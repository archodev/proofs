# Negative-parameter Hall–Littlewood Schur positivity fails

**Primary source:** [Original problem](https://arxiv.org/html/2610.41155v1#S1.SS3).

**Verified scope:** Stable counterexample and exact finite n=6 gap-two Schur coefficient −1. Do not claim the original narrowly finite monomial version is refuted.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

**Replay and supporting files:**
- [embedded-01.py](../replay/164/embedded-01.py)

---

# Gap-two Hall–Littlewood negative-parameter positivity: explicit counterexamples and exact scope

**Stable Schur and monomial variants: false. Even the original fixed-variable strengthened Schur formulation is false. Original fixed-variable monomial formulation is not resolved below. Count at most one strengthened/quoted stable problem, not two variants of one construction.**

Primary formulations: [Igor Makhlin's 2014 MathOverflow question](https://mathoverflow.net/questions/190646/on-a-positivity-property-of-hall-littlewood-polynomials) stipulates an n-tuple of nonnegative parts with every consecutive gap ≥2 and fixes n variables; this is a potentially true narrower **monomial** conjecture. Stanley's visible comment handles a stronger spacing hypothesis, gap ≥n−1, for Schur coefficients after the negative parameter specialization. [Changing parameters in Hall–Littlewood functions, arXiv:2610.41155v1, §1.3](https://arxiv.org/html/2610.41155v1#S1.SS3) explicitly states the stable version: in P_λ(−t), gap ≥2 for i<ℓ(λ) should give monomial/Schur positivity, without matching number of variables to length. [SymCat's recorded conjecture](https://www.symmetricfunctions.com/hallLittlewood.htm#mathoverflow-conjecture) likewise states the gap restriction only on consecutive parts up to ℓ−1 and claims Schur positivity. The recent paper's separate Conjecture 1.2 about b_{λμ}(t+1,t) is NOT being refuted here. Targeted exact-name, counterexample, example terms, and registry searches found no earlier resolution of these formulations. Generic ordinary P-basis transition matrices contain enough data to yield the size-four counterexample, so no claim is made about the novelty of the numerical coefficients themselves.

## Stable counterexample: λ=(3,1) in four variables

Let δ=(m−1,m−2,...,0), let Alt mean signed alternation over variables, and let a_δ=Alt(x^δ). The Hall–Littlewood symmetrization gives
  P_λ(x;−t) = Alt[x^(λ+δ) Π_{i<j}(1+t x_j/x_i)] / (v_λ(−t) a_δ).
For λ=(3,1,0,0) in four variables, v_λ(−t)=1−t. The edge (3,4) may be removed from the product, cancelling v_λ: the remaining factors are invariant under swapping 3,4, and partial alternation in these two variables multiplies the tail fraction of the numerator by 1−t compared with the expression without (3,4), as (x_3−x_4)+t(x_4−x_3)=(1−t)(x_3−x_4). Thus the five edges to consider are 12,13,14,23,24. For each subset E, start at λ+δ=(6,3,1,0), decrease source and increase target exponents by 1 for each selected edge, and discard exponent repeats. Sort final exponents decreasingly. The sign of this sorting is the term sign, and the sorted exponents minus δ give its Schur index. This is just the bialternant definition of s_μ, and gives an exact certificate with 32 subsets.

For μ=(1,1,1,1), the target decreasing exponent tuple is (4,3,2,1). The only matching subsets are:
* size 2: {13,14}, sign +;
* size 3: {13,14,23} −, {12,14,24} −, {12,14,23} +, {12,13,24} +, {12,13,14} −;
* size 4: {13,14,23,24} +, {12,13,23,24} −.
No other degrees match. Hence [s_(1^4)]P_(3,1)(−t)=t²−t³. The same enumeration gives the full expansion
  s_(3,1) + t s_(2,2) + t s_(2,1,1) + (t²−t³)s_(1^4).
Four variables are sufficient for every size-four Schur index, so these exact coefficients are stable. The squarefree monomial coefficient (equivalently [m_(1^4)]) is 3+5t+t²−t³, since the numbers of standard tableaux in (3,1),(2,2),(2,1,1),(1^4) are 3,2,3,1. Thus coefficientwise monomial positivity fails in the stable interpretation too. This does not contradict the known Schur positivity at t=1, where the negative and positive coefficient of s_(1^4) cancel.

## Fixed variable strengthened Schur counterexample: six variables

Take λ=(11,9,7,5,3,1) and μ=(7,7,7,5,5,5). Here all six parts are positive, consecutive gaps equal 2, and v_λ=1, so no normalization issue or trailing-zero reinterpretation occurs. In the 15-edge root-subset expansion, [t^11 s_μ] equals 26−27=−1. An exact small replay with exponent counts:
```python
from itertools import combinations
n = 6
lam = (11,9,7,5,3,1)
mu = (7,7,7,5,5,5)
delta = tuple(range(n-1,-1,-1))
base = tuple(a+b for a,b in zip(lam,delta))
goal = tuple(a+b for a,b in zip(mu,delta))
roots = list(combinations(range(n),2))
even = odd = 0
for es in combinations(roots,11):
    alpha = list(base)
    for i,j in es:
        alpha[i] -= 1
        alpha[j] += 1
    if tuple(sorted(alpha,reverse=True)) != goal:
        continue
    p = sum(alpha[i] < alpha[j] for i,j in roots) % 2
    even += p == 0
    odd += p == 1
assert (even,odd) == (26,27)
```
This is independently a counterexample to the Schur coefficientwise strengthening even under the original constraints on variables, but a negative Schur coefficient does not imply a negative monomial coefficient. The original finite monomial question needs its own argument.

## Full stable two-row counterexample family

For all integers a>b≥1, the Schur coefficient of the single column is
  [s_(1^(a+b))] P_(a,b)(x;−t) = (−1)^(b−1) t^(a+2b−3) (1−t).
Thus all strict two-row shapes fail stable coefficientwise Schur positivity, including arbitrarily large internal and terminal gaps. This general formula also gives a short certificate for (3,1).

Indeed use the standard Hall–Littlewood raising-operator identity Q_(a,b)(q)=[(1−R)/(1−qR)]q_a(q)q_b(q), R advancing a and decreasing b by 1. Distinct positive parts give Q_(a,b)(−t)=(1+t)^2P_(a,b)(−t). Apply ω and specialize to one variable x. The one-row generating series transforms to (1+xz)/(1−t xz), so ω q_j(−t)=(1+t)t^(j−1)x^j for j≥1 and q_0=1. Only s_(1^(a+b)) survives as x^(a+b). The R^0 term gives t^(a+b−2) after normalization, the terms 1≤j<b subtract (1+t)t^(a+b−2) Σ_{j=1}^{b−1}(−t)^(j−1), leaving (−t)^(b−1)t^(a+b−2). The endpoint j=b subtracts (−t)^(b−1)t^(a+b−1), which proves the formula.

## Additional finite Schur scope

The six-variable witness coefficient has full polynomial t^8+2t^9+3t^10−t^11. Negative witnesses exist in every variable count n≥6 by adjoining singleton parts with arbitrarily large gaps from each other and from the six known parts (and copying those singleton parts into the target μ). Choose all adjoining gaps ≥n, so no perturbed exponent can sort across the block boundaries, since for i<j the largest shift difference is n+j−i−1, less than the unperturbed exponent distance λ_i−λ_j+j−i when λ_i−λ_j≥n. Requiring output prefix sums at each such boundary equal the source prefix forfeits no root subsets except those with a crossing edge; each crossing edge would strictly decrease that prefix. Thus each selected edge lies inside the original block, and the same signed coefficient occurs.

In fact six is the least n admitting an original-scope negative Schur coefficient. Adding the same constant to all λ parts multiplies by (x_1⋯x_n)^constant. Adjacent gaps above n can be capped at n without changing signs: no sorting occurs across such a boundary at either gap, and both exponent vectors and sorted output coordinates just translate by a constant within each intervening block, bijectively preserving aggregation. It suffices to exhaust gap tuples g_i∈{2,…,n}. In n=2,3,4,5 the exact root-subset program checked respectively 1,4,27,256 tuples, all positive. This finite minimality concerns the fixed-variable strengthened Schur problem only; stable four-variable counterexample has shorter partition length.

For the original monomial conjecture, checked every weight for the minimum-gap staircase λ=(2n−1,2n−3,…,1) for n≤7 and found no negative coefficient. An independent Hall–Littlewood branching DP confirmed the balanced-weight polynomial at each n. This is restricted evidence, not a proof or contradiction.
