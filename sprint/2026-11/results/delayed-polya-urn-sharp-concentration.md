# Delayed Pólya urn: sharp concentration and a large-delay central limit theorem

## Primary question, timing, and exact solved scope

Matjaž Krnc, [MO347210, Delayed Pólya's urn process](https://mathoverflow.net/questions/347210/delayed-p%C3%B3lyas-urn-process), Nov. 29, 2019. Each draw observes and returns its selected ball; one new ball of that color is added after an independent positive integer delay. The question asks in particular for tight concentration of the color ratio over time, including the highlighted deterministic-delay case. We solve that case with exact weights, explicit subGaussian bounds, optimal variance scale, and a sharp Gaussian limit as the deterministic delay grows. For general independent delays we additionally prove a.s. convergence under a finite log moment, but do not claim full sharp concentration for arbitrary delay laws.

Let r,g>0 initially, a=r+g, p=r/a. Take arrivals at time i before the draw at time i, so deterministic delay d=1 is the classical Pólya urn. Use P_n=(r+Y_1+...+Y_n)/(a+n), where Y_i is the indicator of a red draw, and P_0=p. P_n is the proportion if every observed draw through n had already been reinforced, not yet the actual urn proportion. Under deterministic delay d the actual red fraction at draw i is P_((i−d)_+).

For fixed d, P_n and the actual red fraction converge a.s. and in L² to P_∞ in (0,1) a.s. with mean p. Uniformly in n≥d,

    P(|P_n−p|≥x) ≤ 2 exp(−2(a+d)x²/11),                 (A)

and this also holds for P_∞. For n<d the first n draws are iid and satisfy the sharper estimate proved below. The variance of P_∞ is bounded by

    p(1−p)/[88(a+d)] ≤ Var(P_∞) ≤ 10 p(1−p)/(a+d).

In particular at fixed starting urn, the standard deviation scale d^(−1/2) is exact. More precisely for a fixed initial urn with 0<p<1 and d→∞,

    sqrt(d)(P_∞−p) ⇒ Normal(0,p(1−p) C),
    d Var(P_∞) → p(1−p) C,

with explicit universal constant

    C = ∫_0^∞ [ ∫_0^∞ exp(−s t−Ein(t)) dt ]² ds,
    Ein(t)= ∫_0^t (1−exp(−u))/u du,

and 1≤C≤10. This also gives tight nondegenerate concentration, not just an upper tail scale.

## 1. Exact linear recursion in the innovation variables

Fix d. At time i set m=(i−d)_+ and ξ_i=Y_i−P_m. Since conditional on the previous draws Y_i is Bernoulli(P_m), the ξ_i are orthogonal mean-zero martingale differences with conditional support interval of length 1. Then W_n=(a+n)(P_n−p) satisfies

    W_n = W_(n−1)+ W_((n−d)_+)/(a+(n−d)_+) + ξ_n,   W_0=0.

All coefficients are deterministic, so P_n−p=Σ_(i=1)^n c_(n,i) ξ_i. The response to a unit innovation at time i is c_(n,i)=0 for n<i, c_(i,i)=1/(a+i), and for n>i

    c_(n,i) = [(a+n−1)c_(n−1,i)+c_((n−d)_+,i)]/(a+n).  (1)

In particular it is a convex average after its initial impulse and always bounded above by 1/(a+i). Until first reinforcement (i≤n<i+d), c_(n,i)=1/(a+n). From n≥i+d onward (1) preserves the minimum over that initial length-d window. Thus c_(n,i)≥1/(a+i+d−1) for every n≥i.

The coefficient has a limit c_i. Indeed the first difference in (1) has absolute value at most 1/[(a+i)(a+n)] for n>i. When n≥i+d, bounding c_((n−d),i)−c_(n−1,i) by the sum of its intervening differences shows that the first difference is at most (d−1)/[(a+i)(a+n)(a+n−d+1)]. This is summable.

P_n itself converges a.s. because its increments are ξ_n/(a+n) plus (P_((n−d)_+)−P_(n−1))/(a+n). The first series is a square-integrable martingale with summable variance, and the second series is absolutely summable, since changing the count from n−1 to (n−d)_+ changes the proportion by at most (d−1)/(a+n−1). Boundedness gives L² convergence and the same limit for the actual fraction. Orthogonality and the dominating square-summable sequence 1/(a+i) give

    P_∞−p = Σ_(i≥1) c_i ξ_i                       (in L²).   (2)

All finite P_n and P_∞ have the same mean p. In particular the exact finite variance recursion is

    Var(P_n) = Σ_(i=1)^n c_(n,i)^2
                    [p(1−p)−Var(P_((i−d)_+))].

The limit variance is the same infinite sum with c_i; this follows from E[ξ_i²]=E[P_m(1−P_m)] and orthogonality. It gives a deterministic way to evaluate the variance, rather than a random simulation.

## 2. Uniform concentration and the nondegenerate limit

For i+d≤n≤i+2d−1, the unnormalized response in (1) is
(a+n)c_(n,i)=1+Σ_(j=i)^(n−d)1/(a+j)
because it sees only the pre-reinforcement responses in its lagged term. Therefore over that complete d-window the coefficients are at most

    B_i := [2+log(1+d/(a+i))]/(a+i+d).

Here the harmonic sum is at most 1/(a+i)+log(1+d/(a+i)). All later responses preserve the same upper bound by convex averaging. Thus c_i≤B_i, and the bound also holds for every n≥i+d. Summing a decreasing majorant and setting v=d/(u+d),

    Σ_(i≥1) B_i²
       ≤ ∫_a^∞ [2+log(1+d/u)]²/(u+d)² du
       = d^(−1) ∫_0^(d/(a+d)) [2−log(1−v)]² dv
       ≤ (a+d)^(−1) ∫_0^1 [2−log(1−v)]² dv
       = 10/(a+d).

The penultimate inequality uses that the mean of an increasing function on the initial interval is no larger than its mean on [0,1]. For any n≥d there are additionally at most d recent terms with c_(n,i)=1/(a+n), adding at most d/(a+n)²≤1/(a+d). For n<d all coefficients equal 1/(a+n), so their squared sum is exactly n/(a+n)².

Conditional Hoeffding's lemma applies to each range-one ξ_i: its conditional centered log-mgf is at most t²/8 because its second derivative is the variance of a tilted Bernoulli and is at most 1/4. Combining conditional mgf bounds gives
P(|Σ_i c_(n,i) ξ_i|≥x)≤2 exp(−2x²/Σ_i c_(n,i)²), proving (A) and the sharper n<d bound. For P_∞ the denominator bound is 10/(a+d) by (2), using Fatou's lemma for the mgf of its convergent martingale series (the weighted series converges a.s. because its variance sum is finite). The variance upper bound follows directly from (2) since E ξ_i²≤p(1−p).

For the variance lower bound, first suppose a+d≥22. At all n we have Var(P_n)≤p(1−p)/2: for n≥d use Σ c²≤11/(a+d), for n<d use n/(a+n)²≤1/(4a). Thus E ξ_i²≥p(1−p)/2 at every i. By the coefficient lower bound,

    Σ_i c_i² ≥ Σ_(i≥1) (a+i+d−1)^(−2) ≥ 1/(a+d).

For a+d<22 use only the first d iid draws, giving variance at least p(1−p)d/(a+2d−1)²≥p(1−p)/[88(a+d)]. These prove the uniform claimed bounds. At fixed initial a the finite variance is also at least p(1−p)d/(a+2d−1)² for every n≥d, so the large-delay concentration scale is sharp over that entire empirical time range.

For the endpoint claim, each color is drawn infinitely often a.s.: a red draw has conditional probability at least r/(a+i−1), so the conditional probability of no more red draws after any fixed time is bounded by the product of the corresponding 1−r/(a+i−1), which tends to zero; similarly green. For n≥d, put L_n=min P_j and U_n=max P_j over n−d+1≤j≤n. The deterministic convex recursion for conditional means given the first n draws implies that E[P_∞|F_n] and all conditional expectations of future draw probabilities lie in [L_n,U_n]. Let R_n=r+Σ_(i≤n)Y_i. Eventually a.s. L_n≥R_n/[2(a+n)] and U_n≤2R_n/(a+n), because at most d−1 red draws separate the recent counts and R_n→∞. Conditional orthogonality of the tail of (2), and c_i≤1/(a+i), yield

    Var(P_∞|F_n) ≤ U_n Σ_(i>n)(a+i)^(−2)
                  ≤ 2 R_n/(a+n)².

Hence conditional Chebyshev bounds P(P_∞=0|F_n) by 8/R_n for all sufficiently large n on each path. Take expectations and use dominated convergence. The symmetric argument excludes P_∞=1. Thus the actual red/green ratio converges to P_∞/(1−P_∞), genuinely finite and positive.

## 3. Exact eventual weights via a generating-function ODE

For fixed i write F_i(z)=Σ_(n≥0) c_(n,i) z^(a+n). Summing the unnormalized response recurrence yields

    (a+n)c_(n,i) = 1_(n≥i)+Σ_(j=0)^(n−d)c_(j,i)

with empty sums zero (c_(0,i)=0). Hence for 0<z<1,

    F_i'(z) − [z^(d−1)/(1−z)] F_i(z)
             = z^(a+i−1)/(1−z).

Writing H(z)=Σ_(j=1)^(d−1) z^j/j, the integrating factor is (1−z)e^(H(z)), as is checked by logarithmic differentiation. Use F_i(0)=0, then let z↑1, using that (1−z)F_i(z)→c_i for a convergent coefficient sequence. We obtain the exact integral

    c_i = ∫_0^1 u^(a+i−1) exp[−Σ_(j=1)^(d−1)(1−u^j)/j] du.   (3)

The elementary Abelian limit here is simply the geometric probability-weighted average of a convergent sequence. In particular if Z_j are independent Poisson(1/j), (3) equals E[1/(a+i+Σ_(j<d) j Z_j)], by the Poisson pgf and elementary integration. Both formulas include d=1 with empty sum.

## 4. Sharp limiting constant and Gaussian shape

The previous lower and upper coefficient bounds imply 1/(a+d)≤Σ c_i²≤10/(a+d). For s>0 choose i=ceil(sd), substitute u=exp(−t/d) in (3), and obtain

    d c_i = ∫_0^∞ exp[−(a+i)t/d−Σ_(j<d)(1−exp(−jt/d))/j] dt.

For fixed t the sum is a Riemann approximation to ∫_0^1 (1−exp(−tv))/v dv=Ein(t), including the continuous extension at v=0. The integrand is bounded by exp(−st). Therefore d c_(ceil(sd))→C(s):=∫_0^∞ exp(−st−Ein(t))dt. For integration in s, d c_(ceil(sd))≤[2+log(1+1/s)]/(1+s) by B_i, an L² majorant since the numerator grows only logarithmically near zero. It follows that

    d Σ_i c_i² = ∫_0^∞ [d c_(ceil(sd))]² ds → ∫_0^∞ C(s)² ds = C.

The previously proved finite coefficient bounds imply 1≤C≤10.

For the normal limit put w_i=√d c_i. These are deterministic with Σ_i w_i²→C and max_i w_i=O(log(d)/√d)→0. Terms i>d² have total squared weight O(1/d) by B_i=O(1/i) there, and hence are negligible in L². The predictable variances can be uniformly replaced by p(1−p) in the summed weighted L¹ error:

    Σ_i w_i² E|P_((i−d)_+)(1−P_((i−d)_+))−p(1−p)| → 0.     (4)

Indeed the terms i≤d vanish; for d<i<d+ceil(√d) one has c_i=O(1/d), giving total squared weight O(1/√d); for i≥d+ceil(√d) the expectation in (4) is O(d^(−1/4)) by Cauchy–Schwarz and the uniform variance bounds in §2. Specifically whenever m≥ceil(√d), the bound for m<d is at most p(1−p)/(a+m), and for m≥d it is O(1/d).

For completeness the Gaussian convergence can be proved with a direct characteristic-function telescope. For a fixed real t, conditional Taylor expansion of exp(it w_i ξ_i), using |ξ_i|≤1, differs from 1−t²w_i² P_m(1−P_m)/2 in absolute value by at most a constant times |w_i|³. Compare instead with the deterministic factor exp[−t²w_i²p(1−p)/2]. The sum of expected absolute errors is o(1) by (4), bounded Σ w_i², vanishing max w_i, and the quadratic expansion error O(w_i^4) of that factor. Successively condition the last remaining increment in the characteristic function of Σ_(i≤d²) w_i ξ_i and telescope against the product of these deterministic factors (each has modulus at most 1). Its characteristic function thus tends to exp[−t² p(1−p)C/2], and the omitted tail is negligible. This proves the claimed Gaussian limit by the continuity theorem. Equation (4) with orthogonality likewise gives the claimed variance limit. No ordinary-time CLT for fixed d, where the limit remains random, is asserted.

## 5. General independent delays: a convergence result

Now let D_i be iid positive-integer delays, independent of the randomization used to draw balls; reveal the delay sequence initially for the analysis. At draw i let K_i count still-pending earlier reinforcements. The actual red fraction X_i averages over the matured subset and the initial urn. The empirical P_(i−1) includes also the pending observations as a mixture, so |X_i−P_(i−1)|≤K_i/(a+i−1), and the innovation Y_i−X_i is a bounded mean-zero martingale difference. The empirical increment again decomposes into square-summable martingale noise and a drift, this time bounded by K_i/[(a+i−1)(a+i)]. Exactly,

    Σ_i E[K_i]/[(a+i−1)(a+i)]
       = Σ_(h≥1) P(D>h)/(a+h) <∞

if E log(1+D)<∞. The identity is Tonelli followed by telescoping, since E K_i=Σ_(1≤h<i)P(D>h). The finite logarithmic moment bounds the expected harmonic sum over h<D. The drift is thus absolutely summable a.s. and P_i converges a.s. and in L². Also K_i/i→0 a.s. for any proper iid delay law: for fixed H, there are at most H recent pending draws, and every other pending draw has delay exceeding H, whose empirical proportion converges to P(D>H) by the strong law; let H→∞. Therefore actual X_i shares the same limit under the log-moment condition. Means remain p by induction conditional on the delay schedule, since each conditional expected red probability is an average of means p. No general analogue of the deterministic law's sharp concentration is claimed here.

## Priority and limitations

The canonical 2019 question's current answer gives simulation and finite-state heuristic observations, including apparent normal-shaped concentration for long deterministic delays, not a rigorous bound, rate, or limit. The exact ID and title, LeftToSolve, author activity, delayed Pólya/recursive trees/Dickman/concentration searches, and entire private campaign returned no prior exact equivalent. The accessible abstract of [Jamshidi–Torkaman, Stochastic Models 39 (2023), DOI 10.1080/15326349.2022.2155194](https://www.tandfonline.com/doi/abs/10.1080/15326349.2022.2155194) treats the closely related fixed observation delay and parameter estimation, not this concentration limit; its full publisher text returned 403, so this is not a claim that incidental overlap is impossible. [Crimaldi–Leisen's generalized urn work](https://www.eco.uninsubria.it/RePEc/pdf/QF2007_5.pdf) covers delayed/missing responses in a different generalized urn setting; do not confuse those ordinary-time results or memory-truncation models with our delay-size asymptotic. The proof above is independent of these papers. No claim about a closed density at each fixed d, monotone variance in d, or all random delay laws.

## Exact replay

The standard-library Python checks 4,704 coefficient identities for the generating-function integrating factor and compares the variance recursion with 135 full finite draw laws, all in rational arithmetic. It also checks the deterministic response minimum and maximum on these cases.

```python
from fractions import Fraction as F
from itertools import product

def response(a,d,i,n):
    c=[F(0)]*(n+1)
    for t in range(i,n+1):
        c[t]=(F(t==i)+(a+t-1)*c[t-1]+c[max(0,t-d)])/(a+t)
    return c

formal=0
for a in range(2,6):
    for d in range(1,9):
        N=20
        e=[F(1)]
        for v in range(1,N+1):
            e.append(sum((e[v-j] for j in range(1,min(v,d-1)+1)),F(0))/v)
        A=[e[0]]+[e[v]-e[v-1] for v in range(1,N+1)]
        for i in range(1,8):
            c=response(a,d,i,N)
            for n in range(N+1):
                assert sum(A[z]*c[n-z] for z in range(n+1))==(
                    e[n-i]/(a+n) if n>=i else 0)
                if n>=i:
                    assert F(1,a+i+d-1)<=c[n]<=F(1,a+i)
                formal+=1

boards=0
for r,g in [(1,1),(1,2),(2,3)]:
    a=r+g
    p=F(r,a)
    for d in range(1,6):
        N=9
        vars=[F(0)]
        for n in range(1,N+1):
            v=sum(response(a,d,i,n)[n]**2*
                  (p*(1-p)-vars[max(0,i-d)]) for i in range(1,n+1))
            vars.append(v)
            ef=ev=tot=F(0)
            for y in product((0,1),repeat=n):
                pr=F(1)
                for i,b in enumerate(y,1):
                    l=max(0,i-d)
                    P=F(r+sum(y[:l]),a+l)
                    pr*=P if b else 1-P
                x=F(r+sum(y),a+n)
                tot+=pr
                ef+=pr*x
                ev+=pr*(x-p)**2
            assert (tot,ef,ev)==(1,p,v)
            boards+=1

print(formal,"formal generating-function coefficient checks;",
      boards,"exact finite-urn law/variance comparisons")
```
