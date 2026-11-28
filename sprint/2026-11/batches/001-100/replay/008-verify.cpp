#include <bits/stdc++.h>
using namespace std;
using U=uint64_t;
using F=vector<int>;
struct Obj{ vector<F> f; };
int n;
bool found(const U *a,int u,int d,U seen){
 if(d==6)return true;
 U ext=a[u]&~seen;
 while(ext){int v=__builtin_ctzll(ext);ext&=ext-1;if(found(a,v,d+1,seen|a[u]|(1ull<<u)))return true;}
 return false;
}
void build(const Obj &g,U *a,int T[45][45],int N){
 fill(a,a+N,0);
 for(const auto &f:g.f)for(int k=0;k<(int)f.size();k++){
  int i=f[k],j=f[(k+1)%f.size()],l=f[(k+f.size()-1)%f.size()];T[i][j]=l;a[i]|=1ull<<j;
 }
}
string canon(const U *a,int R[45][45],int N){
 int d[45],min1=46,min2=46,P[45][45];
 for(int v=0;v<N;v++){d[v]=__builtin_popcountll(a[v]); min1=min(min1,d[v]);
  for(U q=a[v];q;q&=q-1){int w=__builtin_ctzll(q);P[v][R[v][w]]=w;}
 }
 for(int v=0;v<N;v++)if(d[v]==min1)for(U q=a[v];q;q&=q-1)min2=min(min2,d[__builtin_ctzll(q)]);
 string best;
 for(int v=0;v<N;v++)if(d[v]==min1)for(U q=a[v];q;q&=q-1){int w=__builtin_ctzll(q);if(d[w]!=min2)continue;
  for(int s=0;s<2;s++){
   int (*T)[45]=s?P:R;
   int id[45],ord[45],par[45];fill(id,id+N,-1);
   id[v]=0;id[w]=1;ord[0]=v;ord[1]=w;par[v]=w;par[w]=v;
   int k=2;char out[7*45];int pos=0;
   for(int j=0;j<N;j++){
     int u=ord[j],z=par[u];out[pos++]=d[u];
     do{if(id[z]<0){id[z]=k;ord[k++]=z;par[z]=u;}out[pos++]=id[z];z=T[u][z];}while(z!=par[u]);
   }
   if(best.empty()||lexicographical_compare(out,out+pos,best.begin(),best.end()))best.assign(out,out+pos);
  }
 }
 return best;
}
void dump(const Obj&g,int N){
 U a[45];int R[45][45];build(g,a,R,N);
 printf("EDGES:");for(int i=0;i<N;i++)for(int j=i+1;j<N;j++)if(a[i]>>j&1)printf(" (%d,%d)",i,j);puts("");
 printf("FACES:");for(F f:g.f){printf(" (");for(int v:f)printf("%d,",v);printf(")");}puts("");fflush(stdout);
}

bool hasP(const U*a,int n,int v) {
 if(found(a,n,1,1ull<<n)||found(a,v,1,1ull<<v))return true;
 for(int k=0;k<n;k++)if(k!=v&&found(a,k,1,1ull<<k))return true;
 return false;
}

bool art(const U *a,int u,int par,U &seen,int *tin,int &timer,U mask,int &l){
 seen|=1ull<<u;l=tin[u]=++timer; int child=0;
 for(U es=a[u]&mask;es;es&=es-1){int v=__builtin_ctzll(es);if(v==par)continue;
   if((seen>>v)&1)l=min(l,tin[v]);else{int r;if(art(a,v,u,seen,tin,timer,mask,r))return true;l=min(l,r);child++;if(par>=0&&r>=tin[u])return true;}
 }
 return par<0&&child>1;
}
bool three(const U*a,int n,int v){
 if(__builtin_popcountll(a[v])<3||__builtin_popcountll(a[n-1])<3)return false;
 // Parent is 3-connected. If both split vertices survive deletions, contraction
 // of the connecting edge proves connectivity. If both are deleted,
 // connectivity follows by deleting the old split vertex in the parent.
 for(int u:{v,n-1}){
   U mask=((1ull<<n)-1)^(1ull<<u),seen=0;int tin[45],timer=0,l;
   if(art(a,u==0?1:0,-1,seen,tin,timer,mask,l)||seen!=mask)return false;
 }
 return true;
}
void run(const Obj&g,int n,int defect,int D,vector<vector<Obj>>&out,vector<unordered_set<string>>&known,vector<long long>&tries,vector<long long>&free) {
 U a[45];int R[45][45];build(g,a,R,n);
 for(int v=0;v<n;v++){
  vector<int>cy;int z=__builtin_ctzll(a[v]);do{cy.push_back(z);z=R[v][z];}while(z!=cy[0]);
  int d=cy.size(),at[45];for(int i=0;i<d;i++)at[cy[i]]=2*i+1;
  for(int i=0;i<2*d;i++)for(int j=i+1;j<2*d;j++){
   int dd=defect+(i%2)+(j%2);if(dd>D)continue;
   Obj H=g;
   for(auto &f:H.f)for(int k=0;k<(int)f.size();k++)if(f[k]==v){
     int z=at[f[(k+1)%f.size()]];
     if(z==i){f.insert(f.begin()+k,n);}
     else if(z==j){f.insert(f.begin()+k+1,n);}
     else if(z>i&&z<j)f[k]=n;
     break;
   }
   if(i%2==0)H.f.push_back({v,cy[i/2],n});
   if(j%2==0)H.f.push_back({v,n,cy[j/2]});
   tries[dd]++;
   U aa[45];int T[45][45];build(H,aa,T,n+1);
   if(!three(aa,n+1,v))continue;
   if(hasP(aa,n,v))continue;
   free[dd]++;
   if(known[dd].insert(canon(aa,T,n+1)).second)out[dd].push_back(move(H));
  }
 }
}
int main(int argc,char**argv){
 int D=argc>1?atoi(argv[1]):2;
 vector<vector<Obj>> state(D+1);
 state[0].push_back({{{0,1,2},{0,2,3},{0,3,1},{1,3,2}}});
 for(int n=4;n<44;n++){
   vector<vector<Obj>> next(D+1);
   vector<unordered_set<string>> known(D+1);
   vector<long long> tries(D+1),free(D+1);
   for(int d=0;d<=D;d++)for(auto &g:state[d])run(g,n,d,D,next,known,tries,free);
   bool done=true;printf("n=%d",n+1);
   for(int d=0;d<=D;d++){
     printf(" d%d=%zu(%lld,%lld)",d,next[d].size(),tries[d],free[d]);
     if(!next[d].empty())done=false;
   }
   puts("");fflush(stdout);if(done)break;
   state=move(next);
 }
}
