# Au Example IV seven rational Hilbert series

**Primary source:** [Original problem](https://arxiv.org/html/2602.08721v4#S3).

**Verified scope:** Conjecture 3.7: seven exact rational coefficient-sequence series and both denominator forms; no numerical multiple zeta claim.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

**Replay and supporting files:**
- [embedded-01.py](../replay/124/embedded-01.py)

---

# Au Example IV: complete proof of Conjecture 3.7

**Status: affirmative, all seven rationality statements and both displayed exact series.** This is Kam Cheong Au's [arXiv:2602.08721v4, Example IV and Conjecture 3.7](https://arxiv.org/html/2602.08721v4#S3), separate from Example III and distinct from the MZV image dimensions. Use [§2.2](https://arxiv.org/html/2602.08721v4#S2.SS2): V_N is the Q-span of Taylor coefficient **sequences in n**, not of their evaluated sums. S1 and S3 are their displayed left-hand summands, S2 is a times the displayed second left-hand summand. No assumption about numerical MZVs is used. The seven rows are each of the three spaces, their three pair sums, and their triple sum. The exact two series are 1/((1−t)^4(1−t²)) for S1 and 1/((1−t)^3(1−t²)) for S3.

## 1. A finite-module criterion for subset sums

For a finite set of distinct rational colors γ in (0,1], put H_{γ,j}(n)=sum_{k=0}^{n−1}(k+γ)^(−j), j≥1. All these sequences are algebraically independent over Q(n), in the sense that every finite subcollection is independent. Indeed, if a polynomial relation exists, normalize to leading coefficient one and choose one with least leading monomial in graded lexicographic order. Replacing n by n+1 and each harmonic variable by itself plus (n+γ)^(−j) gives another relation with the same leading monomial; their difference vanishes as a polynomial by minimality. Its top-degree homogeneous part has periodic rational coefficients, hence constants. Comparing the next homogeneous part now forces a nonzero constant linear combination of (n+γ)^(−j) to be the difference f(n+1)−f(n) of a rational function (use a nonzero coefficient among the partial derivatives of the top homogeneous part). In each integer-shift orbit of poles and for each Laurent pole order j, sum of principal coefficients of a rational difference is zero. Distinct colors are distinct orbits and pole orders separate j, a contradiction. This works with eventual sequence equalities.

For each summand i, move its bounded number of end factors into a rational prefactor R_i(X_i,n), leaving rising factorials (γ+ℓ(X_i))_{qn}, where ℓ is linear. Split each via (γ+ℓ)_{qn}=q^{qn} product_{h=0}^{q−1}((γ+h)/q+ℓ/q)_n. After removing each factor's value at X_i=0, log expansion shows that the normalized summand is
  R_i(X_i,n) exp( sum_{γ,j≥1} (−1)^(j−1)/j · H_{γ,j}(n) L_{i,γ,j}(X_i) ),
where L is the signed sum of jth powers of the color's linear shifts, positive for numerator and negative for denominator. Any polynomial numerator, or factor a in S2, stays in R_i. The parameter-independent common hypergeometric factor removed from all three is (−1)^(n−1)(1)_n³/(1)_{3n}: for S1 all half-base factors cancel at zero and integer factors of length 2n cancel, for S2 integer length-2n factors cancel and one length-n denominator remains, and for S3 half-base factors cancel, leaving five numerator and two denominator integer length-n factors. This common factor never vanishes and therefore does not affect ranks or dimensions of sums.

For a subset of indices J, write B_i=Q[X_i], with the usual grading, and use the graded ambient ring B=product_{i in J} B_i. For each N, form W_N inside B_N as follows: take the homogeneous degree-N coefficient polynomials in variables X_i of the tuple of normalized summands, now regarding the H as independent formal variables; extract any common harmonic monomial H^m, then apply any Q-linear functional on the remaining Q(n) coefficient, componentwise with the same functional. Span all such vectors. By independence, W_N is the transpose row space of the linear map from the sum of the parameter homogeneous dual spaces to the coefficient sequence space. Its dimension equals dim(sum_{i in J} V_N(S_i)). Finite rank implies this equality by ordinary duality; choose a basis of the finitely many rational-function coefficients for each harmonic monomial. No apparent relations supported at finitely many n are lost: all rational coefficients after Taylor expansion have denominators nonzero for n≥1 (the normalized finite end factors at zero have positive integer or half-integer arguments, and 4n−1 is nonzero). If an eventual vanishing combination is formally zero it thus vanishes at all n≥1.

Set W=⊕ W_N. It is a graded module over the algebra of simultaneous tuples L_{γ,j}=(L_{i,γ,j})_{i in J}, acting by componentwise multiplication. This follows by increasing the harmonic monomial exponent m_(γ,j) by one before applying the same functional, with the common nonzero scalar from the exponential expansion. It holds for arbitrary prefactors.

Use the finitely generated Q-subalgebra A of B generated by all L_{γ,j} with 1≤j≤7. If in every B_i these polynomials vanish simultaneously only at the origin even over C, then B_i is finite as an A-module. Indeed their ideal has quotient finite-dimensional by Nullstellensatz (and scalar descent). Lift a homogeneous basis of that quotient, then induction in degree expresses every element as an A-linear combination of these lifts. Hence B is finite over the Noetherian algebra A and so is its submodule W. Hilbert–Serre proves rationality of the Hilbert series of W. This proves every subset case at once once we verify its three component zero loci.

## 2. Exact signed shifts and zero loci

In each list the positives are separated from the negatives by a vertical bar. Omitted colors have no shifts; color 2/3 repeats 1/3, and color 3/4 repeats 1/4. All signs and scales follow immediately from the displayed Pochhammer factors and the splitting identity.

S1:
* γ=1: −d, (a+e)/2, b+e, a−b−c, (a−b−d)/2 | (a−c+e)/2, (a−b−c−d)/2, (a−d+e)/3.
* γ=1/2: (a+e)/2, (a−b−d)/2, c+e | e, (a−c+e)/2, (a−b−c−d)/2.
* γ=1/3: empty | (a−d+e)/3.
* γ=1/4: (a−c−d)/2 | (a−b+e)/2.

S2:
* γ=1: −d, (a+e)/2, (b+e)/2, (c+e)/2, d+e, a−b−d, a−c−d | e/2, (a−b+e)/2, (a−c+e)/2, (a−d+e)/3, a−b−c−d.
* γ=1/2: (a+e)/2, (b+e)/2, (c+e)/2 | e/2, (a−b+e)/2, (a−c+e)/2.
* γ=1/3: empty | (a−d+e)/3.

S3:
* γ=1: −b, a+d, b+2d, c+d, 2a−b−2c | d, (2a−b+2d)/3, a−c+d.
* γ=1/2: a−b | a−b−c.
* γ=1/3: empty | (2a−b+2d)/3.

Equal signed power sums for j=1,...,7 force equality of each pair of multisets after padding the shorter list with zero, by Newton's identities; no list has size greater than seven. For S1 the linear conditions are precisely a=d−e, b=d+e, c=0. The integer-color shifts then cancel down to −d,d+2e,−2e versus zeros, forcing d=e=0. For S3 the linear conditions are a=b/2−d, c=0, and the integer shifts cancel down to −b,b+2d,−2d versus zeros. Thus b=d=0.

For S2 the linear conditions are a=d−e, b=(d−e)/2−c. The integer color has seven positive shifts and five negative shifts, of which (a−d+e)/3 is now zero. Consequently at least three positive shifts must vanish. Those seven shifts (up to nonzero scalar factors) are d,d, D,D, c+e,c+e, d+e, where D=d+e−2c. Thus two of the four distinct linear forms d,D,c+e,d+e vanish. Any two are independent and their complex common kernel is the complexification of a real line. The integer signed quadratic on the linear slice is Q=2c²−cd+ce+2d²+2de+2e², which is positive definite over R: in v=d+e, w=d−e it equals 2(c−w/4)²+3v²/2+3w²/8. It is therefore nonzero on any nonzero vector on the complexification of a real line. This forces the origin also in S2, finishing all seven rationalities.

## 3. Exact S3 series

Let z=a+d, w=2z−b, v=z+d, u=a−b=w−v, r=d−z+c. The reflection fixes w,v,c and sends r to −r: equivalently it swaps d and z−c, sends z to d+c, and on original variables is (a,b,c,d)→(2c−a,b+2c−2a,c,a+d−c). All signed lists above are individually invariant. Its action swaps the original short integer rising-factorial shifts in pairs, and fixes the short half shift u. More explicitly the rational prefactor is
  R3=P3/[2(n−b)(n+z)(n+c+d)(n+2a−b−2c)(n+u−1/2)].
The printed P3 is invariant by direct substitution (short replay below). Thus W3 is contained in I3=Q[w,c,u,r²], graded with degrees 1,1,1,2.

The linear moments supply w and c. The integer-color quadratic is 2r² plus a polynomial in w,c,u (read off the r-slopes from the list). To adjoin powers of u to W3, observe the rational prefactor has one factor n+u−1/2, while all other denominator factors are regular at n=1/2 at zero parameters. Its residue there at zero parameters is 6, since R3(0,n)=2(7n−2)/(n²(2n−1)). In the homogeneous degree-m part of R3, extracting the coefficient of (n−1/2)^(−m−1) gives 6(−u)^m: lower powers of u can have at most order m. This is an admissible Q-linear rational-coefficient functional for the harmonic monomial 1. Thus W3 contains all u^m, and stability under multiplication by w,c and the integer quadratic yields all of Q[w,c,u,r²]. It follows that its Hilbert series is exactly 1/((1−t)^3(1−t²)).

## 4. Exact S1 series

Set w_0=a−d+e, g=b−c−d−e, and r=d+(g+c+2e)/2. The linear reflection T1=(a−b−d−e,−d−e,c,−b−e,e) fixes w_0,c,g,e and sends r to −r. Every signed list is invariant. The rational prefactor, upon moving end factors, is R1=P1/Q1 where, writing A=(a+e)/2, M=(a−b−d)/2,
  Q1=(2a−2c−2d+4n−1)(n−d)(n+b+e)(n+c+e−1/2)(n+a−b−c)
     ·(2n+2A)(2n+2A−1)(2n+2M)(2n+2M−1).
This denominator is invariant: A,M swap, −d,b+e swap, and the rest are fixed. The reconstruction in §5 proves that P1 is invariant. Hence W1⊂I1=Q[w_0,c,g,e,r²].

Let B0 be the subalgebra generated by w_0,c,g and the integer-color power sums L_2,L_3. These are in the harmonic algebra (linear powers supply w_0,c,g). We have W1 stable under B0. Modulo the first three generators the slice is a=r−2e, b=r, c=0, d=r−e, so L_2=2r²+6e² and L_3=6e(r²−e²). Accordingly
  I1/(w_0,c,g,L_2,L_3)I1 ≅ Q[e]/(e³), with r²=−3e².
The rational coefficient functional n=1 on the harmonic monomial 1 in degrees 0,1,2 gives, on the same slice, the beginnings
  R1=40−29e+(471e²+131r²)/2+O(total degree≥3).
This exact computation is replayed in §6. In the quotient the quadratic is 39e². Thus the images of W1 span the quotient, and ordinary induction in degree, subtracting those representatives and using stability under the positive-degree generators of B0, gives W1=I1. Its promised Hilbert series is 1/((1−t)^4(1−t²)).

## 5. S1 exact source bridge and Gosper polynomial

The seed display in Example IV has an apparent typo in F1's last argument: it says k+d+s+1/2 whereas the immediately subsequent five-variable RHS and Pochhammer LHS use k+e+s+1/2. This is forced even by the k-ratio of the displayed RHS (independent of any normalizing scalar). Use the latter and normalize the seed by a factor independent of s,k so F(0,k) is exactly the displayed RHS summand. No claim that equality of definite sums alone identifies S1.

Let s=n−1 and define h_0=(a+2e+3s+3/2)/2, h=h_0+k. Write (x,y,z,w)=(e+s+3/2,a−b+e+2s+3/2,a−c+e+2s+2,a−d+e+3s+2)−(h_0,h_0,h_0,h_0). In the seed gamma formula F(s,k)=2h K(s,k), each k-dependent denominator gamma has argument h+u with u in (x,y,z,w); its paired numerator gamma has argument h+1−u. In going from s to s+1 the argument increments are (1,2,2,3) in the denominator and (2,1,1,0) in the numerator. Write
  D(h)=product_{i=1}^4 (h+u_i)_{m_i}, m=(1,2,2,3);
  p(h)=product_{i=1}^4 (h+u_i+m_i−1);
  q(h)=product_{i=1}^4 (h+1−u_i);
  N(h)=(h+1−x)_2 (h+1−y)(h+1−z);
  B=(x+y+z+w−3)(x+y+z+w−2);
  C=(1−w−x)(y+z−1)(w+y−1)(w+y)(w+z−1)(w+z).
The k-independent gamma ratio in the s-step is C/B, directly by Γ(v+1)=vΓ(v); for example denominator end factors are (a−b−c−d+2s+1)_2=B, and reciprocal Γ(d−s) contributes d−s−1=1−w−x. Thus K(s+1,k)/K(s,k)=C N(h)/(B D(h)) and K(s,k+1)/K(s,k)=q(h)/product_i(h+u_i).

The polynomial V of degree ≤6 in h is uniquely determined over Q(x,y,z,w) by
  q(h)V(h+1)−p(h)V(h) = 4C(2h+3)N(h)−8BhD(h).       (*)
To compute it, subtract successive terms from degree 9 down through 3 on the right: for a column q(h)(h+1)^j−p(h)h^j its leading degree is j+3, with coefficient j−2(x+y+z+w). All seven divisions give polynomials and the remaining degree ≤2 polynomial is zero, exact replay below. Therefore
  G(s,k)=K(s,k)V(h)/[4B product_i(h+u_i)_{m_i−1}]
satisfies the WZ identity, by the two ratios and (*). Near zero parameters and for fixed s≥0, K=O(k^(4−2Re(x+y+z+w))) by gamma ratios, and x+y+z+w=4+2s+a−b−c−d, while the rational coefficient is O(k²). Thus G→0 as k→∞. The source's mate is chosen with this same vanishing boundary, and two such mates differ by a k-constant, necessarily zero.

For explicit normalization, K(0,0)=2(a−c−d+1/2)/[(e+1/2)(a−b+e+1/2)(a−c+e+1)(a−d+e+1)]. Its translated K(s,0) is
  2(−1)^s (1−d)_s(a+e+1)_{2s}(b+e+1)_s(c+e+1/2)_s(a−b−c+1)_s
     ·(a−b−d+1)_{2s}(a−c−d+1/2)_{2s+1}
  divided by
  (e+1/2)_{s+1}(a−b+e+1/2)_{2s+1}(a−c+e+1)_{2s+1}
     ·(a−d+e+1)_{3s+1}(a−b−c−d+1)_{2s}.
The B and four-product shift these to the exact displayed denominator lengths. The displayed numerator length 2n with the extra factor 2a−2c−2d+4n−1 equals half of its version with length 2n−1. This matches the factor 2/4 in G, proving P1(n)=V(h_0,x,y,z,w) in the displayed normalization. In these coordinates at k=0 the reflection sends
  (h,x,y,z,w) →
  ((h+w+x+y)/2−1,(h−w+x−y)/2+1,(h−w−x+y)/2+1, (−h+w+x+y)/2+z−1,(h+w−x−y)/2+1).
Substitution in V gives V exactly. (The aggregate specialization of the first and third examples is only up to an irrelevant nonzero scalar, consistent with their printed prefactors.)

## 6. Portable exact replay

Run the following Python/SymPy program. The five-variable reflection is a finite polynomial identity over Q, not a numerical symmetry test. The coefficient test is formal algebra to degree 2 at prescribed n=1; it is used with the algebraic induction above, not to extrapolate a series.

```python
import sympy as S
from sympy.polys.rings import ring
from sympy.polys.domains import QQ

base, x, y, z, w = ring("x,y,z,w", QQ)
K = base.to_field()
x, y, z, w = map(K, (x,y,z,w))
R, h = ring("h", K)
U = (x,y,z,w)
m = (1,2,2,3)
D = S.prod(h+u+j for u,mi in zip(U,m) for j in range(mi))
p = S.prod(h+u+mi-1 for u,mi in zip(U,m))
q = S.prod(h+1-u for u in U)
N = (h+1-x)*(h+2-x)*(h+1-y)*(h+1-z)
B = (sum(U)-3)*(sum(U)-2)
C = (1-w-x)*(y+z-1)*(w+y-1)*(w+y)*(w+z-1)*(w+z)
rem = 4*C*(2*h+3)*N-8*B*h*D
V = R.zero
for j in range(6,-1,-1):
    col = q*(h+1)**j - p*h**j
    f = rem[(j+3,)] / col[(j+3,)]
    assert f.denom == base.one
    rem -= col*f
    V += f*h**j
assert not rem

T,h,x,y,z,w = ring("h,x,y,z,w",QQ)
vg = T.from_expr(V.as_expr())
inputs = (h,x,y,z,w)
reflection = ((h+w+x+y)/2-1,(h-w+x-y)/2+1,(h-w-x+y)/2+1,
              (-h+w+x+y)/2+z-1,(h+w-x-y)/2+1)
assert vg.compose(list(zip(inputs,reflection))) == vg

# n=1, s=0, a=r−2E, b=r, c=0, d=r−E, e=E.
r,E = x,y
a,b,c,d,e = r-2*E,r,T.zero,r-E,E
h0 = (a+2*e+S.Rational(3,2))/2
cl = (e+S.Rational(3,2),a-b+e+S.Rational(3,2),a-c+e+2,a-d+e+2)
P = vg.compose(list(zip(inputs,(h0,*(o-h0 for o in cl)))))
den = 4*(1-E/2-S.Rational(1,4))*(1-r+E)*(1+r+E)*(1+E-S.Rational(1,2))*(1-2*E)*(2+r-E)*(1+r-E)*(2-r-E)*(1-r-E)
test = P-den*(40-29*E+(471*E**2+131*r**2)/2)
assert den[(0,0,0,0,0)] != 0
assert all(sum(mon) >= 3 for mon in test)

a,b,c,d,n = S.symbols("a b c d n")
P3 = (4*a**3-2*a**2*(1+3*b+2*c-6*d)
      +2*d*(b+2*b**2+c+3*b*c-d-3*b*d-2*c*d+2*d**2)
      +a*(b+2*b**2+2*c+4*b*c-4*d-14*b*d-8*c*d+12*d**2)
      +(18*a**2-a*(5+18*b+12*c-38*d)
        +2*(b+2*b**2+c+3*b*c-3*d-10*b*d-7*c*d+9*d**2))*n
      +2*(-2+14*a-7*b-5*c+14*d)*n**2+14*n**3)
assert S.expand(P3.subs({a:2*c-a,b:b+2*c-2*a,d:a+d-c},simultaneous=True)-P3)==0
print("exact Gosper recurrence, S1 and S3 reflections, and S1 low-degree certificate passed")
```

## 7. Priority and scope

Latest primary version 4, dated November 9, 2026, explicitly retains Conjecture 3.7. Exact searches for its ID, number, title, Example IV, and priority catalogs found no earlier exact solution. The author-cited [Chu–Zhang 2014](https://doi.org/10.1090/S0025-5718-2013-02701-9) supplies the fast series and unexpanded weight polynomials, not this all-degree coefficient-space theorem. The source-cited [Noam Shalev arXiv:2610.34482](https://arxiv.org/abs/2610.34482) concerns a symmetric extension of Zhao's ζ(5) series in Example X, not Example IV or its seven rows. The accompanying [author Mathematica files](https://sites.google.com/view/kc-au/2602-08721) are calculation material, not a located prior all-degree resolution. This note proves only the seven sequence-rank assertions and the two requested exact forms; it makes no claims about other Examples or the numerical images under infinite summation.

The complete program was extracted verbatim from this note and executed successfully; all its exact assertions passed.
