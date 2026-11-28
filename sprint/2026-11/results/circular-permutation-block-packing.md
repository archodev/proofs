# Packing circular permutations with no common contiguous block (MO490545)

## Exact source and scope

Amir, [Maximum number of circular permutations of n objects with no common subsequence of size k](https://mathoverflow.net/questions/490545/maximum-number-of-circular-permutations-of-n-objects-with-no-common-subsequenc), April 2025, asks for a formula or bound for \(f(n,k)\). A circular permutation identifies rotations, not reflections; a block is contiguous, ordered, and may wrap. An admissible family has no ordered length-\(k\) block in two members. The counting upper bound \(f(n,k)\le (n)_k/n=(n-1)_{k-1}\) appears there, and small cases are reported through \(n=7\). The posted answer treats \(k=2\), equivalent to arc-disjoint Hamilton cycles in the complete symmetric directed graph. This note proves the sharp asymptotic
\[
\boxed{\quad f(n,k)=(1-o(1))(n-1)_{k-1}\qquad(n\to\infty,\ k\text{ fixed}).\quad}
\]
This covers every \(n\), not just a divisibility subsequence. Additional exact special cases are below; no general finite formula is asserted.

 Public exact-ID/title and directed/ordered tight Hamilton decomposition searches found no result establishing this ordered all-\(n\) statement. Undirected tight cycle packing results do not suffice directly: both orientations of an unordered tight cycle cover only two of the \(k!\) orders of a particular edge. See [Joos–Kühn–Schülke, Decomposing hypergraphs into cycle factors](https://doi.org/10.1016/j.jctb.2022.09.004) and [Frieze–Krivelevich–Loh, Packing tight Hamilton cycles in uniform hypergraphs](https://arxiv.org/abs/1102.1488) for the neighboring undirected setting. The published combinatorial ingredient used below is Pippenger's near-perfect matching theorem, following Frankl–Rödl, as in [Pippenger–Spencer 1989](https://doi.org/10.1016/0097-3165(89)90074-5). No claim of absolute priority beyond the sources checked.

## 1. Finite template and the blow-up

Let \(k\ge3\) be fixed, and independently fix an integer \(m>k\). For each sufficiently large \(n\), let \(q\) be the largest integer at most \(n/m\) that is \(1\bmod m!\). Put \(r=n-mq\), so \(0\le r<m\cdot m!\), a constant for this part of the proof, and \(q\to\infty\). Write \(R=\mathbb Z/q\mathbb Z\); primality is unnecessary. Use ordinary letters \((j,z)\), \(0\le j<m\), \(z\in R\), and extra letters \(x=1,\ldots,r\) distinct from the ordinary letters. Call \(j\) the class. The class abscissae are \(0,\ldots,m-1\), and \(\theta_x=m+x\) are distinct integer abscissae off the class set. Class-abscissa differences are units in \(R\) because \(\gcd(q,m!)=1\).

A configuration consists of a cyclic template \(C\) on the \(m\) classes (write it starting at class \(0\)), an offset vector \(a\in R^m\), and a choice \(g_x\) of one of the \(m\) template gaps for each extra letter \(x\). The gap follows a class position in the template; the gap after the last template class belongs to the round just ending. Run through \(q\) rounds, indexed by \(t\in R\) in cyclic order by step \(+1\); in round \(t\) output the template order, replacing its class \(j\) by \((j,t+a_j+P(j))\). Here \(P\in R[X]\) has degree at most \(k-2\) and constant coefficient zero. Each \((j,z)\) appears exactly once. Insert \(x\) in gap \(g_x\) in round \(-P(\theta_x)\). Forbid \(P\) for which any two extra insertion rounds differ by \(0,1,-1\bmod q\). For any \(P\) not forbidden, at least \(m\) ordinary letters separate each pair of successive insertions when there are two or more; hence no \(k\)-block sees two extra letters. The bound also holds across round \(q-1\) to \(0\). For a fixed pair \(x\ne y\), condition on all coefficients except that of \(X\). The coefficient of that variable in \(P(\theta_x)-P(\theta_y)\) is \(\theta_x-\theta_y\), a nonzero fixed integer, so each specified difference has at most \(|\theta_x-\theta_y|\) preimages among the \(q\) choices. Thus uniformly in configurations the number of nonforbidden \(P\)'s is \(q^{k-2}(1-O_{m,k}(q^{-1}))\), with the bound on \(r\) implicit in the constant.

For a set \(S\) of \(k\) classes let \(L_S\) be the coefficient of \(X^{k-1}\) of the unique interpolating polynomial of degree at most \(k-1\) on \(S\). For a set \(S\) of \(k-1\) classes and an extra \(x\), let \(E_{S,x}\) be interpolation on those classes to degree at most \(k-2\), evaluated at \(\theta_x\). These linear functionals of the samples are given by Lagrange interpolation, which makes sense over \(R\) since every class difference is a unit. For a fixed ordered block, apply the functional to the coordinates indexed by its classes, ignoring the extra letter if present. Equal labelled blocks necessarily have equal class pattern and equal functional values.

An ordinary block of \(k\) consecutive underlying letters, before inserting any extras, has a distinct-class ordered template window \(T\). Relative to the round \(t\) of its first letter, the rounds of its other letters are \(t+\epsilon_j\) with \(\epsilon_j\in\{0,1\}\) determined solely by \(T\)'s position in the chosen template. For \(S\) the classes in \(T\) its color is
\[
L_S\big((a_j+\epsilon_j)_{j\in S}\big).
\]
Indeed \(L_S\) kills samples of the degree-\((k-2)\) polynomial \(t+P\). The same formula holds for all blocks of the finished circle with no extra letter; their fact of surviving insertion is irrelevant to the color. Take one color vertex for each of the \(m\) template windows, whether or not a particular occurrence was lost to insertion. Wrap constants are integer round differences and are reduced modulo \(q\).

For a block containing extra \(x\) at position \(p\in\{0,\ldots,k-1\}\), remove \(x\) to obtain \(k-1\) consecutive distinct underlying classes in a prescribed order, \(T\); they straddle the gap as appropriate when \(0<p<k-1\). Their round numbers are \(-P(\theta_x)+\epsilon_j\), where \(\epsilon_j\in\{-1,0,1\}\) comes from the fixed template gap and the prescribed counts of letters before and after it, computed relative to the round in which the gap occurs. This includes the gap after the last class, whose successor class is in the next round, and all modular wraps. The second-coordinate vector is therefore \(a_j+\epsilon_j+P(j)-P(\theta_x)\). Its color is
\[
E_{S,x}\big((a_j+\epsilon_j)_{j\in S}\big),
\]
because the interpolation of \(P(X)-P(\theta_x)\) evaluates to zero at \(\theta_x\). One gets one color vertex for each of the \(k\) possible positions of each extra \(x\). The forbidden-round rule ensures all those windows exist exactly as constructed.

### No internal collisions within one configuration

If the same ordinary \(k\)-block occurred in two circles produced by \(P,Q\), the ordered class pattern locates its unique template window. Subtract the same offsets and wrap constants; on \(k\) distinct classes the polynomials \(t+P(X)\) and \(u+Q(X)\), both of degree at most \(k-2\), then agree. Vandermonde invertibility implies equality as polynomials, so the zero-constant normalization gives \(P=Q\) (and \(t=u\)). For a common block containing \(x\), the position \(p\), fixed gap, and underlying class window give the same wrap offsets. The samples of \(P(X)-P(\theta_x)\) and \(Q(X)-Q(\theta_x)\) agree on \(k-1\) distinct classes. Interpolation implies their difference is the zero polynomial, so \(P-Q\) is constant and hence zero. Thus all circles within one configuration are valid together, and in particular distinct.

## 2. Matching different configurations

Make a finite-uniform auxiliary hypergraph (degree counts initially include repeated copies). Ordinary vertices are pairs \((T,c)\) where \(T\) is any ordered \(k\)-tuple of distinct classes and \(c\in R\); there are \((m)_kq\). For each extra \(x\), make an additional disjoint vertex type consisting of \((x,p,T,c)\) with \(p\in\{0,\ldots,k-1\}\), \(T\) any ordered \((k-1)\)-tuple of distinct classes and \(c\in R\); there are \(k(m)_{k-1}q\) per type. For each configuration make a real edge of size \(s=m+kr\) comprising exactly the \(m+kr\) color vertices described above. No repeated vertex within an edge: ordinary windows have distinct starting class, and positions give distinct seam vertices even for the same extra. A matching of real edges packs their corresponding full circle families: any repeated labelled \(k\)-block implies a common auxiliary color vertex, and the preceding interpolation checks exclude repeats within each real edge.

### Degree computation

Let \(A=(m-1)!\,m^r\) be the number of template/gap choices before assigning offsets. The total number of real configuration edges counting multiplicity is \(Aq^m\). Every ordinary vertex has the same degree
\[
D=Aq^m\frac{m}{(m)_kq}.
\]
For each fixed extra \(x\), all its vertices have the same degree
\[
D_x=Aq^m\frac{1}{(m)_{k-1}q}=D\,\frac{m-k+1}{m}.
\]
For justification, a uniformly chosen template/gap choice is invariant under arbitrary relabellings of the classes, even though each template is written starting at class \(0\). The ordinary windows, and the seam window at each specified position, are consequently uniformly distributed over ordered class tuples when averaged over templates/gaps. Template normalization can affect the wrap constants only; these do not affect counts in \(a\). For an ordinary vertex the color constraint is a surjective linear form plus a fixed constant: each Lagrange leading coefficient \(\prod_{i\in S,\,i\ne j}(j-i)^{-1}\) is a unit. Each seam functional is also surjective since its coefficients sum to \(1\), so adding a common constant to all coordinates adds that constant to the color. Thus for every given eligible template/gap choice there are exactly \(q^{m-1}\) offsets for a specified color.

### Codegrees

For two distinct vertices to occur in the same edge their two linear forms in \(a\) must be independent over \(\mathbb Q\). Here view the same Lagrange formulas first over \(\mathbb Q\); constant wrap offsets are irrelevant. Two ordinary forms have different supports: consecutive sets of size \(k<m\) in a template on distinct classes are distinct. Each nonzero coefficient is supported exactly on its class set. Two seam forms for the same \(x\) also have different supports: the \(k\) starting positions of the \(k\) reduced ordinary windows of size \(k-1<m\) are distinct modulo \(m\). Each coefficient is nonzero over \(\mathbb Q\) since \(\theta_x\) is off the entire class set. Two seam forms with different extra letters either have different supports, or, since both map constant samples to \(1\), proportionality would imply they are equal. They then have distinct values on samples of \(X\), because \(k-2\ge1\) and their evaluation points \(\theta_x\ne\theta_y\) differ. Finally, an ordinary form and a seam form are independent since one maps constants to \(0\) and the other to \(1\).

Thus some two-variable minor is a nonzero rational number whose denominator is a product of class differences, invertible modulo \(q\), and whose numerator is a fixed nonzero integer \(b\), bounded in terms of \(m,k\) (also bounding \(r\)). After fixing the remaining \(m-2\) offsets, the two equations have \(O_{m,k}(1)\) solutions for those two variables over \(R\): applying the adjugate imposes \(\det B\) times each variable separately, allowing at most \(\gcd(q,b)^2\le |b|^2\) solutions. Consequently every real codegree, counting multiplicity, is \(O_{m,k}(Aq^{m-2})=O_{m,k}(D/q)\).

### Regularization and the nibble

Ordinary degree is \(D\) and all seam degrees are at most \(D\). Add weighted dummy \(s\)-edges wholly within each extra type \(V_x\), giving every \(s\)-subset there weight \((D-D_x)/\binom{|V_x|-1}{s-1}\). For large \(q\), there are enough vertices in each type. Weighted degrees now are exactly \(D\); the dummy contribution to any codegree is at most
\[
(D-D_x)(s-1)/(|V_x|-1)=O_{m,k}(D/q).
\]
Real edge weight is multiplicity and there are no dummies involving ordinary vertices. The same \(O(D/q)\) upper bound applies to the weight of any edge, because it contains a pair. To use the simple-hypergraph matching theorem without a multigraph assumption, include each distinct edge independently with probability \(\sqrt q\, w(e)/D\), which is below \(1\) for large \(q\). The resulting expected degrees are all \(\sqrt q\), and expected codegrees are \(O(q^{-1/2})\). Chernoff bounds and union bounds over \(O(q)\) vertices and \(O(q^2)\) pairs give a realization with degrees all \((1+o(1))\sqrt q\) and codegrees at most \(\lceil\log q\rceil\): for instance use relative degree tolerance \(q^{-1/8}\), and use \(\Pr(X\ge h)\le(e\,\mathbb EX/h)^h\) for a sum of independent indicators. Pippenger's theorem gives a matching covering all but \(o(q)\) vertices for each fixed \(m,k,r\), since the number of vertices is a fixed positive multiple of \(q\). Because \(r<m\cdot m!\), this conclusion holds uniformly across the finitely many possible values of \(r\). Ordinary vertices can only be covered by real edges, each covering exactly \(m\) of them, so the matching supplies at least \((1-o(1))(m)_kq/m\) real edges. For a real edge represented by several configurations choose any one (if an edge were both real and dummy select the corresponding type; in fact a real edge necessarily has ordinary vertices).

Together with Section 1, the number of full circular permutations is at least
\[
(1-o(1))\frac{(m)_k}{m}\,q^{k-1}.
\]
Since \(q\sim n/m\), this implies
\[
\liminf_{n\to\infty}\frac{f(n,k)}{(n-1)_{k-1}}\ \ge\ \frac{(m)_k}{m^k}
\]
for every fixed \(m>k\). Letting \(m\to\infty\) proves the stated result. For \(k=1\), \(f(n,1)=1\). For \(k=2\), the original thread already identifies the exact decomposition result \(f(n,2)=n-1\) outside \(n=4,6\); the small exceptions are not new here. See [Tillson 1980](https://doi.org/10.1016/0095-8956(80)90044-1) for even orders at least eight; the odd case follows from Walecki by orienting each Hamilton cycle both ways.

## 3. Additional exact cases

**Prime-power projective line.** For every prime power \(Q\ge2\), \(f(Q+1,3)=Q(Q-1)\). The group \(G=\operatorname{PGL}(2,Q)\) acts sharply 3-transitively on \(\mathbb P^1(\mathbb F_Q)\): there is a unique fractional linear map taking a prescribed ordered triple of distinct points to another. View this projective line as the one-dimensional \(\mathbb F_Q\)-subspaces of \(\mathbb F_{Q^2}\). Multiplying by a generator of \(\mathbb F_{Q^2}^\times\) induces one cycle \(h\) of length \(Q+1\), since its quotient by scalar multiplication \(\mathbb F_Q^\times\) acts regularly. Let \(v\) be a consecutive ordered triple in the cycle. Take one image of that circle for each left coset \(g\langle h\rangle\). Its triples are \(g h^i(v)\), and sharp transitivity implies that a shared triple forces equality of cosets. The family attains the source's counting bound. This also handles \(Q=2\), where the block is the entire circle.

**All odd \(n\) for \(k=n-2\).** When \(n\ge5\) is odd, \(f(n,n-2)=(n-1)!/2\). If two distinct circles share such a block, align it in their written forms. The remaining two positions are adjacent in both circles and the two omitted labels have been swapped. Conversely an adjacent swap leaves a common block on the remaining \(n-2\) labels. Rotations are even for odd \(n\), so the parity of a written form is unambiguous, both parities each have \((n-1)!/2\) circles, and each parity is an admissible family. This matches the source bound.

**All even \(n\) for \(k=n-2\): strict nonattainment.** For even \(n\ge4\), anchor a distinguished label first and write the rest as a linear permutation on \(m=n-1\) labels, odd \(m\). Within the same cyclic order of these \(m\) labels, the \(m\) possible positions of the anchor form a cycle of adjacent-swap conflicts (swapping the anchor across either adjacent label is a one-step rotation of this linear word). Thus taking at most \((m-1)/2\) per fiber gives
\[
f(n,n-2)\ \le\ \frac{n-2}{2}(n-2)!\ <\ \frac{(n-1)!}{2}.
\]
This improves the universal counting upper bound on an infinite family, not an exact answer for every even \(n\). For example the original computation for \(n=6,k=4\) is \(44\), while this upper bound is \(48\).

## 4. Independent finite check of the lift and seam bookkeeping

This modular integer replay constructs 2,294 complete circles in 63 configurations, checks all 219,506 labelled windows against the predicted auxiliary vertices (including 21,424 seam windows and 5,982 windows crossing the modular round wrap), and verifies no repeated word in each of four greedily matched subcollections, totaling 1,726 circles. It intentionally tests both prime and composite moduli. This is a check of the construction, not the asymptotic matching claim.

```javascript
function assert(z,msg){if(!z) throw Error(msg);}
const range=n=>Array.from({length:n},(_,i)=>i);
const mod=(x,q)=>(x%q+q)%q;
function inv(x,q){for(let u=1;u<q;u++)if(mod(x*u,q)===1)return u;throw Error("nonunit");}
function lag(S,z,q){
  return S.map(j=>{let a=1;for(const i of S)if(i!==j){a=mod(a*inv(j-i,q),q);if(z!==null)a=mod(a*(z-i),q);}return a;});
}
function color(T,B,z,q){
  const W=lag(T,z,q);return mod(W.reduce((s,w,i)=>s+w*B[i],0),q);
}
const key=(x,p,T,c)=>[x,p,T.join("."),c].join("/");
function expected(C,A,G,k,q){
  const m=C.length, out=new Set();
  for(let i=0;i<m;i++){
    const U=range(k).map(h=>i+h), T=U.map(j=>C[j%m]);
    const B=U.map(j=>A[C[j%m]]+Math.floor(j/m));
    out.add(key(0,0,T,color(T,B,null,q)));
  }
  for(let x=0;x<G.length;x++) for(let p=0;p<k;p++){
    const U=range(k-1).map(j=>G[x]-p+1+j),T=U.map(j=>C[mod(j,m)]);
    const B=U.map(j=>A[C[mod(j,m)]]+Math.floor(j/m));
    out.add(key(x+1,p,T,color(T,B,m+x+1,q)));
  }
  assert(out.size===m+k*G.length,"vertex cardinality");
  return out;
}
function replay(C,A,G,k,q){
  const m=C.length,n=m*q+G.length, out=expected(C,A,G,k,q);
  let circles=0, rejected=0, seamWindows=0, wrapWindows=0;
  const seen=new Set();
  for(let code=0;code<q**(k-2);code++){
    let N=code, K=[];for(let i=0;i<k-2;i++){K.push(N%q);N=Math.floor(N/q);}
    const P=j=>mod(K.reduceRight((v,a)=>mod((v+a)*j,q),0),q);
    const T=G.map((g,x)=>mod(-P(m+x+1),q));
    if(T.some((t,x)=>T.slice(0,x).some(s=>[0,1,q-1].includes(mod(t-s,q))))){rejected++;continue;}
    const W=[];
    for(let t=0;t<q;t++) for(let i=0;i<m;i++){
      const j=C[i];W.push([j,mod(t+A[j]+P(j),q),t]);
      const x=T.findIndex((t2,x)=>t===t2&&i===G[x]);
      if(x>=0)W.push([-x-1,0,t]);
    }
    assert(W.length===n&&new Set(W.map(([j,z])=>[j,z].join("."))).size===n,"not a permutation");
    for(let i=0;i<n;i++){
      const B=range(k).map(h=>W[(i+h)%n]),U=B.filter(([j])=>j>=0),p=B.findIndex(([j])=>j<0);
      assert(U.length>=k-1,"two extra letters");
      const x=p<0?0:-B[p][0],S=U.map(([j])=>j), Z=U.map(([,z])=>z);
      const v=key(x,p<0?0:p,S,color(S,Z,x===0?null:m+x,q));
      assert(out.has(v),"incorrect predicted aux vertex");
      seamWindows+=p>=0;wrapWindows+=B.some(([,,t])=>t===0)&&B.some(([,,t])=>t===q-1);
      const s=B.map(([j,z])=>[j,z].join(".")).join(",");
      assert(!seen.has(s),"a labelled window repeats");
      seen.add(s);
    }
    circles++;
  }
  return {out,seen,circles,rejected,seamWindows,wrapWindows};
}
function run(){
 let state=1946;
 function rand(n){state=(Math.imul(1664525,state)+1013904223)|0;return (state>>>0)%n;}
 const info=[];
 for(const [m,k,q,r] of [[4,3,25,0],[4,3,25,3],[5,4,7,2],[5,4,25,4]]){
   const usedVertices=new Set(),usedWords=new Set();
   let circles=0,nwords=0,rejected=0,seams=0,wraps=0,matchCircles=0,matchSize=0;
   for(let z=0;z<(q===25&&k===4?3:20);z++){
     const C=range(m);for(let i=m-1;i>1;i--){const j=1+rand(i);[C[i],C[j]]=[C[j],C[i]];}
     const A=C.map(()=>rand(q)),G=range(r).map(()=>rand(m));
     const R=replay(C,A,G,k,q);circles+=R.circles;nwords+=R.seen.size;rejected+=R.rejected;
     seams+=R.seamWindows;wraps+=R.wrapWindows;
     if([...R.out].every(v=>!usedVertices.has(v))){
       for(const a of R.out)usedVertices.add(a);
       for(const b of R.seen){assert(!usedWords.has(b),"between configurations repeat");usedWords.add(b);}
       matchCircles+=R.circles;matchSize++;
     }
   }
   info.push({m,k,q,r,circles,nwords,rejected,seams,wraps,matchCircles,matchSize});
 }
 return info;
}
console.log(run());
```

```
[
  {
    "m": 4,
    "k": 3,
    "q": 25,
    "r": 0,
    "circles": 500,
    "nwords": 50000,
    "rejected": 0,
    "seams": 0,
    "wraps": 1000,
    "matchCircles": 400,
    "matchSize": 16
  },
  {
    "m": 4,
    "k": 3,
    "q": 25,
    "r": 3,
    "circles": 400,
    "nwords": 41200,
    "rejected": 100,
    "seams": 3600,
    "wraps": 800,
    "matchCircles": 240,
    "matchSize": 12
  },
  {
    "m": 5,
    "k": 4,
    "q": 7,
    "r": 2,
    "circles": 560,
    "nwords": 20720,
    "rejected": 420,
    "seams": 4480,
    "wraps": 1680,
    "matchCircles": 252,
    "matchSize": 9
  },
  {
    "m": 5,
    "k": 4,
    "q": 25,
    "r": 4,
    "circles": 834,
    "nwords": 107586,
    "rejected": 1041,
    "seams": 13344,
    "wraps": 2502,
    "matchCircles": 834,
    "matchSize": 3
  }
]
```
