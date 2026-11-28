#include <algorithm>
#include <array>
#include <cassert>
#include <cfenv>
#include <cfloat>
#include <cmath>
#include <iostream>
#include <fstream>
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

constexpr int J=32,N=300,V=1024;
const I R=rat(13,20), rmax=rat(57,100), rc=rat(287,500), delta=rat(1,256);
const I B=180,S=rmax/R,SC=rc/R;
I A[J+1][N+1], profile[V+1][J+1],P0[J+1],ax[2][N+1],Y[J+1];
void setup(){
 std::ifstream in("spheroid-table.txt");
 long long v;
 const F unit=1.L/(1LL<<42);
 for(int j=1;j<=J;j++)for(int n=0;n<=N;n++){
  assert((bool)(in>>v)); A[j][n]=I((v-2)*unit,(v+2)*unit);
  if(n<j){assert(v==0);A[j][n]=I(0);}
 }
 for(int k=0;k<=V;k++)for(int j=1;j<=J;j++){
   assert((bool)(in>>v)); profile[k][j]=I(v*unit,(v+1)*unit);
 }
 P0[0]=I(1); for(int j=1;j<=J;j++)P0[j]=-P0[j-1]*rat(2*j-1,2*j);
 for(int i=0;i<2;i++)for(int n=0;n<=N;n++){
  I z=n==0?1:0;
  for(int j=1;j<=J;j++) z=z+(i==1?I(1):P0[j])*A[j][n];ax[i][n]=z;
 }
}
I angTail,axisTail,axisDerTail;
I polyAxis(I rr,int ob,int d){
 I s=rr/R,z=0;
 for(int n=N;n>=d;n--){
  I v=ax[ob][n];if(d)v=v*I(n)/R;
  z=z*s+v;
 }
 return z;
}
void ycoeff(I r){
 I s=r/R;
 for(int j=1;j<=J;j++){I value=0;for(int n=N;n>=1;n--)value=value*s+A[j][n];Y[j]=value/R;}
}
void tails(){
 I A0=0,A1=0;
 for(int j=1;j<=J;j++){
   I e=I((4*j+3)*(4*j+3))/I(2);A0=A0+e;A1=A1+I(2*j*j)*e;
 }
 angTail=B*A1*powi(S,N)/(R*(I(1)-S));
 axisTail=B*A0*powi(S,N+1)/(I(1)-S);
 axisDerTail=B*A0*powi(S,N)/R*(I(N+1)/(I(1)-S)+S/powi(I(1)-S,2));
 // Spatial tail: beta-disk at each real center, diagonal-scaled inverse norm <50.
 I eps=I(1)/powi(I(1)-delta/(I(1)-rmax),2)-I(1);
 I corr=I(2)*rmax/(I(1)+rmax*rmax);
 assert((corr*rat(13,12)+eps*rat(25,12)).u<rat(98,100).l);
 assert((I(1)/powi(I(1)+rmax,2)).l>rat(2,5).u);
 assert((I(1)/powi(I(1)-rmax,2)).u<6);
 assert((I(4)/(I(4*J-1)*powi(I(4*J+1),2)*I(4*J+3))).u<(I(1)/powi(I(8000),2)).l);
 I last=B*(I((4*J+3)*(4*J+3))/I(2))*powi(SC,N)/(R*(I(1)-SC));
 for(int n=1;n<=N;n++)last=last+absU(A[J][n])*powi(SC,n-1)/R;
 int j=J+1,a=4*j+3;
 const I C0=I(3*a*a+8*a*6+16*30);
 const I C1=I(2)*(I(a*a*j*j)*I(3)+I(2*a*a*j+8*a*j*j)*I(6)
         +I(a*a+16*a*j+16*j*j)*I(30)+I(8*a+32*j)*I(222)+I(16*2190));
 const I S0=rat(200,8000)*C0*last*rc,S1=rat(200,8000)*C1*last;
 angTail=angTail+S1;axisTail=axisTail+S0;axisDerTail=axisDerTail+S0/delta;
 std::cerr<<"last coefficient over beta: "<<last.u<<"; combined tails angular, value, beta derivative: "
           <<angTail.u<<","<<axisTail.u<<","<<axisDerTail.u<<"\n";
}
void run(I L,I U,int ob){
 const int cells=768;
 I rr=(ob?-L:U)/R,step=(U-L)/I(cells);
 I Hbb=0,Hvv=0,Hder=0;
 for(int n=1;n<=N;n++){
  I pow0=powi(rr,n-1)/R,pow1=n<3?I(0):powi(rr,n-3)/powi(R,3);
  if(n>=3)Hder=Hder+absU(ax[ob][n])*I((F)n*(n-1)*(n-2))*pow1;
  for(int j=1;j<=J;j++){
   I z=absU(A[j][n]);
   if(j>=3)Hvv=Hvv+z*pow0*I(8.L*j*j*(j*j-1)*(j*j-4))/I(15);
   if(n>=3)Hbb=Hbb+z*pow1*I(2.L*j*j*(n-1)*(n-2));
  }
 }
 I err=(Hbb*step*step+Hvv/powi(I(V),2))/I(8)+angTail;
 I errDer=Hder*step*step/I(8)+axisDerTail;
 F mn=INFINITY,dd=-INFINITY;
 for(int k=0;k<=cells;k++){
    I beta=L+I(k)*step; ycoeff(beta);
    I temp=polyAxis(beta,ob,1);
    dd=std::max(dd,(ob?-temp:temp).u);
    for(int t=0;t<=V;t++){
      I val=0;for(int j=1;j<=J;j++)val=val+Y[j]*profile[t][j];mn=std::min(mn,val.l);
    }
 }
 std::cerr<<"oblate="<<ob<<" angular minimum/error: "<<mn<<","<<err.u
          <<" axis derivative max/error: "<<dd<<","<<errDer.u<<"\n";
 assert((I(mn)-err).l>0);
 assert((I(dd)+errDer).u<0);
 I b1=rat(ob?-12060:55620,100000),b2=rat(ob?-12059:55640,100000);
 I p1=polyAxis(b1,ob,0),p2=polyAxis(b2,ob,0);
 std::cerr<<"root grid signs: "<<p1.l<<","<<p2.u<<"; tail "<<axisTail.u<<"\n";
 if(ob){assert((p1+axisTail).u<0);assert((p2-axisTail).l>0);}
 else {assert((p1-axisTail).l>0);assert((p2+axisTail).u<0);}
}

void middle_oblate(){
 I L=rat(-57,100),U=rat(-13,100);
 const int cells=400;
 I h=(U-L)/I(cells),second=0;
 for(int n=2;n<=N;n++)second=second+absU(ax[1][n])*I(n*(n-1))*powi(S,n-2)/powi(R,2);
 I err=second*h*h/I(8)+axisTail;
 F mx=-INFINITY;
 for(int i=0;i<=cells;i++)mx=std::max(mx,polyAxis(L+I(i)*h,1,0).u);
 std::cerr<<"middle oblate polar value max/error: "<<mx<<","<<err.u<<"\n";
 assert((I(mx)+err).u<0);
}
int main(){
 static_assert(std::numeric_limits<F>::is_iec559 && FLT_RADIX==2 && LDBL_MANT_DIG>=64 && FLT_EVAL_METHOD==0);
 assert(std::fesetround(FE_TONEAREST)==0);
 setup();tails();
 run(rat(-13,100),I(0),1);run(I(0),rmax,0);middle_oblate();
 std::cout<<"PASS: two exact first spheroid sign changes\n";
}
