# Even two-interior-branch threshold and finite-size asymptotic

**Primary source:** [Original problem](https://arxiv.org/html/2603.28179v2#A2).

**Verified scope:** Appendix A.2: specific branch crossing thresholds strictly increase to q*, with gap C/m; not a proof of the global even configuration threshold.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

**Replay and supporting files:**
- [emmerich-odd-global-transition.md](../replay/122/emmerich-odd-global-transition.md)

---

# Emmerich Appendix A.2: strict even-branch monotonicity and limit

Primary source Michael T. M. Emmerich arXiv:2603.28179 Appendix A.2, https://arxiv.org/html/2603.28179#A2. This is the exact branch question, not the full even global transition or odd A.1. CrabResearch's exact q=1 and local-perturbation results explicitly do not answer A.1/A.2 (https://crabresearch.com/research/exponential-energy-clusters?lang=en&returnTo=%2Fresearch%2Fmathematics%3Fview%3Dall%26lang%3Den%23exponential-energy-clusters).

Let f_q(d)=exp(−d^q), m≥2. The energy difference for two symmetric inner points a,1−a, a∈[0,1/2], against the m,m endpoints is Δ_m(a,q)=2(m−1)K_q(a)+C_q(a), where K_q(a)=f_q(a)+f_q(1−a)−1−e^(−1), and C_q(a)=f_q(1−2a)−e^(−1). This follows by counting the endpoint within-cluster pairs (−2(m−1)), between endpoints (−(2m−1)e^(−1)), inner-to-endpoint interaction 2(m−1)(f_q(a)+f_q(1−a)), and inner pair f_q(1−2a). At a=0 difference is identically zero, so the threshold is the supremum of q with some negative competitor (do not claim min Δ becomes positive). For fixed a>0 this Δ is continuous and strictly increasing in q (d↦ sign of −d^q log d≥0, strict in 0<d<1; the two K terms are strict), with C>0. At q=1, Δ derivative in a at 0 is −2(m−1)+2m/e<0 for m≥2. By continuity some q>1 also has a negative competitor. For q>1 the near-zero expansion K_q(a)=(q/e)a+o(a), C_q(a)=2(q/e)a+o(a) is uniform in q on compact intervals bounded away from 1, so Δ>0 for all sufficiently small a>0 uniformly in a neighborhood of any such q.

Let q_* be the unique number with 2 f_q(1/2)=1+e^(−1), in (1,2). At q=1 strict midpoint convexity of f_1 gives left < right; at q=2 the following derivative criterion makes K_2 strictly increasing, hence midpoint K_2>0. For a∈(0,1/2), t=(1−a)/a>1, the sign of K_q'(a) is that of q−1−φ_q(t), φ_q(t)=(t^q−1)/((1+t)^q log t). When 1≤q≤2, φ_q strictly decreases in t. Indeed u=log(t)/2, φ is a positive constant times sinh(qu)/(u cosh(u)^q), whose log derivative has the sign of qu(coth(qu)−tanh u)−1. For fixed u, the term before minus 1 is convex in q because x coth x has second derivative 2 csch(x)^2 (x coth x−1)>0 for x>0. At both q=1,2 that term is 2u/sinh(2u)<1, by elementary hyperbolic identities. As a increases, φ strictly increases from 0 toward q 2^(−q). Thus for q∈(1,2] the derivative starts positive and may change sign only once, to negative, making the minima of K occur at endpoints. For q=2, q−1=1>lim φ=1/2, explaining strict increase. At q* both endpoint values are zero and K_{q*}>0 at all interior a∈(0,1/2). Hence Δ_m(a,q*)>0 for every a>0. The uniform local expansion and a compact lower bound away from 0 imply q_m<q_* strictly for every m. For q>q* no negative branch either by monotonicity.

The beating parameter set is an interval below q_m (strictly decreasing q preserves a strict negative comparison), Δ_m(q_m) nonnegative for every a, and by compactness a negative sequence q→q_m yields a nonzero limiting a_m with Δ_m(a_m,q_m)=0, since the small-a uniform bound forbids a_m=0. Then K_{q_m}(a_m)=−C_{q_m}(a_m)/(2(m−1))<0, so Δ_{m+1}(a_m,q_m)=2K_{q_m}(a_m)<0 and remains negative for some q>q_m. Thus q_m is strictly increasing. The midpoint is a negative competitor for all sufficiently large m at any fixed q<q_* since K_q(1/2)<0. Consequently q_m→q_*.

Quantitative leading finite-size correction. All possible chosen a_m→1/2: K_{q_m}(a_m)=−O(1/m), compactness limits are zeros of K_{q_*}, and a_m bounded away from 0 uniformly because the local expansion makes K positive for small a whenever q is near q_*>1. Put D_*=∂_q K_q(1/2)|_{q=q_*}=2 log(2)·2^(−q_*)·exp(−2^(−q_*))>0. By mean value and K_{q_*}(a_m)≥0, the zero at a_m gives 2(m−1)(q_*−q_m)[D_*+o(1)]≥C_{q_m}(a_m)→1−e^(−1). At a=1/2, Δ_m nonnegative at threshold, so the same mean value (K_{q_*}(1/2)=0) gives reverse inequality 2(m−1)(q_*−q_m)[D_*+o(1)]≤1−e^(−1). Thus m(q_*−q_m)→(1−e^(−1))/(2D_*). No actual asymptotic proof for full global even thresholds is implied. Baseline f model unweighted pair sum; double counting constant does not affect roots.
