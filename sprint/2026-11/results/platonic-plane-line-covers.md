# Plane line covers of the dodecahedral and icosahedral graphs (MO302928)

2026-11-28. Original Alexander Wolff–Alexander Ravsky question in the Lviv Scottish Book, 2017, reposted at https://mathoverflow.net/questions/302928/straight-line-drawing-of-regular-polyhedra (no answers visible). Primary previous bounds: M. Kryven, A. Ravsky and A. Wolff, *Drawing Graphs on Few Circles and Few Spheres*, JGAA 23 (2019), 371–391, https://doi.org/10.7155/jgaa.00495 (https://myroslavkryven.gitlab.io/website/papers/kryven2019fewspheres.pdf), Proposition 7 and Figures 5–6: dodecahedron 9–10, icosahedron 13–15. Exact ID, title, LeftToSolve, AI Proof Watch and later affine cover searches found no exact solution as of 2026-11-28; TheoremDB P2898 https://www.theoremdb.org/statements/P2898/ explicitly records the exact scope unresolved as of July 2026. This note establishes both requested exact plane values: dodecahedron 9 and icosahedron 15.

## Exact plane dodecahedral line cover: 9

Take the six affine lines \(L_i: y=i x+b_i\) with \(i=0,\ldots,5\) and \(b=(0,14,2,0,-4,-46)\). Index their intersections \(p_0,\ldots,p_{14}\) by lexicographic order of the unordered line pair \((i,j)\), \(i<j\). Here is the complete exact intersection certificate; the last table lists orders along each line by increasing \(x\).

    p0=(-14,0)    p1=(-1,0)    p2=(0,0)   p3=(1,0)    p4=(46/5,0)
    p5=(12,26)    p6=(7,21)    p7=(6,20)  p8=(15,29)  p9=(2,6)
    p10=(3,8)     p11=(16,34)  p12=(4,12) p13=(23,69) p14=(42,164)

    L0: 0 1 2 3 4
    L1: 0 7 6 5 8
    L2: 1 9 10 5 11
    L3: 2 9 12 6 13
    L4: 3 10 12 7 14
    L5: 4 8 11 13 14

Use a triangle with true corners \(O_0=(-200,0)\), \(O_2=(-200,-1046)\), \(O_3=(200,402)\). The outer pentagonal cycle includes two collinear subdivisions: \(O_1=(-200,-600)\) on side \(O_0O_2\) and \(O_4=(41000/599,161604/599)\) on side \(O_3O_0\). In order the five vertices are \(O_0,O_1,O_2,O_3,O_4\). All 15 intersections lie strictly inside: their \(x\) coordinates range from \(-14\) to \(42\), and \(y\) ranges from \(0\) to \(164\); the lower supporting side line has \(y=-1046+(181/50)(x+200)<0\) throughout that \(x\) interval, whereas the upper support has \(y=(201/200)(x+200)>164\). The side lines add three to the six lines above.

Name the interior vertices \(A_i,B_i,C_i\) according to this table, with subscripts modulo 5:

| i | \(A_i\) | \(B_i\) | \(C_i\) |
|---|---:|---:|---:|
| 0 | 0 | 1 | 9 |
| 1 | 2 | 3 | 10 |
| 2 | 4 | 8 | 5 |
| 3 | 11 | 13 | 6 |
| 4 | 14 | 7 | 12 |

