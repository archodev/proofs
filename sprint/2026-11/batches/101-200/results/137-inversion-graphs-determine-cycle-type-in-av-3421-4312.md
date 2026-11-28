# Inversion graphs determine cycle type in Av(3421,4312)

**Primary source:** [Original problem](https://arxiv.org/html/2611.33575v1#S8).

**Verified scope:** Mandrick–Tenner–Vatter C8.5 and its weaker cycle-count C8.3 follow, one bundle, over all permutation lengths.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

**Replay and supporting files:**
- [embedded-01.cpp](../replay/137/embedded-01.cpp)

---

# Inversion graphs determine cycle type on Av(3421,4312)

**Status: complete proof of Conjecture 8.5**, and hence of its explicitly weaker consequence Conjecture 8.3, in [Mandrick–Tenner–Vatter, Reflections in graphs, arXiv:2611.33575v1, §8](https://arxiv.org/pdf/2611.33575#page=19). The theorem is for all finite permutations in the class, not bounded verification. Whole cycle type includes fixed points. We use inversion graphs labeled by positions for the argument; the map \(i\mapsto\pi(i)\) identifies this with the authors' value-labeled graph, so the unlabeled graph invariant is unchanged. The arXiv record has the November 25 initial version. Exact title/ID, pattern/statement, and tracker searches found no earlier settlement as of November 28; scoped check only. Count the stronger theorem once, not separately its cycle-count consequence.

## 1. Common intervals and a one-position displacement bound

Write \(\mathcal C=\operatorname{Av}(3421,4312)\). A common interval \(I\) of a permutation \(\pi\) is a contiguous positional interval \([a,a+m-1]\) whose values are a contiguous interval \([b,b+m-1]\). Let \(\sigma\) be its standardized interior permutation. If \(u\) is the number of entries earlier than \(I\) with values above all its values, and \(v\) the number later than \(I\) with values below all its values, then
\[
b-a=v-u.
\]
Indeed, both \(a-1\) and \(b-1\) count the same earlier-lower entries, and contribute respectively \(u\) and \(v\) as the additional entries.

If \(\sigma\) is nonmonotone, it has both an ascending and a descending pair. Two exterior entries counted in \(u\), or two counted in \(v\), together with an interior pair of opposite monotonicity would realize one of \(12\ominus21=3421\) or \(21\ominus12=4312\), where \(\ominus\) is skew sum. Thus \(u,v\le1\), and \(b-a\in\{-1,0,1\}\). If \(b-a=1\), a later lower entry would extend any interior \(231\) occurrence to \(3421\), so \(\sigma\) avoids \(231\) as well. If \(b-a=-1\), an earlier higher entry would extend any interior \(312\) occurrence to \(4312\), so \(\sigma\) avoids \(312\). A monotone block has a unique standardized permutation for its inversion graph (empty or complete), regardless of its displacement.

## 2. The shifted path profile is an inversion-graph invariant

For a permutation \(\sigma\) of \([m]\), draw the partial bijection \(j\mapsto1+\sigma(j)\) on \([m+1]\), with domain \([m]\) and range \(\{2,\dots,m+1\}\). Its components are one directed path from 1 to \(m+1\) and some directed cycles: there is a unique vertex of indegree zero and a unique vertex of outdegree zero, with all other vertices of each degree one. The profile records the length in edges of this open path and the multiset of lengths of the cycles.

**Claim:** For \(\sigma\in\operatorname{Av}(231,4312)\) this profile is determined by its inversion graph. Direct sums of permutations concatenate their shifted paths at the shared boundary vertex, and contribute the disjoint union of their internal cycles. The connected components of the inversion graph are exactly the direct-sum indecomposable blocks (also the edgeless-quotient case of the standard modular-decomposition facts below). A direct-sum indecomposable 231-avoider of size \(m'\) is \(m'\beta\): if its maximum were not first, every entry before the maximum would have to be smaller than all entries after it, else the maximum and the two entries form \(231\). The nonempty prefix before the maximum would therefore be a direct-sum prefix. The suffix \(\beta\) of \(m'\beta\) avoids \(231\) by heredity and avoids \(312\), since its leading maximum would extend any \(312\) to \(4312\). These two avoidances mean \(\beta\) is layered, a direct sum of descending blocks: applying the same maximum argument to each sum component forces the maximum first, and any increasing pair after it would give \(312\). Thus \(G_\beta\) is a disjoint union of cliques, and determines the cycle type of \(\beta\): a clique of size \(s\) contributes \(\lfloor s/2\rfloor\) transpositions and one fixed point if \(s\) is odd.

The shifted diagram of \(m'\beta\) has the single-edge path \(1\to m'+1\); the remaining vertices \(2,\dots,m'\) carry the ordinary cycles of \(\beta\) (translate their labels down by one). Its graph determines \(G_\beta\) by deleting a universal vertex, the leading maximum; all universal vertices are interchangeable via graph automorphisms. This proves the claim for each component and hence for the complete shifted profile. It includes singleton components with empty \(\beta\). For displacement −1, reverse all local arrows and exchange \(I\)'s position and value intervals. The interior becomes \(\sigma^{-1}\), which avoids \(231\) and \(4312\) because \(\sigma\) avoids \(312\) and both \(3421,4312\); inversion preserves its unlabelled inversion graph. The path length and internal cycle lengths are unchanged under reversal.

**Local replacement principle.** For fixed positional and value intervals at displacement +1 or −1 the full permutation's restriction to their union has this one open directed path and its internal cycles. The path begins at the unique position outside the value interval and ends at the unique value outside the position interval. All intermediate vertices have both arrows internal. Replacing the restriction by another with the same shifted profile preserves all cycle lengths in the whole permutation: the only outside-using cycle through the restriction traverses the path from the same entry to the same exit with the same length, and the internal cycle multiset is unchanged. For displacement zero the interval is invariant under the permutation, so its ordinary cycle multiset simply adds to that of the exterior.

## 3. Modular decomposition and the induction

We use standard graph-theoretic facts, with exact references: the maximal proper strong modules partition the vertices, and their quotient is edgeless (disconnected graph, modules the connected components), complete (disconnected complement, modules the complement components), or prime. A strong module of a permutation graph is a common interval in every realization; see [L. Katthän, Decomposing Sets of Inversions, Theorem 2.7](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v20i1p40/pdf/) and the linked [arXiv preprint](https://arxiv.org/abs/1111.3419). For modular quotients and orientations see [Partial and Simultaneous Transitive Orientations via Modular Decompositions](https://doi.org/10.1007/s00453-023-01188-y). Gallai’s unique-orientation theorem gives just two transitive orientations, related by reversal, for a prime comparability graph; see also [Chains and unique transitive orientations of prime graphs](https://arxiv.org/abs/2609.08057).

Induct on the number \(n\) of vertices. The assertion for \(n\le1\) is immediate. Identify the isomorphic inversion graphs of two given realizations in \(\mathcal C\) on a common vertex set, hence identify their maximal proper strong modules as well. A block graph is fixed under this identification and its internal standardized permutations are in \(\mathcal C\) by heredity. Consider the root quotient.

* **Edgeless quotient.** The module blocks are disjoint inversion-graph components, ordered as a direct sum. Permuting the order of these components does not affect their union of cycle types, and each proper component’s ordinary type is fixed by induction.
* **Complete quotient.** The modules are skew blocks. If all are singletons, every realization is the decreasing permutation. Any nonsingleton complement component has a nonedge in the original graph and thus an ascending pair in its block. Two other skew blocks on one side give a descending pair of exterior vertices, impossible by the two forbidden patterns. Thus if there are at least three blocks and some nonsingleton, there are exactly three, with the nonsingleton in the middle and the other two singleton. The outside endpoints form a transposition, and the middle block has displacement zero, so induction gives its cycle type. With two nonsingleton blocks, each has an ascending pair, and any descending pair in either block combined with the ascending pair in the other would be forbidden. Hence both are increasing. The two skew block orders give inverse permutations and have the same type. With one nonsingleton and one singleton, use whole-permutation inversion if needed so both realizations put the singleton last. The nonsingleton then has displacement +1. If monotone it is the same standardized permutation in both; otherwise §2 applies and its open path and internal cycles are unchanged, so the full type is fixed.
* **Prime quotient.** Compress the common-interval blocks to get two orders on the same named quotient vertices: position order and value order. Orient the quotient edges and, separately, its nonedges by position order. Each is a transitive orientation, since positions and values are opposite on edges and agree on nonedges. The quotient and its complement are prime comparability graphs. Gallai’s uniqueness lets the two orientations differ only by independent reversals. Swapping the two orders reverses the edge orientation alone, and reversing both orders reverses both orientations. Thus applying global inversion and/or reverse-complement to one entire permutation aligns **both labeled quotient orders**, not merely the unlabeled skeleton. The transformations preserve \(\mathcal C\) (each interchanges \(3421\) and \(4312\)), and preserve cycle type (inverse; conjugation by the decreasing permutation). Since block sizes are matched, their exact position and value intervals now coincide. Monotone blocks are the same. Every nonmonotone block has displacement −1, 0, or +1 by §1. At zero the ordinary type is fixed by induction, and at ±1 the shifted profile is fixed by §2. Replace the interiors one at a time, each replacement preserving the full cycle type by the local principle. Intermediate hybrid permutations need not be asserted to avoid the patterns: their local pieces retain the required endpoint/profile data regardless of the surrounding blocks. After all replacements the second realization is obtained.

This completes the induction. Both the full cycle-type invariant and the cycle-count invariant follow.

## 4. Independent finite check (not needed for proof)

An exact generator via insertion of the new largest entry matches the primary length-10 tally (105,632 permutations, 12,128 isomorphism classes) and verifies both conjectures at n=11 (442,916 permutations, 46,002 classes) and n=12 (1,860,498 permutations, 178,090 classes). It compares cycle types after exact adjacency canonicalization, not just a hash. Length 13 was started (7,826,120 avoiders generated); report it as completed only if the final class count below is present.

Build and replay the completed range with `g++ -O3 -mpopcnt search.cpp -o search && ./search 12`. In the insertion routine the only newly created forbidden occurrence must contain the newly inserted maximum. A 4312 has that maximum first and hence requires a 312 triple in the suffix. A 3421 has it second and hence requires a descending suffix pair whose larger element falls below some prefix entry. The canonicalization enumerates permutations respecting stable refinement colors, using only exact equal-neighborhood swaps as automorphism pruning; adjacency strings are full 128-bit integers, not fingerprints. The code prints a witness if types differ.

```cpp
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

```

**Immediate maximality corollary (same result).** This class is inclusion-maximal among permutation classes on which either complete cycle type or just cycle count is an inversion-graph invariant. Any strictly larger class contains one of 3421 and 4312 by downward closure, while it already contains 4231. All three inversion graphs are diamonds; 3421 and 4312 are 4-cycles, whereas 4231 has one transposition and two fixed points. This does not classify all other maximal classes in Questions 8.2 and 8.4.
