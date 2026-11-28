# Joint entropy concavity for one complementary collision

**Result.** For independent Bernoulli variables \(B_1,B_2,B_3\) of arbitrary parameters, \(H(w_1B_1+w_2B_2+w_3B_3)\) is jointly concave on the parameter cube if \(w_1,w_2>0\), \(w_1\ne w_2\), and \(w_3=w_1+w_2\). In fact its Hessian is negative definite at every interior point. This answers the explicitly left-open heterogeneous Case 2 of [Amir's MathOverflow answer 515134](https://mathoverflow.net/a/515134), in reply to [Neunhäuserer MO514729](https://mathoverflow.net/questions/514729/a-recursive-overlap-construction-of-finite-bernoulli-sum-laws-and-an-entropy-con). The source separately proves Cases 1, 3, and 5 and gives ssssnnnn's counterexample in Case 4; neither is this case. The theorem does **not** resolve the all-\(n\) IID conjecture in [Neunhäuserer arXiv:2609.05546v2, Conjecture 3.1](https://arxiv.org/html/2609.05546#S3). The source and exact web/arXiv searches did not reveal an earlier proof of this specific case; priority is screened, not exhaustive.

## Hessian proof

The three distinct weights have exactly one subset-sum collision, namely \(001\) with \(110\) in the coordinate order \(1,2,3\). Complement bit 3, an affine reparametrization, so the identification instead merges \(000,111\). Write \(p_i\) for the reparametrized success probabilities, \(q_i=1-p_i\), \(v_i=p_iq_i\), \(a=\prod_i p_i\), \(b=\prod_i q_i\), and \(s=a+b\). With natural logarithms, the merged entropy is
\[
H=\sum_i[-p_i\log p_i-q_i\log q_i]-s\log s+a\log a+b\log b.
\]
The precise base of the logarithm just scales the Hessian.

For any direction vector \(z\), since \(a' = a\sum_i z_i/p_i\), \(b'=-b\sum_i z_i/q_i\) along that direction, differentiation gives
\[
H''=-\sum_i z_i^2/v_i+\frac{ab}{s}\left(\sum_i z_i/v_i\right)^2
 -2\sum_{i<j}(p_k\log(s/a)+q_k\log(s/b))z_i z_j,
\]
where \(k\) is the index outside \(\{i,j\}\). The rank-one term follows identically from \((a')^2/a+(b')^2/b-(a'+b')^2/(a+b)\). Also \(a''=2\sum_{i<j}p_k z_i z_j\), and similarly with \(q_k\) for \(b''\), which explains the last term, including signs.

Let \(B\) be the Hessian congruence-transform by the positive diagonal \(\operatorname{diag}(\sqrt{v_i})\). Then \(B_{ii}=-d_i\), \(d_i=1-ab/(s v_i)\). For each \(i\ne j\), let
\[
P=p_i p_j,\quad Q=q_iq_j,\quad u=p_k,\quad
r=\frac{u(1-u)}{s},\quad S=P+Q,\quad M=1-S,\quad K=(\sqrt P+\sqrt Q)^2.
\]
In these symbols \(s=Pu+Q(1-u)\), \(d_i=1-rv_j\), \(d_j=1-rv_i\), and
\[
 B_{ij}=\sqrt{PQ}\left(r-u\log(s/a)-(1-u)\log(s/b)\right).
\]
By weighted Cauchy–Schwarz or elementary minimization,
\[
 1/r=P/(1-u)+Q/u\ge K.
\]

**Upper off-diagonal bound.** Since \(\log(1+x)\ge x/(1+x)\),
\[
 u\log(s/a)+(1-u)\log(s/b)\ge (ub+(1-u)a)/s=rS.
\]
Consequently \(B_{ij}\le r\sqrt{PQ}M\le\sqrt{PQ}M/K\). Furthermore
\[
 K-v_i=p_i^2p_j+q_i^2q_j+2\sqrt{PQ}\ge2\sqrt{PQ},
\]
and likewise with \(i,j\) exchanged. Hence both \(d_i,d_j\) are at least \(2\sqrt{PQ}/K>0\), and \(B_{ij}<\frac12\sqrt{d_i d_j}\), since \(M<1\) in the open cube.

**Lower off-diagonal bound.** The inequality \(\log(1+x)<\sqrt{x}\) for \(x>0\) follows by putting \(x=t^2\) and differentiating \(t-\log(1+t^2)\), whose derivative is \((t-1)^2/(1+t^2)\). Thus
\[
 \sqrt{PQ}\big(u\log(s/a)+(1-u)\log(s/b)\big)
 < (P+Q)\sqrt{u(1-u)}\le S/2
\]
by substituting \(a=Pu,b=Q(1-u)\) in the square roots. To compare this to the Hessian diagonals, note
\[
 S(1-S)=v_i+v_j-4v_iv_j\ge\max(v_i,v_j)
\]
(the two inequalities use \(v_i,v_j\le1/4\)), and \(K\ge S\). Therefore \(rv_i,rv_j\le M\) and \(d_i,d_j\ge S\). The positive first part of \(B_{ij}\) can now be dropped to obtain \(B_{ij}>-\frac12\sqrt{d_i d_j}\).

A further congruence transform of \(B\) by \(\operatorname{diag}(d_i^{-1/2})\) has diagonal \(-1\), while each of the two off-diagonal entries in any row has absolute value strictly below \(1/2\). A real symmetric strictly diagonally dominant matrix with negative diagonal has negative eigenvalues; e.g. apply Gershgorin or \(2|z_i z_j|\le z_i^2+z_j^2\) to its quadratic form. This proves negative definiteness throughout the open cube. Shannon entropy is continuous on the closed cube, using \(0\log0=0\), so joint concavity follows on the boundary by limits.

## Scope caveat about the IID source

The exact original recursion corresponds to integer-weight vectors containing a 1, up to reflection and translation, not literally to all positive integer weight vectors. Nevertheless existence of a positive-second-derivative counterexample to the IID conjecture is equivalent in the two classes: replicate the offending finite weighted sum as independent blocks on separated mixed radices (the sum encodes their joint outcomes exactly and entropies add), make every block weight even, then append the mandatory Bernoulli weight 1. At any fixed interior point of positive curvature, taking sufficiently many copies overwhelms the negative curvature of the final single-bit entropy. No counterexample is asserted here.
