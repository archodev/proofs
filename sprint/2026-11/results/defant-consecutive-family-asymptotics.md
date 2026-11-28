# Full asymptotics for Defant's infinite consecutive-pattern family

**Resolved.** For the class in [Colin Defant, MO440555 (2023)](https://mathoverflow.net/questions/440555/permutations-avoiding-a-family-of-consecutive-patterns), the number a_n of permutations avoiding every consecutive pattern
(p_m=1(m-1)(m-2)\cdots 2m, m\ge4), satisfies
[
 \frac{a_n}{n!}=K\alpha^n+O((10/11)^n),\qquad
 0.9437<\alpha<0.9439.
]
The exact constants are specified below by a convergent signed cluster series; approximately α=0.9438071773 and K=1.2182450051 (these additional digits are illustrative, not the certified enclosure). In particular the question explicitly requests any strict exponential improvement over avoiding only 1324. The same calculation certifies that the singleton-pattern base exceeds 0.95, so the improvement is unconditional and quantitative. There is also a simpler exact finite blocking bound O(0.947^n n!) below.

## Priority

The current canonical question renders no answer. Its comments state the known A113228 single-pattern asymptotic base ≈0.95585, explicitly ask for any improvement, and give Peter Taylor's initial full-family avoidance counts through n=12. The recurrence below independently reproduces, but does not claim priority for, these initial terms. Focused title, expression, author/arXiv, indexed open-problem tracker (LeftToSolve, MathDB, TruReTuring), and exact number searches found no exact full-family asymptotic or improved base. Searches could not identify the in-progress paper mentioned in the question, so no exhaustive claim about all later Defant work is warranted. Bóna's [Layered Patterns discussion, FPSAC 2004 §3](https://igm.univ-mlv.fr/~fpsac/FPSAC04/ARTICLES/Bona.pdf) treats the same shapes as **classical**, not consecutive, avoidance; it is not this result. The signed cluster method is classical; see [Elizalde–Noy, Clusters, generating functions and asymptotics for consecutive patterns in permutations](https://arxiv.org/abs/1108.1569). The family-specific rank recurrence and analytic certificate below give the exact application. The independent operator comparison is also based on the standard [Ehrenborg–Kitaev–Perry framework](https://arxiv.org/abs/1009.2119), not a new general spectral method.

## Exact cluster recurrence

A marked occurrence is a consecutive position interval occupied by a pattern p_m, with weight −1. A cluster consists of a permutation and a nonempty designated set of marked occurrences forming one overlapping chain covering all its positions. Unmarked additional occurrences are allowed. No marked interval can properly contain another: p_m has exactly its first and last adjacent comparisons ascending, and a proper subwindow cannot contain both of them, whereas any p_j needs both. Any proper prefix of length at least three starts with an ascent, while any proper suffix of length at least three starts with a descent, so two successive marked occurrences overlap only in one or two positions. For length two both relative orders are increasing. Marked intervals are consequently strictly ordered by increasing starts and ends.

After each appended occurrence its last entry is the maximum M of the entire cluster: initially clear, and appending with either overlap identifies the former maximum with the new minimum (overlap one) or the new largest interior entry (overlap two), with the new final maximum above it.

Record signed cluster numbers D[n,j], where n is length and j is the rank in the *entire cluster* of its penultimate entry q. A one-occurrence p_m contributes −1 to D[m,2]. Suppose a length-n cluster is extended by p_m:
* Overlap one: all m−1 new positions must lie above the old maximum, and their internal relative order is uniquely specified. The new length is n+m−1, and the new penultimate rank is n+1. Subtract D[n,j] in that entry.
* Overlap two: old penultimate q and maximum M become the new first (minimum) and second (largest interior). The new last entry exceeds M; the remaining h=m−3 new entries form a descending chain strictly between q and M. In a particular old linear ordering there are n−j−1 old entries in this open value interval. If ℓ of them precede the smallest new interior entry, then the new penultimate rank is j+1+ℓ. The other h−1 new entries can interleave with the remaining n−j−1−ℓ old entries in
[
 \binom{n-j-1-\ell+h-1}{h-1}
]
ways. For each 0≤ℓ≤n−j−1 subtract D[n,j] times this binomial into D[n+m−2,j+1+ℓ]. The old cluster order outside the open interval is unchanged, so no other information is required.

Each extension has unique previous marked prefix. Consequently these recurrences count the signed objects exactly. With C(z)=Σ c_n z^n/n! and c_n=Σ_j D[n,j], the avoidance EGF is
[
 P(z)=\sum_{n\ge0}a_n\frac{z^n}{n!}=\frac1{1-z-C(z)}.
]
For self-contained justification, on a fixed permutation sum over all sets of marked occurrences using inclusion-exclusion, yielding one for an avoider and zero otherwise. A marked permutation uniquely decomposes into the sequence of connected overlapping marked components and uncovered singleton positions. The labeled product accounts for choices of which labels go into each part. The EGF for a sequence of singletons and signed clusters is exactly the displayed reciprocal. The same recurrence with every sign positive gives the absolute cluster series \(widehat C(z)\), where \(|c_n|\le\widehat c_n\).

## Analytic control for the full infinite family

Set R₁=6/5. In the continuous independent uniform model, the probability of the marked inequalities for n positional variables is their number of linear extensions divided by n!, so the positive series is a sum of R₁-weighted probabilities of occurrence chains. Given the old values 0≤q<M≤1, the conditional sum of the weights of *all* possible one-occurrence continuations, in both overlap types, is
[
 e^{u}-1-u-u^2/2
 + R_1(1-M)\big(e^{R_1(M-q)}-1\big),\qquad u=R_1(1-M).
]
Indeed overlap one adds d=m−1≥3 entries all in (M,1) in one prescribed order; weighted probability u^d/d!. Overlap two adds h≥1 entries in (q,M) in one order and one final variable in (M,1); weighted probability R₁(1−M)(R₁(M−q))^h/h!. These bounds are conditional on any given old cluster realization, so can be iterated to bound the positive total mass.

Using e^(3/5)<11/6 and e^(6/5)<10/3, when M≤1/2 the overlap-one term is less than 31/75, while convexity gives e^(R₁ M)−1≤2M(e^(3/5)−1) and bounds the overlap-two term by 1/2. Their sum is less than 11/12. When M≥1/2 the overlap-one term is less than 4/75, and the chord bound e^(R₁ M)−1≤M(e^(6/5)−1), combined with M(1−M)≤1/4, bounds the second by 7/10. Again the sum is less than 11/12. The cited exponential rational bounds follow, for example, by bounding the tail after degree five at 3/5 by ((3/5)^6/6!)/(1−3/35), which gives e^(3/5)<73/40; its square is less than 10/3.

The total initial mass Σ_{m≥4}(6/5)^m/m! is less than 47/375<1/7 by the same exponential bound. Iterating shows \(widehat C(6/5)<(1/7)/(1-11/12)<2\). In particular the signed C converges absolutely for |z|≤6/5 and is analytic inside. At every |z|≤6/5 its degree>100 tail has absolute value at most
[
 2\left(\frac{5|z|}{6}\right)^{101}.
]
The same bound holds when only some patterns are retained, because the positive cluster series only decreases.

## Isolating the single pole

The exact rational replay verifies that the sum through degree 100 of the positive cluster series at R₀=11/10 is less than 9/100, and 2(11/12)^101<1/100. Thus |C(z)|<1/10 on |z|=11/10, while |1-z|≥1/10 there. Rouché's theorem gives exactly one zero ρ (counting multiplicity) of Ω=1−z−C(z) in that disk. The finite rational replay, including the rigorous tail guarantee, finds Ω(10000/9439)>0 and Ω(10000/9437)<0, so this is the positive real root in that interval. It is simple, and Ω'(ρ)<0 by the crossing. Therefore with
[
 \alpha=\rho^{-1},\qquad K=-1/(\rho\Omega'(\rho)),
]
the difference \(P(z)-K/(1-z/\rho)\) is holomorphic in a neighborhood of |z|≤11/10. Cauchy's coefficient bound gives the claimed remainder of order (10/11)^n in the normalized counts.

For the singleton family p₄ alone, the same Rouché bound applies because its positive cluster series is coefficientwise smaller. The same exact replay checks Ω₄(20/19)<0, while Ω₄(0)=1, so its positive root is less than 20/19 and its exponential base is strictly greater than .95. This proves the advertised strict improvement without relying on rounded published constants.

As an independent simpler certification of an explicit upper base (but not of the full asymptotic), the exact recurrence gives
`a_60=315432202739750252784609198173558556677069599701855716990995759848213179566796089`
and checks \(a_{60}/60!<(947/1000)^{60}\) by integer multiplication. Uniform relative orders in disjoint 60-element blocks of a random permutation are independent (sample independent continuous uniform variables), and a full avoider must avoid inside each block. Hence \(a_n/n!\le(a_{60}/60!)^{\lfloor n/60\rfloor}=O(.947^n)\).

## Parallel strict spectral argument for two forbidden patterns (optional)

Restrict the usual shift transfer on dimension four to the domain A of 1324-avoiding tuples. From x=(x₁,…,x₄) append u and pass to (x₂,x₃,x₄,u), allowed if the new tuple lies in A; T is the transition integrating over u. U additionally forbids pattern 14325 on (x₁,…,x₄,u). Both are positive and bounded on L²(A) (Cauchy–Schwarz and integrating all components), and T⁴,U⁴ are bounded-kernel integral operators on A, hence compact. For arbitrary tuples x,y from A, one can go from x to y in ten appends: three decreasing lows below all coordinates of x,y, then three increasing highs above all coordinates, then all four y entries. Any 1324 window interacting with a low as its end ends too low; the next two windows ending in the first two highs have their first entry not minimum; the window ending in the third high has its middle pair increasing. As y enters, the first three windows still have one high and end too low, and the last is y itself. The allowed insertion choices form a positive-measure product of simplexes. Thus T^10 has strictly positive kernel a.e. on A. On pairs of tuples whose coordinates are away from 0 and 1 this argument gives a uniform positive minorization, which ensures a positive spectral radius.

By the positive power-compact Perron/Jentzsch theorem, T has positive right and left eigenfunctions at r(T) and its normalized avoidance count ⟨1,T^(n−4)1⟩ has exponential base r(T) (equivalently use simple dominant eigenspace for T^10 and project for the ten remainders). Since 0≤U≤T, r(U)≤r(T). If equal, U has a nonnegative nonzero eigenfunction g (its power is compact and its radius is positive). Pairing with a positive left eigenfunction ψ of T gives ⟨ψ,(T−U)g⟩=0, thus (T−U)g=0 and Tg=r(T)g. Positivity of T^10 implies g is positive a.e. But (T−U) removes the positive-measure open order region 14325 with both 4-windows still in A, so its application to g cannot vanish identically. Contradiction. Hence even forbidding just the first two patterns gives a strictly smaller base. The direct full-family cluster proof above is stronger.

## Exact replay (plain JavaScript, no dependencies)

```js
function consecutive(N,maxPattern=N,abs=false){
 const sign=abs?1n:-1n;
 const binom=Array.from({length:2*N+2},()=>Array(2*N+2).fill(0n));
 for(let i=0;i<binom.length;i++){binom[i][0]=binom[i][i]=1n;
   for(let j=1;j<i;j++)binom[i][j]=binom[i-1][j-1]+binom[i-1][j];}
 const D=Array.from({length:N+1},()=>Array(N+1).fill(0n));
 for(let m=4;m<=Math.min(maxPattern,N);m++)D[m][2]=sign;
 for(let n=4;n<=N;n++)for(let j=2;j<n;j++)if(D[n][j]!==0n){
    let w=D[n][j];
    for(let m=4;m<=maxPattern&&n+m-2<=N;m++){
      if(n+m-1<=N)D[n+m-1][n+1]+=sign*w;
      let pair=n-j-1,h=m-3;
      for(let ell=0;ell<=pair;ell++)
         D[n+m-2][j+1+ell]+=sign*w*binom[pair-ell+h-1][h-1];
    }
 }
 const C=D.map(row=>row.reduce((x,y)=>x+y,0n)), A=Array(N+1).fill(0n);A[0]=1n;
 for(let n=1;n<=N;n++) {
   A[n]=BigInt(n)*A[n-1];
   for(let j=4;j<=n;j++)A[n]+=binom[n][j]*C[j]*A[n-j];
 }
 return {A,C};
}
const M=100;
function absBig(x){return x<0n?-x:x}
function sumRat(C,p,q){
 const N=C.length-1,f=[1n],pow1=[1n],pow2=[1n];
 for(let i=1;i<=N;i++){f.push(f[i-1]*BigInt(i));pow1.push(pow1[i-1]*p);pow2.push(pow2[i-1]*q);}
 let U=0n;
 for(let i=0;i<=N;i++)U+=C[i]*pow1[i]*pow2[N-i]*(f[N]/f[i]);
 return [U,pow2[N]*f[N]];
}
function denominatorSign(C,p,q){
 const [U,V]=sumRat(C,p,q),W=(q-p)*(V/q)-U,k=BigInt(C.length);
 // Remaining degree ≥ k, using absolute radius-6/5 mass < 2.
 if(absBig(W)*(6n*q)**k<=2n*V*(5n*p)**k)throw Error("inconclusive sign");
 return W>0n?1:-1;
}
const signed=consecutive(M),absSeries=consecutive(M,M,true),single=consecutive(M,4);
const [U,V]=sumRat(absSeries.C,11n,10n);
if(100n*U>=9n*V)throw Error("absolute sum");
if(200n*11n**101n>=12n**101n)throw Error("tail");
if(denominatorSign(signed.C,10000n,9439n)!==1)throw Error("lower root");
if(denominatorSign(signed.C,10000n,9437n)!==-1)throw Error("upper root");
if(denominatorSign(single.C,20n,19n)!==-1)throw Error("single 1324");
function factorial(n){let f=1n;for(let i=2;i<=n;i++)f*=BigInt(i);return f}
if(signed.A[60]*1000n**60n>=factorial(60)*947n**60n)throw Error("optional block bound");
const initial=[1n,1n,2n,6n,23n,109n,619n,4094n,30920n,262673n,2479256n,25739699n,291520932n];
if(initial.some((v,i)=>v!==signed.A[i]))throw Error("source sequence");

console.log("All exact rational inequalities and the source coefficient check passed.");
```

No publication or external outreach.
