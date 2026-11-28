# The sharp odd-girth spectral constant for regular graphs is π²

**Primary source:** [Original problem](https://arxiv.org/html/2610.05172v1#S6).

**Verified scope:** Wang's entire regular-graph limit, including possibly disconnected or bipartite graphs; the separate irregular all-graphs question remains open.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

---

# Sharp regular spectral constant at large odd girth

**Status: full proof of Wang’s regular-graphs conjecture.** For odd integers \(g\to\infty\), \(g^3\gamma_g^{\mathrm{reg}}\to\pi^2\), with \(\gamma_g^{\mathrm{reg}}\) the supremum of \((\lambda_1+\lambda_{\min})/n\) over finite simple regular graphs of odd girth at least \(g\). Exact source: [Chen Wang, Asymptotic Spectral Bounds under Odd-Girth Constraints, arXiv:2610.05172v1 §6](https://arxiv.org/html/2610.05172v1#S6). Its regular theorem gave upper constant 12 via cone vectors. The [arXiv abstract](https://arxiv.org/abs/2610.05172) lists only the October 4 initial version. Exact title, ID, conjectural phrase, MathDB site and Fourier-double-cover searches found no prior solution; this is a limited priority screen. The distinct general-graph \(O(g^{-3})\) question remains unresolved here. The abstract moment conjecture is not addressed.

## 1. A sharp complex extension from the lifted shortest odd cycle

Let \(G\) be connected and nonbipartite of odd girth \(h\ge5\). In its bipartite double cover \(B\), vertices have lifts \(v^+,v^-\), joined along opposite signs over graph edges, and the deck involution \(\tau\) swaps signs. The cover is connected because the base graph is connected with an odd closed walk. A shortest odd cycle \(C_h\) lifts to a cycle \(C_{2h}\) with cyclic vertices \(u_0,\dots,u_{2h-1}\) and \(\tau u_j=u_{j+h}\).

The lifted cycle is isometric. For two of its vertices choose a shorter lifted arc of length \(s\le h\). A shorter cover path has the parity of \(s\). Project it to \(G\) and append the complementary original-cycle arc of length \(h-s\). This yields an odd closed walk of length less than \(h\), hence a shorter odd cycle. For \(s=h\) the projected endpoints coincide and the complementary arc has length zero, so the same argument applies.

Put \(\theta=\pi/h\), \(\zeta=e^{i\theta}\), and
\[
F(x)=\sum_{j=0}^{2h-1}\zeta^j d_B(x,u_j).
\]
Reindexing under the deck map gives \(F(\tau x)=-F(x)\). The distance sequence at \(u_0\) is \(b_j=\min(j,2h-j)\), whose cyclic second difference is 2 at \(j=0\), −2 at \(j=h\), and 0 otherwise. Taking its Fourier coefficient gives
\[
(\zeta+\zeta^{-1}-2)F(u_0)=4,\qquad F(u_0)=-\csc^2(\theta/2).
\]
Cyclic shifts have equal magnitude on the whole lifted cycle.

For real \(|r_j|\le1\), projecting onto the direction of their complex sum gives
\[
\Bigl|\sum_j r_j\zeta^j\Bigr|\le2\csc(\theta/2).
\]
In a generic projection direction the positive roots form \(h\) consecutive indices, and the negative roots are their antipodes. The absolute projections sum to at most twice the magnitude of those \(h\) consecutive roots’ sum, which is \(2/\sin(\theta/2)\); boundary directions follow by continuity. Since adjacent vertices have distance-coordinate differences in \([-1,1]\), the normalized map \(Z=F/|F(u_0)|\) satisfies
\[
Z(\tau x)=-Z(x),\quad |Z(u_j)|=1,\quad |Z(x)-Z(y)|\le L_h:=2\sin(\pi/(2h))\quad(xy\in E(B)).
\]
On the base put \(z(v)=Z(v^+)\). Then \(|z(v)+z(w)|\le L_h\) for every base edge and \(|z(v)|\ge1-L_h\) for every \(v\in B_1(C_h)\).

## 2. Complete regular proof

Every vertex has at most two neighbors on \(C_h\). For two such distinct neighbors the connecting odd arc must have length at least \(h-2\), for otherwise the two-edge walk through the vertex closes a shorter odd walk. Thus the other arc has length two. The links of cyclic step two themselves form the triangle-free cycle \(C_h\); hence there cannot be three such pairwise links. This holds on and off \(C_h\). Counting incidences in a \(d\)-regular graph now gives \(|B_1(C_h)|\ge hd/2\). With adjacency matrix \(M\), complex Rayleigh is valid for \(dI+M\) (or split into real and imaginary parts):
\[
d+\lambda_{\min}\le
\frac{\sum_{vw\in E(G)}|z(v)+z(w)|^2}{\sum_v|z(v)|^2}
\le\frac{(nd/2)L_h^2}{(hd/2)(1-L_h)^2}.
\]
The right hand side divided by \(n\) decreases with \(h\ge5\), since \(0<L_h<1\) decreases and \(L^2/(1-L)^2\) increases on that interval. A bipartite \(d\)-regular graph or one with a bipartite component has \(\lambda_{\min}=-d\). Other disconnected regular graphs satisfy the same bound by applying it to a nonbipartite component, since its order is at most \(n\) and the whole graph’s smallest eigenvalue is no larger than the component’s. The edgeless case is trivial. The lower example \(C_g\) has spectral sum \(2-2\cos(\pi/g)=L_g^2\). Thus
\[
\frac{L_g^2}{g}\le\gamma_g^{\mathrm{reg}}\le\frac{L_g^2}{g(1-L_g)^2},
\qquad
\lim_{\substack{g\to\infty\\g\text{ odd}}}g^3\gamma_g^{\mathrm{reg}}=\pi^2.
\]

## 3. Separate irregular progress, not general resolution

With unit positive Perron vector \(p\) and \(\lambda=\lambda_1\) for connected \(G\), substituting \(w(v)=p_vz(v)\) into the Rayleigh quotient and using the Perron equations gives
\[
\lambda+\lambda_{\min}=\min_{z\not\equiv0}
\frac{\sum_{uv\in E(G)}p_up_v|z(u)+z(v)|^2}{\sum_v p_v^2|z(v)|^2}.
\]
The same Fourier extension gives
\[
\lambda+\lambda_{\min}\le\frac{\lambda L_h^2}{2(1-L_h)^2\sum_{v\in B_1(C_h)}p_v^2}.
\]
A lower bound on the shortest cycle neighborhood’s Perron mass of order \(h\lambda/n\) would suffice; none is proved in general. A dense almost-bipartite region can localize mass away from the shortest cycle. The Fourier construction also gives a unit-at-root, \(L_h\)-Lipschitz deck-antisymmetric map at any chosen root \(v\): take a shortest lift path from \(v^+\) to its deck image of length \(\ell\ge h\) and append its deck translate. Apply the formula along that indexed walk of length \(2\ell\), allowing repeats. Root distances are \(0,1,\dots,\ell\) along the first path and \(\ell,\ell-1,\dots,0\) along its deck translate by geodesicity of the path. The rest of that walk need not be isometric. A bound on the weighted mass/energy ratio is still needed.

### Sharp finite bound for graphs homomorphic to an odd cycle

If a possibly irregular \(G\) admits a homomorphism to \(C_h\), then
\[
(\lambda_1+\lambda_{\min})/n\le4\sin^2(\pi/(2h))/h.
\]
Indeed for connected \(G\) set \(A_i=\sum_{v\text{ in fiber }i}p_v\), so \(\sum_iA_i\le\sqrt n\), and \(c_i=\sum_{uv\text{ over edge }i,i+1}p_up_v\le A_iA_{i+1}\). If some \(c_i=0\), the image lies over a bipartite path. Otherwise use unit test phases indexed by fiber, advancing by \(\pi-t_i\) around the cycle where \(t_i\ge0,\ \sum_it_i=\pi\). They are consistent since \(h\) is odd. The numerator is \(\sum_i4c_i\sin^2(t_i/2)\) and the denominator one.

Put \(\alpha_0=(\sqrt n/h)\sin(\pi/(2h))\). If some \(\sqrt{c_i}\le\alpha_0\), put all \(t=\pi\) at that edge to get at most \(4\alpha_0^2\le4h\alpha_0^2\). Otherwise AM–GM gives \(\sum_i c_i^{-1/2}\ge h^2/\sum_i A_i\ge h^2/\sqrt n\). Jensen applied to arcsine then yields \(\sum_i\arcsin(\alpha_0/\sqrt{c_i})\ge\pi/2\). By continuity choose \(0\le\alpha\le\alpha_0\) making the sum exactly \(\pi/2\) and set \(t_i=2\arcsin(\alpha/\sqrt{c_i})\). The numerator is \(4h\alpha^2\le4h\alpha_0^2\). For disconnected \(G\), use a component attaining the top eigenvalue and that the whole graph’s bottom eigenvalue is no larger. This subclass accounts for all cyclic blow-ups, not the general irregular problem.