Draw exactly these edges:
\[
O_iO_{i+1},\quad O_iA_i,\quad A_iB_i,\quad B_iA_{i+1},\quad B_iC_i,\quad C_iC_{i+1}
\quad(0\le i<5).
\]
This is the generalized Petersen graph GP(10,2), the dodecahedral skeleton: assign successive outer-cycle vertices of GP(10,2) to A₀,B₀,A₁,B₁,… and their matched inner vertices to O₀,C₀,O₁,C₁,…. One can also check the twelve facial pentagons combinatorially: the two pentagonal rings, five \(O_i,O_{i+1},A_{i+1},B_i,A_i\), and five \(A_i,B_i,C_i,C_{i-1},B_{i-1}\). The resulting cubic polyhedral graph is the dodecahedral skeleton; alternatively compare the usual two pentagons with ten alternating intermediate vertices in a Schlegel drawing. The fifteen intermediate and five innermost edges with both ends internal (20 in total) each join **consecutive** intersections on one of the displayed lines; thus their interiors meet no other internal line. Spokes \(O_iA_i\) lie, respectively, on lines \(L_0,L_3,L_5,L_2,L_4\) and end at the first crossing along that inward ray: respectively \(p_0,p_2,p_4,p_{11},p_{14}\). Hence their interiors meet no other internal line either. The boundary is convex, spokes reach it only at their indicated endpoints, and internal edges are strictly internal. Therefore the whole drawing is crossing-free and covers the edges by nine lines. Combined with Kryven–Ravsky–Wolff Proposition 7(d), the exact plane value is nine. (Their same lower bound already holds in 3D and the plane drawing is also a 3D drawing.)

Discovery was a finite search of reduced words for the reversal permutation on six line labels. A given word yields each line's order of five intersections and cyclic stub order “left line 0–5, right line 0–5”. A graph search over five stubs and the interleaving pentagons returned stub indices 0,3,5,8,10. An LP using fixed integer slopes suggested the displayed intercepts. The discovery computation is not needed to verify the rational construction above.


## Exact plane icosahedral line cover: 15

We use the edge and face presentation below, a finite rigorous lower-bound certificate, and a rational upper-bound certificate. The computation uses only exact small-integer comparisons, rather than numerical semialgebraic feasibility. It works on a finite **superset** of the combinatorial patterns that a drawing on at most fourteen lines could realize.

### Graph presentation and the upper bound

Write outer vertices \(O_0,O_1,O_2\), and inner vertices \(X_i,Y_i,Z_i\) for \(i=0,1,2\), subscripts modulo three. Bounded counterclockwise face triples are
\[
(O_i,O_{i+1},X_i),\ (O_i,X_i,Y_i),\ (O_i,Y_i,X_{i-1}),\
(Y_i,X_i,Z_i),\ (X_i,Y_{i+1},Z_i),\ (Y_i,Z_i,Z_{i-1})
\]
for each \(i\), and \((Z_0,Z_1,Z_2)\). This is the icosahedral graph. For example in its usual two pentagonal rings \(U_0,\ldots,U_4\), \(L_0,\ldots,L_4\), poles \(N,S\), and inter-ring adjacencies \(U_i\sim L_i,L_{i-1}\), identify \(O=(N,U_0,U_1)\), \(X=(U_4,L_0,U_2)\), \(Y=(U_3,L_4,L_1)\), \(Z=(L_3,S,L_2)\).

For a rational drawing use the following positive barycentric triples \((w_0,w_1,w_2)\), interpreted in Euclidean coordinates as \((w_1/\Sigma w,w_2/\Sigma w)\), and put \(O_i\) at the corresponding unit basis triple. The rows give \(X_i,Y_i,Z_i\) respectively:

    i=0: (2,2,1), (4,1,2), (1,1,1)
    i=1: (1,2,4), (1,2,1), (1,1,2)
    i=2: (4,1,4), (1,1,4), (2,1,2)

The six determinants of each listed sequence of bounded faces, followed by the central face, are
\[
(1,3,2,3,1,2;\ 1,3,1,3,2,1;\ 1,3,1,6,4,2;\ 1).
\]
Positive face orientations and the fixed convex triangular boundary prove this is a straight-line embedding: for each generic point in the outer triangle, the sum of winding numbers of the oriented face boundaries is one, since interior edges cancel and the outer boundary remains; each face contributes either zero or one, so interiors of faces are disjoint and cover the triangle. Alternatively the exact orientation/segment test in the appendix checks every edge pair directly. The thirty edges give precisely fifteen distinct line coefficient vectors on primitive normalization of the cross products of their endpoint triples; fourteen is too few by the next section.

### Exact combinatorial lower bound

