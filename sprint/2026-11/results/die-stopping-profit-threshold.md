# Exact cutoff and terminal-gain law for the die stopping game

## Source and answer, depending on meaning of the expectation

Let101, [MO379086, Random process on a sequence of rolls of an n-sided die](https://mathoverflow.net/questions/379086/random-process-on-a-sequence-of-rolls-of-an-n-sided-die), Dec. 16, 2020. There is a fair n-sided die; initially the counter is 1. A roll x≤k pays +x and lowers the counter by 1; a roll x>k pays −x and raises the counter by x−1. Stop at counter 0. The question asks for the least k with strictly positive expected net gain.

Let T be the stopping time and S_j the cumulative net gain after j rolls. These are the exact answers under the distinct sensible conventions:

- **Ordinary finite expected completed-game gain:** the least cutoff is k=n for every n. It is the only cutoff with finite unconditional expected completed-game gain; the gain there is (n+1)/2.
- **Almost-sure completion, allowing a well-defined extended (+∞ or −∞) expectation of net gain:** the least cutoff is k=n for n=1,2,3, and k=n−1 for n≥4. At the latter cutoff the expectation is +∞. For k≤n−2 the game may never end, and on such paths separately adding all winnings and all losses gives ∞−∞, not a literal total.
- **Extended almost-sure limit of the *net running balance***, allowing ±∞, or **expected net gain after any fixed positive number of rolls if not already stopped:** both give the same least cutoff, for every n,

      floor((sqrt(1+2n(n+1))−1)/2)+1.

  These are different random quantities: e.g. n=3,k=2 gives zero mean for every bounded-time truncation, but the limit is finite almost surely with positive and negative parts both of infinite expectation.
- **Conditional on eventual completion, allowing extended expectations:** the least cutoff is k=1 for n=1 and n≥3, and k=2 for n=2. For this minimum the conditional expectation is always finite.

This note solves the original mathematical question under each named convention and gives all individual signs, not merely the condition from an unjustified optional stopping.

## 1. Closure and extinction-conditioned law

A roll consumes one pending item and creates D(x)=0 pending items if x≤k, or D(x)=x if x>k. Interpret exploration in queue order as a Galton–Watson family tree started at one ancestor. Offspring and reward of a processed individual are determined by its independent die label x. Thus T is total progeny (possibly infinite), with offspring generating function

    f(z) = (k + Σ_(x=k+1)^n z^x)/n.

Extinction probability q is the least fixed point of f on [0,1]: iteration from 0 gives the extinction-by-generation probabilities and then their limit. If k=n there are no offspring and T=1. If k=n−1 and n≥2, f'(1)=1, and strict convexity of f gives f(z)>z on [0,1), so q=1. The expected total progeny is infinite: expected generation sizes are all 1 and add to infinity. If k≤n−2, f'(1)≥(n+n−1)/n>1, strict convexity and f(0)>0 give a unique fixed point q in (0,1), and f'(q)<1 by the secant from (q,q) to (1,1).

For the last case, conditional on T<∞ the process has independent tilted labels until completion, with

    p_q(x) = q^(D(x)−1)/n.

Indeed these probabilities sum to f(q)/q=1; on any finished length-j label sequence the implicit exponent sum is Σ(D(x_i)−1)=−1, so its new probability is q^(−1)n^(−j), equal to its original probability conditional on completion. The new offspring expectation is f'(q)<1; the new E[T] is 1/(1−f'(q)) by summing expected generation sizes. Thus terminal absolute gain is integrable under this conditional law. Writing

    μ_q = [Σ_(x≤k) x − Σ_(x>k) x q^x]/(nq),

