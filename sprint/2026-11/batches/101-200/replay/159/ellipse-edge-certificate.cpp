#include <algorithm>
#include <array>
#include <cassert>
#include <cfenv>
#include <cfloat>
#include <cmath>
#include <iostream>
#include <limits>
#include <vector>
#include "ellipse-edge-constants.h"
using ld=long double;
using ll=long long;
ld dn(ld x){return std::nextafterl(x,-INFINITY);}
ld up(ld x){return std::nextafterl(x,+INFINITY);}
struct I{ld l,u; I(ld x=0):l(x),u(x){} I(ld x,ld y):l(x),u(y){} };
I operator+(I a,I b){return I(dn(a.l+b.l),up(a.u+b.u));}
I operator-(I a,I b){return I(dn(a.l-b.u),up(a.u-b.l));}
I operator-(I a){return I(-a.u,-a.l);}
I operator*(I a,I b){
 if(a.l>=0 && b.l>=0)return I(dn(a.l*b.l),up(a.u*b.u));
 if(a.l>=0 && b.u<=0)return I(dn(a.u*b.l),up(a.l*b.u));
 if(a.u<=0 && b.l>=0)return I(dn(a.l*b.u),up(a.u*b.l));
 if(a.u<=0 && b.u<=0)return I(dn(a.u*b.u),up(a.l*b.l));
 ld x=a.l*b.l,y=a.l*b.u,z=a.u*b.l,w=a.u*b.u;
 return I(dn(std::min({x,y,z,w})),up(std::max({x,y,z,w})));
}
I operator/(I a,I b){assert(b.l>0 || b.u<0); return a*I(dn(1/b.u),up(1/b.l));}
I absI(I a){if(a.l>=0)return a;if(a.u<=0)return -a;return I(0,std::max(-a.l,a.u));}
I sq(I a){I b=absI(a);return I(std::max(0.L,dn(b.l*b.l)),up(b.u*b.u));}
I root(I a){
 assert(a.l>0);
 ld l=std::sqrt(a.l),u=std::sqrt(a.u);
 while(up(l*l)>a.l) l=dn(l);
 while(dn(u*u)<a.u) u=up(u);
 return I(l,u);
}
I rat(ll n,ll d){return I((ld)n)/I((ld)d);}
constexpr ll e18=1000000000000000000LL,e16=10000000000000000LL,e15=1000000000000000LL;
I bracket(ll n){return I(rat(n,e18).l,rat(n+1,e18).u);}
ld mid(I x){return (x.l+x.u)/2;}
struct V {I u,h,d;};
I cheb[16];
std::vector<I> gx,gw;
void init(){
 for(int j=0;j<16;j++)cheb[j]=rat(cheb_n[j],e18); // exact rational interpolation locations
 for(int p=0;p<128;p++) for(int j=0;j<12;j++){
    gx.push_back((I(p)+bracket(gau_x[j]))/I(128));
    gw.push_back(bracket(gau_w[j])/I(128));
 }
 // A direct interval bound on the Lebesgue constant of these rational nodes.
 for(int i=0;i<8192;i++){
  I x((ld)i/8192,(ld)(i+1)/8192),sum=0;
  for(int j=0;j<16;j++){I w=1;for(int k=0;k<16;k++)if(j!=k)w=w*(absI(x-cheb[k])/absI(cheb[j]-cheb[k]));sum=sum+w;}
  assert(sum.u<4);
 }
}
struct Problem{
 int a; I z0, cut, norm; const ll* c; ld cp[50]; std::vector<I> prew, prem;
 Problem(int aa, ll zz, I cc, const ll* co):a(aa),z0(rat(zz,e16)),cut(cc),norm(0),c(co){
  I sum=0,mom=0,cx=0;
  for(int j=0;j<50;j++){
   I v=rat(c[j],e15); cp[j]=mid(v);
   sum=sum+absI(v);mom=mom+I(j*j)*absI(v);cx=cx+I(std::ldexp(1.L,j))*absI(v);
   if(j%2==0) norm=norm+v/I(1-j*j);
  }
  assert(sum.u<6 && mom.u<18 && cx.u<65);
  assert(norm.l>.99L && norm.u<1.01L);
  for(int k=0;k<=8192;k++)assert(density(I((ld)k/8192)).l>.005L);
  for(size_t i=0;i<gx.size();i++){prew.push_back(z0*gx[i]);prem.push_back(gw[i]*density(gx[i])/norm);}
 }
 I density(I x) const {
  assert(x.l>=-1e-15L && x.u<=1+1e-15L && x.u-x.l<1e-15L);
  ld y=std::max(-1.L,std::min(1.L,2*mid(x)-1));
  ld p=1,q=y,s=cp[0]+cp[1]*q;
  for(int j=2;j<50;j++){ld v=(2*y)*q-p;p=q;q=v;s+=cp[j]*q;}
  ld delta=up(std::max(fabsl((y+1)/2-x.l),fabsl(x.u-(y+1)/2))+1e-18L);
  // Stable recurrence error (<1e-16), plus exact polynomial's Lipschitz bound 36.
  ld e=up(1e-16L+36*delta);
  return I(dn(s-e),up(s+e));
 }
 V ker(I z, I w, int side, bool needH, bool needD) const {
  I zp=z+w, zm=z-w, wp=I(1)+z*w, wm=I(1)-z*w;
  I dz=I(1)+sq(z), dw=I(1)+sq(w), D=dz*dw;
  I B[]={side>0?zm:-zm,zp,wp,wm};
  I A[]={I(a*a)*sq(zp)+sq(wm),I(a*a)*sq(zm)+sq(wp),I(a*a)*sq(wm)+sq(zp),I(a*a)*sq(wp)+sq(zm)};
  I V=needH? I(1)+I(4*(a*a-1))*sq(z)/sq(dz):I(0);
  I Bp[]={I(side),I(1),w,-w};
  I Ap[4];
  if(needD) {
   Ap[0]=I(2*a*a)*zp-I(2)*w*wm;Ap[1]=I(2*a*a)*zm+I(2)*w*wp;
   Ap[2]=-I(2*a*a)*w*wm+I(2)*zp;Ap[3]=I(2*a*a)*w*wp+I(2)*zm;
  }
  I u=0,h=0,d=0;
  for(int j=0;j<4;j++){
    I q=root(A[j]);u=u+B[j]*q;
    if(needH)h=h+(B[j]/q)*(V*D/(I(2)*A[j])-I(1));
    if(needD)d=d+Bp[j]*q+B[j]*Ap[j]/(I(2)*q)-I(2)*z*B[j]*q/dz;
  }
  return {u/(I(2)*D),h/I(4),needD?d/(I(2)*D):I(0)};
 }
 V eval(I z,bool split, bool needH, bool needD=false) const {
  I u=0,h=0,d=0;
  if(split){
   I x=z/z0;
   for(int part=0;part<2;part++){
    I l=part?x:I(0), k=part?I(1)-x:x;
    I uu=0,hh=0;
    for(size_t i=0;i<gx.size();i++){
     I y=l+k*gx[i]; I w=z0*y;
     I m=gw[i]*density(y)/norm;
     V f=ker(z,w,part?-1:1,needH,false);
     uu=uu+m*f.u; if(needH)hh=hh+m*f.h;
    }
    u=u+k*uu;if(needH)h=h+k*hh;
   }
  }else{
   for(size_t i=0;i<gx.size();i++){
    V f=ker(z,prew[i],1,needH,needD);
    u=u+prem[i]*f.u; if(needH)h=h+prem[i]*f.h; if(needD)d=d+prem[i]*f.d;
   }  
  }
  // Certified 12-point Gauss error, 128 subintervals: see proof.
  return {u+I(-1e-16L,1e-16L),h+I(-1e-13L,1e-13L),d+I(-1e-15L,1e-15L)};
 }
 void interval_scan(I l,I r,int parts,bool split,int mode,I ref){
  // modes: cap (=0), intermediate forcing only (=1), exterior gap (=2).
  I step=(r-l)/I(parts); assert(step.u<.0078125L);
  ld check1=-INFINITY,check2=-INFINITY;
  for(int k=0;k<parts;k++){
   ld umn=INFINITY,umx=-INFINITY,hmn=INFINITY,hmx=-INFINITY;
   for(int j=0;j<16;j++){
    I z=l+(I(k)+cheb[j])*step;
    V v=eval(z,split,mode!=2);
    I s=v.u-ref; umn=std::min(umn,s.l);umx=std::max(umx,s.u);
    hmn=std::min(hmn,v.h.l);hmx=std::max(hmx,v.h.u);
   }
   I midU=(I(umx)+I(umn))/I(2);
   I U=midU+I(-4,4)*(I(umx)-I(umn))/I(2)+I(-1e-14L,1e-14L);
   I midH=(I(hmx)+I(hmn))/I(2);
   I H=midH+I(-4,4)*(I(hmx)-I(hmn))/I(2)+I(-1e-11L,1e-11L);
   if(mode==0){check1=std::max(check1,absI(U).u);check2=std::max(check2,H.u);}
   if(mode==1)check2=std::max(check2,H.u);
   if(mode==2)check1=std::max(check1,U.u);
   bool ok=(mode==0? (absI(U).u<1e-12L && H.u<-.002L) : mode==1?H.u<-.002L:U.u<-1.5e-5L);
   if(!ok){std::cerr<<"failure a="<<a<<" mode="<<mode<<" cell "<<k<<" U=["<<U.l<<","<<U.u<<"] H=["<<H.l<<","<<H.u<<"]\n";assert(ok);}
  }
  std::cerr<<"a="<<a<<" mode="<<mode<<" extrema "<<check1<<" "<<check2<<"\n";
 }
 void run(){
  V u=eval(z0,false,true,true);
  std::cerr<<"a="<<a<<" edge derivative "<<u.d.l<<" "<<u.d.u<<"\n";assert(absI(u.d).u<1e-12L);
  interval_scan(0,z0,a==3?96:64,true,0,u.u);
  interval_scan(z0,cut,a==3?32:24,false,1,u.u);
  interval_scan(cut,1,96,false,2,u.u);
 }
};
int main(int argc,char**argv){
 static_assert(std::numeric_limits<ld>::is_iec559 && FLT_RADIX==2 && LDBL_MANT_DIG>=64 && FLT_EVAL_METHOD==0);
 assert(std::fesetround(FE_TONEAREST)==0);
 init();
 if(argc==1 || *argv[1]=='3')Problem(3,z3,rat(69,100),coef3).run();
 if(argc==1 || *argv[1]=='5')Problem(5,z5,rat(37,100),coef5).run();
 std::cout<<"PASS\n";
}
