# Exact induced-P₆ planar Turán numbers

**Primary source:** [original statement](https://arxiv.org/html/2604.25829v1#S5).

**Scope:** Conj. 5.1: for n≥3 exact value is 3n−6 through 19 and floor(50(n−2)/17)+1 thereafter. Requires finite exact triangulation certificate, not merely a bounded conjecture test.

**Replay:** [008-check-construction.py](../replay/008-check-construction.py), [008-verify.cpp](../replay/008-verify.cpp). Code blocks below are kept with their original proofs; see the proof for dependencies and arguments.

Source: Ervin Győri and Hilal Hama Karim, [Induced planar Turán numbers, arXiv:2604.25829v1](https://arxiv.org/html/2604.25829v1#S5), Conjecture 5.1. All graphs below are finite, simple and planar; the forbidden induced path P6 is on six vertices. For n≥3 the exact value is 3n−6 through n=19 and `floor(50(n−2)/17)+1` thereafter. The proof uses an exact, exhaustive finite C++ calculation for one lemma.

## 1. Independently checkable lower bound

Start from an oriented triangle 0,1,2 and add vertices 3,4,…,18 in the following faces in order (a face is split into its three incident triangles). All listed faces are presently available; take the unused side of 0,1,2 as the outer face.

```
3: (0,1,2)  4: (1,2,3)  5: (0,1,3)  6: (2,3,4)  7: (0,1,5)  8: (1,5,7)  9: (1,3,5)  10: (5,7,8)  11: (3,5,9)  12: (3,0,5)  13: (0,1,7)  14: (2,0,3)  15: (7,0,13)  16: (5,0,7)  17: (1,7,13)  18: (7,13,17)
```

This is a sphere triangulation H with 19 vertices and 51 edges. The following portable exact checker independently verifies the face sequence, all induced-path tests, and rooted gluing profile:

```python
faces={(0,1,2)}
adj=[set() for i in range(19)]
def edge(x,y):
    adj[x].add(y); adj[y].add(x)
edge(0,1); edge(1,2); edge(2,0)
hist=[[0,1,2],[1,2,3],[0,1,3],[2,3,4],[0,1,5],[1,5,7],[1,3,5],[5,7,8],[3,5,9],[3,0,5],[0,1,7],[2,0,3],[7,0,13],[5,0,7],[1,7,13],[7,13,17]]
for i,f in enumerate(hist,3):
    f=tuple(sorted(f))
    assert f in faces
    faces.remove(f)
    for v in f: edge(i,v)
    for j in range(3):
        faces.add(tuple(sorted((i,f[j],f[(j+1)%3]))))
assert sum(map(len,adj))==102
# Number of additional vertices on longest induced path from u;
# ban is a set of vertices forbidden for subsequent steps.
def radius(u,ban):
    return max((1+radius(v,ban|adj[u]|{u}) for v in adj[u]-ban),default=0)
assert max(radius(u,{u}) for u in range(19))<5
assert (radius(0,{0,1}),radius(1,{0,1}),
        radius(0,{0,1}|adj[1]),radius(1,{0,1}|adj[0]))==(2,2,1,2)
```

For any number of copies of H identified only along the edge 01, the graph is planar because each copy can be inserted along that edge in one of its incident faces; 2-clique sum here is a planar operation. A path crossing between copies uses either one root vertex (two outside extensions of size at most 2 each, plus one root, so total at most 5), or both root vertices, consecutively since they are adjacent. In the latter case the extensions must avoid all neighbors of the opposite root, so their total size is at most 1+2, giving at most 5 again. An induced path spanning more than one copy has at least one of these forms, and one wholly inside a piece is already excluded. The profile only weakens for an induced subgraph of H containing roots and obtained by taking a stacking prefix. Thus for n=2+17q+r, 0≤r≤16, glue q full copies and, if r>0, the prefix triangulation on r+2 vertices. The edge count is `1+50q` when r=0 and `1+50q+3r−1` when r>0, exactly `floor(50(n−2)/17)+1`. Single prefixes attain 3n−6 up to n=19.

## 2. Reduction of the upper bound to a 20-vertex finite check

**Induced P6-freeness is preserved by induced subgraphs and edge contractions.** For a contraction of uv to z, an induced path avoiding z exists unchanged in the original graph. If the path uses z, all its nonneighbors on the path are nonneighbors of both u and v. When z is an endpoint, lift to any preimage adjacent to its path neighbor. When z is internal, use a single preimage if it sees both path neighbors. Otherwise those neighbors see different preimages only, and replacing z by the edge uv in the correct order lifts the path to an induced path one vertex longer. Either way an induced P6 in the contraction implies one in the original.

**Finite lemma.** Every 3-connected P6-free planar graph has at most 19 vertices. Tutte's contraction theorem says that a simple 3-connected graph on at least five vertices has an edge whose simple contraction remains 3-connected; see also [Schmidt, Contractions, Removals, and Certifying 3-Connectivity in Linear Time](https://arxiv.org/abs/0912.2561). In a plane 3-connected graph an edge chosen this way cannot be in a separating triangle, since contracting one side of that triangle leaves a two-vertex cut, consisting of the merged vertex and the remaining triangle vertex. Every nonfacial triangle has vertices on both sides in a simple plane graph, and is separating. Therefore the common neighbors at a 3-contractible edge are precisely the third vertices of its facial incident triangles: zero, one or two.

Consequently every 3-connected P6-free planar graph can be contracted through such graphs down to K4, descending one vertex each time. It suffices to generate in reverse all such graphs on at most 20 vertices. In the inverse operation, list the neighbors of a vertex cyclically in its rotation. Cut the circle at two distinct positions, each either a neighbor or a gap between two consecutive neighbors. Replace the vertex by an adjacent pair, distributing the two arcs to the two endpoints and retaining each neighbor at a cut position at both endpoints. A cut at a neighbor creates a triangular face along the new edge. A cut at a gap lengthens its face by inserting the new edge. These are precisely all inverse contraction operations: the two positions arise from the faces on the two sides of the contracted edge; a triangular face contracts away, while a longer face contracts to the gap. Within each arc cyclic order is inherited. Different cuts give possibly isomorphic candidates. Reject graphs that are not 3-connected or not P6-free, and deduplicate rotation maps. The exact code below exhausts the resulting levels and has no surviving states at order 20, proving the finite lemma.

**Density bound for arbitrary planar graphs.** Define `d(G)=3|V(G)|−6−|E(G)|`. We prove `|V(G)|≤17d(G)+19` by induction on the order, for order at least two. The orders 2 and 3 satisfy this directly (at order 2 one edge gives d=−1 and equality). At order at least four, 3-connected graphs satisfy it by the finite lemma and d≥0.

* If G is disconnected and has an isolated vertex, remove it: n drops by one and d drops by three. Otherwise partition its components into two nonempty sets, giving induced graphs G1,G2 with orders at least two. Then n=n1+n2 and d=d1+d2+6. Induction gives n≤17(d−6)+38≤17d+19.
* If a connected G has a cut vertex, take a partition into two induced sides sharing only that vertex, each of order at least two. Then n=n1+n2−1 and d=d1+d2+3. Induction gives n≤17(d−3)+37≤17d+19.
* Otherwise, if G is not 3-connected, take a separating pair x,y. Partition the components of G−{x,y} into two nonempty groups and include x,y in each induced side. Each side has order at least three, and each contains an x–y path because G is 2-connected. If xy is an edge, the shared edge is counted twice in the sides, so d=d1+d2+1 and n=n1+n2−2. The two inductive bounds give exactly n≤17d+19. If xy is not an edge, add it to both sides before applying induction. Each augmented side is still planar and P6-free: take the induced subgraph of G on the side together with the internal vertices of an x–y path in the other side; the path interior has no edges to the first side except at x,y. Contract all but one edge of the path toward x. The resulting simple graph is precisely the first side with xy added. Use the same argument for the second. Calling the augmented defects d1',d2', now d=d1'+d2'+2 and n=n1+n2−2, which gives n≤17(d−2)+36≤17d+19.

For n≥3 the integer bound is `d≥ceil((n−2)/17)−1`, hence `e≤floor(50(n−2)/17)+1`. The construction in §1 attains it, including 3n−6 for 3≤n≤19. This proves the entire conjecture.

## 3. Exact finite verification code and output

From this batch directory, compile with `g++ -O3 -std=c++20 replay/008-verify.cpp -o verify`, and run `./verify 54`. Argument 54 bounds defect but cannot restrict any state through order 20, since even order 20 with no edges has defect 54. Do not omit the argument: the configurable default is 2. A few seconds of runtime. A column `dD=k(t,f)` gives unique maps k, attempted splits t, and accepted labeled splits f before map deduplication, at defect D. Summing k over all columns gives:

```
n       4  5  6   7    8    9   10   11   12   13   14   15  16  17  18  19  20
maps    1  2  7  34  210  679  859  881  688  475  260  135  53  21   4   1   0
```

The rotation representation is the list of oriented face boundary walks. At a vertex v, if f traverses ... l,v,j ... then R[v][j]=l is the next neighbor in the cyclic rotation. The split enumerates all 2d positions by putting even indices on neighbors and odd indices on gaps. A face angle strictly between the indices transfers to the second vertex; a gap serving as boundary inserts the new vertex immediately before or after v, as appropriate. For neighbor boundaries the two possible oriented triangles are written explicitly. The adjacency masks then support full induced-path DFS from every vertex. For the 3-connectivity test, it suffices to check that deleting either new split endpoint leaves a biconnected graph (standard low-link articulation DFS): if neither endpoint is deleted in a putative two-cut, contracting the surviving split edge gives the connected parent minus the same two vertices; and if both are deleted, what remains equals the parent minus the old vertex. The canonical rotation key records every cyclic neighbor list by breadth-first discovery from a directed edge and a rotation direction, taking a minimum over all tied minimum-degree root choices and both directions. An equal key determines an explicit bijection preserving the rotation graph, so pruning cannot eliminate all representatives of a possible continuation.

```cpp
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
```

## 4. Verification audit and source status

A separate instrumented replay produced byte-for-byte identical enumeration output. For every attempted split it checked unique directed darts, simple face cycles, symmetry of adjacency, Euler characteristic 2, and the actual edge deficit. It compared the low-link connectivity test against a direct flood-fill after deleting each pair of vertices for every attempted split. It also compared induced-path DFS to brute-force six-subset enumeration (requiring a connected induced subgraph with exactly two vertices of degree one and four of degree two) in a deterministic sample, on all 3-connected candidates at order 20, and on every retained state at all levels. All checks passed. The arXiv record lists only v1; focused searches for the exact statement and the 19-vertex lemma did not locate an earlier proof. This is not a novelty or priority determination.