the conditional mean terminal gain is μ_q/(1−f'(q)), by summing the expected reward on each still-active step.

In fact μ_q>0 for *every* supercritical pair. For k≥2, Σ_(x>k) xq^x = nq f'(q)<nq. Also Σ_(x>k) q^x < nq/(k+1), so nq=k+Σ_(x>k)q^x < k+nq/(k+1), hence nq<k+1≤k(k+1)/2. For k=1, n≥3. Put u=√2−1. At n=3, 3u=1+u²+u³; increasing n preserves nu≥1+Σ_(x=2)^n u^x because the change on the left is u and that on the right is u^(n+1)<u. The smallest root therefore satisfies q≤u, and

    Σ_(x=2)^n x q^x ≤ Σ_(x≥2) x u^x
                    = u/(1−u)^2−u = (3−√2)/2 < 1.

This proves the stated conditional cutoff once the critical n=2 case is handled below.

## 2. Full critical endpoint k=n−1

Here the only losing label is n. Let L be the number of losing rolls before termination. Counter bookkeeping gives W=1+(n−1)L winning rolls and T=1+nL; in particular E[L]=∞. Conditional on L=ℓ, the W winning labels are iid uniform on {1,...,n−1}: the event specifying L and completion depends only on the win/loss indicators, not on which winning labels occur. Hence the conditional mean net gain is

    n/2 + n(n−3)ℓ/2.

For n=2 the net gain itself is 1−L, so its extended mean is −∞. For n≥4 the conditional mean grows linearly in ℓ. The probability of negative gain given L=ℓ decays exponentially in ℓ, by the bounded-iid Hoeffding bound for the W winning labels (when ℓ=0 there is no negative gain). The negative part of the gain is at most nℓ, so the negative part is integrable. The positive part has infinite mean by the displayed conditional expectation and E[L]=∞, giving extended mean +∞.

The critical n=3 case is different. Given L=ℓ the net gain is 3/2+(1/2)Σ_(i=1)^(2ℓ+1) ε_i for iid symmetric ±1 signs. The exact first-hit law is

    P(L=ℓ) = C(1+nℓ,ℓ) (1/n)^ℓ ((n−1)/n)^(1+(n−1)ℓ)/(1+nℓ).

For clarity, use independent increments D(x_i)−1, with distribution invariant under cyclic rotation. Given their sum −1 at time j, exactly one of the j indexed rotations has all proper prefix sums nonnegative: start just after the first occurrence of the smallest prefix sum (start at index 0 if it occurs first at index j). Later nonwrapped prefixes never go below it; wrapped prefixes use earlier prefix sums, strictly larger by at least 1, and the total increment −1. Conversely, nonnegative proper prefixes force precisely those two conditions, so this start is unique. Dividing the binomial probability of L=ℓ over j=1+nℓ steps by j proves the law. This is the classical Dwass/cycle identity.

Stirling's formula gives P(L=ℓ) asymptotic to a positive constant times ℓ^(−3/2). For a sum U of s≥1 independent symmetric signs, E[U²]=s and E[U⁴]=3s²−2s imply P(U²≥s/2)≥1/12 by the elementary Paley–Zygmund bound, and E|U|≥√(s/2)/12. (The bound follows by Cauchy–Schwarz on U² times the indicator U²≥s/2.) By symmetry each of the positive and negative parts of the critical gain conditional on ℓ has expected value at least a positive constant times √(2ℓ+1) minus 3/2. Summing over ℓ gives *both* means infinite, because Σℓ^(−1) diverges. The unconditional terminal expectation at (n,k)=(3,2) is therefore undefined, not zero.

## 3. Running balance, nontermination, and the exact threshold

The unconditional mean one-roll gain is

    μ = [k(k+1)−n(n+1)/2]/n.

For fixed finite M≥1, E[S_(T∧M)]=μ E[T∧M]: the event the i-th increment is taken is determined by the earlier labels and is independent of that increment. Thus the sign for every finite horizon is the sign of μ.

For k≤n−2, on T=∞ the strong law gives S_j→+∞ when μ>0, and −∞ when μ<0. The absolute gain on T<∞ is integrable by §1, so the expectation of the extended running limit is respectively +∞ or −∞. If μ=0 there is no limit on the nontermination event, which has positive probability. Indeed, for all A,B>0 the centered walk eventually exits [−B,A] almost surely: long runs of the same positive face, which occur almost surely in successive independent blocks, force exit. Optional stopping for the walk stopped at this first exit is legitimate since the stopped values are bounded by A,B plus at most n. Thus the probability of exiting through the lower side is at most (A+n)/(A+n+B) using mean zero and the overshoot bound. Let B→∞ to show the walk hits every positive level almost surely; apply the same argument to the negative walk. The unrestricted sequence therefore oscillates almost surely on T=∞ as well. If one instead subtracts separately summed winnings and losses on this event, both sums are infinite at every supercritical cutoff, by infinitely many occurrences of each type almost surely, independent of the sign of μ.

Combining with the critical and deterministic cases, the extended running-limit expectation is strictly positive exactly when μ>0. The inequality 2k(k+1)>n(n+1) gives the stated strict quadratic cutoff. As an optional exact description of where μ=0, put x=2n+1,y=2k+1, giving x²−2y²=−1. The positive solutions are x+y√2=(1+√2)^(2j+1); n,k>0 start at (3,2), then (20,14), (119,84), etc. This follows by stepping down with multiplication by 3−2√2, which keeps both coefficients positive and decreases y when y≥3 (use 4/3<x/y<√2), until (x,y)=(1,1). Thus the later zero-drift cases really are supercritical and do not define a terminal running balance.

## 4. Exact joint finite-terminal distribution

The same rotation argument gives a coefficient formula for arbitrary n,k and for every finite t≥1, integer g:

    P(T=t, S_T=g)
      = [w^(t−1) u^g] (Σ_(x≤k) u^x + Σ_(x>k) w^x u^(−x))^t /(t n^t).

The coefficient counts equally likely label strings with total offspring t−1 and total reward g. Rotation preserves both quantities, and exactly one indexed rotation gives first hitting time t. No conditioning or integrability is needed for this identity. Equivalently the formal generating function in the length variable z solves
F=(z/n)(Σ_(x≤k) u^x + Σ_(x>k)u^(−x)F^x)
by root-then-subtrees decomposition, though the rotation proof alone is enough.

## Priority and scope

The [canonical question](https://mathoverflow.net/questions/379086/random-process-on-a-sequence-of-rolls-of-an-n-sided-die) had zero answers in the retrieved full ordinary-page snapshot; visible comments notice possible positive counter drift and the lack of hypotheses for Wald, but do not determine the terminal means or cutoffs. The canonical snapshot collapses three comments; attempts to retrieve comment endpoint/API and StackPrinter were unavailable, so credit cannot rule out a hidden remark. Exact-title, author, source-ID, quoted-rule phrase, crosspost and LeftToSolve searches did not show an exact treatment, and private project ID/title searches were empty before writing. This is a bounded prior screen, not a novelty guarantee. Galton–Watson exploration and the first-hit/cycle argument are classical; see [Dwass, 1969, The total progeny in a branching process and a related random walk](https://www.cambridge.org/core/journals/journal-of-applied-probability/article/abs/total-progeny-in-a-branching-process-and-a-related-random-walk/B9505DF87F411C873D3AA511F21EBF8C). The work here is the case-complete application to this posed die game, with exact endpoint integrability and clear stopping-law distinctions.

## Exact replay

The following standard-library Python counts all length-M label words by dynamic programming (including padding), checks the exact critical total-progeny formula independently by counter DP, and checks 100,000 strict quadratic-cutoff inequalities. It does not substitute for the integrability or all-order proofs.

```python
from collections import Counter
from math import comb,isqrt

def replay_finite_horizon(n,k,M):
    # Count all n**M strings, including artificial padding after absorption.
    states={(1,0):1}
    clock_sum=0
    for m in range(M):
        alive=sum(c for (t,s),c in states.items() if t>0)
        clock_sum=clock_sum*n+alive*n  # now uses denominator n**(m+1)
        out=Counter()
        for (t,s),c in states.items():
            if not t:
                out[t,s]+=c*n
                continue
            for x in range(1,n+1):
                if x<=k:
                    out[t-1,s+x]+=c
                else:
                    out[t+x-1,s-x]+=c
        states=out
        assert sum(states.values())==n**(m+1)
    reward_num=sum(s*c for (t,s),c in states.items())
    mu_num=k*(k+1)-n*(n+1)//2
    assert n*reward_num==mu_num*clock_sum

for n in range(1,10):
    for k in range(1,n+1):
        for M in range(1,13):
            replay_finite_horizon(n,k,M)

# Exact critical first-hit masses, via independent counter DP versus cycle lemma.
for n in range(2,9):
    live={1:1}
    for T in range(1,1+6*n+1):
        out=Counter()
        for t,c in live.items():
            out[t-1]+=(n-1)*c
            out[t+n-1]+=c
        hits=out.pop(0,0)
        if (T-1)%n:
            assert hits==0
        else:
            ell=(T-1)//n
            assert T*hits==comb(T,ell)*(n-1)**(T-ell)
        live=out

for n in range(1,100001):
    k=(isqrt(1+2*n*(n+1))-1)//2+1
    assert 2*(k-1)*k<=n*(n+1)<2*k*(k+1)
    assert 1<=k<=n

print("540 finite-horizon profit checks, exact critical masses through 1+6n,")
print("and 100,000 cutoff inequalities verified")
```
