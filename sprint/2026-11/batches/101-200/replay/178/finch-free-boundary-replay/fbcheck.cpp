// C++17 + GNU IEEE-754 binary128: compile without fast-math and without NDEBUG.
#include <quadmath.h>
#include <algorithm>
#include <cassert>
#include <cfenv>
#include <cfloat>
#include <fstream>
#include <stdexcept>
#include <iostream>
#include <string>
#include <vector>
using Q=__float128;
static_assert(FLT_RADIX==2 && FLT128_MANT_DIG==113);
Q dn(Q x){return x-(fabsq(x)*0x1p-110Q+0x1p-1000Q);}
Q up(Q x){return x+(fabsq(x)*0x1p-110Q+0x1p-1000Q);}
struct I{Q l,u; I(Q x=0):l(x),u(x){} I(Q a,Q b):l(a),u(b){} };
I operator+(I a,I b){return I(dn(a.l+b.l),up(a.u+b.u));}
I operator-(I a,I b){return I(dn(a.l-b.u),up(a.u-b.l));}
I operator-(I a){return I(-a.u,-a.l);}
I operator*(I a,I b){
 if(a.l>=0 && b.l>=0)return I(dn(a.l*b.l),up(a.u*b.u));
 if(a.l>=0 && b.u<=0)return I(dn(a.u*b.l),up(a.l*b.u));
 if(a.u<=0 && b.l>=0)return I(dn(a.l*b.u),up(a.u*b.l));
 if(a.u<=0 && b.u<=0)return I(dn(a.u*b.u),up(a.l*b.l));
 Q x=a.l*b.l,y=a.l*b.u,z=a.u*b.l,w=a.u*b.u;
 return I(dn(std::min({x,y,z,w})),up(std::max({x,y,z,w})));
}
I operator/(I a,I b){assert(b.l>0 || b.u<0);return a*I(dn(1/b.u),up(1/b.l));}
Q mag(I a){return std::max(-a.l,a.u);}
Q mid(I a){return (a.l+a.u)*.5Q;}
I sq(I a){if(a.u<=0)a=-a;return I(a.l<=0?0:dn(a.l*a.l),up(std::max(-a.l,a.u)*std::max(-a.l,a.u)));}
I root(I a){assert(a.l>0);
 Q l=sqrtq(a.l),u=sqrtq(a.u);
 while(up(l*l)>a.l)l=dn(l);
 while(dn(u*u)<a.u)u=up(u);
 return I(l,u);
}
void show(const char *label,Q x){char s[100];quadmath_snprintf(s,sizeof s,"%.39Qf",x);std::cerr<<label<<s<<"\n";}
Q thresh(const char* s){return strtoflt128(s,nullptr);}// used only at wide-margin guards, not as exact data
I integer(std::string s){
 bool neg=s[0]=='-';I n;
 for(size_t i=neg;i<s.size();i++){assert(s[i]>='0'&&s[i]<='9');n=n*I(10)+I(s[i]-'0');}
 return neg?-n:n;
}
I p10(int n){I d=1;for(int i=0;i<n;i++)d=d*I(10);return d;}
I decimal(std::string s){
 int n=0;size_t i=s.find('.');
 if(i!=std::string::npos){n=s.size()-i-1;s.erase(i,1);}
 return integer(s)/p10(n);
}
I bracket(std::string s){I x=integer(s),d=p10(42);return I((x/d).l,((x+I(1))/d).u);}
constexpr int G=56,J=32;
I cn[J];std::vector<I> q,w;
void init(){
 std::ifstream in("fbconstants.dat");assert(in.good());std::string p,a,b;
 for(int j=0;j<G;j++){in>>p>>a>>b;q.push_back(bracket(a));w.push_back(bracket(b));}
 for(int j=0;j<J;j++){in>>a;cn[j]=bracket(a);}
 assert(in.good());
 std::vector<I> q0=q,w0=w;q.clear();w.clear();
 for(int k=0;k<8;k++)for(int j=0;j<G;j++){q.push_back((I(k)+q0[j])/I(8));w.push_back(w0[j]/I(8));}
}
struct P {
 int a,n;I b,norm,cut;std::vector<I> c,ww,wm;std::vector<Q> cp;
 P(int A):a(A){
  std::ifstream in(a==3?"fb3.dat":"fb5.dat");
  int h;in>>h>>n;assert(h==a&&n>=2&&n<=140);std::string s;
  in>>s;b=decimal(s);assert(b.l>.32Q&&b.u<.64Q);cut=I(a==3?69:37)/I(100);
  I cs,ds,gs;
  for(int j=0;j<n;j++){
   in>>s;assert(in.good());I x=decimal(s);Q u=mid(x);
   assert(mag(x-I(u))<1e-30Q);
   c.push_back(x);cp.push_back(u);
   cs=cs+I(mag(x));ds=ds+I(j*j)*I(mag(x));gs=gs+I(ldexpq(1,j))*I(mag(x));
   if(j%2==0)norm=norm+x/I(1-j*j);
  }
  assert(cs.u<6 && ds.u<18 && gs.u<65 && norm.l>.99Q && norm.u<1.01Q);
  // Sharper bound than required for the Chebyshev center arithmetic.
  I centers=0;for(int j=0;j<n;j++)centers=centers+I(mag(c[j]-I(cp[j])));show("centers ",centers.u);assert(centers.u<6e-31Q);
  for(int k=0;k<=8192;k++)assert(poly(I(k)/I(8192)).l>.005Q);
  for(size_t j=0;j<q.size();j++){
   ww.push_back(b*q[j]);wm.push_back(w[j]*poly(q[j])/norm);
  }
  // Transfer the robust transition forcing and outside gap from the old trial.
  std::ifstream old("fb-old.dat");assert(old.good());
  for(int k=0;k<2;k++){
    old>>h>>s;I oldb=decimal(s);I change=0,oldnorm=0;
    for(int j=0;j<50;j++){
     old>>s; I d=integer(s)/I(1000000000000000LL);
     change=change+I(mag(c[j]-d));if(j%2==0)oldnorm=oldnorm+d/I(1-j*j);
    }
    for(int j=50;j<n;j++)change=change+I(mag(c[j]));
    if(h==a){assert(mag(b-oldb)<1e-12Q);assert(change.u<1e-11Q);assert(oldnorm.l>.99Q);}
  }
 }
 I poly(I x) const {
  assert(x.l>-1e-30Q&&x.u<1+1e-30Q);
  Q y=std::max(-1.Q,std::min(1.Q,2*mid(x)-1));
  Q p=1,r=y,s=cp[0]+cp[1]*r;
  for(int j=2;j<n;j++){Q q=2*y*r-p;p=r;r=q;s+=cp[j]*r;}
  Q d=up(std::max(fabsq((y+1)/2-x.l),fabsq(x.u-(y+1)/2))+1e-32Q);
  Q e=up(1e-30Q+36*d);
  return I(dn(s-e),up(s+e));
 }
 I K(I z,I w,int si,bool derivative=false) const{
  I zp=z+w,zm=z-w,U=I(1)+z*w,V=I(1)-z*w,x=I(1)+sq(z),D=x*(I(1)+sq(w)),k=a*a;
  I B[]={si>0?zm:-zm,zp,U,V};
  I A[]={k*sq(zp)+sq(V),k*sq(zm)+sq(U),k*sq(V)+sq(zp),k*sq(U)+sq(zm)};
  I out=0;
  if(!derivative)for(int j=0;j<4;j++)out=out+B[j]*root(A[j]);
  else{
   I Bp[]={si,1,w,-w};
   I halfAp[]={k*zp-w*V,k*zm+w*U,zp-k*w*V,zm+k*w*U};
   for(int j=0;j<4;j++){I r=root(A[j]);out=out+Bp[j]*r+B[j]*(halfAp[j]/r-I(2)*z*r/x);}
  }
  return out/(I(2)*D);
 }
 I eval(I z,bool split,bool deriv=false) const {
  I ans;
  if(!split)for(size_t i=0;i<ww.size();i++)ans=ans+wm[i]*K(z,ww[i],1,deriv);
  else{
   I x=z/b,y=I(1)-x,U=0,V=0;
   for(size_t i=0;i<q.size();i++){
    I t=x*q[i],u=x+y*q[i];
    U=U+w[i]*poly(t)*K(z,b*t,1);
    V=V+w[i]*poly(u)*K(z,b*u,-1);
   }
   ans=(x*U+y*V)/norm;
  }
  return ans+I(-1e-28Q,1e-28Q);
 }
 void run() const {
  I U=eval(b,false),D=eval(b,false,true);
  show("U(ref) low  ",U.l);show("U(ref) high ",U.u);
  show("U'(ref) abs ",mag(D));
  const int M=64;
  I l=b/I(M);assert(l.u<I(1).l/96);
  Q d=0;
  for(int k=0;k<M;k++)for(int j=0;j<J;j++){
   I z=(I(k)+cn[j])*l;
   d=std::max(d,mag(eval(z,true)-U));
  }
  // Uniform error from degree-31 Chebyshev interpolation (sum |L_j|<=64).
  I e=I(64)*I(d)+I(1e-29Q);
  show("cap error upper ",e.u);assert(e.u<1e-25Q);
  assert(mag(D)<1e-25Q);
  I Mplus=I((U-e).l,(U+I(2)*I(std::max(e.u,mag(D)))+e).u);
  show("Mplus lower ",Mplus.l); show("Mplus upper ",Mplus.u);
  // Compare against exact decimal bracketing claims, in companion data.
  std::ifstream acc("fb-claim.dat");std::string t,s;int h;
  for(int k=0;k<2;k++){acc>>h>>t>>s;if(h==a){assert(Mplus.l>decimal(t).u);assert(Mplus.u<decimal(s).l);}}
 }
};
int main(int argc,char**argv){
 assert(std::fesetround(FE_TONEAREST)==0);
 assert(scalbnq(1,113)+1==scalbnq(1,113));
 init();
 if(argc==1 || *argv[1]=='3')P(3).run();
 if(argc==1 || *argv[1]=='5')P(5).run();
 std::cout<<"PASS\n";
}
