# Exact optimal turning-chain rank patterns for four and five points

**Source:** [Original problem](https://mathoverflow.net/questions/442949/what-sequence-maximizes-the-final-distance).

**The two explicitly conjectured values are proved: \(a_4=3\) and \(a_5=6\).** Below are structural constraints valid for every \(n\), an explicit exhaustive optimization algorithm with at most \(2\binom{2n-6}{n-3}\) candidate rank pairs, an analytic upper proof for both small values, and exact strict attainment witnesses. This is not an exact formula for all \(a_n\).

Primary: [Arthur Queiroz Moura, MO 442949 (2023)](https://mathoverflow.net/questions/442949/what-sequence-maximizes-the-final-distance), attributing problem to Ronaldo Garcia. The linked [author's sampled list](https://pastebin.com/raw/tX7NjmwQ) and Claude Chaunier's comments give empirical lower patterns and qualitative observations; they did not prove upper bounds. The [2012 MSE thread](https://math.stackexchange.com/questions/221764/what-is-the-sequence-that-maximizes-this-distance) has MvG's prior projection-sorting algorithm for fixed angle orders (credit that part). The [2012 MO thread](https://mathoverflow.net/questions/117370/what-is-the-sequence-that-maximizes-this-distance) uses prescribed lengths \(1,\ldots,n\) and does not give these counts. Exact title, number, named-author, and key-phrase searches found no earlier proof of the two stated values. Distinct positive lengths, distinct positive turns, total turn at most \(\pi/2\); ranks are zero-based and simultaneous reversal is identified, as in source. A pattern counts if it maximizes for some allowed data; the nine witnesses below are strict modulo reversal.

## Structure for all sizes

Write the ordered segment directions as \(\theta_1<\cdots<\theta_n\), with \(\theta_1=0\) and each gap an input turn. Let \(Z=\sum_i l_i e^{i\theta_i}\) and \(\phi=\arg Z\) at an optimum. For \(n\ge2\), \(\phi\) is strictly inside the arc of directions because all lengths are positive and the arc has width at most \(\pi/2\). We may optimize the projection onto the original unit direction \(e^{i\phi}\); a strictly improved projection gives a strictly larger norm. Also if a move preserves projection but changes the vector, its nonzero perpendicular component makes the norm strictly larger.

* **Projection ranking.** Swapping two lengths forces longer lengths to lie strictly closer to \(\phi\); equality of projections for distinct directions would change the resultant while preserving its projection. Thus the lengths are unimodal with a peak, and among sorted positions \(i<j\),
\[
 l_i<l_j \iff \phi>(\theta_i+\theta_j)/2.
\]
* **The two shortest lengths are the endpoints.** The minimum is at an endpoint by projection ranking; reverse so it is at the left. If the second minimum is not the right endpoint, it is at position 2 because the farthest point of the remaining angular interval is at one of its endpoints. Its distance \(x=\phi-\theta_2\) is larger than the distance \(y=\theta_n-\phi\) of the right endpoint (and in particular \(\theta_2<\phi\)). Remove the minimum segment and its incident gap \(a=\theta_2-\theta_1\), and reattach both at the right; all remaining directions stay fixed by letting \(\theta_2\) be the new starting direction. The distance of the minimum segment from \(\phi\) falls from \(x+a\) to \(y+a\), with both in \([0,\pi/2]\). Strict projection improvement is a contradiction.
* **Turn valley and exact adjacent rank rule.** Swapping adjacent gaps \(\alpha_i,\alpha_{i+1}\) changes only direction \(\theta_{i+1}\). The two possible middle directions have midpoint \((\theta_i+\theta_{i+2})/2\); their projection tie would again give a strictly improved norm after the swap. Hence
\[
 \alpha_i>\alpha_{i+1}\iff \phi>(\theta_i+\theta_{i+2})/2\iff l_i<l_{i+2}.
\]
The midpoints increase along the chain, so the turns strictly decrease to their minimum and then strictly increase. The minimum turn is exactly between the longest and second-longest segments: the peak's larger immediate neighbor is the second longest by unimodality, and the displayed local rule chooses the smaller gap on precisely this side.

This also proves the source's decreasing-length “naive never” claim for \(n\ge3\): a decreasing chain places its two shortest lengths at one end rather than at opposite endpoints (or simply swap its first two lengths, bringing the longest closer to all other directions). We do not count this elementary consequence separately.

**Uniform algorithmic upper bound.** For \(n\ge4\), normalize endpoint ranks 0 on the left and 1 on the right. Split the \(n-3\) remaining nonpeak ranks between the peak's left and right; within each side their order is forced. Of these candidates, group by the side of rank \(n-2\). If it is left and \(j\) other internal ranks are left, choose them in \(\binom{n-4}{j}\) ways and choose \(\binom{n-2}{j+1}\) sets of larger angle ranks to the left of the minimum turn. The same factor arises if rank \(n-2\) is right and \(j\) other internal ranks are left. The two sides of the valley have forced order. Vandermonde's identity gives the exact number of these candidate templates as
\[
 2\sum_{j=0}^{n-4}\binom{n-4}{j}\binom{n-2}{j+1}
 =2\binom{2n-6}{n-3}.
\]
This is an upper bound on \(a_n\), not an equality, and an exact solver for any given input by checking all these candidates, with \(O(n\binom{2n-6}{n-3})\) arithmetic/trig operations.

## Screening the small values

Write lengths and turns as strings of ranks, and put physical lengths \(p<q<\cdots\), with the ends \(p,q\) after reversal.

* At \(n=4\) internal ranks are 2,3 in either order and the middle gap is smallest. In length pattern \(0321\), projection ranking gives \(T/2<\phi<(\theta_2+\theta_3)/2\), where \(T\) is total turn. For ordered gaps \(A,B,C\) this forces \(C<A\). The surviving three pairs are \(0231\mid102\), \(0231\mid201\), \(0321\mid201\).
* At \(n=5\) name the physical gaps \(A,B,C,D\) left to right. The only possible length strings are \(02341,02431,03421,04321\). For the first two, the local rule requires \(A>B>C<D\). For \(02341\), ranking the third and fourth directions and then the second and last gives \((\theta_3+\theta_4)/2<\phi<(\theta_2+\theta_5)/2\), hence \(B<D\); its turn patterns are \(2103\) and \(3102\). For \(02431\), the three valley turn patterns are \(2103,3102,3201\). For \(03421\) and \(04321\) the rule gives \(A>B<C<D\). In both, \(l_2>l_4\) and the endpoint ranks yield \(T/2<\phi<(\theta_2+\theta_4)/2\), so \(D<A\); only \(3012\) remains. It remains to rule out \(02341\mid2103\), done next.

## One decisive five-segment exclusion

The putative losing pattern uses physical lengths \(p,u,v,w,q\), where \(p<q<u<v<w\), and gaps \(A,B,C,D\) with \(D>A>B>C>0\). Let \(T=A+B+C+D\le\pi/2\), \(\delta=D-A>0\), \(e=\delta/2\), \(h=C/2\), \(M=(A+D)/2\), \(R=M+h\). All the single-angle sine arguments below are between 0 and \(T\), except where a signed difference is expressly shown.

Necessary consequences of two length swaps:
1. \(D<A+B+C\), thus \(\delta<B+C\). Otherwise all three interior directions are \(\le T/2\), two strictly below, and their combined vector would make swapping endpoint lengths \(p,q\) strictly advantageous. The endpoint-only contribution is invariant, and the interaction with the interior is larger when the larger endpoint length is placed closer to the interior resultant.
2. From comparing \(v,w\) with their swap, holding gaps fixed, we must have
\[
 q\sin(D+h)\ge p\sin(A+B+h)+u\sin(B+h). \tag{1}
\]
Indeed in coordinates with \(w\) at angle 0, \(v\) at \(-C\), the external lengths \(p,u,q\) have angles \(-A-B-C,-B-C,D\). Their signed perpendicular projection on the centered direction \(-h\) must be nonnegative to prefer the longer \(w\) on the right. This follows by expanding the norm-square difference and cancelling the \(v,w\) block norm. We need only the weak inequality.
Also \(\sin(B+h)>2\sin h\) throughout: \(B>2h\), while \(h<\pi/6\) and \(\sin(3h)=3\sin h-4\sin^3h>2\sin h\).

**Case \(\delta\ge B\).** Use competitor lengths \(p,v,w,u,q\), gaps \(D,C,B,A\), i.e. \(03421\mid3012\). Write \(L=(A+D+B)/2\), \(K_3=q\sin L-p\sin(L+C)\), \(J_3=q\sin(L+C)-p\sin L\), and \(r=w-v>0\). Directly from \(\sum_{i<j}l_il_j\cos(\theta_j-\theta_i)\), the competitor's score gain, divided by 2, is
\[
 u(q-p)[\cos A-\cos(B+C+D)]
 +2ur\sin h\sin(B+h)
 +2\sin((\delta-B)/2)\,[rK_3+v(K_3+J_3)] . \tag{2}
\]
For replay of this comparison, anchor both at the \(w\)-direction 0. In the original, the directions of \((p,u,v,w,q)\) are \((-A-B-C,-B-C,-C,0,D)\); in the competitor they are \((-D-C,B,-C,0,A+B)\). The \(p,u\) term pairs with \(u,q\); \(u,v\) pairs with \(u,w\); the \(p,q\) and \(v,w\) terms cancel. The other four terms yield the final sine expression in (2). Its first term is positive. Further,
\[
 K_3\ge-2p\sin h,\quad K_3+J_3=(q-p)[\sin L+\sin(L+C)]>0,\quad
 0\le\sin((\delta-B)/2)<\sin h .
\]
Thus the second term strictly exceeds the magnitude of a potentially negative \(rK_3\) contribution, because \(u>p\) and \(\sin(B+h)>2\sin h\). This proves a strict gain.

**Case \(0<\delta<B\).** Let \(K=q\sin R-p\sin(R+B)\). It is positive from (1). In detail, \(u>q\) implies \(q[\sin(D+h)-\sin(B+h)]>p\sin(A+B+h)\); the square bracket is positive. Set \(D+h=R+e\) and \(A+B+h=R+B-e\). Cross-multiplying the comparison of this lower bound on \(q/p\) with \(\sin(R+B)/\sin R\), the relevant difference in numerators is
\[
 \sin(R+B-e)\sin R-\sin(R+B)[\sin(R+e)-\sin(B+h)]
 =\sin(R+B)\sin(B+h)-\sin e\sin(2R+B)>0.
\]
The sign follows by \(\sin(2R+B)/\sin(R+B)<2\cos(B/2)\) (expand the double angle at \(R+B/2\), use increasing sine), and \(e<B/2\), which bounds the subtracted factor after division by \(\sin(R+B)\) by \(\sin B<\sin(B+h)\).

If swapping only \(A,D\) improves the score, we are done. Otherwise put \(K_0=q\sin M-p\sin(M+B+C)\); we must have \(K_0<0\). Indeed rotating the three interior directions by \(\delta\), holding endpoints fixed, makes the gain divided by \(4\sin e\) the sum of interior-length weights times \(q\sin(M+B+C-s)-p\sin(M+s)\), for offsets \(s=0,B,B+C\). Every such bracket is at least \(K_0\), and the first is strictly greater. Consequently \(p/q>\sin M/\sin(M+B+C)\) and
\[
 K/q<\frac{\sin h\sin(2R+B)}{\sin(M+B+C)}<2\sin h ,
\]
where the first inequality uses \(\sin R\sin(M+B+C)-\sin(R+B)\sin M=\sin h\sin(2R+B)\), and the second uses \(2R+B=T\) and \(M+B+C>T/2\).

Now try competitor lengths \(p,u,w,v,q\), gaps \(D,B,C,A\), i.e. \(02431\mid3102\). The score gain divided by 2 is
\[
\begin{aligned}
 &2ur\sin h\sin(B+h)\\
 &+u\{q[\cos(A+B+C)-\cos(D+B+C)]-p[\cos A-\cos D]\}\\
 &+4vK\sin e\cos h+2rK\sin(e-h). \tag{3}
\end{aligned}
\]
Its directions in the order \((p,u,v,w,q)\) anchored at \(w\) are \((-D-B,-B,C,0,A+C)\); comparison with the previous original table verifies (3). In particular the \(p,v/q,v\) paired terms give \(2vK\sin(e+h)\), and \(p,w/q,w\) give \(2wK\sin(e-h)\), which sum to the final terms shown. The middle brace is strictly positive: the cosine drop from \(A+B+C\) to \(D+B+C\) is bigger than that from \(A\) to \(D\), by the increasing sine derivative magnitude and total turn bound, and \(q>p\). The final term is nonnegative for \(e\ge h\). For \(e<h\) its negative magnitude is smaller than the first term because \(K<2q\sin h<u\sin(B+h)\) and \(\sin(h-e)<\sin h\). This again proves a strict gain. The unwanted seventh candidate is impossible, even as a tied optimum.

## Strict integer/rational witnesses and exact replay

Each row gives the rank pair, increasing lengths, and increasing integers \(h_i\) for \(\tan(\alpha_i/2)=h_i/100\). All \(\sum\alpha_i<2\sum h_i/100<1.5<\pi/2\); the \(h_i\) label ranks correctly. The final column gives the gap between the largest and second largest squared norms after multiplication by \(D_*^2\), where \(D_*=\prod_i(10000+h_i^2)\).

| ranks | lengths | \(h_i\) | exact scaled gap |
|---|---|---|---:|
| 0231/102 | 6,7,9,35 | 14,15,18 | 3014877554147962368000000 |
| 0231/201 | 1,15,16,40 | 11,13,18 | 1441324714334137052160000 |
| 0321/201 | 6,7,9,26 | 5,6,19 | 1904437325667033612000000 |
| 02341/3102 | 1,17,18,21,40 | 4,5,18,19 | 857007359352974059115418624000000 |
| 02431/2103 | 7,8,10,21,38 | 3,14,15,19 | 754003863001681549974945228000000 |
| 02431/3102 | 1,6,13,15,39 | 7,13,16,19 | 883529616695537152699637760000000 |
| 02431/3201 | 1,13,14,15,39 | 13,17,18,19 | 55888892386642596697960527360000 |
| 03421/3012 | 11,12,16,21,35 | 6,8,9,19 | 728850201181151113856567193600000 |
| 04321/3012 | 7,9,10,12,36 | 1,2,3,18 | 58504918489363209406993676656640 |

The full witness audit was run in JS BigInt, without restricting to the candidate template (72 and 1440 arrangements modulo reversal, respectively). Independent portable Python 3 replay for any row:

```python
from itertools import permutations
from math import prod

def witness(lengths, h):
    n = len(lengths)
    rotations = [(10000-x*x,200*x,10000+x*x) for x in h]
    scale = prod(r[2] for r in rotations)
    result = []
    for L in permutations(range(n)):
        if L[0] > L[-1]:      # exactly one simultaneous-reversal representative
            continue
        for A in permutations(range(n-1)):
            x = y = 0
            u, v, den = 1, 0, 1
            for t, k in enumerate(L):
                fac = lengths[k] * (scale//den)
                x, y = x+fac*u, y+fac*v
                if t < n-1:
                    a,b,c = rotations[A[t]]
                    u,v,den = u*a-v*b, u*b+v*a, den*c
            result.append((x*x+y*y, L, A))
    result.sort(reverse=True)
    val, L, A = result[0]
    return (''.join(map(str,L)), ''.join(map(str,A)), val-result[1][0], len(result))
```
The prefix product tracks \(e^{i\theta_t}\) exactly using rational rotations; the quotient \(\mathrm{scale}/\mathrm{den}\) is integral because every chosen angle appears once. Sort integer norm-squares; a positive first-minus-second gap proves strictness against all other arrangements. Together with the analytic exclusion and screening this establishes the two conjectured values, not merely sampled lower bounds.


### Faster exact fixed-input solver

There are \(2^{n-2}\) valley turn orders (choose which of the \(n-2\) nonminimum ranks goes on its decreasing side), and only half up to simultaneous reversal for \(n\ge3\). For any such order, use MvG's projection strategy in explicit sweep form: sort the \(\binom n2\) midpoints \((\theta_i+\theta_j)/2\). At \(\phi=\theta_1\) lengths must be assigned in descending order; as \(\phi\) passes a midpoint precisely the two relevant directional projections exchange order. Each such pair is an adjacent pair in their sorted projected values; at a simultaneous crossing the tied pairs are disjoint (there is no third angle at the same nonzero angular distance), so perform them as a batch. Maintain the complex resultant by two changed contributions per swap. No maximizing arrangement is at a projection tie, by the strict improvement argument, so every fixed-order optimum is scored in the sweep. This gives an exact \(O(2^n n^2\log n)\) arithmetic/trig algorithm for the overall optimum, combining the proved angle valley with the credited prior projection idea. It does not count all attainable rank patterns.
