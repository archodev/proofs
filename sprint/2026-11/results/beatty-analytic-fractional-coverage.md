# Analytic Beatty sampling: both finiteness claims fail

**Status: complete counterexample to both questions in MO515932, one source bundle.** In fact, for every irrational \(2<\alpha<4\) there is a nonconstant real-analytic \(f\) of least positive period \(1\) for which the sampled closure is the entire ordinary value range (and hence the entire fractional-part range in the construction) for **every odd** \(\beta\).

Source: [John C, MO515932, Finiteness of fractional-part coverage for real-analytic periodic functions along Beatty sequences](https://mathoverflow.net/questions/515932/finiteness-of-fractional-part-coverage-for-real-analytic-periodic-functions-alon), October 11, 2026. The primary asks whether
\[
A_\beta=\overline{\left\{\left\{f\!\left(\frac{\lfloor k\alpha\rfloor}{\alpha\beta}\right)\right\}:k\in\mathbb N\right\}}
\]
can equal the closed full fractional-part range for only finitely many \(\beta\), and more strongly whether the number of connected components of \(A_\beta\) must tend to infinity. The direct primary page showed no answers; its sole substantive comment exchange distinguished ordinary values from fractional parts. Targeted source-title and ID searches (including Left to Solve, Halmos, TruReTuring) showed no exact prior solution, and full project notes had no prior ID/title match.

## Exact Beatty sample closure

Take the circle \(\mathbb T=\mathbb R/\mathbb Z\). Rewrite the sample input as
\[
\frac{\lfloor k\alpha\rfloor}{\alpha\beta}=\frac{k}{\beta}-\frac{\{k\alpha\}}{\alpha\beta}.
\]
For every fixed residue \(k\equiv j\bmod\beta\), the fractional parts \(\{k\alpha\}\) are dense in the unit interval, since \(\beta\alpha\) is irrational. Thus the exact closure of the inputs on the circle is
\[
B_\beta=\bigcup_{j=0}^{\beta-1}\left[\frac{j-1/\alpha}{\beta},\frac j\beta\right] \bmod1
       =\{x\in\mathbb T: \beta x\bmod1\in[-1/\alpha,0]\bmod1\}.
\]
In particular, if neither \(x\) nor \(-x\) belongs to \(B_\beta\), then with \(u=1/\alpha\) the usual representative of \(\beta x\) modulo 1 lies in the open interval \((u,1-u)\).

## Explicit construction and verification of least period

Fix for example any \(0<\varepsilon<1/(2\pi)\), such as \(1/100\), and set
\[
\psi(s)=s+\varepsilon\sin(2\pi s),\qquad
f(x)=\frac{1+\cos(2\pi m\,\psi^{-1}(x))}{4}.
\]
Here \(m\ge4\) is a power of 2 to be chosen. The derivative of \(\psi\) is everywhere positive, it is onto, and its inverse is real analytic by the inverse function theorem. Also \(\psi(-s)=-\psi(s)\) and \(\psi(s+1)=\psi(s)+1\). Thus \(f\) is even, nonconstant, real-analytic, and 1-periodic. Its range is \([0,1/2]\), so fractional parts cause no endpoint-discontinuity issue and agree identically with ordinary values.

To check the word *least*, the increasing maxima in one period are \(\psi(i/m)\), \(0\le i<m\), and the cyclic gaps between consecutive maxima are
\[
\psi((i+1)/m)-\psi(i/m)
=\frac1m+2\varepsilon\sin(\pi/m)\cos((2i+1)\pi/m).
\]
The two largest gaps occur exactly at the adjacent cyclic indices \(0,m-1\). No nonzero cyclic shift preserves this adjacent pair for \(m\ge4\). A translation period would preserve all maxima in order and therefore act on gaps by a cyclic shift. It follows that no translation in \((0,1)\) is a period.

## Entire value coverage for every odd \(\beta\)

Set \(r=m/2\). Given any output value choose \(t\in\mathbb R\) so that it equals \([1+\cos(2\pi t)]/4\). Among its input preimages are
\[
x_i=\psi((t+i)/m)\quad (0\le i<m)
\]
and their negatives. The sine terms cancel in opposite pairs, giving
\[
x_i+x_{i+r}=\frac{2(t+i)}m+\frac12 \quad (0\le i<r).
\]
For odd \(\beta\), \(\gcd(\beta,r)=1\). Hence the \(r\) phases \(\beta(x_i+x_{i+r})\bmod1\) form an equally spaced complete \(r\)-point grid, up to an overall translation.

Suppose the chosen output had no preimage in \(B_\beta\). Then for every \(i\) both \(x_i\) and \(-x_i\) would be outside \(B_\beta\), and consequently every representative of \(\beta x_i\bmod1\) would belong to \((u,1-u)\). Their opposite pair sums modulo 1 would therefore all lie in the image of \((2u,2-2u)\). For \(2<\alpha<4\) we have \(1/4<u<1/2\); this last image is an open circle arc of length \(2-4u<1\), whose closed complement has length \(4u-1>0\). Choose \(m\) (a power of 2, at least 4) so that
\[
\frac1r=\frac2m\ \le\ 4/\alpha-1.
\]
An equally spaced grid with mesh \(1/r\) must meet any closed arc of length at least \(1/r\), contradiction. Therefore every output value belongs to \(f(B_\beta)\).

Continuity, compactness and density of the Beatty inputs in \(B_\beta\) give \(A_\beta=f(B_\beta)=[0,1/2]\) for every odd \(\beta\). This immediately refutes the main statement (infinitely many such \(\beta\)) and the stronger one (the number of components is 1 on that infinite subsequence).

A single exact example sufficient to answer both questions is \(\alpha=\sqrt5\), \(m=4\), \(\varepsilon=1/100\): the mesh inequality is \(1/2\le 4/\sqrt5-1\). In this special case an alternative one-line obstruction is the exact alternating identity \(x_0-x_1+x_2-x_3=-1/2\). The four phases, if all failed both signs of sampling, would be within \(1/2-1/\sqrt5\) of \(1/2\), forcing the absolute alternating sum to be strictly smaller than \(1/2\), while its residue modulo 1 is exactly \(1/2\) for odd \(\beta\).
