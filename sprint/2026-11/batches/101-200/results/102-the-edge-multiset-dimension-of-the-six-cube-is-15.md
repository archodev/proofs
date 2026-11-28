# The edge multiset dimension of the six-cube is 15

**Primary source:** [Original problem](https://arxiv.org/html/2608.09983v1#S10).

**Verified scope:** Allikvere Problem 1 for Q6: analytic exclusions below 6, exhaustive exclusions at 6–14, and an explicit 15-landmark witness resolving 192 edges.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

**Replay and supporting files:**
- [witness-check.py](../replay/102/witness-check.py)
- [exhaustive-search.cpp](../replay/102/exhaustive-search.cpp)
- [search-counters.txt](../replay/102/search-counters.txt)

---

# Allikvere §10 Problem 1: exact edge multiset dimension of the six-cube

**Solved exactly: the edge multiset dimension of Q6 is 15.** All 52 exhaustive buckets for sizes 6–14 completed without a witness, and the source's elementary lower bound excludes 1–5. Its published size-15 mask was independently verified against all 192 edges. No assumption of cardinality monotonicity is made. The full proof and all final replay counters are provided below.

Source: Jaan Allikvere, *The edge multiset dimension of hypercubes*, arXiv:2608.09983v1, https://arxiv.org/html/2608.09983#S10 . The target is Problem 1; the known finite/infinite classification is not the target. The preprint's prior experimental search did not prove absence at 14. Further exact-title/ID/Q6-value searches surfaced no subsequent exact resolution. No absolute priority claim.

## Exact deterministic search and completeness argument

Let k be the fixed size. Let t be the maximum, over the six directions, of the number of cube edges in that direction with both endpoints in S. Move one direction attaining t to bit 5 by a cube automorphism. In the resulting Q5 projection split the occupancy into D (doubles, both fiber vertices in S) and C (singles, exactly one). Then |D|=t and |C|=k−2t, 0≤t≤floor(k/2). Conversely each lifted occupancy that has exactly t paired vertices in the ignored direction and at most t in every other direction is an eligible candidate. Every actual size-k solution therefore occurs in at least one of the searched buckets.

**Occupancy symmetry (twice, not an assumption).** If t>0, translate some double to projection vertex 0; if t=0, translate some single to 0. In each case further permute the five remaining coordinates. The recursive generator chooses the projected double list first in ascending vertex order, and then the single list in ascending order (only the latter if t=0). At each prefix it keeps a partition of the coordinates whose chosen bits have been identical throughout that prefix. It restricts the next vertex to the lexicographically least image under permutations within those classes: its 1-bit positions in each class must be the least-significant available positions for their count. This retains every globally least list under the allowed automorphisms: any smaller image of the next vertex under a prefix stabilizer would give a smaller full list. In the double phase the prefix comparison prioritizes all doubles before singles. The same logic still applies when some doubles have already been fixed. The recursive refinement is just splitting each class by the next chosen bit.

When t>0 the code then computes additional exact canonical tests. For generating the doubles it compares every translation taking some double to 0 and all coordinate permutations. It retains only a least double list; in a tie the exact transformations preserving that list are stored. For the singles it retains only a least single list under these tie transforms. A globally lexicographically least pair of lists (doubles first, singles second) passes both these exact comparisons and the earlier prefix rule. No lift of a possibly deduplicated occupancy is lost, because the same projection symmetry lifts to a cube automorphism. At t=0 the extra exact symmetry tests are not imposed, so the search may contain duplicates; completeness does not require uniqueness. Finally the permutation interchanging the two sheets lets the program fix the first ordered single on sheet 0. Empty C needs no such restriction.

**Projection filter.** The 32 edges of direction 5 have histograms calculated by H_x(j)=|C∩sphere_j(x)|+2|D∩sphere_j(x)|. Complementing all five bits reverses each histogram; in five dimensions this antipodal map swaps reference vertex parity. Even reference vertices have a constant sum in the even-index bins, equal to total occupancy on even-parity projection vertices; odd reference vertices have its complementary sum k minus that constant. If these sums differ, it suffices to check distinctness on the 16 even reference vertices (the other 16 are their reversals and don't cross-collide). If equal, the filter checks those histograms and all 16 reversals together. This is an exact necessary test on the occupancy, independent of the sheet assignments.

**Lifting.** A Q5 edge in direction j between two doubles contributes exactly two internal edges to direction j of the lifted S; between a double and a single it contributes exactly one independent of sheet; between two singles it contributes one if and only if they share the chosen sheet. The recursion charges the first two types upfront and charges the last type once when its later endpoint is assigned. Pruning when a direction count exceeds t is therefore necessary and valid, with no forced choices other than the sheet flip noted above.

**Final check.** Compute all 192 exact histograms, which use distance `popcount((edgeReference XOR landmark) AND NOT (1<<direction))`. Using bin counts as 4-bit nibbles is injective because k≤14 in the exclusion run (and also for the given size-15 witness). The terminal repeated-histogram hash is exact: collisions in hashing cause probing and do not merge unequal encoded values. The projection 5 values are cached identically for every lift of an occupancy, but are compared again to all other 160 using the same hash. Any returned witness is independently testable by the direct code below. A DONE line for each t from 0 through floor(k/2) means the whole size-k search finished without witness.

## Exact upper witness (from the source, independently verified)

The known mask is 0x02283022a042a00a, with vertices {1,3,13,15,17,22,29,31,33,37,44,45,51,53,57}. Direct independent Python verifier:

```python
S = [v for v in range(64) if (0x02283022a042a00a >> v) & 1]
H = set()
for i in range(6):
    for u in range(64):
        if (u >> i) & 1:
            continue
        h = [0] * 6
        for s in S:
            h[((u ^ s) & ~(1 << i)).bit_count()] += 1
        H.add(tuple(h))
assert len(S) == 15 and len(H) == 192
```

## Replay code

Save the following as `em6_canon.cpp`; compile with `g++ -O3 -march=native -std=c++17 em6_canon.cpp -o em6_canon`. Run `./em6_canon 6 14`, or independently shard by arguments `./em6_canon kmin kmax tmin tmax`. Each completed bucket outputs counts, and any witness terminates immediately. The optional `-march=native` enables hardware popcount but does not alter semantics.

```cpp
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
```
## Final run and exact result

Four shards of the single embedded C++ implementation completed at `6 11`, `12 13`, `14 14 0 2`, `14 14 3 7`. The compile/run session for the final three shards (joined with wait) and the preceding small-size replay session both returned exit code 0; each expected bucket printed its own terminal DONE line, including **k=14,t=2** after exactly 243,602,335 eligible lifts. A separate script checked the 52 distinct bucket keys are exactly {(k,t):6≤k≤14,0≤t≤floor(k/2)} and that not one WITNESS line was present. The completed run considered 695,418,677 eligible terminal lifts. These are not necessarily distinct automorphism orbits, since completeness, not full uniqueness, was needed at t=0 and among lifts. CPU time columns are informational.

SHA-256 of the copied replay source: `073c7255e4d7dd2375a1d1c4970c144290d59cc142a3279c88763c6d7b0b33e6`. SHA-256 of the concatenated replay output (including CPU columns): `aa210e1e20c0783dea74437d92e3cd425fdde8da4c66e88eb293b65b6caf7435`. All counters follow verbatim; the embedded source above is the durable copy.

```text
DONE k=6 t=0 occ=12789 viable=12789 goodproj=0 lifts=0 time=0.000876
DONE k=6 t=1 occ=1821 viable=1821 goodproj=0 lifts=0 time=0.000125
DONE k=6 t=2 occ=336 viable=336 goodproj=0 lifts=0 time=0.000163
DONE k=6 t=3 occ=10 viable=10 goodproj=0 lifts=0 time=0.000176
DONE k=7 t=0 occ=73880 viable=73880 goodproj=324 lifts=1800 time=0.005787
DONE k=7 t=1 occ=12789 viable=12789 goodproj=9 lifts=112 time=0.000933
DONE k=7 t=2 occ=2823 viable=2823 goodproj=13 lifts=52 time=0.000215
DONE k=7 t=3 occ=142 viable=142 goodproj=0 lifts=0 time=3.9e-05
DONE k=8 t=0 occ=344054 viable=344054 goodproj=3761 lifts=38892 time=0.030611
DONE k=8 t=1 occ=73880 viable=73880 goodproj=155 lifts=3836 time=0.007603
DONE k=8 t=2 occ=21071 viable=21071 goodproj=147 lifts=1160 time=0.001287
DONE k=8 t=3 occ=1583 viable=1583 goodproj=35 lifts=70 time=0.000142
DONE k=8 t=4 occ=47 viable=47 goodproj=0 lifts=0 time=0.000145
DONE k=9 t=0 occ=1300574 viable=1300574 goodproj=30852 lifts=197968 time=0.129613
DONE k=9 t=1 occ=344054 viable=344054 goodproj=1411 lifts=55610 time=0.028181
DONE k=9 t=2 occ=129970 viable=129970 goodproj=1862 lifts=28532 time=0.011122
DONE k=9 t=3 occ=14345 viable=14345 goodproj=571 lifts=2284 time=0.001146
DONE k=9 t=4 occ=866 viable=866 goodproj=0 lifts=0 time=0.000172
DONE k=10 t=0 occ=4053531 viable=4053531 goodproj=209441 lifts=1533154 time=0.569947
DONE k=10 t=1 occ=1300574 viable=1300574 goodproj=5626 lifts=341368 time=0.151058
DONE k=10 t=2 occ=647084 viable=647084 goodproj=9046 lifts=269632 time=0.10195
DONE k=10 t=3 occ=102384 viable=102384 goodproj=4156 lifts=33136 time=0.015409
DONE k=10 t=4 occ=10477 viable=10477 goodproj=269 lifts=538 time=0.001188
DONE k=10 t=5 occ=131 viable=131 goodproj=0 lifts=0 time=0.00069
DONE k=11 t=0 occ=10582906 viable=10582906 goodproj=703676 lifts=3819960 time=1.56246
DONE k=11 t=1 occ=4053531 viable=4053531 goodproj=21880 lifts=1710839 time=0.511068
DONE k=11 t=2 occ=2610400 viable=2610400 goodproj=49616 lifts=2755292 time=0.574946
DONE k=11 t=3 occ=571766 viable=571766 goodproj=33872 lifts=535068 time=0.098401
DONE k=11 t=4 occ=92186 viable=92186 goodproj=6723 lifts=26880 time=0.009786
DONE k=11 t=5 occ=2939 viable=2939 goodproj=60 lifts=60 time=0.000726
DONE k=12 t=0 occ=23453731 viable=23453731 goodproj=1540960 lifts=7279052 time=3.3341
DONE k=12 t=1 occ=10582906 viable=10582906 goodproj=46033 lifts=4626812 time=1.54853
DONE k=12 t=2 occ=8654455 viable=8654455 goodproj=132869 lifts=13601517 time=2.20191
DONE k=12 t=3 occ=2532181 viable=2532181 goodproj=128443 lifts=4017254 time=0.685024
DONE k=12 t=4 occ=609391 viable=609391 goodproj=43251 lifts=345712 time=0.098873
DONE k=12 t=5 occ=36848 viable=36848 goodproj=3694 lifts=7388 time=0.006079
DONE k=12 t=6 occ=472 viable=472 goodproj=0 lifts=0 time=0.002719
DONE k=13 t=0 occ=44578853 viable=44578853 goodproj=4809245 lifts=14911131 time=8.74168
DONE k=13 t=1 occ=23453731 viable=23453731 goodproj=134503 lifts=12351979 time=3.78452
DONE k=13 t=2 occ=23950698 viable=23950698 goodproj=483217 lifts=80733526 time=12.4013
DONE k=13 t=3 occ=9074746 viable=9074746 goodproj=624797 lifts=37833830 time=5.72515
DONE k=13 t=4 occ=3111353 viable=3111353 goodproj=304656 lifts=4852878 time=1.0124
DONE k=13 t=5 occ=312860 viable=312860 goodproj=47372 lifts=189464 time=0.067659
DONE k=13 t=6 occ=11138 viable=11138 goodproj=637 lifts=637 time=0.004015
DONE k=14 t=0 occ=73233239 viable=73233239 goodproj=7951789 lifts=21272310 time=14.1907
DONE k=14 t=1 occ=44578853 viable=44578853 goodproj=206491 lifts=18326378 time=6.71472
DONE k=14 t=2 occ=56079456 viable=56079456 goodproj=919371 lifts=243602335 time=47.052
DONE k=14 t=3 occ=26836710 viable=26836710 goodproj=1572469 lifts=183042619 time=25.0907
DONE k=14 t=4 occ=12606623 viable=12606623 goodproj=1096135 lifts=34756148 time=5.48777
DONE k=14 t=5 occ=1939615 viable=1939615 goodproj=285077 lifts=2279320 time=0.57942
DONE k=14 t=6 occ=137277 viable=137277 goodproj=16070 lifts=32140 time=0.023396
DONE k=14 t=7 occ=1326 viable=1326 goodproj=4 lifts=4 time=0.009812
```

Combining these exact exclusions with the paper's elementary 1–5 bound and independently verified 15-landmark construction proves `edim_m(Q6)=15`.

**Positive pipeline check.** Normalize the published k=15 mask by moving its unique maximum-count direction to bit 5, and use the same canonical projected lists: D=(0,1,6,10), C=(4,11,12,14,15,19,20). In a copy of the code restrict the double generator's option mask to 1091 and the single generator's to 1628176, without altering any other test. Running `15 15 4 4` visited exactly one occupancy, accepted its directional histogram, and reported `WITNESS k=15 t=4 104c5300089443 counts 1 1 47`. This is the known witness up to the global projection automorphism and sheet swap. Thus the same normalization, prefix checks, exact projection filter, lift checks, and terminal hash all admit a known positive control. This was a test-only source copy; the embedded replay above is the unmodified exclusion program.
