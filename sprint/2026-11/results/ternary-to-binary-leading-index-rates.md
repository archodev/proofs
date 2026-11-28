# Exact success rates when predicting the binary length from the leading ternary digit

**Solved:** Turbo, [MathOverflow 488593](https://mathoverflow.net/questions/488593/base-3-leading-digit-to-base-2-leading-digit-probabilities-when-limits-do), posted February 28, 2025, latest visible revision March 2. The exact final question is how often t+i is the leading binary index for i∈{0,1,2}, conditional on leading ternary digit c∈{1,2}, with t=ceil(k log₂3) and k the leading ternary index. The source first looks for a limit at individual k, notes its absence, and then seeks an aggregate frequency without specifying a sampling measure. The table below supplies every conditional per-length probability, the exact limiting frequency with uniformly sampled lengths, what happens with ordinary integer sampling, and the alternate harmonic sampling convention. One source bundle.

## For each individual k

Write α=log₂3 and R_k=2^ceil(kα)/3^k. For k≥1, α is irrational (otherwise 3^a=2^b for nonzero positive integers a,b), so 1<R_k<2. Conditional on leading ternary digit c and on k, N is chosen uniformly from the exactly 3^k integers of [c 3^k,(c+1)3^k). The intervals for binary offset i, in the variable N/3^k, are [2^i R_k,2^(i+1)R_k). All relevant binary interval endpoints in the unscaled variable are integers, so lengths of intersections in the scaled variable give the exact probabilities. For the omitted possible offset i=−1 this remains true for k≥1. For k=0 the leading ternary digit fixes N=c, and the possible finite exception does not affect any limit.

| Leading ternary digit | i=−1 | i=0 | i=1 | i=2 |
|---|---:|---:|---:|---:|
| 1 | R_k−1 | 2−R_k | 0 | 0 |
| 2 | 0 | min(3,2R_k)−2 | 3−min(3,2R_k) | 0 |

In particular the post's incomplete set of offsets leaves a nonzero unlisted case when c=1. The individual-k probabilities at the nonconstant entries have no limit, because R_k is dense in [1,2].

## Uniform over lengths, then uniform over numbers of that length and digit

The phases {kα} are equidistributed on [0,1] by the geometric-sum proof of Weyl's criterion: for nonzero integer h the averages of the exponentials e^(2π i h kα) tend to zero since the ratio is not 1. Therefore the limiting mean of any entry of the table is its integral against dR/(R ln 2) on [1,2], since R=2^(1−{kα}). In particular E[R]=1/ln 2. For c=2, the i=1 rate is
(1/ln 2)∫₁^(3/2)(3−2R)dR/R = (3 ln(3/2)−1)/ln 2.
Thus the exact rate table is:

| Leading ternary digit | i=−1 | i=0 | i=1 | i=2 |
|---|---:|---:|---:|---:|
| 1 | 1/ln 2−1 | 2−1/ln 2 | 0 | 0 |
| 2 | 0 | 1−(3 ln(3/2)−1)/ln 2 | (3 ln(3/2)−1)/ln 2 | 0 |

The best fixed offset is i=0 for both digits, with success approximately 55.73% and 68.78%. For c=1 this remains best even allowing i=−1, since ln 2 = 2 arctanh(1/3)>2/3. For c=2, ln(3/2)≤1/2−1/8+1/24=5/12 by the alternating Taylor series, so 3 ln(3/2)−1≤1/4<ln 2/2.

## What sampling over integers means instead

For uniform n≤X conditional on leading ternary digit c, no natural limiting success probability exists for any entry that depends nonconstantly on R_k. In fact, assuming a limit L for that entry would imply the same limit when subtracting consecutive full length prefixes N<3^(K+1) and N<3^K. Each prefix has denominator (3^(K+1)−1)/2 and (3^K−1)/2, respectively, independent of c. The difference of success counts divided by the denominator difference 3^K would then tend to L, contradicting the nonconvergence of the corresponding exact per-length entry. Zero entries are zero for all k≥1.

For harmonic sampling, weighting each integer N by 1/N, conditioned on the digit, each complete length block has weight ln((c+1)/c)+O(3^−k). Its normalized scaled mantissa y=N/3^k has limiting law d y/(y ln((c+1)/c)) on [c,c+1), uniformly for any interval event; the errors are summable by elementary integral comparison and the final incomplete block has bounded weight. Its logarithm is thus uniform, while ln R_k is uniform in [0,ln 2] when averaged over length. For digit 1, the i=0 and −1 rates are each 1/2: i=0 succeeds when ln R≤ln y, comparing two independent uniform variables in [0,ln 2]. For digit 2, the i=1 success rate is ln(3/2)/(2 ln 2) since it occurs when ln R≤ln(y/2), and i=0 is the complement. The independence here refers to the product integral over uniform phase and limiting logarithmic mantissa, not to a claim about fixed k random digit position.

## General base-to-base statement

For input base b and output base a, log_a b irrational, fix leading input digit c∈{1,...,b−1}. With the same choice t=ceil(k log_a b), the limit under uniform length followed by uniform mantissa is
∫_c^(c+1) (1−|log_a y−i−1|)_+ dy.
Indeed V=ceil(k log_a b)−k log_a b is asymptotically uniform on [0,1]. Conditional on y, the event is i≤log_a y−V<i+1, so its phase measure is the intersection length of [0,1] with (log_a y−i−1,log_a y−i], the triangular kernel displayed. For harmonic integer sampling use instead d y/(y ln((c+1)/c)). For multiplicatively dependent bases the offsets V form a finite periodic sequence, and the same method uses the discrete period-average in place of the uniform phase integral. For an exact finite k with negative i so large that exponent t+i is negative, use direct integer interval counting; asymptotic formulae are unaffected.

## Priority

Direct primary displays zero answers and has only editorial/related-literature comments, including a link about digits of powers of 2, not this computation. Exact ID/title and focused public searches found no matching answer. The private exact ID search found only an unrelated numerical substring in a matrix fixture, not previous work on this question. Standard Weyl equidistribution is classical and not a novelty claim.
### Exact natural-prefix oscillation, if desired
The nonexistence assertion can be made quantitative without selecting an arbitrary midpoint phase. Write X=3^K x with 1≤x<3, define B_c(x)=max(0,min(1,x−c)), and let L_{c,i}(x,R) be the length of the intersection of [c,c+B_c(x)] with [2^iR,2^(i+1)R]. Let p_{c,i} be the per-length table entry as a function of R. Dividing both integer counts by 3^K gives, up to uniform O(3^−K) rounding,
conditional success ratio = [Σ_{l=1}^K 3^−l p_{c,i}(R_{K−l})+L_{c,i}(x,R_K)]/[1/2+B_c(x)].
This is from summing all previous complete levels, with exactly 3^(K−l) choices per c, then the one partial level. The entire set of subsequential limits is given by replacing K by ∞ in the tail sum, replacing R_{K−l} by 2^(1−{θ−lα}) and R_K by 2^(1−{θ}), taking both one-sided evaluations in θ on the circle, and allowing every θ∈[0,1), x∈[1,3]. In particular, this specifies exact sharp lower/upper limits by infimum/supremum of the displayed ratio. For the proof, the tail converges uniformly with error at most (1/2)3^−L after L terms. Each fixed summand has one-sided limits; if a phase approaches a discontinuity, extraction of a common side is sufficient. Compactness of the phase and x gives no further limits, and irrational rotation permits approach to each given phase from either side while picking integer X with X/3^K tending to any desired x. A finite L gives certified extremal approximations with error ≤3^−L; its finitely many phase cuts are θ={lα}, and currently used ratios are continuous on each piece and in x. The endpoint x=3 is obtained as a left limit within its block.
