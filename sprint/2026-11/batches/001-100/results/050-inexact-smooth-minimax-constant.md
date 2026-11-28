# The sharp asymptotic minimax constant for inexactly smooth convex optimization

**Primary source:** [original statement](https://arxiv.org/html/2606.01505v2#S4.SS3).

**Scope:** Conj. 4.4: sharp leading coefficient for the subgradient-span minimax class with L(δ)=κ/δ^q, 0≤q≤1. New interior lower bound matches Theorem 4.3; known endpoints credited.

**Full proof of Zoll–Grimmer Conjecture 4.4.** Source: Aaron Zoll and Benjamin Grimmer, *Inexactly Smooth Performance Estimation and New Optimized Gradient Methods*, [arXiv:2606.01505v2 §4.3](https://arxiv.org/html/2606.01505v2#S4.SS3). Their Theorem 4.3 supplies the matching upper bound. The construction below is a single explicit convex function, depending on N, q, κ, D and x₀ but not on the algorithm, and gives the required lower bound in the exact target class, not a class relaxed by a constant. No numerical optimization or interpolation sufficiency conjecture is used.

## Parameters and function

For 0<q<1, put
    α = 2/(1−q),   p = 1/(α−1) = (1−q)/(1+q),
    B = ((1−q)/q) (q/(2κ))^(1/(1−q)),   C = B 2^(α/2−1).
For q=0, use α=2, p=1, B=C=1/(2κ); this endpoint equivalently assumes κ-Lipschitz gradients. Let m=N+1, c=√m and η=(1+1/c)^(−p−1), and set
    A = [p η D/(2C√m)]^p,
    a_i = A(i+c)^(−p),    H_i = D a_i/√m   for i=0,...,N.
Take N+1 orthonormal coordinate vectors e_0,...,e_N in the prescribed d-dimensional space, possible already for d≥N+1. Put X_i=⟨e_i,x−x₀⟩. For the subprobability simplex T={t≥0 : sum t_i≤1}, define
    f(x)=max_{t in T}{ sum_{i=0}^N t_i(a_i X_i+H_i) − C sum_{i=0}^N a_i^α t_i² }.
This is finite and convex; the maximizing t is unique because the objective is strictly concave in t. The gradient is therefore g(x)=sum_i a_i t_i(x)e_i. For completeness, uniqueness and compactness imply that t(x+h)→t(x) as h→0; comparing the defining objectives at these two maximizers sandwiches the error after subtracting ⟨g(x),h⟩ by o(||h||), proving differentiability. The oracle returns this unique gradient.

The choice t=0 gives f≥0. At
    x⋆=x₀−(D/√m) sum_{i=0}^N e_i
all affine scores a_i X_i+H_i equal zero, so f(x⋆)=0 and ||x₀−x⋆||=D.

## Exact inexact smoothness

For 0<q<1 and r≥0, direct maximization over positive δ gives
    sup_{δ>0} [δ^q r²/(2κ)−δ] = B r^α.
For q=0 the analogous supremum is r²/(2κ).

Identify g_i=a_i t_i in the orthonormal subspace. Define Q(g)=C sum_i a_i^(α−2) g_i² − sum_i H_i g_i/a_i, with domain g_i=a_i t_i, t in T, extending by +∞ outside that simplex. Then f(x)=max_g (⟨x−x₀,g⟩−Q(g)). For any t,s in T, write d_i=t_i−s_i. The positive and negative parts each have ℓ₁ mass ≤1, so sum d_i²≤2. Jensen's inequality with exponent α/2≥1 and weights d_i²/(sum d_i²) gives
    (sum_i a_i² d_i²)^(α/2) ≤ (sum_i d_i²)^(α/2−1) sum_i a_i^α d_i²
                              ≤ 2^(α/2−1) sum_i a_i^α d_i²,
with the zero difference immediate. Therefore the exact quadratic remainder in Q between any feasible g,h is at least B||h−g||^α. If g wins the maximum at x, first-order optimality along the segment from g to h gives ⟨∇Q(g),h−g⟩≥⟨x−x₀,h−g⟩, where ∇Q means the ordinary polynomial part in the subspace. Thus
    Q(h) ≥ Q(g)+⟨x−x₀,h−g⟩ + ||h−g||²/(2L(δ)) − δ
for every feasible h and δ>0. Using this in the supremum defining f(y) and then extending the supremum over h−g to the whole space gives
    f(y) ≤ f(x)+⟨g,y−x⟩ +(L(δ)/2)||y−x||²+δ.
This is the exact definition of L(δ)=κ/δ^q inexact smoothness; at q=0 pass to δ=0, and at q>0 the convention L(0)=∞ adds no nontrivial restriction.

## One revealed coordinate per span step

For i<N, since pα=p+1 and because (i+c+1)/(i+c)≤1+1/c,
    a_i−a_{i+1} ≥ A p(i+c+1)^(−p−1)
                 ≥ Apη(i+c)^(−p−1).
Multiplying by D/√m and using A^(α−1)=pηD/(2C√m) yields
    H_i−H_{i+1} ≥ 2C a_i^α.                 (1)

If x−x₀ is supported on indices 0,...,i−1, its unknown coordinates j≥i have affine scores H_j. If an optimizer t gave positive mass t_j>0 to j>i, move a small amount of that mass to i while keeping total mass fixed. The derivative of the objective along this move is
    H_i−H_j−2C a_i^α t_i+2C a_j^α t_j
    ≥ 2C a_i^α(1−t_i)+2C a_j^α t_j > 0,
by (1), a contradiction. Thus the gradient is supported on indices 0,...,i. Induction from the given start now forces x_n−x₀ to lie in the first n coordinates for every method that keeps x_n in x₀+span{g(x₀),...,g(x_{n−1})}. The argument holds for any adaptive choices or observed function values, and pathwise for any random choices that respect the span condition. In particular coordinate N is still zero at x_N. Evaluating the max at the Nth simplex vertex t=e_N yields
    f(x_N)−f(x⋆) ≥ H_N−C a_N^α.

## Exact leading constant

Direct substitution gives
    H_N−C a_N^α
     = (p/(2C))^p D^(1+p) m^(−(1+p)/2) (N+c)^(−p) η^p
        [1−pη/(2(N+c))].
Here c=o(N) and η→1, and the bracket tends to 1. Relative to (p/(2C))^p D^(1+p) m^(−(1+3p)/2), the factor is explicitly (m/(N+c))^p η^p[1−pη/(2(N+c))]=1−O(m^−1/2), uniformly for 0<p≤1. For 0<q<1 the constant calculation is
    2C = ((1−q)/q)(q/κ)^(1/(1−q)),
    p/(2C) = [q/(1+q)](κ/q)^(1/(1−q)),
    (p/(2C))^p = (q+1)^((q−1)/(q+1)) q^(−q/(q+1)) κ^(1/(q+1)).
Moreover 1+p=2/(q+1), and (1+3p)/2=(2−q)/(q+1). This is precisely Conjecture 4.4. At q=0 the same construction gives (κD²+o(1))/(N+1)^2, the smooth coefficient (the paper notes the already known OGM endpoint).

At q=1 use the source's exact Theorem 4.2 with β=√(2κ), or directly let H=√κ D/√m and f(x)=max{0,max_i(√κ X_i+H)}. Choose the smallest maximizing i when the value is positive and gradient 0 if the value is zero. All subgradients belong to the convex hull of {0,√κ e_0,...,√κ e_N}, of diameter √(2κ). Convexity then bounds the Bregman remainder from any subgradient by √(2κ)||y−x||, which equals the infimum over δ>0 of κ||y−x||²/(2δ)+δ. The same support induction follows from tying all unseen scores and picking the first, and f(x_N)≥H, exactly the endpoint coefficient. The novelty of this proof is the interior 0<q<1; known endpoints are included for completeness.

## Prior art and scope

The source explicitly labels interior sharpness Conjecture 4.4, proves only an approximate interpolation theorem in Section 3, and gives the exact upper bound in Theorem 4.3. Exact source-title, arXiv identifier, theorem identifier, authors-plus-coefficient, and description-of-construction web searches found the preprint and reproductions, not a prior exact interior lower bound. Existing zero-chain and smoothed-maximum machinery explains the exponent; the sharp step here is the amplitude-dependent diagonal dual penalty with the exact weighted Jensen constant and the descending power law for amplitudes. This is a rigorous resolution in the source's **subgradient-span** model and exact **inexact smoothness** class. It does not assert the same leading constant in narrower Hölder-gradient classes or unrestricted oracle models.
