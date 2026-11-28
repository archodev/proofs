#include <array>
#include <cassert>
#include <iostream>
#include <map>
#include <vector>
using namespace std;
using V=array<int,3>;
int Q;
int mod(int x){x%=Q; return x<0?x+Q:x;}
int dot(V a,V b){return mod(a[0]*b[0]+a[1]*b[1]+a[2]*b[2]);}
V cof(V b,V c){return {mod(b[1]*c[2]+b[2]*c[1]),mod(b[0]*c[2]+b[2]*c[0]),mod(b[0]*c[1]+b[1]*c[0])};}
int per(V a,V b,V c){return dot(a,cof(b,c));}
int det(V a,V b,V c){return mod(a[0]*(b[1]*c[2]-b[2]*c[1])+a[1]*(b[2]*c[0]-b[0]*c[2])+a[2]*(b[0]*c[1]-b[1]*c[0]));}
struct U {vector<int> all; vector<int> basis;int plane;};
int main(int argc,char**argv){
 Q=stoi(argv[1]);
 vector<V> v;
 for(int a=0;a<Q;a++)for(int b=0;b<Q;b++)for(int c=0;c<Q;c++)
 if((a==1)||(!a&&b==1)||(!a&&!b&&c==1))v.push_back(V{a,b,c});
 int N=v.size();
 vector<U> S;
 for(int i=0;i<N;i++)S.push_back(U{{i},{i},0});
 for(int i=0;i<N;i++){
  vector<int> z;
  for(int j=0;j<N;j++)if(dot(v[i],v[j])==0)z.push_back(j);
  S.push_back(U{z,{z[0],z[1]},1});
 }
 long long total[4]={};
 for(const auto& X:S)for(const auto& Y:S)for(const auto& Z:S){
  bool ok=true;
  for(int x:X.basis)for(int y:Y.basis)for(int z:Z.basis)if(per(v[x],v[y],v[z]))ok=false;
  if(!ok)continue;
  vector<V> feasible;
  for(int x:X.all)for(int y:Y.all)for(int z:Z.all)if(det(v[x],v[y],v[z]))feasible.push_back(V{x,y,z});
  if(feasible.empty())continue;
  int bits=X.plane+2*Y.plane+4*Z.plane;
  for(int sub=bits; ;sub=(sub-1)&bits){
   map<V,int> M;
   for(V u:feasible){
    for(int t=0;t<3;t++)if(!(sub&(1<<t)))u[t]=0;
    M[u]++;
   }
   int ss=__builtin_popcount(sub)%2?-1:1;
   for(auto [u,c]:M)total[X.plane+Y.plane+Z.plane]+=ss*c*c;
   if(!sub)break;
  }
 }
 long long f=1;for(int k=0;k<6;k++)f*=Q-1;
 for(int k=0;k<=3;k++)cout<<total[k]*f<<' ';
 cout<<endl;
}
