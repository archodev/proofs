# Equal-volume boxes with distinct surface areas in every dimension d≥3

**Source:** [Original problem](https://topp.openproblem.net/p78).

## Status and primary source

[TOPP Problem 78](https://topp.openproblem.net/p78) names R. Nandakumar and N. Ramana Rao, asks for equal-area rectangles with pairwise different perimeters, conjectures no such rational-edge dissection, and separately records their belief that there is no solution in R^d for d≥3 under the obvious higher-dimensional generalization. The latter statement is false for equal-volume axis-aligned boxes with distinct total surface areas, with or without the requirement that no tile span any added coordinate. The rational 2D question remains unresolved here.

Priority search: [Michael Brand's 2012 solution](https://brand.site.co.il/riddles/201203a.html) gives the exact real 7-tile unit-square example and all larger counts, but leaves rational lengths open. [Nandakumar's later arXiv:1307.3472, §3](https://arxiv.org/pdf/1307.3472) treats the different two-dimensional problem of equal perimeters and different areas; do not conflate it. [MathOverflow 220567](https://mathoverflow.net/questions/220567/tiling-a-square-with-rectangles) has an irrational Blanche example and reported negative bounded computations by Tampieri (nothing for rectangular sides both ≤840 in the noncongruent version, or ≤336 in the variant permitting a rotated repeat); a Feb. 2026 comment by Peter Taylor claims exclusion of up to 12 floorplans but is not itself a full published proof and its precise orientation scope is not independently verified here. The integer square zero-defect Mondrian question is related but noncongruence under rotation is stronger than oriented-size uniqueness. Exact higher-dimensional title/phrase/author searches did not find a source that explicitly states or resolves the recorded higher-dimensional assertion after TOPP, although simple extrusion is an immediate mathematical consequence of the known 2D example. No unstated requirement about each of the d individual lengths being globally distinct is presumed.

## Exact planar seed and higher-dimensional refutation

Take s=√19 and coordinates
    a=(8−s)/15, b=3/5, c=(8+s)/15,
    d=(7−s)/14, e=(8+s)/21, f=(13+s)/21.
The unit square is covered by the following rectangles, with disjoint interiors, recovering Brand's dimensions in a fixed orientation:
    1 [a,b]×[d,e]       2 [b,c]×[d,f]
    3 [0,b]×[e,f]       4 [0,a]×[0,e]
    5 [a,1]×[0,d]       6 [c,1]×[d,1]
    7 [0,c]×[f,1].
The cover can be read off the four horizontal bands with boundaries 0,d,e,f,1. For example [0,a] is filled by tile 4 to height e, over [a,1] bottom band by 5, then bands [d,e], [e,f], [f,1] have widths respectively a | b−a | c−b | 1−c, b | c−b | 1−c, and c | 1−c. Each area is 1/7 using s²=19. The half-perimeters times 210, in order, are 39s−11, 39s+11, 176, 192−4s, 203−s, 203+s, 192+4s; these are distinct because 1 and s are rationally independent.

For any dimension D≥3, multiply each tile by the same (D−2)-orthotope Q. Denote extra volume by V and its boundary (D−3)-measure by S (for Q an interval, S=2). The boundary (D−1)-measure of tile P_i×Q is
    perimeter(P_i)·V + area(P_i)·S,
which is pairwise distinct. Equal volumes are area(P_i)·V. In D=3 with height 1 this is just surface area perimeter(P_i)+2/7. This is a fully explicit counterexample in every dimension to the wording recorded by TOPP.

Stronger non-extruded construction: along each of the D−2 new coordinates split an interval into two unequal integer lengths 1 and p_j, taking distinct integer primes p_j. Multiply both lengths in any one new coordinate by 7. The resulting 2^(D−2) extra cells Q have distinct integer volumes N_Q≥7. In the footprint of Q, choose Brand's equal-area N_Q-piece tiling of the unit square. Equivalently obtain it by repeatedly appending one equal-area exterior strip starting with the seven-tile seed, then rescale its planar dimensions. The oriented width-height pairs of that planar tiling may be taken distinct: exterior strips introduce a new full dimension larger than the corresponding previous ones in Brand's alternating extension, and the fixed unit-square witnesses are also stated on Brand's page. Each tile P×Q then has volume (1/N_Q)N_Q=1, and no tile spans any new coordinate of the whole box. The side vectors are pairwise distinct: within one Q their base pairs differ; in different Q some extra diagonal length differs.

Choose positive rational anisotropy s_j (global diagonal linear scaling) to make all total surface areas distinct, preserving equal volumes. Explicitly set s_j=t^j for rational t>0. With common postscale volume U, the area of a tile with original side vector L is 2U sum_j t^(−j)/L_j. Distinct side vectors yield a nonzero polynomial comparison after clearing t^D, so at most finitely many t are forbidden. Taking any positive integer outside that finite set suffices. The D=3 construction consists of 7- and 14-tile layers at heights 7 and 14, so no tile spans the vertical dimension. This variant still uses real, not rational, base lengths and is not a result on the 2D rational conjecture.

## Useful rational 2D reductions and obstruction

At equal area A, oriented widths determine heights. An axis-aligned rational counterexample with all oriented widths distinct can always be made to have all perimeters distinct by a positive rational global anisotropic stretch: after x→t x, perimeters agree for distinct original widths w,u precisely at t=A/(wu) when y is unchanged. Avoid the finite exceptional rationals. Conversely distinct perimeters implies distinct oriented widths. All dimensions and vertices can be made integral by clearing denominators: any vertical or horizontal coordinate is a sum of tile side lengths along a generic line from the boundary to that side. Independently divide gcds of all horizontal lengths and all vertical lengths if desired. So the rational problem is exactly the search for nontrivial integer rectangle tilings by equal products with pairwise distinct oriented widths, not requiring noncongruence after rotation before stretching.

One cannot use a fixed Brand spiral extension to obtain rational lengths by stretching. Its original seven widths persist up to a common factor, and w1/w2=(√19+1)/(√19−1)=(10+√19)/9 is irrational. This addresses the explicit subsidiary question about continuing the displayed fixed seven-tile spiral; it does not exclude arbitrary other spiral combinatorics.

If the set of available widths (for example all divisors of the common integer area A) has unique subset sums, then no tiling with pairwise distinct widths exists. At any generic horizontal height the active widths sum to the same box width, hence the active set of tile labels is constant. Every tile then spans the full height and equal area forces equal widths; nontrivial tilings are impossible. This applies to every prime-power common area, because base-p subset sums of distinct powers p^j are unique. It also applies when A=∏ p_j^{a_j} with primes ordered and p_j greater than the sum of all divisors of ∏_{i<j}p_i^{a_i}: group a subset sum by p_j-exponent, use no carries, and induct. No assertion is made for generally smooth composite A.

For a fixed layout build the planar network whose vertices are maximal horizontal segments (the entire bottom/top as terminals) and edges the tiles, oriented upward. Distinct voltages are not required for separate disconnected segments at the same height. Use potential y_v and normalize total height to 1. At every interior vertex Kirchhoff-width balance is ∑_{u adjacent v}1/(y_v−y_u)=0, with multiplicity if needed. These are the first derivatives of the strictly concave objective ∑_{oriented u→v} log(y_v−y_u) over the convex feasible potential cone with terminal values fixed. Strictness follows because a nonzero variation that fixes terminals must change the difference on at least one edge of the connected graph. Hence any rational normalized solution for a given admissible layout is the unique real solution. The plane-current dual reconstructs widths when an appropriate planar st embedding exists; reject balanced nonplanar graphs or those where adding a terminal edge destroys planarity.

Exact integer network search in progress: choose heights 0,...,H and allowed positive drops dividing a smooth integer A. Binary edge variables select at most one edge for each drop, and exact integer currents A/drop are balanced at all interior potentials. A candidate needs planarity with the terminal edge and exact geometric certificate; floating MILP feasibility alone is never a witness. Separate skyline search uses fixed integer W,H,A, selects at most one use of each width, and fills the leftmost cell on the least elevated unfilled skyline. Searches impose explicit finite boxes and node caps and are not a disproof.

## Stronger rational arithmetic obstructions

[The October 2026 AFTD Lean result](https://rainwangphy.github.io/aftd-platform/blog/2026-10-26-op-280/) excludes integer **squares** of arbitrary size with a common tile area supported on at most two primes. Its moment-isolation idea extends as follows to the exact oriented-width version on rectangular canvases, and yields an additional universal bound.

**No rectangle with common area supported on at most two primes.** Suppose finitely many integer rectangles of common area A tile W×H with all widths distinct. For any integer-valued function F on y-coordinates, horizontal slice conservation yields
    sum_i w_i [F(y_i+h_i)−F(y_i)] = W[F(H)−F(0)].
It suffices to telescope over integer horizontal layers; occupied widths sum to W at each layer. Suppose A=q^b p^a (distinct primes), b>0. Since A divides WH, q divides at least one side; rotate so q|W. Suppose a tile has width not divisible by q. Such tiles have distinct heights q^b p^t; take the one of smallest height h0 and set m=p h0. All other such heights are divisible by m. If F(y)=1 when y is congruent modulo m to the top coordinate of the selected tile and 0 otherwise, every other q-free tile contributes zero. The selected tile contributes its width (its positive height is h0<m), whereas all q-divisible widths and the right side vanish modulo q. This is a contradiction, so all widths are divisible by q. Shrink only the horizontal coordinate by q. Every vertical boundary has x a sum of widths along a suitable generic horizontal line, so the new coordinates are integers; alternatively tile dimensions remain integral and the same summation proves coordinates integral. The common area becomes A/q and oriented widths are still distinct. Reapply while q divides A (transposing when necessary), then use the prime-power impossibility. This is not restricted to W=H or to uniqueness after rotation. In particular a hypothetical rational solution, normalized to integers, needs at least three area primes.

**Primitive integer area divides N! for N tiles.** Normalize anisotropically by dividing gcd(all widths) and gcd(all heights), making both gcds 1. All coordinates remain integral. Fix a prime p with a=v_p(A)>0. Let e=v_p(W), f=v_p(H), so e+f=a+v_p(N)≥a. Among the width p-valuations the smallest and largest are 0 and a by the two gcd conditions. Consider any adjacent occupied valuations v<u; N_L tiles have valuation at most v and N_R=N−N_L have valuation at least u.

For λ=min(u,e)>v, insert F(y)=floor(y/p^(a−v)) into the slice moment. A tile on the low side has height divisible by p^(a−v), so its term is the same A/p^(a−v), independent of its starting coordinate. A tile on the high side contributes a multiple of p^λ because its width is divisible by p^u. The right side also vanishes mod p^λ. Thus p^(min(u,e)−v) divides N_L when that exponent is positive. Transpose: the height valuations are a−u and a−v for the two corresponding sides, so p^(u−max(v,a−f)) divides N_R when its exponent is positive.

Split the gap [v,u] at c=min(e,a). The length of the part below c is at most v_p(N_L), and the length of the part above c is at most v_p(N_R), using a−f≤c. As gaps advance, the positive lower-part cumulative counts N_L are distinct and ≤S=#tiles of width valuation ≤c; the positive upper-part complementary counts N_R are distinct and ≤R=N−S. Summing their valuation bounds yields
    a ≤ v_p(S! R!) ≤ v_p(N!).
This includes c coincident with an occupied value: lower gaps reaching c count before that value, and upper gaps start at or above c. Thus A divides N!, and indeed p<N, since all proper cumulative counts are <N. This is an explicit finite search bound for arbitrary fixed tile count, not an all-N proof.

First valuation layers also have residue constraints: if p|W, the number of p-free widths is divisible by p separately for each starting-y residue mod p^a. Use F(y)=floor(y/p^a) times the indicator of that residue; the p-free tile's height fixes its residue, and all other widths vanish mod p. If p divides both W,H in primitive data, disjoint extremal classes of p-free widths and p-free heights each have size at least p, so N≥2p.

In the usual geometric interpretation even if rotated tiles were initially permitted, every rectangle in a finite rectangle tiling is axis-parallel to the outer rectangle. A line segment contained in two tiles' common boundary propagates the pair of perpendicular edge directions, and the resulting edge-adjacency graph is connected: connect arbitrary interior points by a generic path crossing edges transversely while avoiding the finite vertex set. Thus one corner tile anchored on the outer boundary determines the orientation of all tiles.

Distinct from the result here, O'Kuhn and Slaughter [arXiv:2610.19193](https://arxiv.org/abs/2610.19193) report infinite near-witnesses with bounded positive defect using the same square-root-19 layout and Pell equations; not an equal-area rational witness.

### Minimal counterexample sharpening and exact seven-tile certificate

In a smallest hypothetical solution no tile spans a full side-length of the canvas. Such a tile splits the complement into up to two rectangular subcanvases, and any nonempty such side cannot consist of just one tile (same spanning dimension and equal area would make that tile a duplicate). It would therefore give a smaller solution.

In a primitive smallest solution, if p divides common area A then p≤N−2. Indeed if p divides both outer side lengths, N≥2p. If p divides only W, there are at least p tiles whose widths are p-free. Since p does not divide H, each generic vertical line must meet at least one tile of p-free height. If there were exactly one p-free-height tile it would span the full width, which is impossible for a smallest solution. There are therefore at least two p-free-height tiles, disjoint from the p-free-width tiles, so N≥p+2. The case p|H alone is symmetric.

Using A|7!, p<7, and area having at least three distinct primes, the only primitive integer areas to check for a 7-tile solution are 30,60,90,120,180,240,360,720. Brand's published minimum of 7 for real cases ensures no full-span tile needs to be checked. For each A, the width/height are any integer factor pair W≤H of 7A. If a prime area factor divides both W,H, also require 2p≤7. The following uncapped skyline DFS is exhaustive over the resulting integer geometries. Choose the leftmost unfilled point at minimal unmatched height: no tile containing that point can begin below the height or to its left, and every column of that tile must have the same current skyline height. So it enumerates all valid next tiles, always avoiding repeated oriented width. An unavailable factor shape or insufficient sum of possible widths/heights to cover both the opposite borders is a safe rejection (no tile spans an orthogonal full side). Run with Node:

```js
const target=7;
let outer=0,dfsCases=0,nodes=0;
function solve(A,W,H){
  const widths=[];
  for(let w=1;w<W;w++)if(A%w===0&&A/w<H)widths.push(w);
  if(widths.length<target||widths.reduce((s,w)=>s+w,0)<2*W
     ||widths.reduce((s,w)=>s+A/w,0)<2*H)return;
  dfsCases++;
  const heights=widths.map(w=>A/w);
  const sky=new Int32Array(W),used=new Uint8Array(widths.length);
  function dfs(n){
    nodes++;
    let y=H,x=-1;
    for(let j=0;j<W;j++)if(sky[j]<y){y=sky[j];x=j;}
    if(x<0)return n===target;
    if(n>=target)return false;
    let run=0;while(x+run<W&&sky[x+run]===y)run++;
    for(let i=widths.length-1;i>=0;i--)if(!used[i]
       &&widths[i]<=run&&heights[i]+y<=H){
      const w=widths[i];sky.fill(y+heights[i],x,x+w);used[i]=1;
      if(dfs(n+1))return true;
      used[i]=0;sky.fill(y,x,x+w);
    }
    return false;
  }
  return dfs(0);
}
for(const A of [30,60,90,120,180,240,360,720])
  for(let W=1;W*W<=target*A;W++)if(target*A%W===0){
    const H=target*A/W;outer++;
    if([2,3,5].some(p=>A%p===0&&W%p===0&&H%p===0&&2*p>target))continue;
    if(solve(A,W,H))throw Error("candidate found");
  }
console.log({outer,dfsCases,nodes});
// {outer:140, dfsCases:64, nodes:26333}
```

This rules out seven rational tiles in the oriented-width interpretation using a particularly small exact certificate. It is not an unrestricted impossibility. Larger-area/range heuristic runs found no candidate: one 2D bounded capped skyline run reached 6,643 tested factor-size cases and 62,600,340 nodes up to common area 72,072, with 5,964 hitting the individual 10,000-node cap; a separate direct integer-current MILP over chosen terminal heights through 192 and three smooth area choices found no candidate to verify. These heuristic timeouts cannot support an exhaustive mathematical claim.

The same exact uncapped finite algorithm also finished N=8: replace target by 8, enumerate the divisors of 8! with at least three distinct prime factors from [2,3,5,7], and use that four-prime list in the 2p>target filter. No full-span tile can occur because no smaller rational solution exists (the proof above for N=7 and Brand for N<7). It returned {outer:1272, dfsCases:733, nodes:11511564}, with no witness; this is an independent exact check, not a novelty claim against the stronger reported MathOverflow outcome. N=9 was not finished before stopping.
