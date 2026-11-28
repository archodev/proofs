# Balanced Turán graphs maximize the augmented Sombor index

**Primary source:** [original statement](https://arxiv.org/html/2606.26509#S4).

**Scope:** Intended Conj. 4.1: for k-partite n-vertex graphs with no isolated edge the unique augmented-Sombor maximizer is the balanced complete k-partite graph; corrected printed evaluation.

**Status: full proof of the intended extremal statement, including uniqueness.** Source: [Xu, Das and Bera, arXiv:2606.26509v2, Conjecture 4.1](https://arxiv.org/html/2606.26509#S4). On the source's domain (finite simple graphs of order n≥3 with no isolated edge), for every k≥2 the balanced complete k-partite graph maximizes ASO among k-partite graphs, uniquely up to isomorphism. As usual if k>n and empty parts are permitted this means K_n; k=1 is trivial if the edgeless graph is admitted. This proves the prose claim against the actual value of the Turán graph, not a strict inequality against one printed incorrectly.

## Correct evaluation of the balanced graph

Define h(d,e)=sqrt((d²+e²)/(d+e−2)). Write n=kq+r with 0≤r<k, p=ceil(n/k), d_p=n−p, d_q=n−q. The balanced graph has r large classes of size p and k−r classes of size q. Its ASO is

    r(k−r)pq sqrt((d_p²+d_q²)/(d_p+d_q−2))
       + binom(r,2)p² d_p/sqrt(d_p−1)
       + binom(k−r,2)q² d_q/sqrt(d_q−1),

omitting terms for which there are no edges of that type (before evaluating a denominator). The final printed term is missing the square root; the mixed term also wrongly uses n−2 instead of d_p+d_q−2=2n−p−q−2. These are purely formula corrections. The substantive proof below uses actual ASO throughout.

## Reduction to complete multipartite graphs

[Das–Ali, Theorem 2](https://arxiv.org/html/2512.00618#S3), quoted as source [Lemma 2.4](https://arxiv.org/html/2606.26509#S2), gives strict increase when adding an edge and neither the before nor after graph has an isolated edge. Complete any given partition by adding every missing cross edge. If starting with a nonempty graph, first connect each isolated vertex to an existing nonisolated vertex outside its class (one endpoint of a fixed existing edge is always available); this and all subsequent additions avoid isolated edges. If starting with an edgeless graph, it is directly inferior to any nonempty Turán graph. For 2≤k≤n, a completed graph with fewer than k nonempty parts can be improved by splitting a part of size at least two and adding the new cross edges; once there are two nonempty parts there is never an isolated edge in this process. Thus it suffices to prove balancing for positive integral part sizes. If k≥n, the same argument gives K_n directly.

## Balancing transfer

For complete multipartite parts of sizes x_i, every edge between two different classes of sizes u,v contributes h(n−u,n−v), hence the contribution of this pair of classes is uv·h(n−u,n−v). Let p≥q+2 be two part sizes to be balanced to p−1,q+1, and now write s=p+q, a=s/n, D=2n−s, and Δ=p−q−1>0. All other class sizes are unchanged. We bound the gain of the p,q pair below and the losses against other classes above.

### Gain for the moving pair

Write τ=pq. The p,q pair contribution as a function of τ, at fixed s, is

    F(τ)=τ sqrt((D²/2+s²/2−2τ)/(D−2)).

Balancing increases τ by Δ; all interpolating values have τ≤s²/4. Put w=s²/4−τ≥0. Then

    F′(τ)=(D²/2−s²/4+3w)/(sqrt(D−2) sqrt(D²/2+2w)).

The right side is increasing in w: after multiplication by the positive denominator in its derivative, the sign is that of 3D²/2−(D²/2−s²/4)+3w>0. At w=0 it is sqrt(2)(D/2−s²/(4D))/sqrt(D−2). Since D≥n and D−2<D, this is at least sqrt(2n)·L(a), where

    L(a)=1/2−a²/(4(2−a)²)>0.

Thus the gain in this pair is at least Δ sqrt(2n) L(a). If there is no third nonempty class, this already proves strict transfer.

### Possible loss against other classes

Let c≥1 be a third part size and let y=n−c≥s. Its combined contribution with p,q equals c(g(p)+g(q)), for g(x)=x sqrt(Q(n−x)), where Q(t)=(t²+y²)/(t+y−2). Put K=n+y−2, d=K−x=t+y−2, M=(y−2)²+y². Long division gives Q(t)=t−y+2+M/d, so Q′(t)=1−M/d² and Q″(t)=2M/d³. Differentiation of g, dropping a nonpositive squared term, gives

    g″(x) = [MK/d³−1]/sqrt(Q(t)) − x (Q′(t))²/(4Q(t)^(3/2))
           ≤ [MK/d³−1]/sqrt(Q(t)).

For q≤x≤p, let N=n−1, u=x/N, v=(y−1)/N. Then 0≤u≤v≤1, u≤(s−1)/(n−1)≤a, and t+y≥n, hence sqrt(Q(t))≥sqrt(n/2). Furthermore,

    MK/d³ = 2(v²+N^(−2))(1+v)/(1+v−u)³
          ≤ 2(1+u)/(2−u)² + 4/N²
          ≤ 2(1+a)/(2−a)² + a²/2.

For the first inequality use v/(1+v−u)≤1/(2−u), (1+v)/(1+v−u)≤1+u, and 1+v−u≥1. For the last inequality, u≤a and 4/(n−1)²≤a²/2 because s≥4 and n≥5 when there is a third part. Consequently, letting U(a)=2(1+a)/(2−a)²−1+a²/2, we have throughout [q,p]

    g″(x) ≤ sqrt(2/n)·max(0,U(a)).

If the preceding numerator is negative this follows immediately; otherwise use sqrt(Q(t))≥sqrt(n/2). Integrate derivative differences:

    g(q+1)+g(p−1)−g(q)−g(p)
       = integral_0^1 [g′(q+z)−g′(p−1+z)] dz
       ≥ −Δ sqrt(2/n)·max(0,U(a)).

Sum with coefficients c over all other classes; their sizes sum to n−s. The net gain of the transfer is therefore at least

    Δ sqrt(2n) [L(a)−(1−a) max(0,U(a))].

### Strict positivity

If U(a)≤0 the bracket is positive already. If U(a)>0, put z=1−a∈[0,1]. Exact expansion gives

    4(2−a)² [L(a)−(1−a)U(a)]
       = 17z²−8z+1+8z³−2z⁵
       = 17(z−4/17)²+1/17+2z³(4−z²)>0.

Thus every balancing transfer strictly increases ASO. Iterating terminates because the sum of squares of class sizes strictly decreases. At completion no pair differs by two or more, so the graph is T_n(k); strict ascent and strict edge addition yield the equality characterization.

## Prior screen and reproduction

Exact searches of the title and arXiv identifier with “Conjecture 4.1,” “augmented Sombor,” “Turán,” proof and resolution located the source, indexing records and reviews, but no earlier resolution of this exact ASO multipartite inequality. Das–Ali already supply the needed edge-addition theorem but do not discuss multipartite/Turán extremality; the source itself proves the k=2 case. Ordinary, Euler, elliptic Sombor and augmented Zagreb results are different invariants. This is a bounded priority screen, not an assertion of priority. The balancing proof is fully analytic and reproducible from the displayed inequalities; no numerical case checking is used. No posting or repository changes.

## Optional self-contained edge-addition proof

The cited monotonicity is known; this elementary discrete proof makes the full argument independent of that citation. Let an endpoint have old degree d, and let y be the degree of one of its old neighbors. If d=0 there is no old edge. If d=1, the no-isolated-edge assumption gives y≥2, and

    h(1,y)²−h(2,y)² = 1+2/(y−1)−4/y = 1−2(y−2)/(y(y−1)) ≤ 1.

Since h(2,y)≥2 and h(1,y)>0, a positive loss h(1,y)−h(2,y) is less than 1/2. If d≥2 and y=1, the step d=2 to 3 is equality at sqrt(5), while later steps increase h(d,1), by differentiating d+1+2/(d−1). For y=2, h(d,2)=sqrt(d+4/d) is increasing for d≥2. Finally if d≥2 and y≥3, put b=y−2≥1. For x≥2,

    (x+b)³ − x(x²+y²) = xb(3x+2b−4)+b³−4x > 0,

since b≥1 and 3x+2b−4≥4. Therefore the derivative

    h_x(x,y) = x/[sqrt(x+y−2) sqrt(x²+y²)] − sqrt(x²+y²)/[2(x+y−2)^(3/2)]

is strictly larger than −1/(2sqrt(x)). The one-step loss per old edge is consequently at most 1/(2sqrt(d)) whenever d>0. If the two old endpoint degrees of the new edge are d and e, the total old-edge loss is at most (sqrt(d)+sqrt(e))/2≤sqrt((d+e)/2). No other old edge changes; the edge itself was absent. The new edge has weight h(d+1,e+1)>sqrt((d+e)/2), since d+e>0 by exclusion of an isolated added edge and the sum-of-squares bound gives its weight at least (d+e+2)/sqrt(2(d+e)). This proves strict increase in all needed cases.