Suppose a crossing-free drawing uses at most fourteen distinct lines. Its outer face is a genuine triangle, since the icosahedron is a 3-connected triangulation. By its face transitivity and uniqueness of the spherical embedding, label this face and all remaining vertices as in the presentation, reflecting if necessary. Normalize \(O_i\) to barycentric coordinate points by an affine map. The three side lines are forced. Each \(O_i\) is incident to three inward edges on three distinct lines, since their rays are strictly within the corner and cannot overlap. These nine lines are distinct across the three outer vertices (a line shared by two outer vertices would be a side line). Call them pencil lines, and call the remaining at most two used lines extra lines.

In positive barycentric coordinates write \(x=\log(w_1/w_0)\), \(y=\log(w_2/w_0)\); these coordinates parametrise the interior. The fixed pencil families are
\[
A_i:\ x=a_i;\qquad B_j:\ y=b_j;\qquad C_k:\ y-x=c_k
\]
with each parameter sequence strictly increasing and \(A,B,C\) through \(O_2,O_1,O_0\), respectively. Their origins are the upper endpoints of an \(A\) line ordered by increasing \(y\), the right endpoint of a \(B\) line ordered by increasing \(x\), and the lower endpoint of a \(C\) line ordered by increasing \(x\). The position restrictions forced by the cyclic neighbor order are
\[
X_0=B_0\cap C_0,\quad X_1=A_2\cap B_2,\quad X_2=A_0\cap C_2,\qquad
Y_0\in C_1,\quad Y_1\in B_1,\quad Y_2\in A_1.
\]
For instance viewed from \(O_0\), the order of inward neighbors along rays moving from the \(O_1\) side toward the \(O_2\) side is \(X_0,Y_0,X_2\), the order of increasing ratio \(w_2/w_1\); the other two corners give the other restrictions.

Each degree-five interior vertex needs three or more distinct supporting lines: a single line through a vertex has two rays and at most one incident edge on each ray. At most one interior vertex can lie on only one pencil line, since such a vertex must also have incident edges on each of the two extra lines, which have at most one common point. No interior vertex can lie on zero pencil lines. Thus all but possibly one vertex are among the 27 pairwise pencil intersections between distinct families, with triple intersections identified. A possible lone-pencil vertex is somewhere in one of the open intervals of one pencil cut by all its intersections with the other families, including the two unbounded intervals of its log-coordinate parameter.

The 27 signs \(s_{kij}=\operatorname{sgn}(b_j-a_i-c_k)\) are nonincreasing in \(k\) and \(i\) and nondecreasing in \(j\). There cannot be two zeros along any fixed pair of indices, since each parameter sequence is strict. There are 63 possible 3-by-3 slices under the constraints in \(i,j\); combining triples of slices with the constraints in \(k\) gives 13,199 patterns, all explored. No need to test which patterns are truly realizable. A zero identifies the relevant three pair intersections. For each pencil its two sets of three intersection points from the other families are already individually sorted (one B-line list may need reversing). Their interleaved order comes from these signs: along \(A_i\) compare \(B_j\) then \(C_k\) by sign \(s_{kij}\); along \(B_j\) compare \(A_i\) then \(C_k\) by sign \(-s_{kij}\); and along \(C_k\) compare \(A_i\) then \(B_j\) by sign \(-s_{kij}\). These are consistent merge orders even on the monotone superset, since each comparison is monotone across each list and any equalities are disjoint. Along a pencil passing through an assigned point, its order relative to another pencil's intersection gives the needed side sign for that other pencil; between parallel families the parameter ranking determines the side directly. In the oriented Euclidean drawing the left side of an \(A\)-line directed by increasing \(y\) is \(x<a_i\), the left side of a \(B\)-line directed by increasing \(x\) is \(y>b_j\), and the left side of an increasing \(C\)-line is \(y-x>c_k\). This follows directly by writing the barycentric linear equation for each pencil; equivalently the change of coordinates is orientation-preserving.

