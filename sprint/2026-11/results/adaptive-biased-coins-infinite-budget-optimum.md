# Exact adaptive coin-budget optimum with unlimited flips, plus sharp finite cases

## Primary source and scope

Timothy Chow, [MO107390, Flipping coins on a budget](https://mathoverflow.net/questions/107390/flipping-coins-on-a-budget), September 2012. One must get k heads while adaptively choosing each next head probability p∈[0,1], with the sum of probabilities spent along **every realized history** bounded by initial budget b. For the finite-horizon question a Bellman recursion and individual small cases already appear in the answers. [Sam Hopkins explicitly asks about the unlimited-flip case](https://mathoverflow.net/questions/107390/flipping-coins-on-a-budget/141692), and [Julian Rosen's answer](https://mathoverflow.net/questions/107390/flipping-coins-on-a-budget?noredirect=1) describes, but expressly leaves unproved, the optimality of an infinitesimal-spending strategy; Chow replies that he also lacks proof. Douglas Zare commented that it suffices to check a one-step inequality. This note supplies that all-k inequality, achievable approximation, and nonattainment, not a claim to invent the strategy or the finite recurrence. It also settles explicit named finite instances below.

**Results.** For every k and b, Rosen's f_k is exactly the supremum for unlimited flips and the limit of the finite-horizon optimal values V_(N,k)(b). For k≥2 and 0<b<k this supremum cannot be achieved by any policy using ordinary countably many tosses. Explicit finite approximants have gap at most b²/[2(N−k)] for N≥2k. Also:
- For all 1≤k≤N, if 0≤b≤N/(N−k+1) then the exact finite optimum is E[(Bin(N,b/N)−k+1)_+].
- For k=2 and every N≥2, the exact finite optimum is given by the two-piece formula in §5, including the remaining higher budgets.
- No closed-form finite solution for general k≥3 in the remaining middle/high budget range is asserted. The prior Bellman recursion is still available there.

## 1. The candidate curvature lemma

Define f_0(x)=1 for x≥0, f_1(x)=min(x,1), and for k≥2 define f_k on [0,k−1] by

    f_k(x) = ∫_0^x exp(−(x−u)) f_(k−1)(u) du.

On [k−1,k] extend it affinely from f_k(k−1) to 1, and put f_k=1 for x≥k. The candidate is continuous and takes values in [0,1]. It is positive for x>0, as follows by induction from the integral.

For each k≥1, f_k on [0,k] is continuously differentiable with one-sided derivatives at the endpoints, nondecreasing, convex, and has 0≤f'_k≤1. Moreover f'_k is Lipschitz with constant 1 there; for k≥2 it is strictly increasing on [0,k−1]. For k=1 these statements hold except the strictness, not asserted. To prove the induction, put g=f_(k−1) on [0,k−1]. On the first branch f'_k=g−f_k and f'_k(0)=0, so

    f'_k(x) = ∫_0^x exp(−(x−u)) g'(u) du
             ≤ (1−exp(−x))g'(x) ≤ g'(x) ≤ 1,

using the monotonicity and nonnegativity of g'. Thus f''_k=g'−f'_k lies between 0 and 1, and is strictly positive for x>0 because g'(x)>0 there by induction (it follows for f'_k from the same integral). At x=k−1 the left derivative is 1−f_k(k−1), precisely the slope of the affine continuation and strictly positive, since the integral is at most 1−exp(−(k−1)). This proves all the claims, including the gluing and the Lipschitz derivative bound. Convexity is asserted only up to x=k, not on the subsequent constant plateau.

## 2. Bellman majorant and exact nonattainment

For 0≤p≤min(1,x), put y=x−p. The continuation potential is p f_(k−1)(y)+(1−p)f_k(y). It never exceeds f_k(x). If x≥k this follows just from f≤1. For x<k and y≤k−1 with k≥2 the continuation is the tangent

    f_k(y) + p f'_k(y) ≤ f_k(x),

by the first-branch ODE and convexity. For x<k and y≥k−1 (including k=1), f_(k−1)(y)=1 and f_k is affine, of slope c=1−f_k(k−1)>0. Hence the continuation is

    f_k(y) + p c(k−y) ≤ f_k(y) + pc = f_k(x).

The potential at the current state (remaining heads, remaining budget) is a nonnegative supermartingale under every adaptive policy, even with unrelated randomized choices of the next p. When the goal is reached the potential is 1; unreached goals have nonnegative potential. Thus the probability of success by every finite horizon is at most f_k(b), and the same holds for eventual success by monotone convergence.

For k≥2, 0<x<k, and p>0, the first inequality is strict when y<k−1 by strictly increasing derivative below k−1; the second is strict when y>k−1. The only positive spend avoiding a strict drop is p=x−(k−1) from x>k−1, and its tail branch has positive probability and enters x=k−1. From there any positive spend is strict. Formally consider the first nonzero spend; if the policy never makes one with positive probability, the upper bound is already strict on that zero-success event, since the initial potential is positive. Otherwise a positive-probability strict drop at this spend rules out equality by the continuation bound. If it is always the exceptional spend, apply the same reasoning on its positive-probability tail branch. Thus no ordinary adaptive policy attains the supremum in the claimed interior range. At b=0, b≥k, or k=1 there is a trivial attaining policy.

## 3. Quantitative finite-horizon approximation

Fix a mesh 0<ε≤1. With j heads and x budget remaining:
1. If x≥j, use j certain heads. If x=0 give up. If j=1 use one toss of probability x when x<1.
2. If j−1<x<j, spend p=x−(j−1) once. This is the special clinch attempt; a head leaves enough for certainty, and a tail leaves the same j with budget j−1.
3. Otherwise spend p=min(ε,x).

Steps 1–2 give zero loss of expected potential, by direct terminal values or equality in §2. In step 3, Lipschitz derivative and convexity bound the tangent gap by p²/2 (integrate f'(y+t)−f'(y) over 0≤t≤p). The sum of these losses along each path is at most ε times the total budget spent divided by 2, hence ≤ε b/2. Telescoping expected potential until the policy ends bounds its success probability below by f_k(b)−ε b/2, since final potential is precisely its success indicator.

There are at most ceil(b/ε) mesh moves: all cost ε except possibly the last, which empties the budget. There is at most one special attempt per value of j, since a tail moves to x=j−1, and budget can only decrease until j next decreases. The combined count of special and certain/last-head moves is ≤k. If a special attempt at j succeeds, its preceding attempts all have strictly larger j, and its remaining j−1 certain moves bring the total to at most (k−j)+1+(j−1). If certainty is reached otherwise at j, its preceding attempts also all have larger j: at the same j, a failed attempt leaves x=j−1 and cannot lead to x≥j. Reaching j=1 or exhausting budget gives the same or smaller bound. Thus the total count is at most ceil(b/ε)+k. For N≥2k and 0<b<k take ε=b/(N−k); then the policy uses at most N tosses and

    0 ≤ f_k(b) − V_(N,k)(b) ≤ b²/[2(N−k)].

Letting N→∞ proves the matching lower bound for the unlimited-flip supremum. This argument does not invoke an ideal infinitesimal toss as an admissible ordinary policy.

## 4. Finite exact optimum throughout the small-budget regime

A useful convex-payoff inequality holds even for adaptive biases. Let Z be the total heads of any N-toss policy with pathwise budget ≤b, where 0≤b≤N. For every increasing convex function φ on the possible integer counts,

    E[φ(Z)] ≤ E[φ(Bin(N,b/N))].

Induct on N. The first spend p leaves subsequent budget at most y=min(b−p,N−1) in either outcome. Apply induction separately with φ(z) or φ(z+1), which are both increasing convex. The resulting bound is the payoff of an independent Bernoulli(p) plus a binomial with N−1 trials and mean y. For independent Bernoulli variables, averaging two probabilities a,c at fixed sum cannot decrease the convex payoff: conditional on all other outcomes z, the improvement is ((a+c)^2/4−ac) times φ(z+2)−2φ(z+1)+φ(z)≥0. Iteratively average the maximum and minimum until all probabilities approach their common mean (their variance decreases by half the squared difference at each step). Equalization at mean (p+y)/N≤b/N and monotonicity in that mean give the bound. Exogenous random choices are dealt with by conditioning on the first p. The N=1 case is immediate.

Set φ(z)=(z−k+1)_+, which majorizes the indicator of at least k. If b≤N/(N−k+1), spend q=b/N each toss until the (k−1)st head arrives, then use all remaining budget in one toss if a slot remains. This is admissible because the earliest (k−1)st head is t=k−1, leaving at most (N−k+1)q≤1. In a baseline sequence of N independent q-tosses, conditional on the (k−1)st head occurring at t, the expected number of *subsequent* heads, equal to the conditional expected payoff (Z−k+1)_+, is (N−t)q. The modified policy wins with exactly the same conditional probability; if the baseline never reaches k−1 heads the payoff is zero. This proves the finite formula. For k=1 take t=0, and for k=N the formula recovers uniform spending all the way. Taking N→∞, this also gives the alternative explicit infinite value f_k(b)=E[(Poi(b)−k+1)_+] when 0≤b≤1.

## 5. Full finite answer for k=2

Let x be initial budget. For N≥2 the value is

    V_(N,2)(x) =
      x−1+(1−x/N)^N,                         0≤x≤N/(N−1);
      1−(2−x)[1−(1−1/(N−1))^(N−1)],          N/(N−1)≤x≤2;
      1,                                     x≥2.

The optimal first spend in the two nonsaturated branches is respectively x/N or x−1; thereafter use the corresponding optimal rule for the remaining horizon and heads. At x=2 the answer is trivial, and N=2 on x≤2 has value x²/4 by maximizing the product of the only two necessary head probabilities.

For induction write n=N≥3, h=n−1, y=x−p, and V(y)=V_(h,2)(y). For y≤1 the conditional continuation, since one head can be obtained with probability y, simplifies to

    x−1+(1−x+y)(1−y/h)^h.

For x≤n/(n−1) the product of the n nonnegative factors (one 1−x+y and h copies of 1−y/h) is maximized by AM–GM at y=hx/n, where all are equal. For larger x<2 the unconstrained maximizer is >1, and within the admissible y≤1 interval the product is increasing, because the log derivative is 1/(1−x+y)−1/(1−y/h) ≥0. Its maximum is at y=1. These are exactly the two claimed values; they agree at the breakpoint (2−x)=1−1/h.

For y≥1 and x<2, a head succeeds for certain, so the conditional failure probability is (1−x+y)(1−V(y)). The induction formula for V gives convexity on [1,2]: the first branch is convex and its derivative at h/(h−1) precisely matches the slope of the second affine branch (for h=2 the second branch is only an endpoint). Hence 1−V is positive concave on [1,x]. The product with the positive affine factor is log-concave there, and therefore minimized at an endpoint, either y=1 or y=x. The first was already considered. The second (zero spend) reaches V(x), which does not exceed the claimed new value G(x): below n/(n−1) this follows immediately from (1−x/n)^n≥(1−x/h)^h by AM–GM, averaging h copies of 1−x/h and one 1. Above h/(h−1) it follows from the increasing-in-h sequence (1−1/h)^h by the same comparison with x=1. In the intervening interval G is affine and V convex, so endpoint comparisons suffice. This completes the induction and covers all admissible y and x.

As a check on the finite convergence rate, for fixed 0<b≤1 the k=2 gap is e^(−b)−(1−b/N)^N ∼ e^(−b)b²/(2N); for fixed 1<b<2 it is (2−b)[e^(−1)−(1−1/(N−1))^(N−1)] ∼ (2−b)/(2eN). Thus an O(1/N) general approximation cannot be improved to o(1/N) for each fixed interior instance.

## Priority

Canonical and alternate question views (Nov. 28, 2026) show the original finite Bellman recursion and small examples from Granger, Julian Rosen's infinite candidate recurrence and lack-of-proof caveat, and the request from Hopkins plus Zare's suggestion of a one-step verification; the continuum large-k answer in the thread concerns a separate scaling, not this fixed k,b exact optimum. Granger expressly suggests that a formula for arbitrary N with k=2 should be provable, after handling N=3,4. Exact title, question ID, named-author/strategy keywords, LeftToSolve search, and private full-project duplicate searches disclosed no exact prior for the supermartingale proof, all-N k=2 formula, or all-k finite stop-loss regime. This is a bounded priority screen. No credit claimed for the already posted strategy, candidate functions, sufficient Bellman condition, or the finite dynamic programming recursion. The classical averaging inequality for independent Bernoullis is shown directly in §4; the extra point there is allowing adaptive choices under a pathwise budget, and attaining the convex majorant with a stopping rule.

## Replay

Standard-library Python uses exact fractions to check the full two-head formula against grid first moves, the general finite value against a biased-probability-grid optimum and the stated exact achieving policy, and the claimed mesh-policy error comparison. The analytic arguments above handle all real budgets and actions independently of the grid.

```python
from fractions import Fraction as F
from functools import lru_cache
from math import comb

def two(n,b):
    if n<2:
        return F(0)
    if b>=2:
        return F(1)
    if b<=F(n,n-1):
        return b-1+(1-b/n)**n
    return 1-(2-b)*(1-(1-F(1,n-1))**(n-1))

checks=0
for n in range(3,31):
    for d in range(1,17):
        for B in range(2*d+1):
            b=F(B,d)
            def continuation(p):
                y=b-p
                return p*min(1,y)+(1-p)*two(n-1,y)
            optimal=b/n if b<=F(n,n-1) else b-1
            assert two(n,b)==continuation(optimal)
            for P in range(min(d,B)+1):
                assert two(n,b)>=continuation(F(P,d))
                checks+=1

def stoploss(n,k,b):
    p=b/n
    return sum((j-k+1)*comb(n,j)*p**j*(1-p)**(n-j)
               for j in range(k,n+1))

def low_policy(n,k,b):
    q=b/n
    if k==1:
        return b
    return sum(comb(t-1,k-2)*q**(k-1)*(1-q)**(t-k+1)*(n-t)*q
               for t in range(k-1,n))

@lru_cache(None)
def grid(n,k,B,d):
    if k==0:
        return F(1)
    if n<k or B==0:
        return F(0)
    if B>=k*d:
        return F(1)
    return max(F(P,d)*grid(n-1,k-1,B-P,d)
              +(1-F(P,d))*grid(n-1,k,B-P,d)
              for P in range(min(d,B)+1))

small=0
for n in range(1,13):
    for k in range(1,n+1):
        for B in range((12*n)//(n-k+1)+1):
            b=F(B,12)
            assert grid(n,k,B,12)<=stoploss(n,k,b)==low_policy(n,k,b)
            small+=1

@lru_cache(None)
def eps_policy(k,b,eps):
    if b==0:
        return F(0)
    if b>=k:
        return F(1)
    if k==1:
        return b
    p=b-(k-1) if b>k-1 else min(b,eps)
    return (p*eps_policy(k-1,b-p,eps)+(1-p)*eps_policy(k,b-p,eps))

eps_checks=0
for k in range(2,7):
    for i in range(1,4*k):
        b=F(i,4)
        u,v=F(1,10),F(1,20)
        a,c=eps_policy(k,b,u),eps_policy(k,b,v)
        assert a<=c+b*v/2 and c<=a+b*u/2
        eps_checks+=1

print(checks,"exact one-step comparisons for two heads;")
print(small,"low-budget convex-payoff checks;",eps_checks,"exact mesh-policy pairs")
```
