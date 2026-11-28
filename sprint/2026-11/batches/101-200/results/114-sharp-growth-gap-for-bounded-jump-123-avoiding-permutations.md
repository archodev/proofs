# Sharp growth gap for bounded-jump 123-avoiding permutations

**Primary source:** [Original problem](https://arxiv.org/html/2610.02526v1#S9.SS4).

**Verified scope:** Exact fixed-radius gap 4−ρ_m=Θ(m⁻²), subsequently sharpened in the same result to 16π²/m² with explicit smaller error; distinct from growing radius at the scale √n.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

---

# Nadler §9.4: exact leading growth-gap asymptotic

Full leading asymptotic for Nathaniel Nadler's bounded-adjacent-jump 123-avoiders, [arXiv:2610.02526v1 §9.4](https://arxiv.org/html/2610.02526v1#S9.SS4):
```
4 - rho_m ~ 16 pi^2 / m^2.
```
This removes the source's O(log m/m) estimate and answers the quantitative question including its leading constant. This is distinct from §9.2. Source Theorem 6 proves the nth-root limit defining rho_m at each fixed m. Sections 1–3 below give a simpler standalone proof of sharp order; §4 proves the leading constant. Exact-title/arXiv-number, author-topic, Diderot and TruReTuring searches surfaced the source and unrelated results, no prior sharp rate or constant.

## 1. Excedance queue encoding

Complement the values of the bounded-jump 123-avoider to get a 321-avoider σ with the same jump bound. An excedance is a position i with σ(i)>i. Both its excedance and its nonexcedance subsequences are increasing. If i<j are excedances in an inversion, σ(i)>σ(j)>j, then at least one value ≤j is missing from the first j positions and gives a later third point of a 321. If i<j are nonexcedances in an inversion, σ(j)<σ(i)≤i; among i−1 earlier positions not all can be below σ(i) since σ(j) is below it and lies later. A larger earlier point gives 321. Conversely the union of two increasing subsequences avoids 321.

Write a_i=1 iff i is an excedance position, b_i=1 iff i is an excedance value. Pair the 1s by rank and separately the 0s by rank; both subsequences increasing means this recovers σ uniquely. Let A(t),B(t) be prefix sums, H_t=A(t)−B(t). We have H_0=H_n=0 and H_t≥0 throughout, and b_t=1 requires H_{t−1}≥1 since its corresponding 1 of a must be strictly earlier. Conversely these word-pair conditions give a valid 321-avoider: the required earlier matching for each b-one follows from H_{t−1}≥1, and zeros match to a weakly earlier value because #zero(b until t)≥#zero(a until t). Thus this is a bijection.

Under height ceiling h, word pairs form walks on states 0,...,h. The matrix T_h has the two neighboring off-diagonals 1, diagonal 2 except 0 diagonal 1. Steps up/down are (1,0)/(0,1), and stays (0,0),(1,1), latter allowed only at positive height. Let λ_h be its top eigenvalue. By principal submatrix on heights 1..h and entrywise comparison to the all-2 diagonal on 0..h,
```
2+2 cos(pi/(h+1)) <= λ_h <= 2+2 cos(pi/(h+2)).
```
Both comparisons use the tridiagonal sine eigenvector, or the variational characterizations with a nonnegative top eigenvector.

## 2. Upper bound on rho_m (positive lower bound on gap)

Source Theorem 1 proves localization |σ(i)−i|≤m. At cut t, H_t is the number of a-ones already seen whose matched b-ones lie beyond t; each such position lies in {t−m+1,...,t}. Therefore height≤m. The number of all walks from 0 to 0 under ceiling m is at most λ_m^n (by symmetry/operator norm), so rho_m≤λ_m≤2+2cos(pi/(m+2)). Thus 4−rho_m≥2−2cos(pi/(m+2)) ~ π²/m².

## 3. Lower bound on rho_m (matching upper bound on gap)

Let L=floor((m−1)/4) and h=floor(L/4), for L≥8. Count the word-pair paths from 0 to 0 of lengths n=qL staying within [0,h], with the extra rule that in each of the q aligned blocks of length L each of a and b has at least h+1 1s and h+1 0s. Every interval of 2L consecutive indices lying within [n] contains a complete aligned block, so has that many of each symbol. This bounds maximum rank-matching displacement by 2L:
- A 1 at position i whose matched 1 value j>i has remaining queue rank A(i)−B(i)=H_i≤h at time i. If j>i+2L, the interval i+1,...,i+2L exists entirely inside [n] and has ≥h 1s of b, enough to match it, contradiction.
- A b-zero at value j whose matched a-zero position i>j similarly has remaining queue rank (#zeros of b through j)−(#zeros of a through j)=H_j≤h. If i>j+2L, the complete window j+1,...,j+2L exists and has enough zeros of a, contradiction. Other zeros have displacement zero or follow this case.
There is no truncation problem at the beginning or end: a violation supplies the entire window from the earlier endpoint. Consequently |σ(i+1)−σ(i)|≤1+4L≤m and the counted paths inject into the target permutations.

Let G_{uv} count good length-L block paths from height u to v. G is symmetric: reverse the steps and exchange a with b, preserving the four letter frequencies within the required bounds and the restriction at height zero (the down/up reversal changes signs, and a (1,1) stayed at the same positive height). T_h^L−G has nonnegative entries and is symmetric. Each of its row sums is ≤4^L times the probability that one of four binomial counts (zeros or ones of a or b) is ≤h under an unconstrained uniform sequence of pairs. Hoeffding plus a union bound gives an upper bound 4^{L+1}exp(−L/8), because h≤L/4. This bounds the operator norm as well: a symmetric matrix with nonnegative entries has spectral radius at most its maximum row sum. Test the top eigenvector of T_h in the Rayleigh quotient for G:
```
lambda_max(G) >= λ_h^L - 4^{L+1} exp(-L/8).
```
All G entries are strictly positive. For any endpoints u,v, first take the monotone walk of length d=|u−v|≤h. At v pad with return pairs of an up/down step (or down/up if near the top); h≥1 guarantees an available neighboring height. Each pair has one 1 and one 0 in each binary word. If necessary append (0,0). The number of return pairs is floor((L−d)/2)≥floor((L−h)/2)≥h+1 for L≥8. All this stays inside the strip and meets the good rule. Thus (G^q)_{00}^{1/q} tends to its top eigenvalue by Perron–Frobenius, so rho_m≥lambda_max(G)^{1/L} along n=qL. Since h is asymptotic to L/4, λ_h≥4−O(1/L²) and (4/λ_h)^L is bounded. It follows that lambda_max(G)^{1/L}≥λ_h(1−O(exp(−L/8)))≥4−O(1/m²). Together with the upper bound, this proves the stated sharp-order result.

If desired, the Chernoff bound can be proved directly from Markov on exp(s times a centered sum) and cosh(t)≤exp(t²/2), with s chosen so a half-Bernoulli tail at L/4 costs exp(−L/8). Standard references to Hoeffding are also sufficient.

## 4. Matching sharp constants

Set L=floor(sqrt(m)), ε=m^(−1/8), and ε-adjusted balanced blocks: each aligned block of length L is good iff each word a,b contains between (1/2−ε)L and (1/2+ε)L copies of each binary symbol. The bound on a raw bad-block row fraction, uniformly in starting state and height ceiling, is δ_m=4 exp(−2 ε²L) by Hoeffding and a union bound on the four one-sided events. Note εL→∞, εm≫L, L=o(m), and δ_m=o(m^(−K)) for every fixed K. The matrices T_h^L and good kernel G_h have the same reversal-and-swap symmetry proved above, so the symmetric bad kernel T_h^L−G_h has operator norm at most 4^L δ_m. The strip eigenvalue sandwich in §1 gives 4−λ_h ∼ π²/h² as h→∞.

### 4.1. Lower bound on rho_m, yielding limsup gap constant

Let D=floor((m−1)/2) and h_−=floor((1/2−ε)(D−2L)), so h_−∼m/4. Among word-pair paths of length n=qL of height ≤h_−, count those with all q blocks good. Every interval of length D wholly within the indices contains complete aligned blocks covering at least D−2L positions. Hence it contains ≥h_− copies of either symbol in each word. The rank-matching argument in §3 (with D in place of 2L) shows max displacement ≤D, and then jumps ≤1+2D≤m.

For large m the good kernel G_{h_−} has all diagonal and neighboring entries positive. For vertices u,v with |u−v|≤1, take the zero- or one-step monotone path to v, then pad with up/down return pairs at a valid neighboring height and, if necessary, the valid stationary (0,0) letter. In each binary word the count of ones differs from L/2 by at most 1, well below εL. This proves irreducibility and primitivity even though all entries need not be positive (L is smaller than the strip width). Thus its top eigenvalue ν_- is seen in (G_{h_−}^q)_{00}. Rayleigh and the bad norm give ν_-≥λ_{h_−}^L−4^Lδ_m. Since (4/λ_{h_−})^L=exp(O(L/m²))=1+o(1), raising to 1/L yields rho_m≥ν_-^(1/L)≥λ_{h_−}−o(m^−2). This gives limsup m²(4−rho_m)≤16π².

### 4.2. Upper bound on rho_m via sparse bad blocks, yielding liminf gap constant

Count permutations for n=qL, sufficient because the nth-root limit exists. By source localization their queue height never exceeds m, and every σ(i) lies within m of i. Let R=ceil(m/L)+2. Given a word pair, label its exact set B of bad aligned blocks. Call a block damaged if it lies within R blocks of B or is among the first or last R blocks. There are at most (2R+1)|B|+2R damaged blocks. Thus an undamaged block itself is good, and any interval whose endpoints lie within m+1 of an in-block index meets only good blocks.

For an arbitrary position i, let j=σ(i), d_i=|j−i|. If a_i=1 (so j>i), the word b contains **exactly** H_i ones in (i,j], because b through j has A(i) ones by rank matching. If a_i=0 (so j≤i), b contains **exactly** H_i zeros in (j,i], because b-zero rank through j is i−A(i) and b-zero rank through i is i−B(i). This includes fixed points, where H_i=0. For any i in an undamaged block, all complete aligned blocks met by this displacement interval are good. The two boundary pieces have total length <2L and can be crudely bounded as if every letter matched the symbol. Thus
```
H_i <= (1/2+ε) d_i + 2L.
```
The same bound holds in the current block for i+1 whenever both i,i+1 lie in it. There is an adjacent switch a_i≠a_{i+1} **inside** a good block because it contains at least one 0 and 1. At a switch the two matched displacements point to opposite sides of the identity diagonal. Therefore |σ(i+1)−σ(i)| ≥ d_i+d_{i+1}−1 and d_i+d_{i+1}≤m+1. Sum the last displayed bounds to get H_i+H_{i+1}≤(1/2+ε)(m+1)+4L. Since H changes by at most 1 per time step, H_i≤(1/4+ε/2)(m+1)+2L+1. All heights in that block, including the entry height before its first letter, differ from H_i by ≤L. Thus the entire undamaged block stays within heights 0..h_+, h_+=ceil((1/4+ε)m), for large m (εm≫L). This upper confinement is valid regardless of what the other blocks are doing, once their declared good/bad statuses satisfy the local condition.

Fix a subset B of the q block positions with b=|B|. Overcount all valid word pairs with this exact bad-block set by allowing the following transition matrices on heights 0..m: E_m=T_m^L−G_m on B; T_m^L on damaged blocks outside B; and T_{h_+}^L, padded by zeros on the other heights, on undamaged blocks. This is an overcount because the true path from 0 to 0 has each allowed block path in the indicated kernel; omitted per-block and global restrictions can only add choices. Let λ=λ_{h_+}, u=(4/λ)^L≥1. The operator norms of the three kernels are ≤4^Lδ_m, ≤4^L, and ≤λ^L respectively. Consequently the number for fixed B is ≤λ^(Lq) u^((2R+1)b+2R) δ_m^b, by submultiplicativity and norm domination of the (0,0) entry. Summing arbitrary subsets gives ≤λ^(Lq) u^(2R) (1+δ_m u^(2R+1))^q exactly by the binomial identity. Take 1/(qL)th roots and send q→∞ at fixed m:
```
rho_m <= λ (1+δ_m u^(2R+1))^(1/L).
```
Since R L=O(m), u^(2R+1)=exp(O(1/m)); the multiplicative correction is 1+o(m^−2), yielding rho_m≤λ_{h_+}+o(m^−2). As h_+∼m/4, this yields liminf m²(4−rho_m)≥16π². The lower and upper bounds squeeze to the claimed leading equivalent.

Why the factor 16: a typical half-density queue crossing at height H needs about 2H value steps per matched endpoint. A switch between the two increasing subsequences then jumps across a typical span about 4H. The entropy-maximizing strip ceiling is asymptotically m/4, and the tridiagonal strip gap is π²/(m/4)². This description is intuition only; the good/bad kernel argument above rigorously bounds the rare local density variations.


## 5. Quantified remainder

The same argument yields
```
4 - rho_m = 16 pi²/m² + O(sqrt(log m)/m^(5/2)).
```
Instead of the tiny aligned blocks in §4, use L=m and set w=ceil(2 sqrt(m log m)). A length-m block is good when **every contiguous subinterval wholly within it** has in each binary word a 1-count within w of half its length (then 0-count likewise). This rule is invariant under reversal and swap. Hoeffding on each interval and a union bound over two words, two directions of deviation, and at most m² intervals gives uniform raw bad fraction δ≤4m² exp(−2w²/m)≤4m^(−6). The same symmetric bad-kernel norm applies.

Any interval of length at most m meets at most two aligned blocks. For all-good words its 0-count and 1-count therefore differ from half its length by at most 2w. With D=floor((m−1)/2), h_−=floor(D/2−2w), the same rank-matching argument proves displacement ≤D, preserving all bounded jumps. The good block kernel on [0,h_−] is again primitive. For neighboring or equal starting/ending heights, take at most one monotone step, followed by return pairs up/down at the final height and at most one stationary (0,0) step. In each word the middle sequence alternates and each end contributes at most one stray letter. Every subinterval differs from half its length by at most 3/2; it is good once w≥2.

For upper confinement, mark a block damaged within two blocks of any bad block or at the first or last two positions. In an undamaged block each displacement interval (length ≤m by localization) meets only good blocks. The exact rank argument gives H_i≤d_i/2+2w. At every adjacent switch internal to this block, H_i+H_{i+1}≤(m+1)/2+4w and hence H_i≤(m+1)/4+2w+1/2. Each constant run of the a-word inside a good block has length at most 2w, since an all-one or all-zero interval of length s gives a discrepancy s/2. For large m the block length exceeds 2w, so every cut, including entry and exit cuts, is within 2w+1 of some switch in the same block. Height varies by at most this distance. Thus every undamaged block is confined by h_+=ceil(m/4+4w+2). Repeat the product-norm bound in §4.2 with R=2, L=m and this δ. Both upper and lower spectral errors are O(m^(−6)) or smaller since (4/λ_{h±})^m=1+O(1/m). Finally h_±=m/4+O(w) and the tridiagonal sandwich gives 4−λ_{h±}=π²/h_±²+O(h_±^(−3))=16π²/m²+O(w/m³), which proves the displayed remainder. This is a bound, not a second-order asymptotic coefficient.
