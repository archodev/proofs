#include <algorithm>
#include <array>
#include <cassert>
#include <cfenv>
#include <cfloat>
#include <cmath>
#include <iostream>
#include <fstream>
#include <cstdlib>
#include <chrono>
#include <limits>
#include <vector>
using F = long double;
F pad(F x){return std::fabs(x)*0x1p-62L+0x1p-2000L;}
F dn(F x){return x-pad(x);}
F up(F x){return x+pad(x);}
struct I {F l,u; I(F x=0):l(x),u(x){} I(F a,F b):l(a),u(b){} bool z()const{return l==0&&u==0;}};
I operator+(I a,I b){if(a.z())return b;if(b.z())return a;return I(dn(a.l+b.l),up(a.u+b.u));}
I operator-(I a){return I(-a.u,-a.l);}
I operator-(I a,I b){return a+-b;}
I operator*(I a,I b){
 if(a.z()||b.z())return I(0);
 if(a.l>=0&&b.l>=0)return I(dn(a.l*b.l),up(a.u*b.u));
 if(a.u<=0&&b.u<=0)return I(dn(a.u*b.u),up(a.l*b.l));
 if(a.l>=0&&b.u<=0)return I(dn(a.u*b.l),up(a.l*b.u));
 if(a.u<=0&&b.l>=0)return I(dn(a.l*b.u),up(a.u*b.l));
 F x=a.l*b.l,y=a.l*b.u,z=a.u*b.l,w=a.u*b.u;
 return I(dn(std::min({x,y,z,w})),up(std::max({x,y,z,w})));
}
I operator/(I a,I b){assert(b.l*b.u>0);return a*I(dn(1/b.u),up(1/b.l));}
F amax(I a){return std::max(std::fabs(a.l),std::fabs(a.u));}
I absU(I a){return I(amax(a));}
I powi(I a,int n){I res(1);while(n){if(n&1)res=res*a;a=a*a;n>>=1;}return res;}
I rat(long long n,long long d){return I(n)/I(d);}

I sq(I a) {
 if(a.l>=0)return I(std::max(0.L,dn(a.l*a.l)),up(a.u*a.u));
 if(a.u<=0)return sq(-a);
 return I(0,up(std::max(a.l*a.l,a.u*a.u)));
}
I sqrtI(I a) {
 assert(a.l>=0);
 F lo=std::sqrt(a.l),hi=std::sqrt(a.u);
 if(lo>0) while(up(lo*lo)>a.l)lo=dn(lo);
 if(hi>0) while(dn(hi*hi)<a.u)hi=up(hi);
 return I(lo,hi);
}
I absI(I a){
 if(a.l>=0)return a;if(a.u<=0)return -a;
 return I(0,std::max(-a.l,a.u));
}
struct J{
 I v,k,s;
 J(I a=I(0),I b=I(0),I c=I(0)):v(a),k(b),s(c){}
};
J operator+(J a,J b){return J(a.v+b.v,a.k+b.k,a.s+b.s);}
J operator-(J a){return J(-a.v,-a.k,-a.s);}
J operator-(J a,J b){return a+-b;}
J operator*(J a,J b){return J(a.v*b.v,a.k*b.v+a.v*b.k,a.s*b.v+a.v*b.s);}
J operator/(J a,J b){I inv=I(1)/b.v,x=a.v*inv;return J(x,(a.k-x*b.k)*inv,(a.s-x*b.s)*inv);}
J sq(J a){return J(sq(a.v),I(2)*a.v*a.k,I(2)*a.v*a.s);}
J sqrtI(J a){
 I x=sqrtI(a.v);assert(x.l>0);
 I p=I(.5L)/x;return J(x,p*a.k,p*a.s);
}
J absI(J a){
 if(a.v.l>=0)return a;if(a.v.u<=0)return -a;
 F dk=amax(a.k),ds=amax(a.s);return J(absI(a.v),I(-dk,dk),I(-ds,ds));
}
I ROOT2,MARGIN;
struct Test{int mode;I t,c;};
struct Slab{I lo,hi;bool thin;std::vector<Test> ts; I sum;};

