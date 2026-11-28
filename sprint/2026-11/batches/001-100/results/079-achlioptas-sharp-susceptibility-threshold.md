# A multi-edge random graph process with early diverging susceptibility

**Primary source:** [original statement](https://arxiv.org/html/1204.5068).

**Scope:** Conj. 2: one stationary deterministic finite-choice multi-edge component-size rule yields divergent susceptibility by n/20 yet no linear giant at n/10. Does not address conventional exactly-one-edge rules.

**Result.** There is a single deterministic finite-ℓ vertex size rule, independent of time, n, component identities and outside randomness, for which

- S(G_{⌊n/20⌋})→∞ in probability;
- L₁(G_{⌊n/10⌋})=O(n^(10/11)) with high probability.

Thus t_b≤1/20<1/10≤t_c, and the stronger probability statement fails at t=1/10. This is in the exact multi-edge ℓ-vertex size-rule model of [Riordan–Warnke, arXiv:1204.5068, Conj. 2 and §2](https://arxiv.org/html/1204.5068), [published source](https://doi.org/10.1002/rsa.20530), and [Warnke thesis conjecture as transcribed in catalog Q320](https://github.com/10m-u/open-problems-catalog/blob/main/problems/mathematics/combinatorics-graph-theory-part-1.md#q320). §2 explicitly permits selecting a nonempty set of several pairs; the rule below selects one to three. No claim is made here about the stricter exactly-one-edge rule subclass.

## 1. Constants and the fixed deterministic rule

Call the sizes s_j=3^j, j≥1, **active**; a singleton is not active. Fix

`T=1/10,quad t_0=1/100,quad e_0=1/200,quad r=19/80,quad e_j=e_0r^j,quad mu_j=s_j e_{j-1}/40.`

Set J=600, q_j=2^(−j−1) for j=1,…,J, and
`B_j=ceil[(log 100)/((7/10) μ_j^4)]`.
Use the following disjoint blocks of sample positions each round:
1. J+1 selector blocks, each containing 1000 ordered pairs;
2. for each j≤J, B_j ordered five-position transfer blocks dedicated to j;
3. one additional five-position tail block;
4. 20 triples for seeding;
5. R=1000 ordered backup pairs.

Thus the number sampled is the fixed integer `ℓ=2·1000·(J+1)+5Σ_{j=1}^J B_j+5+3·20+2·1000`. Sampling is iid uniform with replacement as in the question. Every decision below uses only the size in each ordered position. Repeated sampled vertices or placements in the same component are not checked by the rule.

In each selector block, find the first pair with exactly one singleton endpoint. If none is found the whole selector fails; otherwise output a bit according to which endpoint is the singleton. If all bits are found, use them as a binary integer in {0,…,2^(J+1)−1}; allocate the first 2^(J−1) outcomes to category 1, the next 2^(J−2) to category 2, and so on, allocating 2^(J−j) outcomes to category j and the remaining outcomes to the tail category. When there are a positive fraction of singletons and nonsingletons, each bit is exactly fair conditional on its success, by exchange symmetry, independently across selector blocks. The probabilities conditional on full selector success are exactly q_j for category j and >1/2 for the tail.

The operation priority is:
- **Transfer.** If the chosen category is j≤J, use the first of its private five-blocks if any whose first four component sizes are all s_j and whose last size is 1. If the category is tail, use its one block only if the first four have a common active size s_j with j>J and the last size is 1. In the chosen block (v₁,v₂,v₃,v₄,v₅), select the three pairs v₁v₂, v₁v₃, v₄v₅. Ordinarily four different size-s_j components are involved: the first three become active size 3s_j, and the fourth becomes inactive size s_j+1. The rule still selects those same index pairs when components or sampled vertices repeat.
- **Seed.** If no transfer is taken, choose the first seeding triple with all singleton sizes, if any. Select the two pairs from its first position to its other positions. Ordinarily this creates one size-3 active component.
- **Backup.** Otherwise choose one of the R backup pairs minimizing the sum of endpoint component sizes, breaking ties by earliest pair.

This always selects at least one index pair, identical endpoints or existing edges having the usual no-effect interpretation for component sizes. In any round the singleton count can decrease by at most three, since a transfer uses just one singleton, a seed at most three, and a backup at most two. Consequently the singleton vertex fraction p₁ is at least 7/10 throughout the first Tn steps, independently of all events.

## 2. Weighted moment bound through T

Let x=1/10, p=1+x=11/10, and define
`w(s)=10s^p` for active s and `w(s)=s^p` otherwise; `W(G)=n^(-1)Σ_C w(|C|)`.
Initially W=1.

Every transfer is nonincreasing for W, even with same-component repetitions. Write s=3^j≥3 and let d∈{1,2,3} be the number of distinct components sampled in the first three positions.

- If the fourth component is different from those d, the two output sizes are ds and s+1. The latter is inactive, and has weight at most (4/3)^p s^p<2s^p. If d=1 the first component stays unchanged, and if d=2 its new size 2s is inactive, with weight below 4s^p; both cases decrease total weight. If d=3 its new weight is 10·3^p s^p, and together with the (s+1)-component has weight below 37s^p<40s^p, since 3^p<3.5. Thus the weight does not increase in any of these cases.
- If the fourth component is one of those d, the connected output has size ds+1, inactive because its size is 1 mod 3. Its weight is at most (d+1/3)^p s^p <10d s^p, again a decrease, independently of which actual sample vertices repeat.

Here the singleton in the last position cannot belong to any active component. Also, every transfer with all four active components distinct decreases the number of active components by 3, and every transfer with any repetition among them does not increase that number. A seed, including repeated vertices, produces at most one active component and increases W by at most 40/n.

Let Z be the minimum of the R backup pair sums, defined from the sampled backup positions even when no backup is used. Conditional on the history these R pair sums are iid. Until the first crossing W>10 and before Tn, for u≥3,
`P(Z≥u | history) ≤ min(q^R,(22u^(−x))^R),  q=51/100.`
Indeed a pair of singleton vertices gives sum 2 with probability at least (7/10)^2. Also the size A of a uniformly sampled vertex's component satisfies E[A^x|history]≤W≤10, and sum of two sizes at least u entails that one is at least u/2, so a pair's probability is at most 2·10·2^x u^(−x)<22u^(−x). These statements concern independent sampled positions, not independent component identities.

For a backup with Z=2 the weight increment is at most (2^p−2)/n<1/n, and for any Z≥3 its increment is at most 10 Z^p/n. For u≥3 the tail above is at most q^(R−30)22^30 u^(−3). Integrating the tail (including the contribution at u=3) gives uniformly
`E[10 Z^p 1{Z≥3}|history] ≤40 q^(R−30)22^30 < 1.`
For example q<3/5, (3/5)^10<10^(−2), and 22^30<10^60, giving ample margin for the last inequality.

To control overshoot, stop counting after the first W>10, but include the step at which it first happens (its pre-state has W≤10). The chance any active counted round has Z>n^(1/4) is at most `Tn·22^R n^(−R/40)=o(1)`. Let F_i be `(10/n)Z_i^p 1{3≤Z_i≤n^(1/4)}` in the counted rounds, and zero otherwise. Each conditional mean is ≤1/n; each increment is bounded by 10 n^(p/4−1). The centered sum through Tn is o(1) in probability by Azuma, since n(10 n^(p/4−1))²=O(n^(p/2−1))→0. Therefore the counted extra backup increments sum to at most T+o(1) whp. On that event and the no-huge-Z event, the entire W up to and including any first crossing is at most `1+40T+T+T+o(1)=5.2+o(1)<10`, contradiction. Thus

`W≤10` throughout the first ⌊Tn⌋ rounds with high probability, and every component size throughout is at most (10n)^(1/p)=O(n^(10/11)).

## 3. Negligible collisions and losses for each fixed level

On histories before that stopping time, two independent sampled vertices are in the same component with probability Σ_C(|C|/n)²≤L₁/n=O(n^(−1/11)). As ℓ is constant, among the first Tn rounds there are o(n) rounds with any repetition of sampled components, with high probability, by a union bound per round followed by expectation and Markov. This uses the stopped histories and the W bound just proved. A **clean** transfer or seed is one whose selected input components are all distinct. All nonclean chosen seed or transfer rounds are among those o(n) rounds. This cleanliness is only for analysis; the rule never tests it.

For each fixed j≥1, backups lose at most `e_{j-1} n/80` components of active size s_j over the first Tn rounds, whp. To prove it, let p_j be the vertex fraction currently in size-s_j components. A backup that consumes one of those components must choose a pair containing size s_j, whose sum is at least s_j+1, so its R−1 other candidate pairs must also have sums at least s_j+1. Union over pair positions and multiply by at most two lost components per step. Conditional expected losses per stopped round are thus bounded by
`4R p_j min(q,22 s_j^(−x))^(R−1) ≤40 R q^(R−31)22^30 s_j^(−31/10)`,
using p_j≤10s_j^(−x) and taking 30 factors of the polynomial bound. The factor is so small that T times this bound is ≤e_{j-1}/200, uniformly over j: e_{j-1}≥(9/200)s_j^(−2) since 19/80>1/9, and 40R q^(R−31)22^30<10^(−120). The centered stopped per-step loss has absolute bound 2, so Azuma for fixed j gives the claimed e_{j-1}n/80 bound. All conclusions of this section hold jointly for any specified finite number of levels, with failure probability o(1). There is no assertion of a simultaneous n-uniform limit over infinitely many levels.

## 4. Seeding and the finite-time transfer cascade

In every round through Tn there is a seed offer with conditional probability at least 1−(1−(7/10)^3)^20>.99. Bounded-difference concentration of the offer indicators gives at least .98t₀n offers by round ⌊t₀n⌋, whp. Each offer is used unless a preferred transfer takes priority. The clean transfers by time m number at most m/4: each decreases the active component count by 3, all nonclean transfers do not increase it, and every other round creates at most one active component. Thus if P is the clean-transfer count, 3P≤m−P. Nonclean transfers and seeds contribute o(n) rounds by §3. Consequently there are at least `(.98−.25)t₀n−o(n)>e₀ n` clean seeds by time t₀, whp. Since these seeds use distinct singletons and singleton count never increases, the nonsingleton fraction is at least 3e₀=.015 henceforth.

For each fixed j, let E_j count clean transfers at level j (size s_j) cumulatively. A clean transfer from level j−1 creates one size-s_j component, while a clean transfer at level j consumes four of them; clean transfers at other levels do not destroy size-s_j components. For j=1 the seed count substitutes for E₀. Other sources can add size-s_j components and need not be counted. A nonclean preferred/seed round can destroy at most four, so its total losses are o(n), and backups lose at most e_{j-1}n/80 on the corresponding good event. Thus if E_{j−1}≥e_{j−1}n but E_j<e_j n, then the count of size-s_j components at that moment is at least
`e_{j-1} n−4e_j n−e_{j-1} n/80−o(n) ≥ (e_{j-1}/40)n`
for large n, since 4e_j/e_{j-1}=.95. The vertex fraction in that size class is therefore at least μ_j.

Once seed completion has happened, throughout the horizon p₁≥.7 and the nonsingleton fraction is ≥.015. An individual pair in a selector block disagrees in singleton status with probability at least .021. Hence the full selector succeeds with conditional probability ≥1−601(1−.021)^1000>.99, and conditional on success chooses the exact q_j and tail probabilities specified earlier. The selector samples are disjoint from all transfer samples. If the active fraction at size s_j is ≥μ_j and j≤J, each candidate block qualifies with probability at least .7μ_j^4 by iid sampling; B_j blocks ensure probability ≥.99 of at least one, so the conditional chance that the rule selects a transfer at level j is ≥.9q_j. If j>J the tail selection has probability >.49, and the one qualifying block probability ≥.7μ_j^4, so the corresponding lower bound is .3μ_j^4. These are selection probabilities prior to demanding clean components; all nonclean selected rounds together are o(n).

Define deterministic phase durations d_j=2e_j/q_j for j≤J, and d_j=10e_j/μ_j^4 for j>J, with times t_j=t₀+Σ_{h≤j} d_h. Their total is less than 1/20. The finite-prefix sum is bounded by `4e₀Σ_{j≥1}(19/40)^j<.019`. For the tail, continuing its formula back to j=1 gives d₁<10^12 and ratio d_{j+1}/d_j=80³/(81·19³)<.93, so the sum after J=600 is <`10^12·.93^600/(1−.93)<.01`. Adding t₀=.01 proves the assertion.

Induct on each fixed level j. The seed argument handles the prerequisite at t₀. Suppose the previous count has reached e_{j−1}n by t_{j−1}. On the high-probability W, seed, collision and backup loss conditions for the first j levels, if E_j never reaches its target during the phase, the lower mass condition p_j≥μ_j holds throughout the phase. Let I_i indicate selection of a level-j transfer on a phase step, before requiring cleanliness. Its conditional expectation is bounded below by the displayed rate on every history meeting the relevant state conditions. The sum of I_i minus the conditional means over the deterministic phase interval is o(n) in probability by Azuma, regardless of whether those state conditions hold. Therefore on hypothetical failure the selected transfers number at least `.9q_j d_j n−o(n)≥1.8e_j n−o(n)` in the prefix, or `.3μ_j^4 d_j n−o(n)≥3e_j n−o(n)` in the tail. Removing all o(n) nonclean rounds still exceeds e_j n, contradiction. Floors in step indices cost at most O(1) per fixed phase. This proves that for every fixed j, E_j≥e_j n by t_j<1/20 with probability approaching one.

## 5. Susceptibility and the claimed strict separation

Each clean level-j transfer creates an (s_j+1)-vertex frozen component. For a fixed j the frozen vertex sets from different level-j transfers are pairwise disjoint: a vertex in an already frozen set always lies thereafter in a component of size ≥s_j+1, while formation of another such set requires it to lie immediately beforehand in a size-s_j component or be a singleton. The outputs need not remain inactive forever. At a later time each frozen set is contained in one current component, and because the sets are disjoint, the sum of current component size squares is at least the sum of their frozen-set size squares. Hence at t=1/20, for each fixed j and with probability tending to one,
`S≥(s_j+1)^2 E_j/n ≥(s_j+1)^2 e_j.`
Since s_j²e_j=e₀(9·19/80)^j→∞, choose a fixed sufficiently large j for any given target susceptibility C. It follows that S(G_{⌊n/20⌋})→∞ in probability. Section 2 gives L₁(G_{⌊n/10⌋})/n→0. Monotonicity of both quantities, or the respective definitions of the two thresholds, gives `t_b≤1/20<1/10≤t_c`. At t=1/10 the conclusion of the conjecture fails for every fixed δ>0, e.g. taking ε=1/2.

## Relation to prior work

Exact-title, original Conjecture 2, “unbounded size rules”, susceptibility/critical-threshold phrases, and targeted Diderot searches have so far found only the original conjecture, bounded and other positive special cases, and the original authors' explicitly time/n/susceptibility-dependent delayed example (§3.2). [Kang–Riordan, arXiv:2605.09466](https://arxiv.org/html/2605.09466) is restricted to bounded-size processes. No exact original-scope prior was found in this focused pass, but this is not a comprehensive novelty assertion.

The [original Warnke Oxford thesis PDF](https://ora.ox.ac.uk/objects/uuid%3A71b48e5f-a192-4684-a864-ea9059a25d74/files/m108d6ed9ccb9ef25fe381ff65be80b29), pp. 71–72, was independently fetched and checked: Conj. 5.1.2 is the exact same stronger statement; immediately afterward the thesis explicitly says that although usually one pair is selected, several are allowed, with iid sampling and deterministic decisions from the ordered size tuple. [MathDB 381129](https://mathdb.com/p/381129/equality-of-susceptibility-and-component-size-thresholds-for) was listed open with zero posted results in the visible [percolation index](https://mathdb.com/database?tag=percolation). Project Diderot domain searches for both author names, Achlioptas, and 1204.5068 produced no relevant indexed report.
