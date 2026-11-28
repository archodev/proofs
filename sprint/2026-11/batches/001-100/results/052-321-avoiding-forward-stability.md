# Sharp forward stability of 321-avoiding permutations

**Primary source:** [original statement](https://arxiv.org/html/2604.02964v2#S7.SS2).

**Scope:** Conj. 7.7(c): E FS=n+(3/4)√(π/2)√n+O(1) and survival function exp(−2z²)(1+2z²) for the scaled offset.

**Replay:** [052-proof-block-1.py](../replay/052-proof-block-1.py). Code blocks below are kept with their original proofs; see the proof for dependencies and arguments.

**Complete proof of Hardt–Hodges–Yin Conjecture 7.7(c)** ([arXiv:2604.02964v2, §7.2](https://arxiv.org/html/2604.02964v2#S7.SS2)). For independently uniform \(u,v\in\operatorname{Av}_n(321)\),
\[
 \mathbb E[\operatorname{FS}(u,v)]
 =n+\frac34\sqrt{\frac{\pi}{2}}\,\sqrt n+O(1).
\]
The exact constant is \(0.9399856029\ldots\in[0.92,0.94]\). The proof supplies the bounded remainder, not only a scaling limit. It also gives the limit law of \((\operatorname{FS}-n)/\sqrt n\), with survival function \(e^{-2z^2}(1+2z^2)\) for \(z\ge0\).

## 1. Encode records by two Bernoulli paths

In a 321-avoider the nonrecord entries must increase: an inversion between two nonrecords, preceded by a larger witness for the first, would give a 321 pattern. The record entries always increase. Write the record positions as \(1=p_1<\cdots<p_{r+1}\) and values as \(v_1<\cdots<v_{r+1}=n\). For \(i\le r\), put \(D_i=p_{i+1}-1\) and \(A_i=v_i\). The first \(D_i\) entries are at most \(A_i\), so \(D_i\le A_i\). Conversely, any two equal-sized subsets \(D,A\subseteq[n-1]\), listed increasingly and satisfying \(D_i\le A_i\), yield such a permutation. Put the prescribed record entries into those positions and fill the other positions with the unused values increasingly. Up to position \(D_i\) there are \(D_i-i\) nonrecord slots and \(v_i-i\) unused values smaller than \(v_i\), so the filling does not create a record between \(p_i\) and \(p_{i+1}\). The same is automatic after the record \(n\). The two increasing subsequences ensure avoidance. This gives the record-code form of the Krattenthaler bijection (the proof here is direct).

Put \(N=n-1\). Let \(\alpha_j=\mathbf1_{j\in D}\), \(\beta_j=\mathbf1_{j\in A}\) for \(1\le j\le N\), and write \(A_k=\sum_{j\le k}\alpha_j\), \(B_k=\sum_{j\le k}\beta_j\) for the two walks (uppercase walk names now refer to the cumulative indicators, not the earlier subsets). In these variables a uniform permutation is exactly two iid Bernoulli-\(1/2\) increment sequences conditioned on \(A_k\ge B_k\) for all \(k\) and \(A_N=B_N\): those constraints are the ordered-subset inequalities. The record flag at \(j+1\) is \(\alpha_j\), and position 1 is always a record. For the other permutation use an independent copy, with cumulative paths \(C_k,D_k\).

From the source’s (1.2), pad the maximum to all \(1\le i\le n+1\), giving \(\widetilde{\operatorname{FS}}_n\). After subtracting \(n\), the expression maximized is the sum of \(1-\mathrm{rec}_j(u)-\mathrm{rec}_j(v)\) over a suffix. The suffix containing position 1 cannot improve the maximum because that final added summand is \(-1\). Reversal of the pair of length-\(N\) increment sequences together with swapping the two labels preserves the conditioned law; their new nonnegative height at time \(k\) is the old height at \(N-k\). Thus a reversed record indicator sequence has the law of the forward \(\beta\) sequence, and
\[
 \widetilde{\operatorname{FS}}_n-n\ \stackrel d=\ L_N
 :=\max_{0\le k\le N}(k-B_k-D_k).\tag{1}
\]

The padding error has bounded expectation. If \(m=\max(\operatorname{FS}(u),\operatorname{FS}(v))\) in the notation of the source, the padded value is \(\max(\operatorname{FS}(u,v),n)\) and \(\operatorname{FS}(u,v)\ge m\), since at \(i=m+1\) the expression is \(m\), and at later indices it is \(i-1\). The event \(m\le n-j\) means both permutations fix their last \(j\) positions; its probability is \((\mathrm{Cat}_{n-j}/\mathrm{Cat}_n)^2\). For \(1\le j\le n-1\) this is at most \(4^{-j}\), using \(\mathrm{Cat}_{r-1}/\mathrm{Cat}_r=(r+1)/(4r-2)\le1/2\) for \(r\ge2\). Hence \(\mathbb E(\widetilde{\operatorname{FS}}_n-\operatorname{FS})\le1/3\). It suffices to compute \(\mathbb EL_N\) to bounded error.

## 2. A four-path determinant and exact removal of the large terms

For integer \(h\ge0\), complement both increment sequences of the second pair, obtaining paths \(E_k=k-D_k\) and \(F_k=k-C_k\). The conditioning is now \(A\ge B,\ E\ge F\) with pairwise equal endpoints, and \(L_N\le h\) adds \(B+h\ge E\). Let \(H=h+2\). Adding a staircase makes the four walks
\[
 (A_k+H+1,\ B_k+H,\ E_k+1,\ F_k)
\]
strictly ordered at each integer time if and only if all three weak inequalities hold. Their initial heights are \((H+1,H,1,0)\), and the possible final heights with pairwise equal unshifted endpoints are \((x+1,x,y+1,y)\), with \(x-y\ge2\). All walks before conditioning have Bernoulli-\(1/2\) increments, including the complemented pair.

Write \(K_N(d)=2^{-N}\binom{N}{d}\), with zero outside \(0\le d\le N\). Let \(\mathcal D_N(x,y;H)\) be the determinant of \(K_N(t-s)\) with rows the four initial heights \(s\) and columns the four final heights \(t\), each in the stated order. By the standard path-switching determinant, this is the probability of the indicated strictly ordered walks and final positions in the unconditioned model. For clarity, in the determinant expansion pair a collection with a collision with the collection obtained by swapping two path tails at the first collision, using a fixed deterministic tie rule. This preserves its weight and switches endpoint permutation parity. Noncolliding walks cannot exchange their order, since a height difference can change by at most 1 in one step, so the uncanceled permutation is the order-preserving one. The same argument also applies to two paths.

Define
\[
 T_N(d)=K_N(d)^2-K_N(d-1)K_N(d+1),\qquad
 S_N=\sum_dT_N(d)=4^{-N}\mathrm{Cat}_{N+1}.
\]
The two-path determinant gives \(T_N(d)\ge0\) and identifies \(S_N\) as the probability of the conditioning event for one pair. The identity for \(S_N\) follows also from \(\sum_d\binom Nd^2-\sum_d\binom N{d-1}\binom N{d+1}=\binom{2N}N-\binom{2N}{N+2}=\mathrm{Cat}_{N+1}\). Thus the two-pair normalizing probability is \(S_N^2\).

Divide the four rows and columns into their two consecutive pairs. The terms of the determinant in which both top rows use the top columns, and the terms in which both top rows use the bottom columns, give the pure block products \(T_N(x-H)T_N(y)\) and \(T_N(y-H)T_N(x)\), respectively. The exchange has positive sign because moving a two-element block past a two-element block has even sign. Denote the remaining mixed terms by \(\mathcal M_N(x,y;H)\); each term takes exactly one entry from each of the four blocks. Summing the two pure products on \(x-y\ge2\) merges by reflection into the full two-pair mass except the strip \(|x-y|\le1\). Consequently,
\[
 \Pr(L_N>h)=S_N^{-2}
 \left(\sum_{\lvert x-y\rvert\le1} T_N(x-H)T_N(y)
       -\sum_{x-y\ge2}\mathcal M_N(x,y;H)\right).\tag{2}
\]
The sums can be over all integer endpoints; the full ordered-walk determinant vanishes whenever endpoints are unreachable. The total contribution of the first sum to \(\mathbb EL_N=\sum_{h\ge0}\Pr(L_N>h)\) is at most 3. Indeed for fixed \(d_1=x-H,d_2=y\) there are at most three integers \(h\ge0\) with \(|H+d_1-d_2|\le1\), and the total weight of all pairs is \(S_N^2\).

## 3. Uniform, summable Gaussian estimates for the mixed terms

Let \(\eta=2/\sqrt N\), so a centered binomial location \(d\) has scaled coordinate \(z=\eta(d-N/2)\). Let \(g(z)=(2\pi)^{-1/2}e^{-z^2/2}\). In both row pairs subtract the second row from the first, and in both column pairs subtract the second column from the first. The transformed block for lower start \(s\) and lower endpoint \(t\), with \(d=t-s\), is
\[
 \begin{pmatrix}
 2K_N(d)-K_N(d-1)-K_N(d+1) & K_N(d-1)-K_N(d)\\
 K_N(d+1)-K_N(d) & K_N(d)
 \end{pmatrix}.\tag{3}
\]
These operations preserve the full determinant and each of the two pure products by preserving each individual block determinant. They therefore preserve \(\mathcal M_N\) as well.

After taking out the appropriate individual factors \(\eta^3,\eta^2,\eta^2,\eta\) in (3), its block differs entrywise from
\[
 G(z)=g(z)\begin{pmatrix}1-z^2&z\\-z&1\end{pmatrix}
\]
by \(O(\eta e^{-c z^2})\), uniformly over all integers \(d\), for some absolute \(c>0\). Here is a verification of the weighted error, including the second difference. For \(|z|\le N^{1/8}\), Stirling's formula applied to \(p=d/N=1/2+z/(2\sqrt N)\) gives
\[
 \log\frac{K_N(d)}{\eta g(z)}=O\left(N^{-1}(1+z^4)\right)
\]
uniformly: the binary relative entropy is \(2(p-\frac12)^2+O((p-\frac12)^4)\) and the logarithm of the prefactor changes by \(O((p-\frac12)^2)\). In that range the right side is \(O(N^{-1/2})\), so exponentiation preserves the same bound for the relative error. The exact one-step ratios are
\[
 R_\pm:=\frac{K_N(d\pm1)}{K_N(d)}
     =\frac{2\mp\eta z}{2\pm\eta z+\eta^2}.
\]
They give \(\eta^{-1}(R_\pm-1)=\mp z+O(\eta(1+z^2))\). For the second difference one must use their cancellation:
\[
 \eta^{-2}(2-R_+-R_-)
   =\frac{4+2\eta^2-4z^2}{4+4\eta^2+\eta^4-\eta^2z^2}
   =1-z^2+O(\eta^2(1+z^4)).
\]
Multiplication by \(\eta^{-1}K_N(d)\) proves the asserted Gaussian bound in the central range, absorbing polynomial factors by decreasing \(c\). Outside it, a binomial Chernoff bound gives \(K_N(d)\le 2e^{-z^2/2}\), with analogous bounds at \(d\pm1\) after shifting \(z\) by \(\pm\eta\). All Gaussian derivatives here also decay Gaussianly. Since \(z^2>N^{1/4}\), even multiplying the binomial bounds by \(\eta^{-3}\) loses at most a fixed part of the exponential and supplies the required \(O(\eta e^{-c z^2})\) bound. Finite small \(N\) are absorbed by the constants.

Set
\[
 a=\eta H,\qquad X=\eta(x-N/2),\qquad Y=\eta(y-N/2).
\]
Let \(\mathcal M_G(a,X,Y)\) be the mixed part of the determinant with blocks \(G(X-a),G(Y-a),G(X),G(Y)\) in row order. Every determinant term has total power \(\eta^8\) in (3): each entry has a factor \(\eta\), each of the two differentiated rows adds a factor \(\eta\), and each of the two differentiated columns adds a factor \(\eta\). Mixed terms use all four arguments, so the weighted error bound, applied to each product, yields
\[
 \mathcal M_N=\eta^8 \mathcal M_G+
 O\!\left(\eta^9 e^{-c[(X-a)^2+(Y-a)^2+X^2+Y^2]}\right).\tag{4}
\]
The displayed quadratic form in \((a,X,Y)\) is positive definite. Its Gaussian majorant sums over the triple grid \(h,x,y\) to \(O(\eta^{-3})\), uniformly in grid phases, by comparison with one-dimensional Gaussian sums. Hence the error in (4), summed over \(h\ge0,x-y\ge2\), is \(O(\eta^6)\). Since
\[
 S_N=\frac{\eta^3}{2\sqrt\pi}(1+O(N^{-1})),
\]
by Stirling's formula for the Catalan number, the summed normalized error in (2) is \(O(1)\). This is what a pointwise central limit theorem would not provide.

## 4. Evaluate the mixed Gaussian term and its integral

For row start \(s\) and column endpoint \(t\), the block \(G(t-s)\) becomes
\[
 g(t-s)\begin{pmatrix}1+st&t\\s&1\end{pmatrix}
\]
after adding \(s\) times the second row to the first and \(t\) times the second column to the first, within their respective pairs. Factor the diagonal Gaussian row and column factors from \(g(t-s)=(2\pi)^{-1/2}e^{-(s^2+t^2)/2}e^{st}\). Write \(z=X-Y\) and subtract \(Y\) times the second row of each pair from its first, and factor the extra \(e^{sY}\) from each row. The reduced determinant now has blocks with \(s=a,0\) and \(t=z,0\):
\[
 \begin{pmatrix}
 e^{az}\begin{pmatrix}1+az&z\\a&1\end{pmatrix}
    &\begin{pmatrix}1&0\\a&1\end{pmatrix}\\[2mm]
 \begin{pmatrix}1&z\\0&1\end{pmatrix}&I_2
 \end{pmatrix}.
\]
By eliminating the bottom-left block against \(I_2\), its determinant is
\[
 [e^{az}(1+az)-1]\,[e^{az}-1-az]-az(e^{az}-1)^2
 = e^{2az}-(2+a^2z^2)e^{az}+1.
\]
The first and last terms give the pure block products as before. The mixed term thus has explicit negative:
\[
 -\mathcal M_G(a,X,Y)=
 (2+a^2(X-Y)^2)g(X-a)g(Y-a)g(X)g(Y).\tag{5}
\]

The normalized triple Riemann sum of (5) over \(a\in\eta(2+\mathbb Z_{\ge0})\), \(X-Y\ge2\eta\), differs by \(O(\eta)\) from the integral over \(a\ge0,X\ge Y\), where “normalized” means multiplied by \(\eta^3\). To check the rate, let every eligible lattice point represent its half-open cube of side \(\eta\). The union and the limiting domain differ only in strips of width \(O(\eta)\) along the two planar boundaries, whose Gaussian-weighted measure is \(O(\eta)\). Within cubes, the point-to-cube integration error in aggregate is \(O(\eta)\) by the mean-value theorem and the integrable Gaussian envelope for the first derivatives of (5), uniformly over points in each cube. Thus after the prefactor \(\eta^8/S_N^2\), the absolute Riemann-sum error is \(O(1)\).

For each fixed \(a\), the product of the four Gaussians in (5) is
\[
 (4\pi)^{-1}e^{-a^2/2}
\]
times the density of two independent \(N(a/2,1/2)\) variables \(X,Y\), as follows by completing both squares. Their difference is standard normal, and its nonnegative half-space has probability \(1/2\) and second moment \(1/2\). Therefore integration of (5) over \(X\ge Y\) gives
\[
 \frac{1}{4\pi} e^{-a^2/2}(1+a^2/2).
\]
The integral of the expression without \(1/(4\pi)\) over \(a\ge0\) is \(\frac32\sqrt{\pi/2}\).

Combining (2)–(5), the pure boundary terms contribute \(O(1)\), the mixed weighted and Riemann errors contribute \(O(1)\), and normalizing produces
\[
 \mathbb E L_N
 =\eta^{-1}\int_0^\infty e^{-a^2/2}(1+a^2/2)\,da+O(1)
 =\frac34\sqrt{\frac{\pi}{2}}\sqrt N+O(1).
\]
Here \(\eta^8\) from the determinant, \(\eta^{-3}\) from the triple grid, and \(S_N^{-2}\sim4\pi\eta^{-6}\) give the prefactor \(4\pi\eta^{-1}\) multiplying the integral of (5). Replacing \(N=n-1\) by \(n\) and using the bounded padding error proves the theorem. For the claimed distributional statement, fix \(h/\sqrt N\to z\) and use the same estimates with a double endpoint sum. The strip in (2) is \(O(\eta)\) in this fixed-threshold normalization, since \(\sup_d T_N(d)/S_N=O(\eta)\) follows from the two-by-two version of (3). Equation (5) gives the limiting survival at \(a=2z\); padding is negligible on the scaled variable by its bounded expected difference. The constant is below \(0.94\), strictly, for example using \(3.14<\pi<3.1416\) in its square, and above \(0.92\).

## Priority and independent exact replay

The exact-identifier, exact-claim and constant searches found the original Hardt–Hodges–Yin source, a conjecture index, and related work on record/Dyck bijections, not a solution of this exact part (c). This is a limited priority check. The integer replay below verifies the entire padded law at \(n=2,\ldots,7\) independently by brute 321 avoidance and by the four-walk determinant, before obtaining exact determinant expectation values through \(n=40\). The small-\(n\) mean divided by \(\sqrt n\) approaches the limit slowly because of a visible bounded shift; the proof does not infer the coefficient from this fit.

```python
from itertools import combinations, permutations
from math import comb
from collections import Counter
from fractions import Fraction

P4 = []
for p in permutations(range(4)):
    parity = sum(p[i] > p[j] for i,j in combinations(range(4),2)) % 2
    P4.append((1 - 2*parity,p))

def exact_counts(n):
    N = n-1
    C = comb(2*n,n)//(n+1)
    K = lambda d: comb(N,d) if 0 <= d <= N else 0
    def cdf(h):
        H = h+2
        starts = (H+1,H,1,0)
        total = 0
        for x in range(H,H+N+1):
            for y in range(N+1):
                if x-y < 2:
                    continue
                ends = (x+1,x,y+1,y)
                v = [[K(b-a) for b in ends] for a in starts]
                total += sum(s*v[0][p[0]]*v[1][p[1]]*v[2][p[2]]*v[3][p[3]] for s,p in P4)
        return total
    f = [cdf(h) for h in range(N+1)]
    assert f[-1] == C*C
    return [f[0]]+[b-a for a,b in zip(f,f[1:])]

def classical_counts(n):
    records = Counter()
    for p in permutations(range(1,n+1)):
        if any(p[i]>p[j]>p[k] for i,j,k in combinations(range(n),3)):
            continue
        top=0; rec=[]
        for a in p:
            rec.append(int(a>top))
            top=max(a,top)
        records[tuple(rec)] += 1
    result = [0]*n
    for a,A in records.items():
        for b,B in records.items():
            cur=mx=0
            for aa,bb in zip(reversed(a),reversed(b)):
                cur += 1-aa-bb
                mx = max(mx,cur)
            result[mx] += A*B
    return result

for n in range(2,8):
    d=exact_counts(n)
    assert d==classical_counts(n)
    print(n,d)
for n in (10,20,30,40):
    d=exact_counts(n)
    mean=Fraction(sum(i*a for i,a in enumerate(d)),sum(d))
    print(n, float(mean), float(mean)/(n**.5))
```