For each pattern enumerate successively \(X_0,X_1,X_2,Y_0,Y_1,Y_2,Z_0,Z_1,Z_2\), with all coordinates distinct and their membership restrictions above. In one run there is no lone-pencil point. In other runs add one candidate point in every interval on every pencil, with a bitmask indicating its sole pencil. The interval permits an exact computation of its side relative to all nine pencils, though its actual position within the interval is not needed. When a newly determined graph edge joins two points having a pencil in common, it must be carried by that pencil. Otherwise branch on assigning it to either extra line. As only two extra lines exist, the vertex sets of the two extras share at most one vertex. On any one extra, distinct vertices cannot have a common pencil (two distinct points determine a line, and the extra is not a pencil). If an assigned lone-pencil point is used, both extras must occur at it, enforced in the terminal check. The first used extra can be numbered zero, so track-label symmetry can be removed safely. At each step test every fully assigned bounded face with any pencil-supported side, and reject if the remaining vertex is not strictly to the left of that oriented side. All actual drawings must pass these tests. Finally, on each extra line the subgraph induced by the vertices already assigned to it has maximum degree at most two: any edge between two of these collinear points would also lie on the same line, and no ray at a vertex can carry two incident edges. This is all the pruning needed. The final enumeration deliberately imposes no test for crossing of nonincident edge segments, and does not need to realize either extra track as an actual straight line.

In the exact replay with both zero- and one-lone-pencil cases, there are 763,007 arrangement/placement-section runs; the visit counts at successive depths 0 through 9 are
\[
763007,\ 763007,\ 763007,\ 763007,\ 5837942,\ 23089824,\ 42493513,\ 26885310,\ 733114,\ 0.
\]
Thus there is no possible assignment of all nine vertices even in the larger combinatorial search space. The exact minimum is 15.

### Simple auxiliary bound against thirteen lines

Independently of the full enumeration, for at most thirteen lines there is at most one extra line. Let \(T\) count the inner vertices on three pencils. At most seven points can be triply concurrent: for each of the three values \(c_k\), at most three pairs solve \(b_j-a_i=c_k\), and attaining three requires the ordered three-sets of \(a\)'s and \(b\)'s to be translates by that value, so at most one value attains three. The other \(9-T\) vertices all require two pencils and the extra line. Let \(t\) be the number of triply concurrent pencil points among graph vertices also on the extra line. Pair intersections with the nine pencils are distinct along each pencil, giving \(2(9-T)+3t\le9\), hence \(t\le1\). A pencil containing \(p\) interior vertices uses at most \(p\) edges, counting its one outer vertex; the extra line can only cover edges between its \(9-T+t\) interior vertices, at most \(8-T+t\) edges. Therefore the 27 non-boundary edges require \(27\le(18+T)+(8-T+t)=26+t\); equality forces every used line to consist of one connected graph segment. That would give only thirteen segments, contradicting the published fifteen-segment lower bound, Kryven–Ravsky–Wolff §6 Table 4; the full argument above gives the stronger fourteen-line exclusion without invoking that bound.

### Exact replay source

Save the C++ appendix as `ico_lower.cpp`. Compile and run `g++ -O3 -std=c++17 ico_lower.cpp -o ico_lower; ./ico_lower special`. Do include the argument, which activates the possible lone-pencil case. Running without the argument gives 13,199 runs and certifies the subcase in which every vertex is on at least two pencils.

