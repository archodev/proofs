# Exact global endpoint transition for odd Emmerich configurations

**Primary source:** [Original problem](https://arxiv.org/html/2603.28179v2#A1).

**Verified scope:** Appendix A.1: global, not just crossing two candidate branches; q*=1.396363475…, with tie classification.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

---

# Emmerich Appendix A.1: exact odd global endpoint transition
Primary arXiv:2603.28179 Appendix A.1. Distinct from A.2 even two-interior branch threshold; related kernel inequality proved in emmerich-even-branch-quantitative-root.md.

Set c=e^−1, f_q(d)=exp(−d^q), and q_* solving f_q(1/2)=(1+c)/2. The derivative monotonicity proof in companion A.2 shows K_{q_*}(x)=f_{q_*}(x)+f_{q_*}(1−x)−1−c≥0 for every x∈[0,1], equality exactly x∈{0,1/2,1}; the symmetry x↔1−x extends the proof across full interval. For q>q_* the inequality is strict in x∈(0,1) as both f_q(x), f_q(1−x) grow strictly in q, and hence the inequality holds for all q≥q_* (even q>2 need no derivative analysis).

Every minimum of E_q=Σ_{i<j} f_q(|x_i−x_j|) with k≥2 points in compact [0,1] contains 0 and 1. If the minimum or maximum point is inside, moving that extreme to its boundary strictly increases every distance from it and strictly decreases energy; repeats cause no exception. Remove one 0 and 1. At q≥q_*, restoring this pair adds f_q(1)+Σ_{remaining i}(f_q(x_i)+f_q(1−x_i)) ≥ c+(k−2)(1+c). This is exactly the restoring increment for balanced endpoint-only configurations. Starting from k=0,1, prove inductively that balanced pure endpoints achieve the global minimum for every k≥2 whenever q≥q_*. For q>q_*, strictness excludes any interior point in any minimizer (for k=2 already obvious), and optimal endpoint counts differ by at most one by the explicit pair count. For every odd k=2m+1≥3 and q<q_*, moving the odd excess endpoint point to 1/2 strictly improves energy over the balanced endpoint candidate: Δ=m[2f_q(1/2)−1−c]<0, all unbalanced endpoints are no better. Thus the true global odd threshold is exactly q_*, independent of finite odd k.

At q=q_*, the same induction equality step forces all points in {0,1/2,1}. If their multiplicities are l,w,r, respectively, the energy is given by 2E_q+k=((1+c)/2)k²+((1−c)/2)[(l−r)²+w²]. For even k, only w=0, l=r minimizes. For odd k, minimal [ ]=1, exactly w=0 and |l−r|=1, or w=1 and l=r. Thus at threshold there are no lower-energy competing multi-interior branches, not just a crossing comparison. We do not claim anything about exact odd minimizers below q*. CrabResearch explicitly excludes this global transition from its q≈1 local result.
