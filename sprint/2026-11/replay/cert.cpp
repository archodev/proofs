#include <algorithm>
#include <cassert>
#include <cstdint>
#include <climits>
#include <cstdio>
#include <vector>
#include <array>
using I=long long; using J=__int128_t;
constexpr I U=1LL<<40;
I fl(J n,I d){assert(d>0);J q=n>=0?n/d:-((-n+d-1)/d);assert(LLONG_MIN<q && q<=LLONG_MAX);return I(q);}
I ce(J n,I d){return -fl(-n,d);}
struct R{I l,h;};
R rat(I n,I d){return{fl(J(n)*U,d),ce(J(n)*U,d)};}
R add(R a,R b){return {a.l+b.l,a.h+b.h};} 
R sub(R a,R b){return {a.l-b.h,a.h-b.l};}
R mul(R a,R b){
  J z[4]={J(a.l)*b.l,J(a.l)*b.h,J(a.h)*b.l,J(a.h)*b.h};
  return {fl(*std::min_element(z,z+4),U),ce(*std::max_element(z,z+4),U)};
}
R div(R a,R b){
  assert(b.l>0);
  if(a.l>=0)return{fl(J(a.l)*U,b.h),ce(J(a.h)*U,b.l)};
  return{fl(J(a.l)*U,b.l),ce(J(a.h)*U,a.h>=0?b.l:b.h)};
}
R idiv(R a,I n){return{fl(a.l,n),ce(a.h,n)};}
R itimes(R a,I n){assert(n>=0);return{a.l*n,a.h*n};}
R one{U,U};
R pi{rat(314159265358979LL,100000000000000LL).l,rat(314159265358980LL,100000000000000LL).h};
R polynomial(R x,bool sinc){
  assert(x.l>=0 && x.h<=U*21/10); // 2*pi/3<2.1
  auto x2=mul(x,x); R term=one,out=one;
  for(I k=1;k<=12;++k){term=idiv(mul(term,x2), (2*k)*(2*k+(sinc?1:-1)));out=(k%2?sub:add)(out,term);}
  // Since 2.1^26/26! < 2^-40, next term bounds the alternating tail.
  return {out.l-1,out.h+1};
}
R sinpi_pt(I a){
  assert(0<=a&&a<=U/2);
  auto x=mul(pi,{a,a});return mul(x,polynomial(x,true));
}
R sinpi(R a){
  assert(a.l>=0 && a.h<=U && a.l<=a.h);
  I l=std::min(a.l,U-a.h),h=(a.l<=U/2&&U/2<=a.h)?U/2:std::min(a.h,U-a.l);
  return {std::max<I>(0,sinpi_pt(l).l),std::min<I>(U,sinpi_pt(h).h)};
}
R cosrange(R a){
  return {polynomial({a.h,a.h},false).l,std::min<I>(U,polynomial({a.l,a.l},false).h)};
}
I dist(I a){I t=a%U;if(t<0)t+=U;return std::min(t,U-t);}
R torus(R r){
  I m=(r.l+r.h)/2, rad=std::max(m-r.l,r.h-m);
  I d=dist(m);
  return {std::max<I>(0,d-rad),std::min<I>(U/2,d+rad)};
}
R X[26],SN[26];
void setup(){for(int n=3;n<=24;n++){X[n]=idiv(pi,n);SN[n]=polynomial(itimes(X[n],2),true);}}
struct H{R w[3],ang[3],sum;};
H initialize(R a,R b){
  R c=sub(one,add(a,b)); c={std::max<I>(0,c.l),std::min<I>(U,c.h)};
  H h{{sinpi(b),sinpi(c),sinpi(a)},{{0,0},idiv(sub(one,a),2),idiv(sub(itimes(one,2),add(a,b)),2)},{}};
  h.sum=add(add(h.w[0],h.w[1]),h.w[2]);return h;
}
R area(H h,int n){
  // max_i D_i, where D_i is the weighted 1-cos direction loss.
  R loss{0,0};
  R g[3][3];
  for(int i=0;i<3;i++)for(int j=i;j<3;j++){
    auto d = i==j ? X[n] : mul(X[n],sub(one,itimes(torus(itimes(sub(h.ang[i],h.ang[j]),n)),2)));
    if(d.l<0)d.l=0;
    g[i][j]=g[j][i]=sub(one,cosrange(d));
  }
  for(int i=0;i<3;i++){
    R total{0,0};
    for(int j=0;j<3;j++)total=add(total,mul(h.w[j],g[i][j]));
    auto dl=div(total,h.sum); loss={std::max(loss.l,dl.l),std::max(loss.h,dl.h)};
  }
  R Hn=sub(one,loss);
  // The weighted cosines are never below cos(pi/n), at least 1/2.
  Hn.l=std::max(Hn.l,U/2); 
  return div(SN[n],mul(Hn,Hn));
}
constexpr int good[]={3,4,5,7,9,10,11,12,13,15};
constexpr int bad[]={6,8,14,16,17,18,19,20,21,22,23};
struct Box{I a,b,c,d;int depth;};
int main(){
  setup();
  auto tail=div(polynomial(X[24],true),cosrange(X[24]));
  // A square fits with area > 2 sqrt(3), larger than every n>=6 upper bound,
  // whenever b<=1/100, since all outward normals differ from a horizontal ray by <=2*pi*b.
  // Square area >= 4/(1+pi/50)^2 > 7/2 > 2 sqrt(3).
  std::vector<Box> s{{0,U/2,0,U/2,0}};
  I count=0,passed=0,skipped=0,maxdep=0,minmargin=U;
  while(s.size()){
    auto [a,b,c,d,depth]=s.back();s.pop_back();++count;
    if(a>d || a+2*c>U){++skipped;continue;}
    if(d<=U/100){++skipped;continue;}
    R ar{a,std::min(b,d)},br{std::max(c,a),d};
    auto h=initialize(ar,br);bool ok=false;
    if(h.sum.l>0){
      I lower=0,upper=tail.h;
      for(int n:good)lower=std::max(lower,area(h,n).l);
      if(lower>upper){
        for(int n:bad){upper=std::max(upper,area(h,n).h);if(upper>=lower)break;}
        if(lower>upper){ok=true;minmargin=std::min(minmargin,lower-upper);}
      }
    }
    if(ok){++passed;maxdep=std::max<I>(maxdep,depth);continue;}
    if(depth>=22){
      printf("FAIL depth %d a,b=%0.14Lf,%0.14Lf visited %lld\n",depth,(a+b)/2.L/U,(c+d)/2.L/U,count);return 1;
    }
    I m=(a+b)/2,n=(c+d)/2;
    s.push_back({a,m,c,n,depth+1});s.push_back({m,b,c,n,depth+1});
    s.push_back({a,m,n,d,depth+1});s.push_back({m,b,n,d,depth+1});
  }
  printf("PASS total=%lld proven=%lld analytic/empty=%lld maxdepth=%lld minmargin=%lld/%lld tail<%.12Lf\n",count,passed,skipped,maxdep,minmargin,U,tail.h/(long double)U);
  // Point witnesses: (a,b) are sorted angles divided by pi.
  constexpr int wit[][3]={{3,206,327},{4,45,278},{5,205,238},{7,165,355},{9,95,316},{10,191,401},{11,78,267},{12,161,339},{13,75,224},{15,70,194}};
  for(auto row:wit){
    H h=initialize(rat(row[1],1000),rat(row[2],1000));auto score=area(h,row[0]);
    I threat=tail.h;
    for(int n=3;n<=23;n++)if(n!=row[0])threat=std::max(threat,area(h,n).h);
    assert(score.l>threat);
    printf("n=%d, angles=(%d,%d,%d)*pi/1000, certified normalized gap > %.12Lf\n",row[0],row[1],row[2],1000-row[1]-row[2],(score.l-threat)/(long double)U);
  }
}
