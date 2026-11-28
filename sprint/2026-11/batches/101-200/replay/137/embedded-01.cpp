#include <bits/stdc++.h>
using namespace std; using U=__uint128_t; using M=uint32_t;using P=array<uint8_t,16>;
struct UH { size_t operator()(U u)const{uint64_t x=u,y=u>>64; x^=y+(x<<6)+(x>>2)+0x9e3779b97f4a7c15ull;x^=x>>30;x*=0xbf58476d1ce4e5b9ull;x^=x>>27;x*=0x94d049bb133111ebull;return x^(x>>31);}};
int n,ix[16][16],ord[16],colors[16]; M A[16], cell[16], eqv[16];U best;uint64_t visits;
int nextn;
void setup(int nn){n=nn;for(int i=0,k=0;i<n;i++)for(int j=0;j<i;j++)ix[i][j]=ix[j][i]=k++;}
void canonrec(int j,M rem,U val){
 if(j==n){if(val<best)best=val;return;}
 M avail=rem&cell[colors[j]];
 while(avail){
  int v=__builtin_ctz(avail);avail&=~eqv[v];
  U s=val;for(int i=0;i<j;i++)if(A[v]>>ord[i]&1)s|=U(1)<<ix[i][j];
  if(s<best){ord[j]=v;canonrec(j+1,rem^(1u<<v),s);}
 }
}
U canon(const P& p){
 fill(A,A+n,0);
 for(int i=0;i<n;i++)for(int j=0;j<i;j++)if(p[j]>p[i]){A[j]|=1u<<i;A[i]|=1u<<j;}
 int c[16],nc=0;pair<U,int> a[16];
 for(int i=0;i<n;i++)c[i]=__builtin_popcount(A[i]);
 for(;;){
  for(int i=0;i<n;i++){U sig=U(c[i])<<96; M s=A[i];for(;s;s&=s-1){int j=__builtin_ctz(s);sig+=U(1)<<(5*c[j]);}a[i]={sig,i};}
  sort(a,a+n);
  int k=1;for(int i=0;i<n;i++){k+=i>0&&a[i].first!=a[i-1].first;c[a[i].second]=k-1;}
  if(k==n||k==nc){nc=k;break;}nc=k;
 }
 if(nc==n){U z=0;for(int i=0;i<n;i++)for(int j=0;j<i;j++)if(A[a[i].second]>>a[j].second&1)z|=U(1)<<ix[i][j];return z;}
 fill(cell,cell+n,0);
 for(int i=0;i<n;i++){cell[c[i]]|=1u<<i;colors[i]=c[a[i].second];eqv[i]=1u<<i;}
 for(int i=0;i<n;i++)for(int j=0;j<i;j++)if(c[i]==c[j] && ((A[i]^A[j])&~((1u<<i)|(1u<<j)))==0){eqv[i]|=1u<<j;eqv[j]|=1u<<i;}
 best=~U(0);canonrec(0,(1u<<n)-1,0);
 return best;
}
uint64_t cyc(const P&p,int& cnt){
 M s=(1u<<n)-1;uint64_t c=0;cnt=0;
 while(s){int v=__builtin_ctz(s),j=v,k=0;do{s^=1u<<j;j=p[j];k++;}while(j!=v);c+=1ull<<(4*(k-1));cnt++;}
 return c;
}
string str(const P&p){string z;for(int i=0;i<n;i++){if(i)z+=",";z+=to_string(p[i]+1);}return z;}
void extend(const P&p,int l,vector<P>&out){
 int maxpref[16],mx=-1;for(int j=0;j<=l;j++){maxpref[j]=mx;if(j<l)mx=max(mx,(int)p[j]);}
 bool triple=false;
 for(int j=l;j>=0;j--){
  if(j<l){for(int b=j+1;b<l;b++)for(int c=b+1;c<l;c++)if(p[j]>p[c]&&p[c]>p[b])triple=true;}
  if(triple)break;
  bool hit=false;for(int b=j;b<l;b++)if(p[b]<maxpref[j])for(int c=b+1;c<l;c++)if(p[b]>p[c])hit=true;
  if(hit)continue;
  P q=p;for(int k=l;k>j;k--)q[k]=q[k-1];q[j]=l;out.push_back(q);
 }
}
struct Rec{P p; uint64_t type; int cnt;};
int main(int argc,char**argv){
 int mx=atoi(argv[1]);vector<P> prev(1);
 bool gotT=false;
 for(int l=1;l<=mx;l++){
  vector<P> next;next.reserve(prev.size()*5);for(const P&p:prev)extend(p,l-1,next);
  cerr<<"n "<<l<<" class "<<next.size()<<endl;
  if(l>=7){setup(l);unordered_map<U,Rec,UH> seen;seen.reserve(next.size()/7+1);
   for(const P&p:next){U g=canon(p);int cnt;uint64_t typ=cyc(p,cnt); auto it=seen.find(g);
    if(it==seen.end())seen.emplace(g,Rec{p,typ,cnt});
    else if(it->second.type!=typ){if(!gotT||it->second.cnt!=cnt){cout<<(it->second.cnt!=cnt?"VIOLATION COUNT":"VIOLATION TYPE")<<" n="<<n<<" first "<<str(it->second.p)<<" second "<<str(p)<<" cnt "<<it->second.cnt<<" "<<cnt<<" types "<<it->second.type<<" "<<typ<<endl;if(it->second.cnt!=cnt)return 0;}gotT=true;}
   }
   cerr<<"n "<<l<<" iso "<<seen.size()<<endl;
  }
  prev.swap(next);
 }
}
