# Sharp validity and counterexample for two Bradley–Terry inequalities

**Source:** [Original problem](https://mathoverflow.net/questions/487901/diagonal-properties-for-matrices-i-fracnn1-x-1-with-x-succeq-0).

Exact source: [MO487901](https://mathoverflow.net/questions/487901/diagonal-properties-for-matrices-i-fracnn1-x-1-with-x-succeq-0), asked February 15, 2025. It assumes only real symmetric \(X\succeq0\) and defines \(A=(I+nX/(n+1))^{-1}\), \(B=A(I+X)\), \(C=AX\), \(J=\mathbf1\mathbf1^\top\), and \(M=B+CJB/(1-s)\), where \(s=\mathbf1^\top C\mathbf1\). The question's only contextual comment says these matrices appear in generalized Bradley–Terry; no structural hypothesis beyond \(X\succeq 0\) is stated. The post has no answers; targeted searches by ID, exact title, author and Bradley–Terry context found no exact prior resolution. The OP's different question about inverses of strictly diagonally dominant matrices is not this result.

## Main claims

Let \(L=(n+1)/n\). The spectral map \(X\mapsto C\) takes exactly the real symmetric \(0\preceq C\prec LI\), with inverse \(X=C(I-C/L)^{-1}\). Also \(B=I+C/(n+1)\), since \(A=I-C/L\).

For distinct \(i,j\), let \(H=(e_i(e_i-e_j)^\top+(e_i-e_j)e_i^\top)/2\). The only two nonzero eigenvalues of \(H\) are \((1\pm\sqrt2)/2\). If \(\gamma=(\sqrt2-1)/2\), the spectral bounds on \(C\) give \(\mathrm{Tr}(CH)>-\gamma L\) and hence
\[
B_{ii}-B_{ij}>1-\gamma/n>0.
\]
The infimum is sharp: take \(C=tLuu^\top\), \(t\uparrow1\), where \(u\) is a unit negative eigenvector of \(H\). (There is nothing to prove for \(i=j\), or for \(n=1\).)

Write \(c=C\mathbf1\), so \(B\mathbf1=\mathbf1+c/(n+1)\). For \(s\ne1\),
\[
M_{ii}-M_{ij}
=1+\frac{1}{n+1}\left(C_{ii}-C_{ij}+\frac{c_i(c_i-c_j)}{1-s}\right)
\qquad(i\ne j).
\]
Part 2 is false even for positive definite diagonal \(X\) and \(s<1\): take \(n=2\), \(X=\operatorname{diag}(3/7,39/34)\). This gives \(C=\operatorname{diag}(1/3,13/20)\), \(B=\operatorname{diag}(10/9,73/60)\) and \(s=59/60\). Exactly
\[
M_{11}-M_{12}=\frac{10}{9}+\frac{(1/3)(1/3-13/20)}{3(1/60)}=-1.
\]
For \(s=1\), the matrix as defined in the post is undefined, but the counterexample avoids the singularity and lies on the \(s<1\) side.

## Sharp 2-by-2 classification for the second inequality, and simple all-dimensional sufficient ranges

Only consider attainable \(s\), namely \(0\le s<3\) for \(n=2\). If \(s=0\), PSD implies \(c=0\) and \(M=B\). If \(s>0\), write
\[
C=\frac{cc^\top}{s}+R,\quad R\succeq0,\quad R\mathbf1=0.
\]
For example the PSD follows by applying Cauchy–Schwarz to the semi-inner product induced by \(C\). For \(n=2\), \(R=r\left(\begin{smallmatrix}1&-1\\-1&1\end{smallmatrix}\right)\), \(r\ge0\). If \(t=c_i\), then \(c_j=s-t\), and each gap is
\[
1+\frac13\left(2r+\frac{t(2t-s)}{s(1-s)}\right).
\]
For \(0<s<1\), \(t(2t-s)=2(t-s/4)^2-s^2/8\). Thus the minimum gap is \(1-s/[24(1-s)]\), attained by \(C=(s/16)\left(\begin{smallmatrix}1&3\\3&9\end{smallmatrix}\right)\), which has operator norm \(5s/8<3/2\). The property holds for all \(X\) with the specified \(s<1\) iff \(s\le24/25\).

For \(1<s<3\), we must maximize \(t(2t-s)\) for the worst gap; dropping \(r\) improves that gap and never spoils feasibility at fixed \(c\). Indeed all and only \(c\) with \(\|c\|^2<(3/2)s\) and \(\mathbf1^\top c=s\) are attainable, since \(cc^\top/s\) is feasible precisely under this inequality, and \(C^2\preceq(3/2)C\) with strict corresponding inequality on \(c\ne0\) gives necessity. Put \(t=s/2+y\), so \(|y|<\sqrt{s(3-s)}/2\) and \(t(2t-s)=sy+2y^2\). Its supremum is at the positive limiting endpoint. This gives the sharp gap infimum
\[
1-\frac{3-s+\sqrt{s(3-s)}}{6(s-1)}.
\]
It is not attained due to the strict spectral cap. The infimum is nonnegative iff \(7s-9\ge\sqrt{s(3-s)}\), which is equivalent to \(s\ge3/2\) on this range: require \(s\ge9/7\), square and factor with roots \(27/25\) and \(3/2\). Thus the property is universal in dimension 2 exactly on \([0,24/25]\cup[3/2,3)\).

For all dimensions \(n\ge2\), put \(K=C+cc^\top/(1-s)\). Since \(cc^\top\preceq sC\), for \(0\le s<1\) one has \(0\preceq K\preceq C/(1-s)\prec LI/(1-s)\). Applying the same negative-eigenvalue bound to \(\mathrm{Tr}(KH)\) proves the property at least whenever \(s\le1-\gamma/n\). For \(s>1\) use \(-C/(s-1)\preceq K\preceq C\); applying both eigenvalues of \(H\) gives the sufficient range \(s\ge1+(1+\gamma)/(n-\gamma)\). These easy ranges are not asserted sharp in dimensions above two.
