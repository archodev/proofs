# Sun C4.3 full shifted-minus-one Legendre determinants

**Primary source:** [Original problem](https://arxiv.org/html/2405.03626v8#S4).

**Verified scope:** Both prime residue classes and all four variables in (4.8)–(4.9).

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

---

# Sun's shift-minus-one Legendre determinant: full Conjecture 4.3

The exact target is [Zhi-Wei Sun, arXiv:2405.03626v8, Conjecture 4.3, equations (4.8)–(4.9)](https://arxiv.org/html/2405.03626v8#S4), for each prime p>3 and all x,y,z,w, with indices 0≤j,k≤n=(p−1)/2 and shifted kernel χ(j+k−1). The root found the proof below and the subagent independently audited all signs, nonvanishing, coefficient identifications, and published scope. It establishes both p residue classes and all four parameters.

## Jacobi complementary scalar identity

Write χ for the Legendre symbol (extended by χ(0)=0), ρ=χ(−1)=(-1)^n, J for an all-ones matrix, and S_{ij}=χ(i+j) on the full p indices i,j∈F_p. Then S1=0, tr(S)=0, and S²=pI−J. For i≠j the product sum Σ_k χ(k+i)χ(k+j)=−1 by replacing k≠−j with (k+i)/(k+j), which bijects onto F_p\{1}; the diagonal sum is p−1. On 1-perp the eigenvalues ±sqrt(p) have multiplicity n each by zero trace. Thus for x≠0
  det(S+xJ)=xp(-p)^n,       (S+xJ)^(-1)=S/p+J/(xp²).
Let I={1,...,n+1} and let L(x)=det((S+xJ)[I,I]). The complementary set {0,n+2,...,2n} negates to {0,...,n−1}. Simultaneous permutation of rows and columns has no sign. If
  H(t)=det[t+χ(i+j)]_{0≤i,j≤n−1},
Jacobi's principal complementary-minor identity gives
  L(x)=xp(-p)^n p^(−n)ρ^n H(ρ/(px))=px H(ρ/(px)),
since n(n+1) is even. The equality extends as polynomials. In particular take H from [Roman Le Lan and Keqin Liu, arXiv:2611.33667v1, exact equation (2.6)](https://arxiv.org/html/2611.33667v1#S2.SS6), November 25, 2026. Its H is exactly the size-n interval 0,...,n−1 defined clearly in §2.2; the earlier malformed upper index in §2.1 is a display typo. The a_p,b_p conventions in its (1.1) match Sun's (1.1).

Reverse the order in both axes of Sun's matrix S0=[χ(j+k−1)]_{0≤j,k≤n} by simultaneously using s=n+1−j,t=n+1−k, which gives character χ(p−s−t)=ρχ(s+t). Since ρ^(n+1)=1, exactly as Sun's Remark 4.3, det(S0+xJ)=L(ρx). From (2.6) this is D+Ex, with
  D=K(pb_p−2a_p), E=Kp(2b_p−a_p), K=χ(2)2^(n−1)       if p≡1 mod 4;
  D=2K, E=pK, K=2^(n−1)                               if p≡3 mod 4.
The first D is nonzero: if pb_p=2a_p and A=2a_p,B=2b_p are integers, then pB=2A, so p divides A, contrary to norm A²−pB²=±4 of the fundamental unit power. The second D is visibly nonzero.

## All four parameters

Let u=(χ(j))_{j=0}^n. Since u=S0 e_1 (the index-1 column), the two-vector Gram matrix for V=[1,u] and S0^(-1) is
  V^T S0^(-1) V = [[a,1],[1,1]],   a=1^T S0^(-1)1=E/D.
The equalities 1^T S0^(-1)u=1, u^T S0^(-1)u=χ(1)=1 are immediate. Use χ(jk)=χ(j)χ(k) and the matrix determinant lemma for perturbation V [[x,z],[y,w]] V^T. The complete determinant is
  D(1+y+z+w)+Ex+(E−D)(xw−yz).
For p≡1, E−D=K[p b_p−(p−2)a_p], so this is exactly (4.8). For p≡3 it equals K[2(w+y+z+1)+p x+(p−2)(xw−yz)], the expansion of (4.9).

## Priority

Sun v8 still labels the entire four-parameter determinant Conjecture 4.3. Le Lan–Liu prove a distinct **unshifted** result for the smaller interval 0,...,n−1 (their stated main theorem is Sun Conjecture 3.2(i)); their equation (2.6) is the essential published input. Their paper does not state or claim the shifted larger matrix identity (4.8)–(4.9). [arXiv:2605.19517](https://arxiv.org/abs/2605.19517) handles a different j−k+1 kernel in Conjecture 4.8 (some source versions number statements differently) and a different simultaneous sum/difference family; it does not prove this target. Public searches for the exact arXiv number, conjecture number, two coefficient expressions, matrix shift, and Halmos/MathDB/TruReTuring found no prior for the full exact result. The contribution is a short complementary-minor corollary of Le Lan–Liu plus the exact 2×2 determinant reduction, not an independent evaluation of their H.
