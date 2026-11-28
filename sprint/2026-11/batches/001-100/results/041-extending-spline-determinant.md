# The determinant of a free extending-spline basis

**Primary source:** [original statement](https://arxiv.org/html/2602.04440).

**Scope:** Conj. 1.3: determinant equality up to a unit for all free extending-spline modules over GCD domains; no factoriality, coprimality or discrete valuation.

**Replay:** [041-proof-block-1.js](../replay/041-proof-block-1.js). Code blocks below are kept with their original proofs; see the proof for dependencies and arguments.

**Status: full proof of [Dilaver–Altınok, arXiv:2602.04440, Conjecture 1.3](https://arxiv.org/html/2602.04440), as well as a general graph formula answering their adjacent question 1.4.** The proof works without pairwise coprime labels, factoriality, discrete valuations, or a global flow-up basis. Targeted searches located the ordinary-spline theorem and the original extending-spline conjecture, not a prior exact proof or the weighted-tree formula for this extending invariant. No exhaustive priority claim, publication, or formalization.

## Exact setting and notation

In the principal-vertex-ideal and natural quotient-map setting used for Qhat, G is a finite graph, R is a greatest common divisor domain, m_i are vertex labels and r_e are edge labels. The module S consists of f in R^n with m_i dividing f_i for all i, and r_{ij} dividing f_i−f_j for all edges. This is exactly the natural quotient condition; it is not a statement about arbitrary module homomorphisms in the paper's more general preliminary definition. Write x≃y for equality up to multiplication by a unit. As the source does when using the nonzero invariant and full rank, assume all labels nonzero. A zero vertex label or a zero label on an edge between distinct vertices forces an extra linear equation after passing to the fraction field, so the n-element-basis antecedent is impossible in those degenerate cases. Loops, if present, can be omitted.

For i≠j, let L_ij denote the least common multiple of the greatest common divisors of labels along all original trails from v_i to v_j, with an empty least common multiple equal to 1. Trails can be replaced by simple paths: removing closed excursions only increases the gcd in the divisibility order, and all simple paths are trails. Then source Definition 3.2 says

    Qhat = ∏_i Q^(i),
    Q^(i) = lcm(m_i, {gcd(m_j,L_ij): j>i}, {L_ij: j<i}).

Throughout, gcds and lcms are up to associates.

## Grounded-root augmentation and correspondence of invariants

Adjoin a new ordinary spline vertex 0, and for every i add edge 0i carrying label m_i. Keep the original edges labeled r_e. Write G⁺ for this connected augmented graph and order its vertices 0,1,…,n. The ordinary spline module of G⁺ has the direct decomposition

    S(G⁺) = R·(1,…,1) ⊕ ({0}×S).

Indeed subtracting the first coordinate from every coordinate of an ordinary spline gives an ordinary spline with first coordinate zero, which is exactly the extending spline condition on the other n coordinates. Thus an extending basis F_1,…,F_n gives the ordinary basis (1,…,1),(0,F_1),…,(0,F_n) with determinant equal to the original determinant up to row order sign.

For an ordinary spline graph with ordered vertices, define its i-th zero-trail factor to be the lcm of gcds along all trails from vertex i to a strictly earlier vertex. The first factor is 1. For G⁺, original paths from i to earlier j<i contribute L_ij. Any path from i to j<i passing through 0 has gcd dividing the gcd of its prefix ending at 0, so gives no further term. The simple paths from i to 0 give m_i from the direct edge and gcd(m_j, gcd_{e∈P}(r_e)) from every original path P:i→j finished with edge j0. The lcm over P of the latter terms is gcd(m_j,L_ij) by the distributive identity in a GCD domain (source Lemma 2.6(1)). For j<i this is already a divisor of L_ij, so is redundant. Therefore the ordinary zero-trail factor at i equals exactly Q^(i); their product is Qhat. This also checks that the paper's asymmetric earlier-versus-later convention is preserved.

One immediate proof of Conjecture 1.3 is now [Fişekçi–Sarıoğlan, *Basis condition for generalized spline modules*, Theorem 5.3](https://arxiv.org/html/2301.12529#S5), which proves the ordinary zero-trail determinant criterion for arbitrary graphs over arbitrary GCD domains. Applying it to the displayed augmented basis proves the desired determinant equality. Below is an elementary independent proof which also gives the general formula.

## Elementary valuation localizations, with no unique factorization assumption

Call an ideal gcd-closed if it contains gcd(a,b) for every a,b it contains. A principal ideal is gcd-closed: gcd(da,db)≃d gcd(a,b), simply by comparing common divisors and cancelling d. Every nonunit element belongs to a maximal proper gcd-closed ideal M, by Zorn's lemma applied to its principal ideal (unions of chains remain proper and gcd-closed). Such an M is prime: for y outside M, the colon (M:y) is a proper gcd-closed ideal containing M, by the same scaling identity, and so equals M. Thus xy in M with y outside M implies x in M.

Let V_M=R_M. For any nonzero fraction a/b, cancel d=gcd(a,b) in R. The reduced numerator and denominator cannot both lie in M, since their gcd is 1. Therefore either a/b or b/a belongs to V_M, so V_M is a valuation domain. Also

    R = ⋂_M V_M    inside its fraction field.

For a reduced fraction with nonunit denominator, take M containing that denominator. Its numerator is a unit in V_M but its denominator is not, so the fraction does not belong to V_M. In particular two nonzero R-elements which are associates in every V_M are associates in R (both reciprocal ratios belong to the intersection).

Gcds of R-elements are unchanged up to associates in V_M: after cancelling an R-gcd, at least one reduced factor is a unit in V_M. Lcms are preserved as well, using lcm(a,b)≃ab/gcd(a,b). For completeness this last identity follows by writing coprime a′,b′ and observing that if b′ divides a′s then it divides gcd(a′s,b′s)≃s. These conclusions extend to any finite gcd/lcm expression. This argument does not assume that R is Noetherian, atomic or a UFD; valuations of V_M need not be discrete.

The spline conditions localize exactly: S_M equals the same congruence module over V_M. For example S is the kernel of the one R-linear map from R^n listing all the coordinate residue conditions modulo m_i and edge difference residues modulo r_e; localization commutes with this finite kernel.

## Local Kruskal calculation and a graph-only formula

At V=V_M, divisibility of nonzero labels up to units is total. In G⁺ run Kruskal's algorithm with MOST DIVISIBLE labels first. Let K be the resulting spanning tree. For every non-tree edge e, its endpoints are linked at its rejection by already accepted edges whose labels are divisible by the label of e. As these edges persist in K, the K-congruences imply the original e-congruence by summing along that path. Therefore the grounded module S_M is exactly the grounded tree congruence module of K.

Orient K from 0. The map taking grounded vertex values to vertex-minus-parent differences is an invertible integral triangular coordinate change (with inverse given by path sums). Hence S_M is equivalent under a unimodular coordinate change to the direct product of principal ideals (label(e))V over e∈K. The determinant of any basis generates the ideal of their product.

For any threshold label λ, look at the subgraph whose edge labels are divisible by λ. A zero-trail factor Q^(i) is divisible by λ exactly if i is connected to some earlier vertex in this subgraph: local gcd is minimum, lcm maximum, and the same criterion holds for trails or simple paths. The number of these factors divisible by λ is thus (n+1) minus the number of connected components, counting singleton vertices. This is also the number of accepted Kruskal edges of labels divisible by λ: the greedy accepted forest at the end of processing this threshold spans each such component. Each factor is in one of the finitely many augmented edge-label association classes, as it is a maximum of minima and every i≠0 reaches 0. By comparing cumulative counts at every label value, the multiset of these n local factors equals the multiset of K's n labels. Thus the local determinant product is Qhat up to a V-unit.

For any global R-basis this comparison holds in each V_M. Both determinant and Qhat are nonzero, and the intersection argument proves they are associates over R. This proves Conjecture 1.3 from first principles, independently of the ordinary spline theorem.

Here is the promised arbitrary finite graph formula, with all weights interpreted in R:

    Qhat ≃ lcm_{J spanning tree of G⁺} ∏_{e∈J} label(e).

Indeed for any threshold λ, an arbitrary tree J uses at most (n+1) minus the number of threshold components in λ-divisible edges (they are an acyclic subset of that threshold graph). The Kruskal tree attains this bound simultaneously at every threshold. Its sorted edge labels thus dominate every other tree's sorted labels term by term in the total divisibility order over V_M. Consequently its product is the local lcm of all tree products. All finitely many lcms localize, and the intersection argument makes the formula global. This provides an ordering-independent expression solely in terms of tree edge-products with the vertex labels directly incorporated as root-edge labels, for arbitrary graphs, not only the families mentioned in question 1.4.

The same proof also gives sufficiency if desired: for any n spline columns with determinant associate to Qhat, they form a basis after every V_M localization by the local tree determinant argument over a domain. Coefficients expressing an arbitrary spline lie in the fraction field, are unique since the determinant is nonzero, and lie in all V_M, hence in R. For arbitrary columns their determinant is always divisible by Qhat by the same local divisibility and intersection. This supplies the two directions with one common determinant invariant.

## Equivalent rooted forest formula, efficient calculation, and finite check

Deleting 0 from an augmented spanning tree produces a spanning forest of G with precisely one incident root edge into each component. Thus the same formula may be stated intrinsically in G:

    Qhat ≃ lcm over rooted spanning forests F of G of
           (∏_{e∈F} r_e) (∏_{roots v of F} m_v).

For a single edge uv labeled r with vertex labels a,b, this gives lcm(ab,ar,br). Different valuation localizations can choose different maximal trees; no assertion of a single tree realizing the lcm in R. For example an ordinary triangle with pairwise coprime nonunit edge labels x,y,z and all vertex labels 1 gives xyz as the lcm but no tree product equals xyz.

Although the rooted forest expression can enumerate exponentially many terms, Qhat can be evaluated with O(n³) gcd/lcm operations via the usual bottleneck Floyd–Warshall recurrence: initialize entry ij by the lcm of direct edge labels (1 when no edge); as intermediate k becomes available, update L_ij ← lcm(L_ij, gcd(L_ik,L_kj)), skipping i=k or j=k. The distributive lattice law expands this into all combinations of allowed subpaths; concatenations that repeat vertices shorten to paths with weakly greater gcd, so repeated vertices cause no spurious upper bound. On convergence use the displayed Q^(i) formula. This operation count is not a bit-complexity claim for abstract rings.

Independent exact integer check: for 200 deterministic graphs on 2–5 vertices with overlapping labels from {1,2,3,4,6,12}, I computed the literal trail-based expression, the lcm over all 28,695 tested augmented spanning trees, and the index of the congruence sublattice via finite residues modulo the common lcm. All three results matched. The calculation is diagnostic only; the non-UFD proof above does not depend on it.

```javascript
function verify(){
 const gcd=(a,b)=>b===0n?a:gcd(b,a%b), lcm=(a,b)=>a/gcd(a,b)*b;
 let seed=88173;function next(){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return seed>>>0;}
 const labels=[1n,2n,3n,4n,6n,12n]; let cases=0,trees=0;
 for(let trial=0;trial<200;trial++){
   const n=2+next()%4,A=Array.from({length:n},()=>[]),edges=[],m=Array.from({length:n},()=>labels[next()%labels.length]);
   for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(next()%4!==0){
     const a=labels[next()%labels.length];edges.push([i,j,a]);A[i].push([j,a]);A[j].push([i,a]);
   }
   let Q=1n;
   for(let i=0;i<n;i++){
     let qi=m[i];
     const L=Array(n).fill(1n);
     function paths(v,seen,d){
       if(v!==i)L[v]=lcm(L[v],d);
       for(const [j,a] of A[v])if(!(seen&(1<<j)))paths(j,seen|(1<<j),gcd(d,a));
     }
     paths(i,1<<i,0n);
     for(let j=0;j<n;j++)if(j!==i)qi=lcm(qi,j<i?L[j]:gcd(L[j],m[j]));
     Q*=qi;
   }
   const M=[...m,...edges.map(e=>e[2])].reduce(lcm,1n);
   const vals=Array(n).fill(0n);let count=0n;
   function rec(i){
     if(i===n){count++;return;}
     for(let v=0n;v<M;v+=m[i]){
       if(A[i].every(([j,a])=>j>=i||(v-vals[j])%a===0n)){vals[i]=v;rec(i+1);}
     }
   }
   rec(0);
   const power=M**BigInt(n);
   if(power%count!==0n||power/count!==Q)throw Error("index mismatch "+trial);
   const E=edges.concat(m.map((a,i)=>[i,n,a]));
   const D=Array.from({length:n+1},(_,i)=>i);let R=1n;
   function f(x){while(x!==D[x])x=D[x];return x;}
   function sp(k,left,prod){
     if(left===0){R=lcm(R,prod);trees++;return;}
     for(let i=k;i+left<=E.length;i++){
       const [u,v,a]=E[i],x=f(u),y=f(v);
       if(x===y)continue;D[x]=y;sp(i+1,left-1,prod*a);D[x]=x;
     }
   }
   sp(0,n,1n);
   if(Q!==R)throw Error("tree mismatch "+trial);
   cases++;
 }
 return {cases,trees};
}
console.log(verify());
```