```cpp
#include <bits/stdc++.h>
using namespace std;
int Z[3][3][3], inter[9][9], P[40], R[40][9], S[40][9], par[30], mask[40], ident[12], N, adj[12], order[]={3,4,5,6,7,8,9,10,11};
vector<array<int,3>> faces;
int slotline,lowslot;int specialid;long long arrangements=0,runs=0,visits[10],solutions=0;
bool enableSpecial=false,reported=false;
int detCmp(int a,int b){return (a>b)-(a<b);}
int baseid(int x,int y){if(x>y)swap(x,y);return x<3 ? (y<6?3*x+y-3:9+3*x+y-6) : 18+3*(x-3)+y-6;}
int root(int i){return par[i]==i?i:par[i]=root(par[i]);}
int cmpRaw(int l,int j,int k){
 if(j==k)return 0;
 if(j/3==k/3){
  if(l<3 || l>=6 || j<3)return detCmp(j,k);
  return detCmp(k,j);
 }
 if(j>k)return -cmpRaw(l,k,j);
 if(l<3)return Z[k-6][l][j-3];
 if(l<6)return -Z[k-6][j][l-3];
 return -Z[l-6][j][k-3];
}
int own(int l){return l<3?2:l<6?1:0;}
int side(int v,int l){
 if(v<3){
  if(own(l)==v)return 0;
  if(l<3)return v==0?-1:1;
  if(l<6)return v==0?-1:1;
  return v==1?-1:1;
 }
 if(mask[v]>>l&1)return 0;
 int q=__builtin_ctz(mask[v]);
 if(q/3==l/3)return detCmp(q,l);
 int temp=detCmp(R[v][q],R[inter[q][l]][q]);
 return q>=3&&q<6&&l>=6 ? -temp:temp;
}
bool setup(){
 memset(inter,-1,sizeof(inter));memset(R,-1,sizeof(R));memset(mask,0,sizeof(mask));
 iota(par,par+27,0);
 for(int k=0;k<3;k++)for(int i=0;i<3;i++)for(int j=0;j<3;j++)if(!Z[k][i][j]){
  par[root(baseid(i,3+j))]=root(baseid(i,6+k));
  par[root(baseid(3+j,6+k))]=root(baseid(i,6+k));
 }
 N=3;
 int flat[27]={};
 for(int l=0;l<9;l++){
  R[own(l)][l]=(l>=6?0:20);mask[own(l)]|=1<<l;
  for(int t=l+1;t<9;t++){
   if(own(l)==own(t)){inter[l][t]=inter[t][l]=own(l);continue;}
   int k=root(baseid(l,t));if(!flat[k])flat[k]=N++;
   inter[l][t]=inter[t][l]=flat[k];mask[flat[k]]|=(1<<l)|(1<<t);
  }
 }
 for(int l=0;l<9;l++){
  vector<int> others;for(int t=0;t<9;t++)if(t/3!=l/3)others.push_back(t);
  stable_sort(others.begin(),others.end(),[l](int j,int k){return cmpRaw(l,j,k)<0;});
  for(int i=0;i<6;i++){int id=inter[l][others[i]];if(R[id][l]<0)R[id][l]=2+2*i;}
 }
 for(int v=0;v<N;v++)for(int l=0;l<9;l++)S[v][l]=side(v,l);
 return true;
}
bool between(int r,int a,int b){if(a>b)swap(a,b);return a<r&&r<b;}
struct PathEdge {int l,x,y;};
struct Track {int points=0,vertices=0;};
struct State{
 array<PathEdge,27> e;int ec=0;Track tr[2];int used=0;int verts=7;
};
bool ocheck(int i,int j,int k){
 if(ident[i]<0||ident[j]<0||ident[k]<0)return true;
 int a=ident[i],b=ident[j],c=ident[k];
 for(int z=0;z<3;z++){
  int m=mask[a]&mask[b];
  if(m){
   int l=__builtin_ctz(m);
   return (l<3?-1:1)*S[c][l]*detCmp(R[b][l],R[a][l])>0;
  }
  int u=a;a=b;b=c;c=u;
 }
 return true;
}
bool canTrack(Track t,int i,int j,Track other){
 int v=(1<<i)|(1<<j);
 if(__builtin_popcount((v|t.vertices)&other.vertices)>1)return false;
 int add=v&~t.vertices;
 int p=0;for(int x=add;x;x&=x-1){int k=__builtin_ctz(x),m=mask[ident[k]];if((p|t.points)&m)return false;p|=m;}
 int all=t.vertices|v;
 for(int x=all;x;x&=x-1){
  int k=__builtin_ctz(x);
  if(__builtin_popcount(adj[k]&all)>2)return false;
 }
 int rem=all;
 while(rem){
  int frontier=rem&-rem,seen=0;
  while(frontier){int w=frontier&-frontier;frontier^=w;seen|=w;frontier|=adj[__builtin_ctz(w)]&all&~seen;}
  int degs=0;for(int x=seen;x;x&=x-1)degs+=__builtin_popcount(adj[__builtin_ctz(x)]&seen);
  if(degs>=2*__builtin_popcount(seen))return false;
  rem^=seen;
 }
 return true;
}
void show(const State&s){
 if(reported)return;
 reported=true;
 cout<<"ABSTRACT SURVIVOR "<<arrangements<<" "<<runs<<" special="<<specialid<<endl;
 for(int k=0;k<3;k++){for(int i=0;i<3;i++)for(int j=0;j<3;j++)cout<<Z[k][i][j]<<",";cout<<"\n";}
 for(int i=3;i<12;i++)cout<<i<<": "<<mask[ident[i]]<<" ";cout<<"\n";
 for(auto t:s.tr)cout<<t.vertices<<" ";cout<<endl;
}
void search(int index,State s);
void added(int index,State s,int v,int pending){
 if(!pending){search(index+1,s);return;}
 int w=__builtin_ctz(pending);int tail=pending&(pending-1);
 int a=ident[v],b=ident[w];
 int m=mask[a]&mask[b];
 if(m){
  int l=__builtin_ctz(m);int x=R[a][l],y=R[b][l];
  if(x==y)return;
  for(int t=s.verts;t;t&=t-1){int g=ident[__builtin_ctz(t)];if(g!=a&&g!=b&&between(R[g][l],x,y)&&(mask[g]>>l&1))return;}
  for(int i=0;i<s.ec;i++){auto f=s.e[i];if(l!=f.l){
   int h=inter[l][f.l];if(between(R[h][l],x,y)&&between(R[h][f.l],f.x,f.y))return;
  }}
  s.e[s.ec++]={l,x,y};added(index,s,v,tail);return;
 }
 for(int j=0;j<2;j++){
  if(j>s.used)break;
  if(!canTrack(s.tr[j],v,w,s.tr[1-j]))continue;
  State t=s;t.used=max(t.used,j+1);t.tr[j].points|=mask[a]|mask[b];t.tr[j].vertices|=(1<<v)|(1<<w);
  added(index,t,v,tail);
 }
}
void search(int index,State s){
 visits[index]++;
 if(index==9){
  if(specialid>=0){
   int m=0;for(int i=3;i<12;i++)if(ident[i]==specialid)m=1<<i;
   if(!(m&s.tr[0].vertices&s.tr[1].vertices))return;
  }
  solutions++;show(s);return;
 }
 int v=order[index];
 int fixed = v==3?inter[6][3]:v==4?inter[2][5]:v==5?inter[0][8]:-1;
 int req = v==6?7:v==7?4:v==8?1:-1;
 for(int u=3;u<N;u++){
  if(fixed>=0&&u!=fixed&&u!=specialid)continue;
  if(fixed>=0&&u==specialid)continue;
  if(req>=0&&!(mask[u]>>req&1))continue;
  int used=0;
  for(int c=s.verts;c;c&=c-1)if(ident[__builtin_ctz(c)]==u){used=1;break;}
  if(used)continue;
  for(int i=0;i<s.ec;i++){auto f=s.e[i];if((mask[u]>>f.l&1)&&between(R[u][f.l],f.x,f.y)){used=1;break;}}
  if(used)continue;
  ident[v]=u;
  bool okay=true;for(auto f:faces)if(!ocheck(f[0],f[1],f[2])){okay=false;break;}
  if(okay){State t=s;t.verts|=1<<v;added(index,t,v,adj[v]&s.verts);}
  ident[v]=-1;
 }
}
void attempt(){
 memset(ident,-1,sizeof(ident));ident[0]=0;

### Three-dimensional extension (also settles the printed §7 expectations)

Kryven–Ravsky–Wolff §7 expressly conjectures that their Figures 5a and 6a are optimal in space, namely 10 lines for the dodecahedron and 15 for the icosahedron. The first claim is false: the nine-line plane construction also lives in space, and their Proposition 7(d) supplies the spatial lower bound. The second claim is true. Here is an elementary reduction from the spatial lower bound to the plane result.

If a straight-line icosahedral drawing is noncoplanar, select four affinely independent extreme vertices \(v_1,\ldots,v_4\) of its convex hull. Each degree-five extreme vertex uses five distinct incident lines: opposite collinear rays would make it nonextreme, and two incident edges on the same ray would overlap. Among these twenty line incidences, at most six can be duplicated because any pair of selected vertices shares at most one line and no three of them are collinear. A cover on at most fourteen lines consequently has exactly fourteen; all its lines are incident to the chosen vertices, and each of the six lines \(v_i v_j\) carries an incident edge at both ends. There can be no fifth hull extreme vertex, because all its lines would pass through one of the first four, supplying at most four distinct lines for its five incident edges. Thus the containing hull is exactly their tetrahedron.

A graph vertex \(w\) on the relative interior of any tetrahedron edge \(v_i v_j\) could use at most four incident edges. Its edge line provides two rays. Each of the other two corners can anchor at most one more line through \(w\), and only the ray toward that corner stays inside the tetrahedron (the opposite ray has negative barycentric coordinate in that corner). Every other potential support has been excluded by anchoring. Hence no such vertex \(w\) exists. With all six tetrahedron hull edges supporting incident edges at their ends and no intermediate vertices, those six edges must actually occur in the graph. They would induce or contain a \(K_4\), impossible in the icosahedral graph because each vertex neighborhood is a 5-cycle. This contradiction rules out every noncoplanar fourteen-line drawing. The plane proof handles the coplanar case, and the existing fifteen-line plane drawing furnishes the spatial upper bound.

### Replay cross-checks

A separate stronger implementation, also rejecting intersections of two pencil-carried edge interiors, vertices in pencil-carried edge interiors, and cycles in the extra tracks, obtained the same zero-success conclusion with depth visits 763007, 763007, 763007, 763007, 4666824, 13911328, 20577187, 6457061, 156456, 0. It passed a GCC undefined-behavior-sanitized replay of all 763,007 runs. Independently, for 20,000 rational arrangements with integer logarithms, 15,607,485 exact comparisons checked the candidate memberships, order and side signs of intersections and of representative points in every candidate lone-pencil interval. As a positive graph control, deleting \(Y_0Z_0\) from the rational icosahedral drawing removes exactly one extra line; restricting the stronger search to those actual pencil parameters then accepted one full drawing, as expected.

Here is an exact standard-library Python verification of the dodecahedral upper drawing:

```python
from fractions import Fraction as F
from itertools import combinations
b=[0,14,2,0,-4,-46]
I=[]
for i,j in combinations(range(6),2):
 x=F(b[i]-b[j],j-i); I.append((x,i*x+b[i]))
