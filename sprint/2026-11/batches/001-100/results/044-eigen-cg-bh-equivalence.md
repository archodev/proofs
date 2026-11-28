# Exact separation of the Eigen-CG and BH cones

**Primary source:** [original statement](https://arxiv.org/html/2604.00932#S3.SS2).

**Scope:** Conj. 1: a rational 16-variable point satisfies every BH inequality and has violation −1/9 for one E-CG inequality.

**Replay:** [044-proof-block-1.py](../replay/044-proof-block-1.py). Code blocks below are kept with their original proofs; see the proof for dependencies and arguments.

**Complete disproof.** Santanu S. Dey, Nan Jiang, Aleksandr Kazachkov, Andrea Lodi, and Gonzalo Muñoz, “Chvátal-Gomory Rounding of Eigenvector Inequalities for QCQPs,” [arXiv:2604.00932, §3.2](https://arxiv.org/html/2604.00932#S3.SS2), Conjecture 1, says every E-CG for arbitrary real coefficients is implied by a nonnegative combination of BH inequalities. Here is one rational point in 16 variables satisfying every BH inequality but violating an E-CG by −1/9. The point also satisfies the positive semidefinite and McCormick constraints. This proves that even the closed conic hulls differ. It does not challenge the source’s result for the restricted family F2.

## Rounding and moments

In the source’s (8), the E-CG left side is
\[
 \lfloor v_0^2\rfloor+\sum_i\lceil v_i^2+2v_0v_i\rceil x_i
 +\sum_{i<j}\lceil2v_iv_j\rceil X_{ij}.
\]
In (9), the BH left side for arbitrary integers \(m_0,m_1,\ldots,m_n\) is
\[
 m_0(m_0-1)+\sum_i m_i(m_i+2m_0-1)x_i+\sum_{i<j}2m_im_jX_{ij}.
\]
For unit vectors \(u_0,\ldots,u_n\), define \(a_i=(u_0-u_i)/2\), \(x_i=\|a_i\|^2=u_0\cdot a_i\), and \(X_{ij}=a_i\cdot a_j\) including the diagonal. These are Gram moments, with \(\begin{pmatrix}1&x^\top\\x&X\end{pmatrix}\succeq0\). The BH left side is then
\[
 \left\|(m_0-\tfrac12)u_0+\sum_i m_i a_i\right\|^2-\tfrac14.
\]

## Construction and proof for all BH inequalities

Use \(\mathbb R^{12}\), and \(p_I=\mathbf1_I-\tfrac14\mathbf1\) for each 3-subset \(I\). Each \(p_I\) has coordinate sum zero and squared norm \(9/4\). Write \(A=\{1,2,3\}\), \(U=\{4,5,6,7\}\), \(B=\{8,9,10,11,12\}\), and set
- \(q_0=p_A\);
- \(q_1,\ldots,q_6=p_{(A\setminus\{c\})\cup\{o\}}\), using the ordered pairs \((c,o)=(1,4),(1,5),(2,6),(3,7),(1,6),(1,7)\) in that order;
- \(q_7,\ldots,q_{16}=-p_J\), for all 3-subsets \(J\subseteq B\) in lexicographic order.

Define \(u_i=(2/3)q_i\) and the Gram moments above. Consider twice the vector in the BH norm. It is an integer combination of the \(u_i\) with coefficients \(2m_0-1+\sum_i m_i,-m_1,\ldots,-m_n\), whose sum is odd. The corresponding integer combination \(z\) of the \(q_i\) has coordinate sum zero. Modulo 1 each coordinate has the same residue, either \(-1/4\) or \(1/4\): each \(q_i\) contributes a uniform quarter-integer residue, and the signs of the \(q_i\) do not affect parity of the coefficient sum. Negate \(z\) if necessary to obtain residue \(-1/4\). Now \(z_j=k_j-1/4\) for integers \(k_j\) with \(\sum_j k_j=3\), so
\[
 \|z\|^2=\sum_j k_j^2-\tfrac34\ge 3-\tfrac34=\tfrac94
\]
because \(k_j^2\ge k_j\) for every integer \(k_j\). After normalizing by \(2/3\), twice the BH vector has norm at least 1. The BH left side is nonnegative for *every* integer vector. This is an infinite-family proof, not a bounded test.

## A violated Eigen-CG inequality

Set \(w=(-6,-6,-8,-8,2,2,1,1,1,1,1,1,1,1,1,1)\). For \(Q_i=q_0-q_i\), the first six weighted \(Q_i\) sum to \(-8\mathbf1_A+6\mathbf1_U\), by the six listed swaps. The last ten sum to \(10p_A+\sum_{J\subseteq B,\,|J|=3}p_J=10\mathbf1_A+6\mathbf1_B-5\mathbf1\), because each element of \(B\) is in six 3-subsets. Together these sum to \(-4p_A\). Hence \(2u_0+\sum_i w_i a_i=0\), using \(a_i=Q_i/3\).

The unrounded square gives value zero at \((v_0,v)=(2,w)\). Perturb to \(v_0=199/100\) without changing \(v=w\). All off-diagonal coefficients \(2w_iw_j\) remain integral and unchanged. The real linear coefficients now equal \(w_i^2+4w_i-w_i/50\). Their ceilings agree with the old coefficients except for an increase by 1 for each of the first four, exactly the negative weights. The constant decreases from 4 to 3. Each of the first four has \(x_i=\|Q_i/3\|^2=2/9\), since \(Q_i\) is the difference of two coordinate vectors. Consequently the rounded left side is
\[
 0-1+4(2/9)=-1/9<0.
\]
Every BH half-space contains the constructed point, and so does every nonnegative combination and every coefficientwise limit of such combinations. This E-CG does not.

## Independent exact-arithmetic replay

The standalone Python checker gives the moment matrix without a 136-entry table; it checks the lattice generator properties, the exact null relation, McCormick, and the original coefficient-rounding formula. Output verified: “Exact E-CG value: -1/9”. The all-BH argument is the preceding lattice proof.

```python
from fractions import Fraction as F
from itertools import combinations
from math import ceil, floor

A = {1, 2, 3}
B = range(8, 13)
swaps = [(1, 4), (1, 5), (2, 6), (3, 7), (1, 6), (1, 7)]
def P(I):
    return tuple(4 * (k in I) - 1 for k in range(1, 13))
def dot(a, b):
    return sum(x*y for x, y in zip(a, b))
def add(*vecs):
    return tuple(map(sum, zip(*vecs)))
def scale(r, a):
    return tuple(r*x for x in a)

vectors = [P(A)] + [P((A - {i}) | {j}) for i, j in swaps]
vectors += [scale(-1, P(J)) for J in combinations(B, 3)]
assert all(sum(p) == 0 and dot(p, p) == 36
           and len({k % 4 for k in p}) == 1 and p[0] % 2 for p in vectors)
u0, *us = [scale(F(1, 6), p) for p in vectors]
a = [scale(F(1, 2), add(u0, scale(-1, u))) for u in us]
w = [-6, -6, -8, -8, 2, 2] + [1] * 10
n = len(w)
assert add(scale(2, u0), *(scale(k, ai) for k, ai in zip(w, a))) == (0,) * 12
x = [dot(ai, ai) for ai in a]
X = [[dot(ai, aj) for aj in a] for ai in a]
assert x == [F(2, 9)] * 6 + [F(1, 3)] * 10
assert all(dot(u0, ai) == xi for ai, xi in zip(a, x))
assert all(max(0, x[i]+x[j]-1) <= X[i][j] <= min(x[i],x[j])
           for i in range(n) for j in range(n))
v0 = F(199, 100)
value = (floor(v0*v0) + sum(ceil(w[i]**2 + 2*v0*w[i])*x[i] for i in range(n))
         + sum(ceil(2*w[i]*w[j])*X[i][j] for i, j in combinations(range(n), 2)))
assert value == F(-1, 9)
print('Exact E-CG value:', value)
```

## Relation to prior work

Exact identifier and claim searches surfaced the original arXiv v1 and open-problem index, not a subsequent treatment or exact prior counterexample. Related hypermetric-lattice literature supplies context for the odd-sum norm idea, but search results did not connect it to this Eigen-CG conjecture. This is a limited public priority check, not a priority guarantee.
