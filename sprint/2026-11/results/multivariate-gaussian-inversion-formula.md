# Closed inversion formula for three independent Gaussian parameters (MO446914)

**Exact scope resolved:** A nonrecursive closed formula for Alekseyev's fully independent three-weight polynomial, also valid for arbitrarily many letters with independent pair weights. For fixed multiplicities of every letter except the largest, the largest-letter counting OGF has an explicit cofactor numerator and an exact minimal product denominator. Its coefficients are given by a sum with as many terms as there are grid vertices, independent of the largest letter's multiplicity. Corrects one printed specialization. Absolute irreducibility is proved for pairwise coprime positive ternary multiplicities only, not all multiplicities.

## Exact source and conventions

Max Alekseyev, [3D generalization of Gaussian q-binomial coefficient](https://mathoverflow.net/questions/446914/3d-generalization-of-gaussian-q-binomial-coefficient), asks for a closed formula for F_{m,n,k}(x,y,z), the sum over rearrangements of 0^m 1^n 2^k, where a 1 before a 0 contributes x=q₀₁, a 2 before a 0 contributes y=q₀₂, and a 2 before a 1 contributes z=q₁₂. The formula below has no sum over ternary words, no coefficient extraction, and no recursion in k.

## Grid cofactor and closed exponential formula

Use the ordered alphabet 0,…,d, with formal independent weight w_{ij} for an inversion j before i, i<j. Fix multiplicities m=(m₀,…,m_{d−1}) of the first d letters and let k vary for the largest letter d. Form the grid
```
A = {a : 0 ≤ a_i ≤ m_i},    D = |A| = ∏_i (m_i+1).
τ_a = ∏_{i<d} w_{i,d}^{a_i}.
```
Index its vertices lexicographically, with 0 first and m last. Define a D-by-D matrix M(t) by its only nonzero entries:
```
M_{a,a}(t) = 1 − t τ_a;
M_{a,a−e_j}(t) = −∏_{i<j} w_{ij}^{a_i}     when a_j>0.
```
Take P(t)=(-1)^(D+1) times the determinant of M(t) with the first row and last column deleted. For D=1 interpret the empty determinant as 1. Then
```
H_m(t) := Σ_{k≥0} F_{m,k} t^k = P(t) / ∏_{a∈A} (1−t τ_a),
F_{m,k} = Σ_{a∈A} [ P(τ_a^(-1)) / ∏_{b≠a}(1−τ_b/τ_a) ] · τ_a^k .
```
The second formula is an identity in the rational function field of the weights; its value is the polynomial F_{m,k}, so coincident-pole specializations may be taken after clearing denominators or by continuity. For three letters, τ_(i,j)=y^i z^j and D=(m+1)(n+1), with predecessor coefficients 1 and x^i.

**Proof.** Read a word from right to left. The fixed-letter counts already read form a grid vertex a. Prepending a largest letter contributes t τ_a. Prepending a fixed letter j to a suffix with a_i lower letters contributes ∏_{i<j} w_{ij}^{a_i}. Taking the first letter of the resulting word gives M(t)H(t)=e₀, where the vector H lists H_a(t) for targets a∈A. Equivalently, each monotone path from 0 to m represents a fixed-letter skeleton, with the product of its step monomials and factors 1/(1−t τ_a) at every vertex it visits (the latter factors allow arbitrary counts of largest letters in the gaps). Since M is lower triangular, its determinant is ∏(1−t τ_a), and its inverse bottom-left entry is the stated cofactor ratio.

Every path visits exactly L+1 vertices, L=Σ m_i. Combining the path fractions gives a numerator of degree at most D−L−1; it has exactly this degree since at any positive specialization all leading contributions have the same sign (-1)^(D−L−1). The rational function is therefore proper. The τ_a are distinct monomials, and simple-pole partial fractions now give the second formula. Each of its D summands can be evaluated by one explicit determinant of order D−1, no recursion in k, and exponentiation by k.

**No poles cancel.** Specialize the weights w_{i,d} to distinct reciprocals of primes and other weights to positive reals, guaranteeing that the τ_a remain distinct and strictly decrease along a monotone path. At t=1/τ_a, multiply the path sum by 1−t τ_a and let t tend there. Only paths containing a contribute. Their weight is positive, and among the remaining denominator factors exactly those before a are negative, numbering Σ a_i on every such path. At least one path visits a, hence all terms have the same strict sign and the pole persists. Therefore the displayed denominator is reduced over the weight field and the minimal eventual constant-coefficient recurrence in k has order exactly D. This principle persists for arbitrary fixed alphabet size.

## Ternary formula directly in Gaussian binomials

Use the n ones as separators, with m zeros placed in their n+1 gaps in counts α₀,…,αₙ and k twos in counts β₀,…,βₙ. Then
```
F_{m,n,k}(x,y,z) =
  Σ_{Σα=m, Σβ=k}
     x^(Σ_i i α_i) z^(Σ_i (n−i) β_i) y^(Σ_{i<j} β_i α_j)
     · ∏_{i=0}^n GaussianBinomial(α_i+β_i, α_i; y).
```
The powers of x and z are determined by the positions relative to the ones. The y power outside the product counts cross-gap inversions, and each Gaussian factor counts its within-gap permutations. The sum is over integer compositions, not words.

One can remove the β sum by taking the coefficient of t^k in
```
Σ_{Σα=m} x^(Σ_i i α_i)
  ∏_{i=0}^n ∏_{ℓ=0}^{α_i} (1−t z^(n−i) y^(Σ_{j>i} α_j+ℓ))^(-1).
```
For a fixed α_i, the α_i+1 gaps around those zeros give the product of geometric series, and the powers contributed by twos before zeros in later gaps are uniform.

## Correcting a printed specialization

The MO display proposes F_{m,n,k}(q,1,q)=binom(m+k,m) GaussianBinomial(m+n+k,n;q). It fails for m=n=k=1: the six monomials before specialization are 1,x,z,xy,yz,xyz, giving 1+4q+q² rather than 2+2q+2q². More generally the constant term on the left is 1 for positive m,n,k, while the displayed right-hand constant exceeds 1. The exact replacement, by the same gap decomposition, is the bivariate OGF
```
Σ_{m,k≥0} F_{m,n,k}(q,1,q) u^m v^k
    = ∏_{i=0}^n (1−u q^i−v q^(n−i))^(-1).
```
In fact each gap admits arbitrary binary words in 0 and 2, of per-letter weights u q^i and v q^(n−i), respectively.

## Product obstruction by the Newton octahedron

Peter Taylor reports that all 125 cases with 1≤m,n,k≤5 are irreducible; this was a comment, not a formal universal claim. Here is a proof of absolute irreducibility whenever m,n,k are positive and pairwise coprime.

Let a=mn, b=mk, c=nk. The exponent vectors lie in the box [0,a]×[0,b]×[0,c] intersected with
```
0 ≤ X/a − Y/b + Z/c ≤ 1.
```
Indeed for each triple of one letter of each kind the three inversion indicators satisfy 0≤I₀₁−I₀₂+I₁₂≤1; sum over all mnk triples. The intersected region is the box with opposite corners (0,b,0) and (a,0,c) clipped off by planes through their three respective neighbors. Its six vertices are all the possible full-block arrangements (0^m, 1^n, 2^k in all orders). Hence it is the Newton polytope. It is an octahedron with triangular facets and contains coordinate-direction edges of lengths a,b,c.

If a polynomial factors over any field, exponents of nonzero leading face terms multiply and its Newton polytope is the Minkowski sum of those of the factors. A triangular facet has only homothetic triangle or point Minkowski summands: if a summand is two-dimensional, its edge normal directions must be among the three of that triangle and their edge displacements are a common scale multiple by the condition that they sum to zero. A segment summand would force two opposite parallel edge directions, impossible for a triangle. Consequently each facet contributes a scale λ∈[0,1] for the first factor. Adjacent triangular facets give the same λ on their shared edge, since the supporting face of the first summand at a direction exposing that edge is the same exposed edge or point of either facet summand. Connectivity of the facet adjacency graph makes λ global. Therefore λa, λb, and λc must all be integers. When gcd(a,b,c)=1, equivalently when m,n,k are pairwise coprime, this forces λ=0 or 1. The summand with zero scale is a point: for each triangular facet its summand is a point, and all these points coincide by their shared exposed edges; any direction in the normal cone of a polytope vertex then has that same supporting point because it is a nonnegative combination of adjacent facet normals. A point Newton polytope means a monomial factor, and the original constant coefficient is 1, so this factor is a unit. The argument applies over every coefficient field since the six vertex coefficients are 1. No all-multiplicities irreducibility assertion is made.

## Priority and reproducibility

The canonical MO thread has no answer; it discusses classical common-q specializations and possible plethysm. Whole-project private exact ID/title/pair-inversion searches were empty, as were exact topical public searches for this general closed formula including LeftToSolve and MathDB. Paweł Wocjan, [A Factorization Identity for Twisted Multinomial Coefficients](https://arxiv.org/abs/2604.01022), v2 (April 15, 2026), explicitly says the generic pair-weight evaluation has no known closed form, proves a product when weights entering each largest letter coincide, and treats the standard weighted recurrence. That special product is priority, not the independent-weight determinant formula or minimal denominator; similarly Schlosser's elliptic commutation relations use different restricted parameters. No unconditional originality claim and no claim of a general product of ordinary univariate Gaussian factors.

The following prime-field replay compares the cofactor partial-fraction formula against direct multiset permutation enumeration on 145 small ternary and four-letter instances. It is supplementary to the symbolic proof.
```javascript
const p=1000003;
const pow=(a,b)=>{let r=1;while(b){if(b%2)r=r*a%p;a=a*a%p;b=Math.floor(b/2);}return r;};
const inv=a=>{if(!a)throw Error('zero divisor');return pow(a,p-2);};
function det(A) {
 let v=1;
 for(let i=0;i<A.length;i++){
  let j=i;while(j<A.length&&!A[j][i])j++;
  if(j===A.length)return 0;
  if(j!==i){[A[i],A[j]]=[A[j],A[i]];v=(p-v)%p;}
  const x=A[i][i],ix=inv(x);v=v*x%p;
  for(let j=i+1;j<A.length;j++){
   const c=A[j][i]*ix%p;
   for(let k=i;k<A.length;k++)A[j][k]=(A[j][k]-c*A[i][k]%p+p)%p;
  }
 }
 return v;
}
function closed(m,w,K) {
 const d=m.length,R=[];
 function make(prefix){const i=prefix.length;if(i===d)R.push(prefix);else for(let a=0;a<=m[i];a++)make([...prefix,a]);}
 make([]);
 const id=new Map(R.map((a,i)=>[a.join(),i])),D=R.length;
 const q=R.map(a=>a.reduce((u,k,i)=>u*pow(w[i][d],k)%p,1));
 if(new Set(q).size!==q.length)throw Error('colliding eval');
 let result=0;
 for(const Q of q){
   const t=inv(Q), A=Array.from({length:D},()=>Array(D).fill(0));
   for(let i=0;i<D;i++){
    A[i][i]=(1-t*q[i]%p+p)%p;
    for(let j=0;j<d;j++)if(R[i][j]){
      const v=R[i].slice();v[j]--;
      let e=1;for(let h=0;h<j;h++)e=e*pow(w[h][j],R[i][h])%p;
      A[i][id.get(v.join())]=p-e;
    }
   }
   let denom=1;
   for(const T of q)if(T!==Q)denom=denom*(1-T*t%p+p)%p;
   let num=det(A.slice(1).map(row=>row.slice(0,-1)));
   if(D%2===0)num=(p-num)%p;
   result=(result+num*inv(denom)%p*pow(Q,K))%p;
 }
 return result;
}
function direct(m,w) {
 let total=0; const rem=m.slice(),placed=m.map(()=>0);
 function dfs(prod,left){
  if(left===0){total=(total+prod)%p;return;}
  for(let j=0;j<m.length;j++)if(rem[j]){
   let wt=prod;for(let i=j+1;i<m.length;i++)wt=wt*pow(w[j][i],placed[i])%p;
   rem[j]--;placed[j]++;
   dfs(wt,left-1);
   placed[j]--;rem[j]++;
  }
 }
 dfs(1,m.reduce((a,b)=>a+b,0));return total;
}
function replay(){
 let checked=0,w=[[1,13,17,19],[0,1,23,29],[0,0,1,31],[0,0,0,1]];
 for(let m=0;m<=3;m++)for(let n=0;n<=3;n++)for(let k=0;k<=3;k++){
  let r=closed([m,n],w,k),s=direct([m,n,k],w);if(r!==s)throw Error([m,n,k,r,s]);
  checked++;
 }
 for(let a=0;a<=2;a++)for(let b=0;b<=2;b++)for(let c=0;c<=2;c++)for(let k=0;k<=2;k++){
  let r=closed([a,b,c],w,k),s=direct([a,b,c,k],w);if(r!==s)throw Error([a,b,c,k,r,s]);
  checked++;
 }
 return checked;
}
console.log(replay()); // 145
```
