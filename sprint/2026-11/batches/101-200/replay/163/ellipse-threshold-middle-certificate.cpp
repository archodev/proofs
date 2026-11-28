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
constexpr int N=264;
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
  assert(b.u<6200);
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

void interval_negative(I L,I U){
 const int cells=300;
 I B=0,SS=U/R;
 for(int n=2;n<=N;n++)B=B+I(n*(n-1))*absU(A[n])*powi(SS,n-2)/powi(R,2);
 I tail=I(310000)*powi(SS,N+1);
 I h=(U-L)/I(cells);
 I err=B*powi(h,2)/I(8)+tail;
 F mx=-INFINITY;
 for(int j=0;j<=cells;j++){I v=axis(L+I(j)*h,0);mx=std::max(mx,v.u);}
 std::cerr<<"interval "<<L.l<<","<<U.u<<" grid maximum "<<mx<<" error "<<err.u<<"\n";
 assert((I(mx)+err).u<0);
}
int main(){
 static_assert(std::numeric_limits<F>::is_iec559 && FLT_RADIX==2 && LDBL_MANT_DIG>=64 && FLT_EVAL_METHOD==0);
 assert(std::fesetround(FE_TONEAREST)==0);
 majorants();coefficients();
 interval_negative(rat(45,100),rat(47,100));
 interval_negative(rat(47,100),rat(50,100));
 std::cout<<"PASS\n";
}
