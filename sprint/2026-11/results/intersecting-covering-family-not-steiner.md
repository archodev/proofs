# Intersecting covering families are not Steiner systems (MO492060)

**Status:** The source's proposed Steiner characterization is false already in its featured seven-point case. In uniformity 3 there is a complete classification of admissible families, including all nonmaximal ones: six isomorphism types at seven points and no examples on larger ground sets. The input maximal classification is explicitly credited to Polcyn–Ruciński (2017). There are also infinitely many larger-uniformity counterexamples from finite projective planes. This does not classify all k≥4 families.

## Exact source, translation, and counterexamples

Xuhong Liu, [A new combinatorial structure related to Steiner systems and projective planes](https://mathoverflow.net/questions/492060/a-new-combinatorial-structure-related-to-steiner-systems-and-projective-planes) (2025), asks whether an intersecting family H of k-sets on v=2n−1 points, k≤n−1, with full union and a member inside every (2n−k)-set must be a Steiner system S(k−1,k,v). By taking complements, the large-set condition is equivalent to every (k−1)-set missing an edge. Since in an intersecting family every edge itself is a transversal, this is exactly transversal number τ(H)=k.

Take the seven Fano lines from the source and remove line 123:
```
145   167   246   257   347   356.
```
They are still intersecting. Each point was on three lines, so the union is still [7]. Every pair of points meets precisely 3+3−1=5 Fano lines and misses two. It still misses a line after one deletion. Taking complements now verifies every 5-set contains a remaining line. But 12 (and also 13 and 23) is in no line, so H is not a Steiner system. The argument that the pair-covered subclass must be Steiner remains correct; pair coverage simply does not follow from the hypothesized large-set coverage.

For a seven-edge, nonlinear example, add 456 to this six-edge family. Every remaining line meets {4,5,6,7} in two points, so any triple of those four points meets it. The added edge keeps all the hypotheses and repeats, for example, pair 45 already present in 145. Thus neither a proposed seven-edge count nor a presumed two-edge-intersection prohibition can salvage the conjecture.

## Complete classification for k≤3

For k=1 the full-union condition is impossible on the permitted ground set size. For k=2 an intersecting graph with τ=2 is a triangle: with edges ab,ac, if not all edges contain a, then bc must occur, and no edge incident to an outside vertex meets all three. This cannot span a permitted ground set of size v≥5.

For k=3, extend H to an inclusion-maximal intersecting triple system on the same vertex set. Full support and τ=3 remain true (τ cannot decrease by adding edges and any edge is a transversal). By Polcyn–Ruciński, [A hierarchy of maximal intersecting triple systems](https://www.opuscula.agh.edu.pl/vol37/4/art/opuscula_math_3732.pdf), Theorem 1.7 and definitions on pp. 599–601, the only maximal types with τ=3 and no isolates for v≥7 are F₇ and F₁₀, both on exactly seven vertices. The star and H₁,…,H₆ have τ≤2; K₅ and H₇,…,H₁₁ have support ≤6. Hence v=7 is necessary.

Write R={1,2,3}, S={4,5,6,7}, and let H₀ be the six-edge example above. It associates each r∈R to one of the three perfect matchings of K₄ on S, taking the two edges {r}∪P in that matching. Every S-pair occurs in exactly one member of H₀. Then F₇=H₀∪{R} and the paper's F₁₀ is H₀∪binom(S,3) (its x₁,x₂,x₃,z are S and its y_i are R).

* A subfamily of F₇ with τ=3 must retain at least six lines. If it omits two, those two lines have exactly two points outside their union; this pair meets every other Fano line, because it meets five lines and misses the two deleted lines. It would be a transversal. A six-line subfamily is H₀ up to isomorphism, and a seven-line subfamily is F₇.
* A subfamily of F₁₀ with τ=3 must retain every H₀ edge: for each pair T⊂S the only F₁₀ edge disjoint from T is the unique cross edge with S pair S∖T. No purely S-triple fits in S∖T. Conversely H₀ itself already has τ=3, and any subset of the four added S-triples preserves it and full support and intersection. This characterizes all allowable subfamilies.

All choices with the same number t of added S-triples are isomorphic, since any permutation of S permutes its three matchings and extends correspondingly to R. The five t-values 0,…,4 give distinct types; F₇ is a sixth (linearity distinguishes it from the other seven-edge type). The labelled counts for v=7 follow exactly. In every non-Fano type R is the set of degree-2 vertices, hence unique; there are binom(7,3) choices of R, 3! assignments of matchings, and binom(4,t) choices of extra triples. The number of Fano systems is 210/7=30 since every H₀ is uniquely completed by its R line, and each Fano has seven line deletions. The labelled counts for edge sizes 6,7,8,9,10 are therefore 210,870,1260,840,210.

## Infinitely many uniformities and a general bound

For any prime power q≥2 take the projective plane PG(2,q), with v=q²+q+1 odd and k=q+1≤(v−1)/2. Delete any nonempty set of at most q−1 lines. Every q-point set T meets at most 1+q·q lines: choose a point of T contributing q+1 incident lines, and each further point contributes at most q new lines because the line to the first point was already counted. Thus T initially misses at least q lines and still misses one after deletions. Full support remains because every point had degree q+1, and intersection is inherited. The remaining family has τ=k and is not S(k−1,k,v): for q=2 some pair of the deleted line is uncovered; for all q≥2 any q-subset of a deleted line is uncovered because it contains two points determining that line uniquely.

For arbitrary k, the classical transversal search tree gives |H|≤k^k under the hypotheses. At every chosen set T of size <k, choose an edge E_T disjoint from it (since τ=k) and branch by adjoining one of E_T's k vertices. Every H-edge that contains T contains at least one of those extensions by the intersection property. Therefore every H-edge occurs as some size-k leaf and there are at most k^k leaves. In particular full support forces v≤k^{k+1}. This is an elementary structural bound, not a claim of new extremal bounds for general k.

## Exact priority and replay

The direct canonical MO post and its rendered comments state no exact answer. Private checks across the entire math-research project by ID and title were empty. Public exact title/ID searches, including LeftToSolve and MathDB, found no earlier response to this specific question. The 2017 paper already determines the two maximal models in uniformity three and therefore contains the substantial structural prior; the all-subfamily identification and labelled counts here are direct deductions, not claimed independent of that prior. Jobson et al., [Petruska's question on planar convex sets](https://arxiv.org/abs/1912.08080), classify a different seven-point transversal problem subject to excluded triples and do not state the exact MO scope. Both the Fano deletion and the infinite projective-plane deletion proof are self-contained.

Independent exact replay below generates every intersecting family of triples on 7 points in increasing mask order (1,278,686 recursive states), tests the 21 pair-complement conditions and the union, and canonicalizes under degree-respecting relabelings. It confirms the six classes and all labelled counts.
```javascript

function subsets(n,k){
 const a=[];for(let s=1;s<1<<n;s++){let b=0;for(let t=s;t;t&=t-1)b++;if(b===k)a.push(s);}return a;
}
function name(s){let t='';for(let i=0;i<7;i++)if(s&(1<<i))t+=i+1;return t;}
function canon(F){
 let d=Array(7).fill(0);for(const e of F)for(let j=0;j<7;j++)if(e&(1<<j))d[j]++;
 let D=d.slice().sort((a,b)=>b-a);
 let best=null;
 function lab(p,used){
  let j=p.length;
  if(j===7){let k=F.map(e=>p.reduce((a,i,j)=>a|((e>>i&1)<<j),0)).sort((a,b)=>a-b).map(name).join(' ');if(best===null||k<best)best=k;return;}
  for(let i=0;i<7;i++)if(!(used&(1<<i))&&d[i]===D[j])lab([...p,i],used|(1<<i));
 }
 lab([],0);return best;
}
function all(){
 const E=subsets(7,3),P=subsets(7,2),full=(1<<P.length)-1;
 const avoid=E.map(e=>P.reduce((s,p,i)=>(e&p)?s:s|(1<<i),0));
 const bySize={}, iso={};let nodes=0;
 function rec(f,next,u,a){
  nodes++;
  if(u===127&&a===full){
   bySize[f.length]=(bySize[f.length]||0)+1;
   let k=canon(f);iso[f.length]??={};iso[f.length][k]=(iso[f.length][k]||0)+1;
  }
  for(let i=next;i<E.length;i++)if(f.every(e=>e&E[i]))rec([...f,E[i]],i+1,u|E[i],a|avoid[i]);
 }
 rec([],0,0,0);
 return {nodes,bySize,iso};
}
console.log(JSON.stringify(all()));
```
