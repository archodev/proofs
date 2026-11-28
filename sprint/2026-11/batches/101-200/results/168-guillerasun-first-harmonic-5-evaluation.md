# Guillera–Sun first-harmonic ζ(5) evaluation

**Primary source:** [Original problem](https://arxiv.org/html/2603.29973v3#S3).

**Verified scope:** C3.11 (3.15), also MO487665 Identity 6: the exact value is 93ζ(5)/2+π⁴ log 2; one result.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

---

# Sun Conjecture 3.11 (v3): first derivative of Guillera's inverse-binomial series

**Complete proof by combining prior identities; novelty limited to the exact extraction and combination.** The target is [Sun, arXiv:2603.29973v3 §3, Conjecture 3.11, (3.15)](https://arxiv.org/html/2603.29973v3#S3), not the differently numbered v1. Write \(P(x)=21x^3-22x^2+8x-1\), \(H_0=0\), and
\[
 S=\sum_{k\ge1}\frac{256^k}{k^7\binom{2k}{k}^7}
 \bigl[14P(k)(H_{2k-1}-H_{k-1})-P'(k)\bigr].
\]
We prove \(S=\frac{93}{2}\zeta(5)+\pi^4\log2\).

**Priority.** The same conjectural formula already appears in [Deyi Chen's February 14, 2025 MathOverflow update, Q487665 Identity 6](https://mathoverflow.net/questions/487665/some-series-related-to-zeta5-zeta7-zeta9-zeta11-zeta13), also in his comment on Q486518, but that page gives no proof. The equivalence follows by dividing by two, using \(180\zeta(4)=2\pi^4\), \(H_{2k-1}-H_{k-1}=H_{2k}-H_k+1/(2k)\), and \(7P(k)/k-P'(k)=(2k-1)(42k^2-34k+7)/k\). Targeted searches of both exact postings, author/source formula, and keywords found no printed exact proof. The proof below invokes Au's genuinely stronger parameter identity and his separate weight-five evaluation; it should be described as a consequence of those old results rather than as a new hypergeometric evaluation.

## Use the finite part of Au's parameter identity

In [Kam Cheong Au, arXiv:2312.14051, Example XI, equation (4.4)](https://arxiv.org/html/2312.14051#S4), let \(B(a)\) be the first sum on the left, including the coefficient −32. Set
\[
\begin{aligned}
C(a)&=\sum_{j\ge0}\frac{3a+2j+1}{(4a+2j+1)^3}
 \frac{(a+1/2)_j^3(a+1)_j}{(2a+1/2)_j^3(2a+1)_j},\\
D(a)&=\frac{\Gamma(1/2-a)\Gamma(2a+1/2)^4\Gamma(2a+1)}
 {\Gamma(a+1/2)\Gamma(a+1)^4\Gamma(4a+1)},\\
A(a)&=\sum_{k\ge1}2^{-6k}\left(\frac{(2a+1)_k}{(2a+1/2)_k}\right)^7
 \frac{P(k+2a)}{(k+2a)^7}.
\end{aligned}
\]
The right side of Au's (4.4) is \(-8A(a)/a\) after duplication of \((4a+1)_{2k}=2^{2k}(2a+1/2)_k(2a+1)_k\); its cubic is precisely \(P(k+2a)\). The left side is \(B(a)-8D(a)C(a)/a\). Thus
\[
 A(a)=D(a)C(a)-\frac a8B(a).
\]
Every series here is holomorphic in a small disk around zero: the summands of B are uniformly \(O(j^{-3})\) by the gamma-ratio asymptotic (Pochhammer product quotient \(O(j^2)\), rational factor \(O(j^{-5})\)); those of C are \(O(j^{-2-4\Re a})\); and A converges geometrically locally. Hence the constant and derivative extractions and termwise differentiation are valid.

The Pochhammer logarithmic derivative in A is \(28(H_k-H_{2k})\) at zero; the factor \((k+2a)^{-7}\) adds \(-14/k\). Together these are \(-28(H_{2k-1}-H_{k-1})\). The multiplier derivative is \(2P'(k)\), and \(2^{-6k}((1)_k/(1/2)_k)^7=256^k/\binom{2k}{k}^7\). Therefore \(A'(0)=-2S\).

## Exact boundary values and cancellation

Directly \(D(0)=\pi^2\), \(C(0)=\pi^2/8\), and
\[
D'(0)=D(0)\,6[\psi(1/2)-\psi(1)]=-12\pi^2\log2.
\]

At zero, the first sum of Au (4.4) becomes
\[
 B(0)=\sum_{j\ge0}\frac{32(4j+3)}{(j+1)(2j+1)^5}
        \frac{(1)_j^4}{(1/2)_j^4}.
\]
Putting \(k=j+1\) and shifting Pochhammers gives
\[
 \frac{B(0)}8=\sum_{k\ge1}\frac{(1)_k^4}{(1/2)_k^4}
 \frac{4k-1}{4k^5(2k-1)}
 =93\zeta(5)-7\pi^2\zeta(3).
\]
The last equality is the closing displayed evaluation of Au's Example XV in the same article, also quoted in Example X.

To differentiate C, write \(O_j=\sum_{r=1}^j(2r-1)^{-1}\). Its summand derivative at zero is
\[
 -\frac9{(2j+1)^3}-\frac{6O_j+H_j}{(2j+1)^2}.
\]
Put \(U=\sum_{j\ge0}O_j/(2j+1)^2\), \(V=\sum_{j\ge0}H_j/(2j+1)^2\). In Hoffman's descending-index convention, \(U=t(2,1)=t(2)\log2-t(3)/2=\pi^2\log2/8-7\zeta(3)/16\), by [Hoffman, *An odd variant of multiple zeta values*, (1.8)](https://archive.intlpress.com/site/pub/files/_fulltext/journals/cntp/2019/0013/0003/CNTP-2019-0013-0003-a002.pdf). Since \(H_{2j}=O_j+H_j/2\), the classical linear Euler identities \(\sum_{m\ge1}H_m/m^2=2\zeta(3)\) and \(\sum_{m\ge1}(-1)^{m-1}H_m/m^2=5\zeta(3)/8\) give
\[
 U+V/2
 =\sum_{m\text{ odd}}\frac{H_{m-1}}{m^2}
 =\frac{2+5/8}{2}\zeta(3)-\frac78\zeta(3)=\frac7{16}\zeta(3).
\]
For the alternating input see [Flajolet–Salvy, *Euler sums and contour integral representations*, §7](https://algo.inria.fr/flajolet/Publications/FlSa98.pdf), also explicitly recorded in [Xu–Cheng, *Some results on Euler sums*, (3.8)](https://repozytorium.amu.edu.pl/server/api/core/bitstreams/a01016ab-32a5-4fe9-a155-5bbe96fcb329/content).
It follows that
\[
 C'(0)=-\frac{63}{8}\zeta(3)-(6U+V)
 =-7\zeta(3)-\frac{\pi^2}{2}\log2.
\]
Finally,
\[
 A'(0)=D(0)C'(0)+D'(0)C(0)-B(0)/8
 =-93\zeta(5)-2\pi^4\log2.
\]
Together with \(A'(0)=-2S\), this proves the exact conjecture (3.15).

**Printed remark correction.** Sun's Remark 3.11 requires \(\Gamma(2x)^7\), not \(\Gamma(2x)\), in the denominator of its auxiliary \(f(x)=2P(x)256^{x-1}\Gamma(x)^{14}/\Gamma(2x)^7\). Indeed \(k\binom{2k}{k}=2\Gamma(2k)/\Gamma(k)^2\), so that \(f(k)\) is the base summand. With the correction, differentiating f gives \(\sum f'(k)=\pi^4\log2-S=-93\zeta(5)/2\), using the already-known base value \(\pi^4/8\).
