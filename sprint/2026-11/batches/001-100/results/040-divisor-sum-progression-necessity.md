# Necessity of the divisor-sum progression conditions

**Primary source:** [original statement](https://arxiv.org/html/2604.25394#S5).

**Scope:** Conj. 8: all-modulus necessity for divisibility by 4 on the stated arithmetic progression; nearby Conjecture 7 is known prior, not claimed here.

**Replay:** [040-proof-block-1.py](../replay/040-proof-block-1.py). Code blocks below are kept with their original proofs; see the proof for dependencies and arguments.

**Result:** Jirattikansakul–Kittipassorn–Kongsiri–Moonwichit–Sriamorn [arXiv:2604.25394, §5, Conjecture 8](https://arxiv.org/html/2604.25394#S5) holds. If A>0 and 0≤B<A satisfy
    T(An+B) ≡ 0 (mod 4) for every integer n≥0,
    T(N) = Σ_{1≤k<√N} τ(N−k²),   τ=σ₀,
then 4|A and B≡2 (mod 4). This proves necessity, not its converse, and makes no separate claim about Conjecture 7. The key new step is a parity refinement of Zagier's windmill involutions using determinants modulo 2 and one ramified odd prime.

## 1. Preliminaries and dyadic recurrences

Choose an odd positive integer M that has at least six distinct odd prime factors to exponent one, including a prime ℓ≡7 (mod 8). Such choices can be made in any odd residue class, in the precise varying-primes form used in §4. Every 2^j M has ℓ-adic valuation one. Since −1 and −2 are quadratic nonresidues modulo ℓ, no 2^j M is of the form x²+y² or x²+2y² with integer x,y: if ℓ divides a represented value it divides both coordinates and its valuation would be at least two. In particular none is a square or twice a square. Also, for X=2^j M, the odd part of any positive X−k² is never square, because that would give one of these two representations. Write σ=σ₁, and at nonsquares define λ(X)=Σ_{d|X,d<√X}d, equivalently half the sum of min(d,X/d) over all divisors. In particular each λ used below is integral.

We use the classical two-square and x²+2y² formulas r₂(w)=4Σ_{d|w}χ₋₄(d) and r_{1,2}(w)=2Σ_{d|w}χ₋₈(d), with signed ordered-coordinate convention appropriate to the indicated form. If w≡1 (mod 4) is nonsquare, paired divisors have equal χ₋₄, so τ(w)≡r₂(w)/4 (mod 4). If w≡3 (mod 8), the same argument for χ₋₈ gives τ(w)≡r_{1,2}(w)/2 (mod 4). In these congruences a pair contributes 2 or −2, equal modulo four.

We also need the classical Hurwitz class numbers H, taking H(0)=−1/12 and H(w)=0 for w<0 or w≡1,2 (mod 4). Congruences in this proof are in Z_(2) for rational expressions with odd denominator after simplification. For w≡3 (mod 4),
    τ(w) ≡ 2H(w) (mod 4).
Indeed write w=d f² with d squarefree. If d has two or more prime factors, both τ(w)/2 and H(w) are even, the latter by genus theory and the order/class-number conductor formula. If d=p is prime, the weighted fundamental class number is odd by genus theory. In the usual conductor formula the local multiplier for a prime q^a||f is σ(q^a)−χ_{−p}(q)σ(q^{a−1}), which is 1 modulo 2 for q≠p, and a+1 for q=p, precisely the parity of τ(w)/2. The exceptional unit weight at p=3 has odd denominator. The same conductor formula at 2 gives H(4w)=4H(w) for w≡3 (mod 8) and H(4w)=2H(w) for w≡7 (mod 8). For any H(4M) or H(8M) below, every constituent fundamental discriminant retains the six odd exponent-one primes, hence its class number is divisible by 2^5 by genus theory, with no exceptional unit weight. Finally, σ(2^j M) is divisible by 2^6, since each of the six prime factors contributes 1+p. Standard class-number formulas can be found in the background of [Williams, arXiv:1711.10519](https://arxiv.org/abs/1711.10519); the exact parity-split trace needed below is [Williams, arXiv:1708.02569, Corollary 3](https://arxiv.org/pdf/1708.02569).

The terms for even k in T(4X) reduce to T(X) modulo four, since
    τ(4u)−τ(u)=2τ(odd part of u)
and the relevant odd parts are nonsquares.

* If X=M is odd, for odd k we have 4M−k²≡3 (mod 8), and the x²+2y² formula above gives twice the number of positive odd pairs x,y with 4M−k²=x²+2y² (no axes). Swap the positive odd coordinates k,x in the resulting triples. The fixed cases would yield k²+y²=2M, impossible. Thus
    T(4M)≡T(M) (mod 4).
* If X=2^j M is even, for odd k the residual is 7 (mod 8), and these terms are congruent to Σ_{r odd in Z} H(4X−r²). Williams' Corollary 3 says this is 4σ(X/2)−2λ(X) at X≡2 (mod 4), and (2/3)σ(X)+2σ(X/2)−(8/3)σ(X/4)+4λ(X/4)−2λ(X) at X≡0 (mod 4). All σ terms vanish modulo four and λ(X/4) when used is integral. Thus
    T(4X)≡T(X)−2λ(X) (mod 4).

The starting value at X=2M is zero modulo four under our chosen hypotheses. For even k, 2M−k²=2w with w odd and nonsquare, so τ(2w)=2τ(w)≡0. For odd k, 2M−k²≡1 (mod 4); its contribution is r₂(2M−k²)/4 modulo four, twice the number of positive mixed-parity coordinate pairs with the odd coordinate first. There are no axes because 2M is not a sum of two squares. Swap the two odd coordinates in the resulting triples 2M=k²+a²+e² with a odd and e even. Fixed points would yield M=k²+2(e/2)², impossible.

## 2. Odd M≡3 (mod 4)

We prove T(M)≡−λ(M) (mod 4) under the prime-factor hypotheses. The odd-k summands vanish, as M−k²=2w with w odd and nonsquare. For even positive k put w=M−k²≡3 (mod 4). The class-number identities above identify the summand with H(4w) plus an extra 2H(w) if w≡3 (mod 8), modulo four.

To sum the H(4w) terms, start from the Kronecker–Hurwitz relation Σ_{r∈Z}H(4M−r²)=2σ(M)−2λ(M) (M nonsquare). Its odd-r portion is (2/3)σ(M) by Williams' Corollary 3. Its r≡2 (mod 4) portion is σ(M)/2: writing r=2k with k odd, Gauss's three-square formula gives H(4(M−k²))=r₃(M−k²)/12; these representations account for precisely 3/4 of r₄(M) because M≡3 (mod 4). Jacobi gives r₄(M)=8σ(M). Subtract additionally the r=0 term H(4M) and divide by two for signs. The required H(4w) portion is therefore (5/12)σ(M)−λ(M)−H(4M)/2, congruent to −λ(M).

For the extra 2H(w) terms, Gauss gives H(w)=r₃(w)/24 at w≡3 (mod 8); all three coordinates are odd with no zeros, so its parity is the parity of the count of ordered positive triples. Swapping two of the odd coordinates leaves only the triples M=e²+a²+2b² with e positive even and a,b positive odd. Their count is K, say. The signed count for x²+y²+2z²=M equals 16K: exactly one of x,y is even and z is odd; zero coordinates would give one of the excluded two binary forms. The bijection (x,y,z)↦(x+y,x−y,2z) gives precisely the representations by three squares of 2M with last coordinate even, so 16K=r₃(2M)/3=4H(8M). Thus the extra terms contribute 2K=H(8M)/2≡0, as required.

## 3. Odd M≡1 (mod 4): a windmill parity formula

Only the single prime ℓ≡7 (mod 8) to exponent one is needed for this section. The even-k part of T(M) vanishes modulo four: by the Gaussian formula it is twice the number of positive triples M=k²+a²+e² with a odd and k,e even; swapping the even coordinates has no fixed points since M is not x²+2y². For odd k, the residual is divisible by 4, and removing a factor 4 preserves τ modulo four because its odd part is nonsquare. Thus
    T(M) ≡ |S| (mod 4),
    S = {(x,y,z)∈Z_{>0}³ : x²+4yz=M}.
All x in S are odd.

Use [Zagier's windmill involution](https://doi.org/10.1080/00029890.1990.11995565) together with g(x,y,z)=(x,z,y). Let f be given by the three branches
    (x+2z, z, y−x−z)          if x<y−z,
    (2y−x, y, x−y+z)          if y−z<x<2y,
    (x−2y, x−y+z, y)          if x>2y.
The boundaries x=y−z and x=2y cannot occur, respectively since M would be a square and since x is odd. Direct substitution shows that each branch has positive entries and preserves x²+4yz; the outer two cases exchange and are inverse, and the middle is self-inverse. A fixed point of f has x=y=d, a positive divisor d<√M with z=(M/d−d)/4; conversely every such d has integer positive z since M≡1 (mod 4), and gives a fixed point. There are no fixed points of g since y=z would give M=x²+(2y)².

Regard S as a finite two-colored multigraph by putting an f-edge for each nonfixed pair under f and a g-edge for each pair under g. Its components are alternating cycles or paths, retaining parallel edges if necessary. Every path has endpoints fixed by f and not by g. A component with 2b vertices contains b g-edges, so |S|/2 modulo two is the sum of the parities of the g-edge counts.

For a vertex v=(x,y,z), put
    Q_v = [[y,x/2],[x/2,−z]],    J=[[0,1],[−1,0]],
    B_v=2JQ_v=[[x,−2z],[−2y,−x]],   A_v=(I+B_v)/2.
Here Q represents the integral-valued binary quadratic form yX²+xXY−zY²; A is an integer matrix since x is odd. On each oriented edge, the corresponding change Q_new=εPᵀQ_old P is given by:
    edge        ε       P
    g           −       [[0,−1],[1,0]]
    f-first     −       [[0,−1],[1,1]]
    f-middle    +       [[1,1],[0,−1]]
    f-third     −       [[1,1],[−1,0]].
These are direct matrix multiplications and work in both orientations, using the branch of the departing vertex. For any P∈GL₂(Z) let d(P) be 1 if det P=−1 and 0 otherwise, and let s(P) be the sign bit of its mod-two permutation of the three nonzero vectors in F₂². Both are additive under multiplication modulo two. The bits s(P)+d(P) equal 1 for a g-edge and 0 for each f-edge (the two outer reductions are 3-cycles; the middle and g reductions are transpositions). Thus the parity of the number of g-edges traversed equals s(P)+d(P) for their total product P. Since JPᵀ=(det P)P⁻¹J, the corresponding change of B is B_new=ε(det P)P⁻¹ B_old P.

For any v, Q_v has rank one modulo ℓ: its determinant is −M/4, and it cannot be zero because then ℓ²|M. Its nonzero values in F_ℓ therefore all have one common quadratic character. Denote its bit by b_ℓ(v), zero for squares and one for nonsquares. A basis change preserves the bit and negation toggles it, since ℓ≡3 (mod 4).

In a cycle with b g-edges and b f-edges, if c of the f-edges are middle branches, the total sign is ε=(−1)^{b+b−c}=(−1)^c=det P. Since the form returns to itself, the rank-one character forces ε=+1, hence det P=+1. The B equation makes P commute with B_v and therefore with A_v. The characteristic polynomial of A_v modulo two is u²−u+(1−M)/4. If M≡1 (mod 8), its two distinct roots give a two-line decomposition, and the centralizer in GL₂(F₂) is trivial. If M≡5 (mod 8), the polynomial is irreducible and the centralizer is the order-three multiplicative group of F₄, consisting entirely of even permutations. In both cases s(P)=0, and the cycle's g-edge count is even.

For a path from fixed divisor d to fixed divisor e, with b g-edges and b−1 f-edges, the sign calculation instead gives ε=−det P. If b_ℓ(d) denotes the endpoint character bit, this implies
    d(P) = 1+b_ℓ(d)+b_ℓ(e) (mod 2).
The B equation gives P⁻¹ A_d P=I−A_e. Write η₄(d)=(d−1)/2 (mod 2). At a fixed endpoint,
    A_d mod 2 = [[(1+d)/2,z],[1,(1−d)/2]] mod 2,
where z=(M/d−d)/4 is even if M≡1 (mod 8) and odd if M≡5 (mod 8). Thus as η₄(d) varies, the two endpoint matrices are complementary. In the split case they have the same two eigenlines with opposite labels; conjugating one to its complement swaps those two lines and has odd sign (conjugating to itself has even sign). In the irreducible case the two matrices are inverse 3-cycles; conjugating one to its inverse is odd and its centralizer is even. Therefore
    s(P)=1+η₄(d)+η₄(e) (mod 2).
Combining the two bits proves that the parity of the path's g-edge count is η₄(d)+b_ℓ(d)+η₄(e)+b_ℓ(e). Summing over paths and using the cycle result gives
    T(M) ≡ 2 Σ_{d|M, d<√M} w_ℓ(d;M) (mod 4),
    w_ℓ(d;M)=η₄(d)+b_ℓ(d) (mod 2).
For evaluating this weight, if ℓ∤d its character sign is (d/ℓ) by the leading coefficient. If ℓ|d the trailing coefficient −(M/d−d)/4 gives character sign −( (M/d)/ℓ ). This prescription defines the weight for either member of any divisor pair, even if it is not the smaller one. The two members have the same residue modulo four, but exactly one is divisible by ℓ and the two character signs are opposite. Thus selecting the other member of a divisor pair toggles the weight. The evaluation also shows that, away from a change of which member is smaller, a weight depends only on the two residues modulo 4ℓ and on which member is divisible by ℓ.

## 4. A prime-ratio threshold gives a witness in every prohibited progression

Suppose not every positive term of the original progression is 2 (mod 4); equivalently, the necessary coefficient condition fails. Choose a positive term N₀=An₀+B not 2 (mod 4), and set j=v₂(N₀)≠1. The subprogression with original indices n₀+2^{j+3}u, u≥0, has odd part M=b+Lu with b=N₀/2^j odd and L=8A. Its fixed valuation is j. We will choose a sufficiently large witness in that odd residue class, so u≥0.

Let d=gcd(b,L). Choose a product C of at least six distinct odd primes prime to L, including ℓ≡7 (mod 8); put M₀=dC. Use odd parts M=M₀pq, where q is any sufficiently large prime 1 (mod Lℓ), and p is a large prime prime to q and to M₀ in a fixed unit class modulo Lℓ. Choose the class of p to solve Cp≡b/d (mod L/d), lift it to a unit class modulo L, and impose p≡1 (mod ℓ) by CRT. A unit lift exists because primes dividing L but not L/d can be avoided freely; primes dividing L/d already see a unit. Then M≡b (mod L), and the required fixed primes have exact exponent one.

For every fixed scale s=2^h used below, divisor pairs of sM are indexed once each by members not divisible by p d′|sM₀q, as {d′,sM₀qp/d′}. Since q∤sM₀, these d′ are of two types e|sM₀ and qe, e|sM₀. For the first type the switch of the smaller member is at p/q=e²/(sM₀q²), which tends to zero. For the second type its switch is at p/q=e²/(sM₀). If the term in the formula is −2λ(sM) with h>0, this switch matters modulo four only if exactly one of e,sM₀/e is odd, since p,q are odd. Such thresholds have rational 2-adic valuation −h or +h. At each fixed scale all e²/(sM₀) are distinct.

If j is odd and j≥3, §1 gives
    T(2^j M) ≡ −2 Σ_{h=1,3,…,j−2} λ(2^h M) (mod 4).
Take the threshold p/q=1/(2M₀), the e=1 pair at h=1. It changes the parity of this λ exactly once, from an odd entry to an even entry or vice versa, and cannot coincide with a parity-changing threshold of any other h.

If j is even, §1 gives
    T(2^j M) ≡ T(M) − 2 Σ_{h=2,4,…,j−2} λ(2^h M) (mod 4)
(the sum is empty for j=0,2). Take the threshold p/q=1/M₀, e=1 at scale one. If M≡3 (mod 4), §2 gives T(M)≡−λ(M); the two odd pair entries have product 3 modulo four, hence opposite residues there, so swapping which is smaller changes T(M) by 2. If M≡1 (mod 4), §3 gives the same change because their endpoint weights differ by one. No higher-even-scale parity-changing threshold can coincide, since 1/M₀ has 2-adic valuation zero. At any coincident threshold from a pair with both entries even, the parity is unchanged.

In either case choose two sufficiently short fixed open intervals of positive p/q, one on each side of the chosen threshold, with no other relevant threshold in or between them. This is possible because the nonzero fixed threshold list is finite; switches of the first type lie near zero for large q. The intervals can also avoid 1 since M₀>1. The prime number theorem in arithmetic progressions supplies one p in the prescribed fixed unit class in each of those two scaled intervals for all sufficiently large q. As p moves between the intervals in that fixed class, all unchanged selected residues modulo 4 (and modulo ℓ when used for w) stay fixed. The analysis above shows that the two resulting T(2^j M) values differ by 2 modulo four. At least one is nonzero. These are actual integers in the original AP, which proves the desired contradiction. Consequently every positive term is 2 modulo four. Taking n=1 and n=2 then gives A≡0 and B≡2 modulo four.

## 5. Checks and attribution

The exact standalone audit below independently checks the windmill equality, endpoint-weight formula and GL₂ matrices at small and moderate inputs. The run through 150,000 passed at 13,706 distinct M, 16,906 (M,ℓ) checks and 33,272 explicit GL₂ edges. A separate independent divisor-byte sieve through 12,000,000 confirmed T(2M)=0 on 363 distinct six-prime squarefree cores containing 7, the odd-3-mod-4 evaluation on 181 of those, and 291 applicable dyadic recurrences. As a concrete illustration, the previously surviving finite candidate (A,B)=(60840,52833) has first nonzero term at n=99: N=6,075,993 and the exact sum is 39,602≡2 (mod 4). The analytic proof is not a finite extrapolation, and the finite check is not required for validity.

The classical involution is due to Don Zagier; the cited Hurwitz and divisor identities are prior ingredients. Focused searches for the exact source/title and conjecture, and the [MathDB problem page](https://mathdb.com/p/374432/the-coefficient-characterization-conjecture-for-divisor-sum) checked by the campaign, did not surface an exact prior settlement. The related windmill, indefinite-form and class-number literature does not imply a novelty guarantee. The distinct Conjecture 7 is not part of this result.

```python
#!/usr/bin/env python3
"""Optional pure-Python exact audit of the odd-part-1-mod-4 lemma."""
from math import isqrt
from sys import argv
N=int(argv[1]) if len(argv)>1 else 100000
ds=[[] for _ in range(N+1)]
for d in range(1,N+1):
 for n in range(d,N+1,d):ds[n].append(d)
tau=list(map(len,ds))
def chi(a,p):
 b=pow(a%p,(p-1)//2,p)
 assert b in (1,p-1)
 return int(b!=1)
def f(x,y,z):
 if x<y-z:return (x+2*z,z,y-x-z),-1,((0,-1),(1,1))
 if x<2*y:return (2*y-x,y,x-y+z),1,((1,1),(0,-1))
 return (x-2*y,x-y+z,y),-1,((1,1),(-1,0))
def g(x,y,z):
 return (x,z,y),-1,((0,-1),(1,0))
def calcQ(v):
 x,y,z=v;return ((2*y,x),(x,-2*z))
def matmul(A,B):
 return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def test_edge(v,t):
 w,eps,P=t(*v)
 C=matmul(matmul(tuple(zip(*P)),calcQ(v)),P)
 assert calcQ(w)==tuple(tuple(eps*x for x in r) for r in C)
 assert t(*w)[0]==v
 return w
nc=nt=ned=0
for n in range(5,N+1,4):
 ls=[d for d in ds[n] if d%8==7 and len(ds[d])==2 and n%(d*d)!=0]
 if not ls:continue
 result=sum(tau[n-x*x] for x in range(1,isqrt(n-1)+1))%4
 size=sum(tau[(n-x*x)//4] for x in range(1,isqrt(n-1)+1,2))
 assert size%4==result
 for p in ls:
  b=sum(((d-1)//2) + (chi(d,p) if d%p else 1+chi(n//d,p))
        for d in ds[n] if d*d<n)%2
  assert (2*b)==result,(n,p,result,b)
  nt+=1
 nc+=1
 if n<2500:
  for x in range(1,isqrt(n-1)+1,2):
   k=(n-x*x)//4
   for y in ds[k]:
    v=(x,y,k//y)
    test_edge(v,f);test_edge(v,g);ned+=2
print('M values:',nc,'(M, ell) checks:',nt,'checked GL2 edges:',ned)

```