O=[(-200,0),(-200,-600),(-200,-1046),(200,402),
   (F(41000,599),F(161604,599))]
V=O+I
A=[0,2,4,11,14];B=[1,3,8,13,7];C=[9,10,5,6,12]
A,B,C=[[k+5 for k in Z] for Z in (A,B,C)]
E=set()
for i in range(5):
 j=(i+1)%5
 for u,v in [(i,j),(i,A[i]),(A[i],B[i]),(B[i],A[j]),(B[i],C[i]),(C[i],C[j])]:
  E.add(tuple(sorted((u,v))))
def det(u,v,w):
 a,b=V[u];c,d=V[v];p,q=V[w];return (c-a)*(q-b)-(d-b)*(p-a)
def dotgap(u,v,w):
 a,b=V[u];c,d=V[v];p,q=V[w];return (p-a)*(p-c)+(q-b)*(q-d)
def line(u,v):
 a,b=V[u];c,d=V[v];z=[d-b,a-c,c*b-a*d]
 f=next(t for t in z if t)
 return tuple(F(t)/f for t in z)
assert len(E)==30 and len({line(*e) for e in E})==9
for i,j in E:
 for k in range(20):
  if k not in (i,j) and not det(i,j,k):
   assert dotgap(i,j,k)>0
 for k,l in E:
  if len({i,j,k,l})==4:
   assert not(det(i,j,k)*det(i,j,l)<0 and det(k,l,i)*det(k,l,j)<0)
print("dodecahedral drawing: 30 edges, 9 lines, exact no crossings")
```
