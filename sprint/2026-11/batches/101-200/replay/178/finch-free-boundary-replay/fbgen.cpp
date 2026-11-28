#include <quadmath.h>
#include <cassert>
#include <cstdio>
#include <vector>
#include <algorithm>
using Q=__float128;
void out(Q x){char b[128];quadmath_snprintf(b,sizeof b,"%.42Qf",x);puts(b);}
Q sq(Q x){return x*x;}
Q force(int a,Q z,Q w,int si){
 Q Z=z+w,D=z-w,U=1+z*w,V=1-z*w, v=1+4*(a*a-1)*sq(z)/sq(1+sq(z)), dd=(1+sq(z))*(1+sq(w));
 Q A[]={a*a*sq(Z)+sq(V),a*a*sq(D)+sq(U),a*a*sq(V)+sq(Z),a*a*sq(U)+sq(D)};
 Q B[]={si*D,Z,U,V}, s=0;
 for(int j=0;j<4;j++)s+=(B[j]/sqrtq(A[j]))*(v*dd/(2*A[j])-1);
 return s/4;
}
std::vector<Q> solve(std::vector<Q> M,int n){
 int s=n+1;
 for(int i=0;i<n;i++){
  int j=i;for(int v=i+1;v<n;v++)if(fabsq(M[v*s+i])>fabsq(M[j*s+i]))j=v;
  for(int k=i;k<=n;k++)std::swap(M[i*s+k],M[j*s+k]);
  assert(M[i*s+i]!=0);
  for(int v=i+1;v<n;v++){Q r=M[v*s+i]/M[i*s+i];for(int k=i+1;k<=n;k++)M[v*s+k]-=r*M[i*s+k];}
 }
 std::vector<Q> R(n);
 for(int i=n-1;i>=0;i--){
  Q u=M[i*s+n];for(int j=i+1;j<n;j++)u-=M[i*s+j]*R[j];
  R[i]=u/M[i*s+i];
 }
 return R;
}
struct Problem{
 int a,N,G;
 std::vector<Q> xs,qs,ws,ys,cs,vs;
 Problem(int a_,int N_,int G_):a(a_),N(N_),G(G_){
  Q pi=acosq(-1);
  for(int i=0;i<G;i++){
   Q x=cosq(pi*(i+.75Q)/(G+.5Q)),q,p,dp;
   for(int rep=0;rep<20;rep++){
    q=1;p=x;
    for(int k=2;k<=G;k++){Q r=((2*k-1)*x*p-(k-1)*q)/k;q=p;p=r;}
    dp=G*(q-x*p)/(1-x*x);
    Q step=p/dp;x-=step;
    if(fabsq(step)<1e-32Q)break;
   }
   qs.push_back((x+1)/2);ws.push_back(1/((1-x*x)*dp*dp));
  }
  for(int i=0;i<N;i++){
   Q x=(1-cosq(pi*i/(N-1)))/2,t=2*x-1;
   xs.push_back(x);
   Q p=1,q=t;
   vs.push_back(p);vs.push_back(q);
   for(int j=2;j<N;j++){Q r=2*t*q-p;p=q;q=r;vs.push_back(q);}
   for(int h=0;h<2;h++)for(int k=0;k<G;k++){
    Q y=h? x+(1-x)*qs[k]:x*qs[k];ys.push_back(y);
    p=1;q=2*y-1;t=q;cs.push_back(p);cs.push_back(q);
    for(int j=2;j<N;j++){Q r=2*t*q-p;p=q;q=r;cs.push_back(q);}
   }
  }
 }
 std::vector<Q> make(Q b){
  std::vector<Q> M((N+1)*(N+2),0);
  for(int i=0;i<N;i++){
   Q x=xs[i],z=b*x,v=1+4*(a*a-1)*sq(z)/sq(1+sq(z)),f=4*b*a*a/((1+sq(z))*v*sqrtq(v));
   Q *row=&M[i*(N+2)];for(int j=0;j<N;j++)row[j]=vs[i*N+j];
   row[N]=f*force(a,z,b,-1);
   for(int h=0;h<2;h++)for(int k=0;k<G;k++){
    int m=(2*i+h)*G+k;
    Q c=f*(h?1-x:x)*ws[k]*force(a,z,b*ys[m],h?-1:1);
    const Q *r=&cs[m*N];
    for(int j=0;j<N;j++)row[j]+=c*r[j];
   }
  }
  Q *r=&M[N*(N+2)];for(int j=0;j<N;j+=2)r[j]=1.Q/(1-j*j);
  r[N]=1;r[N+1]=1;
  return solve(std::move(M),N+1);
 }
};
int main(int argc,char**argv){
 int a=atoi(argv[1]),n=argc>2?atoi(argv[2]):100;Problem p(a,n,n+30);
 Q z=a==3?.6293435396036996Q:.3272743323250452Q,z1=z+1e-14Q,f=0;
 auto r=p.make(z);f=r.back();
 for(int j=0;j<8;j++){r=p.make(z1);Q g=r.back();if(fabsq(g)<1e-31Q)break;
 Q z2=z1-(z1-z)*g/(g-f);z=z1;f=g;z1=z2;}
 fprintf(stderr,"atom diagnostic %.4g N %d\n",(double)r.back(),n);
 printf("%d %d\n",a,n);out(z1);for(int j=0;j<n;j++)out(r[j]);
}
