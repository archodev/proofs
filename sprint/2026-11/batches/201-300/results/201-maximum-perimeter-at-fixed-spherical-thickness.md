# Maximum perimeter at fixed spherical thickness

**Source:** [Original problem](https://www.impan.pl/shop/en/publication/transaction/download/product/86812).

**Complete affirmative answer.** For every \(0<w<\pi/2\), any reduced spherical convex polygon \(V\) of thickness \(w\) has perimeter at most
\[
6\arccos\!\left(\frac{\cos w+\sqrt{8+\cos^2 w}}4\right),
\]
with equality if and only if \(V\) is the regular spherical triangle of thickness \(w\). This is over *all* vertex counts. It is not the separately answered minimum-at-fixed-\(n\) part.

**Exact source/priority.** Lassak, *Reduced spherical polygons*, Colloq. Math. 138 (2015), 205–216, last paragraph, https://doi.org/10.4064/CM138-2-5 (open author PDF https://www.impan.pl/shop/en/publication/transaction/download/product/86812), and *Spherical geometry: a survey on width and thickness of convex bodies*, Problem 5 first two questions https://arxiv.org/html/2012.13652v3#S8 . Chang–Liu–Su, https://doi.org/10.1007/s00025-020-01263-8, address the endpoint \(w=\pi/2\); Liu–Chang https://arxiv.org/html/2204.06317v1 addresses the fixed-at-most-\(n\) minimum and the maximum **diameter**, not maximum perimeter. Their exact Theorem 4.3 is used below; it is important not to invoke the weaker old Lassak bound as sharp. Targeted searches on the exact perimeter-maximum value, uniqueness, and authors found no result for \(0<w<\pi/2\) other than the conjectural formulation, including searching the 2025 Lassak reducedness characterizations arXiv:2509.12427 and the accessible 2026 Liu–Chang listing. The new step is the concavity in arm length together with spherical Pál, not a re-statement of either earlier theorem.

## Proof

Let \(n=2k+1\) and write \(v_i\) in cyclic order. Lassak's reduced odd-gon characterization (2015 Theorem 3.2, or Liu–Chang Lemma 2.1) says that the perpendicular foot \(t_i\) from \(v_i\) lies in the relative interior of the opposite edge \([v_{i+k},v_{i+k+1}]\), and \(d(v_i,t_i)=w\). Put \(j=i+k+1\) and let \(o_i\) be the interior crossing of the two thickness chords \([v_i,t_i]\) and \([v_j,t_j]\). Their boundary endpoints alternate, and \(t_j\) lies on the forward incident edge \([v_i,v_{i+1}]\). The two right triangles \([v_i,t_j,o_i]\) and \([v_j,t_i,o_i]\) are congruent (Lassak Corollaries 3.6–3.7 and Liu–Chang Lemma 2.5). Put
\[
a_i=d(v_i,t_j)=d(v_j,t_i),\quad
b_i=d(o_i,t_j)=d(o_i,t_i),\quad
\alpha_i=\angle t_jv_io_i=\angle t_iv_jo_i.
\]
The hypotenuse of either of these right triangles has length \(w-b_i\), since the two pieces of each thickness chord sum to \(w\) and the matching short pieces have equal length. The \(n\) butterflies account for each half-edge of \(V\) (each edge has exactly one foot): forward piece \([v_i,t_j]\) at vertex \(v_i\), and the matched backward half-edge \([v_j,t_i]\) at vertex \(v_j\). Thus
\[
P(V)=2\sum_i a_i.
\]
Similarly, the interior angle of \(V\) at \(v_i\) splits at its altitude into its forward angle \(\alpha_i\) and the backward angle supplied by the butterfly whose terminal vertex is \(v_i\); summing gives total interior angle \(2\sum_i\alpha_i\). By Girard's formula, with \(\theta_i=\pi/2-\alpha_i\),
\[
\sum_i\theta_i=\pi-\frac{\operatorname{area}(V)}2.
\]

Put \(C=\cos w,\ S=\sin w\). Right spherical trigonometry in the butterfly gives
\[
\cos a_i=\frac{\cos(w-b_i)}{\cos b_i}=C+S\tan b_i,\qquad
\tan\alpha_i=\frac{\tan b_i}{\sin a_i}.
\]
The second formula also follows immediately by choosing the right-angle vertex as \((1,0,0)\), and the other vertices as \((\cos a_i,\sin a_i,0)\), \((\cos b_i,0,\sin b_i)\), and projecting the outgoing directions to the tangent plane of the first of these two. Therefore
\[
\theta_i=\theta(a_i),\qquad
\theta(a)=\arctan\left(\frac{S\sin a}{\cos a-C}\right).
\]
All \(a_i\) lie in \(0<a_i<w\), because an interior crossing gives \(0<b_i<w\) and \(\cos a_i=C+S\tan b_i>C\). In this range \(\theta(0)=0\) by continuity, and
\[
\theta'(a)
=\frac{S(1-C\cos a)}{(\cos a-C)^2+S^2\sin^2a}
=\frac{S}{1-C\cos a},
\qquad
\theta''(a)=-\frac{SC\sin a}{(1-C\cos a)^2}<0.
\]
This identifies the correct linear-budget variable: \(\theta\) is strictly concave in the arm length, whereas the acute butterfly intersection angles generally do NOT sum to \(\pi\) on the sphere.

Let \(T\) be the regular triangle of thickness \(w\). Write \(2a_*\) for its side length, with
\[
a_*=\arccos\!\left(\frac{C+\sqrt{C^2+8}}4\right),
\qquad
\cos(2a_*)=C\cos a_*.
\]
This right-triangle relation follows by dropping its altitude to the midpoint of one side. Every \(a_i\le a_*\): the right triangle \([v_i,t_i,v_j]\) gives \(\cos d(v_i,v_j)=C\cos a_i\), while Liu–Chang Theorem 4.3 gives \(\operatorname{diam}(V)\le d(v_1,v_2)\) of \(T\), namely \(2a_*\). This comparison uses exact sharp diameter (and is also equivalent to their statement \(\alpha_i\ge\alpha(T)\) in Lemma 2.9). Set \(\theta_*=\theta(a_*)>0\). Concavity and \(\theta(0)=0\) give
\[
a_i\le \frac{a_*}{\theta_*}\theta_i.
\]

Finally the spherical Pál theorem of Bezdek–Blekherman, *Danzer–Grünbaum's theorem revisited*, https://doi.org/10.1023/A:1004878520642 (the exact statement and equality reproduced by Freyer–Sagmeister, *The isominwidth problem on the 2-sphere*, 2026 Theorem 1.1 and §3.1, https://doi.org/10.1112/mtk.70069), says \(\operatorname{area}(V)\ge\operatorname{area}(T)\) for this fixed spherical lune thickness \(w\le\pi/2\), uniquely up to congruence. Applying the angle-budget identity to \(T\) gives \(\pi-\operatorname{area}(T)/2=3\theta_*\). Hence
\[
P(V)=2\sum_i a_i
\le \frac{2a_*}{\theta_*}\left(\pi-\frac{\operatorname{area}(V)}2\right)
\le \frac{2a_*}{\theta_*}\left(\pi-\frac{\operatorname{area}(T)}2\right)
=6a_*.
\]
If \(V\) attains equality, it has the same area as \(T\), hence is congruent by spherical Pál. Alternatively, the strict inequality in the diameter theorem for every nontriangle makes all positive arm lengths less than \(a_*\), and strict concavity gives strictness. The regular triangle is reduced by Lassak Corollary 3.3, so it attains the estimate.

For a visual proof explanation use one butterfly with its two matched boundary arm lengths, then a single graph of the concave function \(\theta(a)\) above its chord from \((0,0)\) to \((a_*,\theta_*)\). The proof must retain the spherical Pál area input; merely bounding the individual butterfly acute angles and replacing their sum by the Euclidean \(\pi\) would be invalid.

**Thesis priority follow-up.** The publicly indexed English abstract of C. Liu's 2023 dissertation, *Reduced Spherical Convex Polygons and Related Problems*, https://globethesis.com/?t=1520306848457854, initially lists all four Lassak questions. It then explicitly says Chapter 2 confirms only three for \(w<\pi/2\), while Chapter 3 confirms all four for \(w=\pi/2\). Liu–Chang's accessible exact primary paper https://arxiv.org/abs/2204.06317 supplies the minimum, and Liu–Chang–Su's https://arxiv.org/abs/2009.13268 supplies both area conjectures for sub-endpoint thickness: these account for the thesis's three. The thesis abstract does not enumerate identities by chapter and the full text was not available in this search; it does not indicate a fourth sub-endpoint result. Do not construe its initial sentence as an unrestricted earlier proof.

**Nondegeneracy and indexing.** For each edge \([v_\ell,v_{\ell+1}]\) there is exactly one assigned perpendicular foot, \(t_{\ell+k+1}\), and it lies strictly inside by the strict-thickness characterization. Thus neither piece used in perimeter sum has zero length. For \(j=i+k+1\), the reverse-indexed butterfly \(i-k-1\) has \(v_i\) as terminal endpoint and supplies its backward interior-angle contribution through congruence. Both altitude chords cross in their relative interiors because all four endpoint positions alternate strictly (feet are nonvertices). Every \(\theta_i\) is strictly between \(0\) and \(\pi/2\). The use of \(a=0\) is only the continuous concavity endpoint and does not add degenerate polygons or equality cases.