template <class T>
T evaluate(const Slab& b,T k,T z){
 const T one=I(1),two=I(2),half=I(.5L),quarter=I(.25L);
 T ps=b.thin?k*z:T(ROOT2)*z;
 T u=b.thin?z:ps/k;
 T aa=sq(ps),w=sq(k);
 T v=u*sqrtI(one-quarter*aa);
 T d0=u*sqrtI(quarter*sq(u)+one-quarter*aa);
 auto opp=[&](T B,T x){
     return w*sq(x)/(sqrtI(sq(B)+sq(w*x))+B);
 };
 T g0=opp(two-half*aa,v);
 T f=-T(b.sum)*(d0+g0);
 for(const auto& [mode,tt,cc]:b.ts){
    T t=mode?T(tt)/k:T(tt);
    T pt=mode?T(tt):k*t;
    T pp=sq(pt);
    T vt=t*sqrtI(one-quarter*pp);
    T B=two-half*(aa+pp);
    T vp=vt+v,vm=vt-v,tp=t+u,tm=t-u;
    T ratio1=half*tp*B/vp, ratio2=vp/tp;
    T d1=absI(tm)*sqrtI(quarter*sq(tp)+sq(ratio1));
    T d2=tp*sqrtI(quarter*sq(tm)+sq(ratio2));
    T qo=half*(opp(B,vp)+opp(B,vm));
    f=f+T(cc)*(half*(d1+d2-sq(t))+qo);
 }
 return f;
}
long long boxes=0,visits=0;
F maxdepth=0,min_cert=INFINITY;
bool verify(const Slab& slab,F kl,F ku,F zl,F zu,int d){
 ++boxes; if(d>100 || boxes>10000000)return false;
 maxdepth=std::max(maxdepth,(F)d);
 F km=(kl+ku)/2,zm=(zl+zu)/2;
 I f0=evaluate(slab,I(km),I(zm));
 if(f0.u<MARGIN.l){
   std::cerr<<"bad witness at "<<km<<" "<<zm<<" margin "<<f0.u<<"\n";return false;
 }
 J v=evaluate(slab,J(I(kl,ku),I(1)),J(I(zl,zu),I(0),I(1)));
 if(v.v.l>MARGIN.u){++visits;min_cert=std::min(min_cert,v.v.l);return true;}
 I ek=I(amax(v.k))*absI(I(ku)-I(kl))*I(.5L);
 I es=I(amax(v.s))*absI(I(zu)-I(zl))*I(.5L);
 // A machine midpoint need not lie exactly in the middle: use the actual radius.
 I rk=I(std::max((I(km)-I(kl)).u,(I(ku)-I(km)).u));
 I rs=I(std::max((I(zm)-I(zl)).u,(I(zu)-I(zm)).u));
 I err=rk*I(amax(v.k))+rs*I(amax(v.s));
 if((f0-err).l>MARGIN.u){++visits;min_cert=std::min(min_cert,(f0-err).l);return true;}
 if(ek.u>es.u) {
  if(km==kl||km==ku)return false;
  return verify(slab,kl,km,zl,zu,d+1)&& verify(slab,km,ku,zl,zu,d+1);
 } else {
  if(zm==zl||zm==zu)return false;
  return verify(slab,kl,ku,zl,zm,d+1)&& verify(slab,kl,ku,zm,zu,d+1);
 }
}
int main(int argc,char**argv){
 static_assert(std::numeric_limits<F>::is_iec559 && FLT_RADIX==2 && LDBL_MANT_DIG>=64 && LDBL_MIN_EXP<=-4000 && FLT_EVAL_METHOD==0);
 assert(std::fesetround(FE_TONEAREST)==0);
 ROOT2=sqrtI(I(2)); MARGIN=rat(1,10000);
 std::ifstream in("nonreentry-data.txt");
 int N; assert((bool)(in>>N));
 const int first=argc>1?std::atoi(argv[1]):0;
 const int last=argc>2?std::atoi(argv[2]):N;
 int prev=0;
 for(int i=0;i<N;i++){
   int l,r,th,n;assert((bool)(in>>l>>r>>th>>n));
   assert(l==prev&&r>l);prev=r;
   assert(th==0||th==1);assert((th==1)==(i==0));
   assert(n>0&&n<=60);
   I lo=l?rat(l,100000):I(0),hi=r==33334?rat(1,3):rat(r,100000);
   Slab b{lo,hi,th!=0,{},I(0)};
   I tail=0,total=0;
   for(int j=0;j<n;j++){
    int a;long long c; assert((bool)(in>>a>>c));assert(a!=0);
    I t=rat(a>0?a:-a,1000),co=rat(c,10000000000LL);
    b.ts.push_back(Test{a<0,t,co});b.sum=b.sum+co;total=total+absI(co);
    if(th){
      assert(a>0&&a<=16000);
      tail=tail+co*(-sq(t)+I(c>0?-2:63));
    }else{
      assert((a>0&&a<=4000)||(a<0&&a>=-1400));
    }
   }
   assert(total.u<2);
   if(th){
       assert(r==7500); 
       assert((I(1)-sq(rat(75,1000)*I(16))/I(2)).l>rat(27,100).u);
       assert((sq(rat(10,7)+rat(75,1000)*I(16))/(I(2)*rat(27,100))).u<15);
       assert(tail.l>MARGIN.u);
   }
   if(i<first||i>=last)continue;
   boxes=visits=0;maxdepth=0;min_cert=INFINITY;
   bool ok=verify(b,lo.l,hi.u,0,th?16:1,0);
   std::cerr<<"slab "<<i<<" "<<l<<".."<<r<<" (thin "<<th<<") boxes="<<boxes
      <<" leaves="<<visits<<" depth="<<maxdepth<<" min="<<min_cert<<" ok="<<ok<<"\n";
   assert(ok);
 }
 assert(prev==33334);
 in>>std::ws; assert(in.eof());
 std::cout<<(first==0&&last==N?"PASS: full continuous nonreentry dual certificates\n":"PASS: selected nonreentry slabs\n");
}
