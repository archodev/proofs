#include <bits/stdc++.h>
using namespace std;using U=uint32_t;using W=uint64_t;
int K,t;
U occmask[32][6];W fullmask[6][32][6];
vector<vector<int>> parts;
U rep[250]; int nxt[250][32];
int ct(U x){return __builtin_popcount(x);}
int ct64(W x){return __builtin_popcountll(x);}
int id(vector<int> G){
 sort(G.begin(),G.end());
 for(int i=0;i<(int)parts.size();i++)if(parts[i]==G)return i;
 parts.push_back(G);return parts.size()-1;
}
U maps[120][4][256];
int pp=0;
vector<pair<int,int>> keep;
bool lexless(U A,U B){U diff=A^B;return bool(A&(diff&-diff));}
U applyp(U S,int p){return maps[p][0][S&255]|maps[p][1][(S>>8)&255]|maps[p][2][(S>>16)&255]|maps[p][3][S>>24];}
U xmask(U S,int v){
 if(v&1) S=((S&0x55555555U)<<1)|((S&0xaaaaaaaaU)>>1);
 if(v&2) S=((S&0x33333333U)<<2)|((S&0xccccccccU)>>2);
 if(v&4) S=((S&0x0f0f0f0fU)<<4)|((S&0xf0f0f0f0U)>>4);
 if(v&8) S=((S&0x00ff00ffU)<<8)|((S&0xff00ff00U)>>8);
 if(v&16) S=(S<<16)|(S>>16);
 return S;
}
bool canonicalD(U D){
 keep.clear();
 for(U xx=D;xx;xx&=xx-1){
  int x=__builtin_ctz(xx);U A=xmask(D,x);
  for(int p=0;p<pp;p++){
   U B=applyp(A,p);
   if(lexless(B,D))return false;
   if(B==D)keep.emplace_back(x,p);
  }
 }
 return true;
}
bool canonicalC(U C){
 int old=-1;U A=C;
 for(auto [x,p]:keep){
  if(x!=old){A=xmask(C,x);old=x;}
  if(lexless(applyp(A,p),C))return false;
 }
 return true;
}
void init(){
 array<int,5>ord{0,1,2,3,4};
 do{
  U edge[32];
  for(int v=0;v<32;v++){int w=0;for(int j=0;j<5;j++)if(v>>j&1)w|=1<<ord[j];edge[v]=1U<<w;}
  for(int j=0;j<4;j++)for(int x=1;x<256;x++)maps[pp][j][x]=maps[pp][j][x&(x-1)]|edge[8*j+__builtin_ctz((U)x)];
  pp++;
 }while(next_permutation(ord.begin(),ord.end()));

 id({31});
 for(int p=0;p<(int)parts.size();p++){
  auto P=parts[p];
  for(int v=0;v<32;v++){
   bool ok=true;vector<int>N;
   for(int g:P){
    int lo=g&v,hi=g&~v;
    if(lo&&hi&&31-__builtin_clz((U)lo)>__builtin_ctz((U)hi))ok=false;
    if(lo)N.push_back(lo);if(hi)N.push_back(hi);
   }
   if(ok)rep[p]|=1U<<v;
   nxt[p][v]=id(N);
  }
 }
 for(int x=0;x<32;x++)for(int s=0;s<32;s++)occmask[x][ct(x^s)]|=1U<<s;
 for(int i=0;i<6;i++)for(int e=0;e<32;e++){
  int x=(e&((1<<i)-1))|((e>>i)<<(i+1));
  for(int s=0;s<64;s++)fullmask[i][e][ct((x^s)&~(1<<i))]|=1ULL<<s;
 }
}
int reverse6(int h){
 return (h&15)<<20 | ((h>>4)&15)<<16 | ((h>>8)&15)<<12 | ((h>>12)&15)<<8 | ((h>>16)&15)<<4 | h>>20;
}
bool addhash(int h,int* a,int n,int bias=0){
 U slot=(((U)h*2712602767U)>>(32-__builtin_ctz((U)n)))&(n-1);
 while(a[slot]!=-1&&a[slot]!=h)slot=(slot+1)&(n-1);
 if(a[slot]==h)return false;a[slot]=h;return true;
}
U EVEN=0;
bool goodproj(U C,U D){
 int a[64];fill(a,a+64,-1);
 bool same=2*(ct(C&EVEN)+2*ct(D&EVEN))==K;
 for(U X=EVEN;X;X&=X-1){
  int x=__builtin_ctz(X),h=0,sum=0;
  int z0=((C>>x)&1)+2*((D>>x)&1);h=z0;sum=z0;
  for(int j=1;j<5;j++){int z=ct(C&occmask[x][j])+2*ct(D&occmask[x][j]);h|=z<<(4*j);sum+=z;}
  h|=(K-sum)<<20; 
  if(!addhash(h,a,64))return false;
  if(same&&!addhash(reverse6(h),a,64))return false;
 }
 return true;
}
uint64_t OCC=0,GOOD=0,LIFTS=0,VIABLE=0;
int basetab[512];
void setup5(U C,U D){
 fill(basetab,basetab+512,-1);
 for(int e=0;e<32;e++){
  int h=0,sum=0;
  for(int j=0;j<5;j++){int z=ct(C&occmask[e][j])+2*ct(D&occmask[e][j]);h|=z<<(4*j);sum+=z;}
  h|=(K-sum)<<20;addhash(h,basetab,512);
 }
}
bool checkall(W S){
 int tab[512];memcpy(tab,basetab,sizeof tab);
 // Fixed split direction is 5; test it first to avoid avoidable cross collisions.
 for(int i=0;i<5;i++){
  for(int e=0;e<32;e++){
   int h=0,sum=0;
   for(int j=0;j<5;j++){int z=ct64(fullmask[i][e][j]&S);h|=z<<(4*j);sum+=z;}
   h|=(K-sum)<<20;
   if(!addhash(h,tab,512))return false;
  }
 }
 return true;
}
int budget[5];int order_[32],num;U nb_[32][5],used_,Dcur;
void lift_rec(int j,U a,U b){
 if(j==num){
  LIFTS++;
  W S=((W)(b|Dcur)<<32)|(a|Dcur);
  if(checkall(S)){
   cout<<"WITNESS k="<<K<<" t="<<t<<" "<<hex<<S<<dec<<" counts "<<OCC<<" "<<GOOD<<" "<<LIFTS<<endl;
   exit(0);
  }
  return;
 }
 int z=order_[j];U bit=1U<<z;
 // Fix the fiber flip symmetry using the first single.
 for(int k=0;k<=min(j,1);k++){
  U other=k?b:a;int changed=0;
  for(int d=0;d<5;d++)if(nb_[z][d]&other){
   budget[d]--;changed|=1<<d;
   if(budget[d]<0)break;
  }
  bool yes=true;for(int d=0;d<5;d++)if(budget[d]<0)yes=false;
  if(yes)lift_rec(j+1,a|(k?0:bit),b|(k?bit:0));
  for(int d=0;d<5;d++)if(changed>>d&1)budget[d]++;
 }
}
void tryocc(U C,U D){
 OCC++;
 U M=C|D;
 for(int j=0;j<5;j++){
  int step=1<<j;
  U neg=~0U;
  if(j==0)neg=0x55555555;else if(j==1)neg=0x33333333;else if(j==2)neg=0x0f0f0f0f;else if(j==3)neg=0x00ff00ff;else neg=0x0000ffff;
  int both=ct(D & (D>>step)&neg);
  int cross=ct(D & (C>>step)&neg)+ct(C & (D>>step)&neg);
  budget[j]=t-2*both-cross;
  if(budget[j]<0)return;
 }
 VIABLE++;
 if(!goodproj(C,D))return;
 if(D&&!canonicalC(C))return;
 GOOD++;
 vector<pair<int,int>> c;
 for(U x=C;x;x&=x-1){
  int z=__builtin_ctz(x),d=0;for(int i=0;i<5;i++){nb_[z][i]= (1U<<(z^(1<<i)))&C;d+=(nb_[z][i]>0)*(5-min(4,budget[i]));}
  c.emplace_back(d,z);
 }
 sort(c.begin(),c.end(),greater<pair<int,int>>());num=c.size();
 for(int j=0;j<num;j++)order_[j]=c[j].second;
 // Keep only interactions to preassigned singles: double-single was charged above.
 Dcur=D;setup5(C,D);lift_rec(0,0,0);
}
void doubles(int p,U D,U avail,int need);
void singles(int p,U D,U C,U avail,int need){
 if(need==0){tryocc(C,D);return;}
 if(ct(avail)<need)return;
 U opts=avail&rep[p];
 for(;opts;opts&=opts-1){
  int v=__builtin_ctz(opts);
  U R=(avail & (~0U<<(v)))&~(1U<<v);
  if(ct(R)<need-1)break;
  singles(nxt[p][v],D,C|(1U<<v),R,need-1);
 }
}
void doubles(int p,U D,U avail,int need){
 if(need==0){if(canonicalD(D))singles(p,D,0,~D,K-2*t);return;}
 if(ct(avail)<need)return;
 for(U opts=avail&rep[p];opts;opts&=opts-1){
  int v=__builtin_ctz(opts);
  U R=(avail&(~0U<<v))&~(1U<<v);
  if(ct(R)<need-1)break;
  doubles(nxt[p][v],D|(1U<<v),R,need-1);
 }
}
int main(int argc,char**argv){
 init();for(int i=0;i<32;i++)if(ct((U)i)%2==0)EVEN|=1U<<i;
 int kmin=atoi(argv[1]),kmax=atoi(argv[2]);int tmin=argc>3?atoi(argv[3]):0,tmax=argc>4?atoi(argv[4]):7;
 for(K=kmin;K<=kmax;K++)for(t=tmin;t<=min(tmax,K/2);t++){
  auto start=clock();OCC=GOOD=LIFTS=VIABLE=0;
  if(t==0)singles(0,0,1,~1U,K-1);else doubles(0,1,~1U,t-1);
  cout<<"DONE k="<<K<<" t="<<t<<" occ="<<OCC<<" viable="<<VIABLE<<" goodproj="<<GOOD<<" lifts="<<LIFTS<<" time="<<(clock()-start)/(double)CLOCKS_PER_SEC<<endl;
 }
}
