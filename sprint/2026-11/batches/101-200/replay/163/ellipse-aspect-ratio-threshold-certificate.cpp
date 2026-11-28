#include <algorithm>
#include <array>
#include <cassert>
#include <cfenv>
#include <cfloat>
#include <cmath>
#include <iostream>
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
constexpr int N=176;
const I R=rat(54,100), rmax=rat(45,100), S=rat(5,6), NN=I(600000);
const int W0[]={0,2052,812,348,187,137,133,160,219};
int W(int i){return i<=8?W0[i]:(i+10)*(i+10);}
I c[500],rp[500],h[400],H[N+1][N+1],X[N+1][N+1],A[N+1],Y[N+1];
I CF1[N+1][N+1],CF2[N+1][N+1];
F d16(int i){return 16.L*i*i-1;}
F d4(int i){return 4.L*i*i-1;}
void majorants(){
  c[0]=I(1);c[1]=I(.5L);rp[0]=I(1);
  for(int k=1;k<500;k++)rp[k]=rp[k-1]*R;
  for(int k=2;k<500;k++)c[k]=c[k-1]*rat(2*k-3,2*k);
  for(int m=0;m<400;m++){
    h[m]=m?c[m]*rp[m]:I(0);
    for(int k=1;k<=32;k++)h[m]=h[m]+c[k]*c[k+m]*rp[2*k+m];
    h[m]=h[m]+rp[66+m]/(I(1)-R*R);
  }
  I q=0;
  // Outside these finite rows the analytic certificate bounds each tail by 10^-12.
  for(int j=1;j<=100;j++){
    I sum=h[0]+I(d16(j))*h[2*j]+rat(1,1000000000000LL);
    for(int i=1;i<=200;i++)if(i!=j){
      I wt=rat(W(i),W(j));
      sum=sum+wt*I(d16(i))*(h[std::abs(i-j)]/I(d4(i+j))+h[i+j]/I(d4(i-j)));
    }
    q=I(std::max(q.u,sum.u));
  }
  assert(q.u<rat(98,100).l);
  I b=rat(1,1000000000000LL);
  for(int i=1;i<=200;i++)b=b+I(10*W(i))*h[i];
  assert(b.u<12000);
  std::cerr<<"majorant finite max="<<q.u<<" rhs bound="<<b.u<<"\n";
}
void coefficients(){
  for(int m=0;m<=N;m++)for(int n=m;n<=N;n+=2){
    if(n==0)continue;
    int k=(n-m)/2;
    if(m==0)H[m][n]=c[k]*c[k]*rp[n];
    else if(!k)H[m][n]=c[m]*rp[n];
    else H[m][n]=-(c[k]*c[k+m]*rp[n]);
  }
  for(int i=1;i<=N;i++)for(int j=1;j<=N;j++)if(i!=j){
    CF1[i][j]=I(d16(i))/I(d4(i+j));
    CF2[i][j]=I(d16(i))/I(d4(i-j));
  }
  for(int n=1;n<=N;n++){
    for(int i=1+(n%2==0);i<=n;i+=2){
      I out=I(2*d16(i))*H[i][n]/I(d4(i));
      for(int k=1;k<n;k++){
        int d=n-k;
        int j0=std::max(1,i-d);if((j0-k)%2!=0)j0++;
        for(int j=j0;j<=std::min(k,i+d);j+=2){
          I z;
          if(i==j){z=-H[0][d];if(2*i<=d)z=z-I(d16(i))*H[2*i][d];}
          else {z=CF1[i][j]*H[std::abs(i-j)][d];if(i+j<=d)z=z+CF2[i][j]*H[i+j][d];}
          out=out+z*X[k][j];
        }
      }
      X[n][i]=out;
      A[n]=A[n]+((i%2)?-out:out);
    }
  }
  A[0]=I(1);
}
I axis(I r,int derivative){
  I s=r/R,v=0;
  for(int n=N;n>=derivative;n--){
    I t=A[n];for(int k=0;k<derivative;k++)t=t*I(n-k)/R;
    v=v*s+t;
  }
  return v;
}
void ycoeff(I r){
 I s=r/R;
 for(int i=1;i<=N;i++){
   I out=0;
   for(int n=N;n>=1;n--)out=out*s+X[n][i];
   Y[i]=out/R;
 }
}
void verify(){
  int RN=512, UN=512;
  I Brr=0,Buu=0,Baxis=0;
  for(int n=1;n<=N;n++){
    I sw=powi(S,n-1)/R;
    if(n>=3){
      Baxis=Baxis+I((F)n*(n-1)*(n-2))*absU(A[n])*powi(S,n-3)/powi(R,3);
    }
    for(int i=1+(n%2==0);i<=n;i+=2){
      I v=absU(X[n][i]);
      if(i>=3)Buu=Buu+v*sw*I((F)i*i*(i*i-1)*(i*i-4))/I(15);
      if(n>=3)Brr=Brr+v*I((F)i*i*(n-1)*(n-2))*powi(S,n-3)/powi(R,3);
    }
  }
  I angularTail=NN/R*powi(S,N), axisTail=NN*powi(S,N+1), derivTail=I(N+1)*angularTail;
  // For n>=N+1, n*S^(n-1) decreases with n.
  assert(I(N+2).u*S.u<N+1);
  std::cerr<<"second derivatives of F rr,uu, and axis derivative: "<<Brr.u<<","<<Buu.u<<","<<Baxis.u<<"\n";
  std::cerr<<"tails angular,axis,deriv: "<<angularTail.u<<","<<axisTail.u<<","<<derivTail.u<<"\n";
  I interp=(Brr*powi(rmax/I(RN),2)+Buu*powi(I(2)/I(UN),2))/I(8)+angularTail;
  I interpAxis=Baxis*powi(rmax/I(RN),2)/I(8)+derivTail;
  std::vector<std::array<I,N+1>> tab(UN+1);
  for(int k=0;k<=UN;k++){
     F u=(F)(2*k-UN)/UN; // dyadic, exact
     F a=0,b=1; // U_{-1}, U_0
     for(int i=1;i<=N;i++){
        I center((F)i*b);
        tab[k][i]=center+I(-1e-8L,1e-8L);
        F t=(2*u)*b-a;a=b;b=t;
     }
  }
  F angularMin=INFINITY, monotoneMax=-INFINITY;
  for(int k=0;k<=RN;k++){
    I r=rmax*rat(k,RN); ycoeff(r);
    monotoneMax=std::max(monotoneMax,axis(r,1).u);
    for(int j=0;j<=UN;j++){
      I v=0;
      for(int i=1;i<=N;i++)v=v+Y[i]*tab[j][i];
      angularMin=std::min(angularMin,v.l);
    }
  }
  std::cerr<<"grid angular minimum/allowance "<<angularMin<<","<<interp.u
           <<" ; axis derivative upper/allowance "<<monotoneMax<<","<<interpAxis.u<<"\n";
  assert((I(angularMin)-interp).l>0);
  assert((I(monotoneMax)+interpAxis).u<0);
  I lo=axis(rat(44446,100000),0)-axisTail,hi=axis(rat(44447,100000),0)+axisTail;
  std::cerr<<"threshold sign brackets "<<lo.l<<","<<hi.u<<"\n";
  assert(lo.l>0 && hi.u<0);
}
int main(){
 static_assert(std::numeric_limits<F>::is_iec559 && FLT_RADIX==2 && LDBL_MANT_DIG>=64 && FLT_EVAL_METHOD==0);
 assert(std::fesetround(FE_TONEAREST)==0);
 majorants();coefficients();verify();std::cout<<"PASS\n";
}
