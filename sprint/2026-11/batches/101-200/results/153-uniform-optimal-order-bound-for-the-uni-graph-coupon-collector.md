# Uniform optimal-order bound for the UNI graph coupon collector

**Primary source:** [Original problem](https://arxiv.org/html/2611.11345v1#S5).

**Verified scope:** cc≤2n+2n(log n+1)/d for every regular graph, and cc/n→1 if d≫log n; not the false stronger additive estimate.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

---

# Uniform graph coupon collector: the optimal order for UNI

**Resolved positive.** For every finite simple d-regular n-vertex graph, d≥1, draw a uniformly random vertex each (independent) step and cover one of its as-yet-uncovered neighbors uniformly, if there is one. The sampled vertex need not be uncovered; there is no forced self-cover step. Then
  cc(G) ≤ 2n + 2n(log n+1)/d.
In fact we obtain a parametric tail bound with dense-regime estimate cc(G)≤n+O(n√((log n+1)/d)+n(log n+1)/d), including (1+o(1))n uniformly for d≫log n.

## Exact scope and primary sources

- [Alon, Problems and results in extremal combinatorics II (2008), §6 Remark 3](https://kam.mff.cuni.cz/~matousek/cla/alon-extremalII.pdf) poses the now-refuted exact clique extremizer and mentions it would imply the stronger additive n+O(n log n/d). The present theorem is the weaker uniform order question, not either disproved stronger claim.
- [Deng–Wang, arXiv:2611.11345v1, §5 after Proposition 5.2](https://arxiv.org/html/2611.11345v1#S5) notes the distinction: two disjoint cliques disprove the additive estimate but are consistent with the weak O(n+(n log n)/d) estimate treated here. V1, November 8, is the version identified in bounded priority searches.
- [Adler–Halperin–Karp–Vazirani, STOC 2003, Theorems 4.1–4.2](https://www.ics.uci.edu/~vazirani/peer.pdf) give O(n+n log n log d/d) as an all-graphs bound, plus sharper hypercube/random-graph cases. [Dimitrov–Plaxton, JDA 2013, §§1.1–1.2](https://www.cs.utexas.edu/~plaxton/pubs/2013/jda.pdf) explicitly distinguish UNI (uniform uncovered neighbor) from globally ranked P-RANK/R-RANK and obtain the target order only for those different rank priority algorithms. The 2010 [Cooper et al. paper, §1](https://nms.kcl.ac.uk/colin.cooper/papers/Speedupw.pdf) separately summarizes log d for the uniformly sampled coupon version and no log d for ranked version; its own walk process is different. Exact topic/title and citation searches located no prior full all-regular UNI bound. This is a bounded priority check, not proof of absence.

## Elementary weighted joint-survival proof

Poissonize by giving each vertex an independent unit-rate clock and performing the stated uniform choice whenever it rings. Let U(t) be the uncovered set and T its hitting time of ∅. The sequence of clock labels is iid uniform independent of the superposed Poisson process's Exp(n) waiting times. Thus the discrete-step mean is cc(G)=n E T, by conditioning on its step count; expectations finite already since each nonempty U has a neighbor and the next-cover expected wait is at most n discrete steps.

For every nonempty set S, let p_S(t)=Pr(S⊆U(t)). These functions are differentiable because the process is a finite continuous-time Markov chain. They are positive at finite times (there may have been no rings). Write a_u=|N(u)∩S| and D_u=|N(u)∩U(t)|. While S survives, a ring at u kills the survival event with probability a_u/D_u (zero when a_u=0, for which the denominator need not be defined). The monotone pure-death process cannot enter S survival after leaving. Hence exactly
  −p'_S(t)/p_S(t) = sum_{u:a_u>0} a_u E[1/D_u | S⊆U(t)].
Note sum_u a_u=d|S|. In particular the right side is always at least |S| because D_u≤d.

Set w_k=(k−1)!/d^(k−1) for 1≤k≤d, and
  M(t)=max_{S:1≤|S|≤d} p_S(t)/w_|S|.
Fix a maximizing S, k=|S|. For k<d and any z∉S,
  Pr(z∈U(t) | S⊆U(t)) = p_(S∪{z})(t)/p_S(t) ≤ w_(k+1)/w_k = k/d.
Consequently E[D_u | S⊆U(t)] ≤ a_u+(d−a_u)k/d≤2k. For a_u>0, Jensen gives E[1/D_u | S⊆U(t)]≥1/(2k); back in the exact hazard the sum is at least dk/(2k)=d/2. For k=d use the simpler baseline hazard≥k=d and no extension. Thus at every maximizing S its weighted derivative is at most −(d/2)M(t). Finite maxima of continuously differentiable functions are locally Lipschitz, with almost-everywhere derivative at most the largest derivative of the active functions. Therefore M(t)≤M(0)e^(−dt/2). All p_S(0)=1 and weights decrease, so M(0)=d^(d−1)/(d−1)!≤e^d (sum log(d/j), j=1,…,d−1, bounded by the integral from 0 to d). Union over singleton sets proves
  Pr(T>t)≤min(1, n exp(d−dt/2)).
Integrating this bound, with transition at t=2+2 log(n)/d, gives E T≤2+2(log n+1)/d and the stated theorem.

## Parametric refinement, same theorem bundle

For any real λ∈(0,d), set m=ceil(λ) and cut off the weighted maximum at k≤m. Instead use w_1=1 and
  w_(k+1)/w_k = k(d−λ)/(λ(d−k))  for 1≤k<m.
The ratios are positive and at most one since k<λ. Exactly as above, for an active set k<m each extra target survives conditionally with probability at most this ratio q. Because q≤1 and a_u≤k,
  E[D_u | S⊆U(t)] ≤ a_u+(d−a_u)q ≤ k+(d−k)q = dk/λ.
So the hazard is at least λ. For k=m it is at least m≥λ by the baseline, and M(t)≤M(0)e^(−λt). Weight multiplication gives
  M(0)=1/w_m = binom(d−1,m−1) [λ/(d−λ)]^(m−1).
For s=λ/d, the product of this expression with (1−s)^(d−1) is a single binomial probability mass and hence at most one. Therefore for any 0<s<1,
  Pr(T>t) ≤ min{1, n (1−s)^−(d−1) exp(−s d t)},
  cc(G)/n ≤ [(d−1) log(1/(1−s))+log n+1]/(s d).
Taking s=sqrt((log n+1)/d) when this is at most 1/2, and using −log(1−s)≤s+s², gives cc(G)/n≤1+2sqrt((log n+1)/d). For larger (log n+1)/d, the initial theorem gives the claimed globally uniform n+O(n√((log n+1)/d)+n(log n+1)/d). For d=1 the edge-pair matching law is simply a globally permuted classical coupon collector (and the parametric inequality still holds). The tail also immediately gives a high probability Poissonized completion bound, and Poisson Chernoff transfers big-order high probability to the original discrete step count if desired.

Generalization: in an arbitrary finite simple directed/bipartite agent-target incidence graph, suppose each sampled agent (clock rate one) has at most D outgoing targets, and each target has at least δ≥1 agents that can cover it. The same weights with d replaced by D give conditional expected local counts at most D k/(sD)=k/s; sum a_u≥δk, so exponential decay rate sδ. For n_target targets, ET≤[(D−1)log(1/(1−s))+log n_target+1]/(s δ). Multiplying by the number of sampled agent vertices gives the discrete mean. This delivers the analogous O(n_agent(D+log n_target)/δ) bound for uniform selection, not just a ranked selection rule. This proof uses no symmetry, spectral expansion, transitivity, or connectedness.
