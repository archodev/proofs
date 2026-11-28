# Negative signed equilibrium does not exclude probability-optimal support

**Primary source:** [Original problem](https://arxiv.org/html/2611.31045v1#S7).

**Verified scope:** Item 5 refuted by an exact planar seven-point witness and a smooth disjoint R⁴-circle construction; no connected planar smooth claim.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

**Replay and supporting files:**
- [embedded-01.py](../replay/151/embedded-01.py)

---

# A signed-negative point can lie in positive equilibrium support

## Scope and status
Exact negative answer to Finch, “When Positivity Matters: Maximal Distance Integrals on Curves and Surfaces,” arXiv:2611.31045v1 §7 item 5, whenever the question means all compact Euclidean sets or even all compact smoothly embedded curves without a connectedness or dimension restriction. The seven-point example is planar, and a smooth closed-curve counterexample consists of seven disjoint circles in R^4. This does not claim a connected, convex, or R² smooth counterexample, nor any particular ellipse. It is independent of the ellipse positivity/width question. The original text asks whether this holds “for the kernel |x−y|” without specifying a connectedness or dimension restriction there. Targeted public title/item-number, exact phenomenon, mathematical registry (MathDB/Diderot/AIRR), and related work searches found no prior Euclidean counterexample; Finch reports Riesz results for a different kernel/range which do not imply this assertion.

## Seven integer points and certified signs
Take the points, in 0-based order,
[
(-12,3),\quad(-7,-4),\quad(-5,-2),\quad(4,-6),\quad(6,1),\quad(10,-2),\quad(12,-4).
]
Let D be the Euclidean distance matrix. The solution w of Dw=λ1, 1ᵀw=1 is the unique maximizer among signed mass-one measures: for any zero-mass difference h, the energy change is 2λ1ᵀh+hᵀDh=hᵀDh≤0, strict for nonzero h by strict conditional negative definiteness of Euclidean distance. This w has coordinate 5 in (−0.000273,−0.000272).

For the positive optimum use all six points other than point 2: solve the same restricted system on S={0,1,3,4,5,6}, then set v₂=0. All six resulting weights are positive; specifically v₅∈(0.001593,0.001595). Their common potential λ_S exceeds 12.638, while the potential at the omitted point is below 11.983. The same energy difference calculation with zero-mass h=ν−v and ν≥0 gives ∫U_v dν≤λ_S; hence v is the unique extremal probability measure on all seven points, not just on S. It supports (10,−2), where w is negative.

## Exact rational certificate
The script below uses only integer square roots and rational elimination for every sign or inequality, no floating input. For a k-point subset, let K = [[D,−1],[1ᵀ,0]] and K₀ use each distance rounded down to denominator 10¹⁰. The exact row-sum ∞-norm bound on Δ=K−K₀ is (k−1)/10¹⁰. Write C=K₀⁻¹, x₀=C e_last. If r=||C||∞||Δ||∞<1, then K is invertible and the infinity-norm error of the true solution is at most r||x₀||∞/(1−r). The script's unrounded intervals are exact; only printed values are converted after outward decimal rounding. It verifies the target signs and the KKT conditions. Root found these coordinates independently of the second finite witness below.

```python
from fractions import Fraction as F
from math import isqrt
P = [(-12,3),(-7,-4),(-5,-2),(4,-6),(6,1),(10,-2),(12,-4)]
B = 10**10
def floor_dist(i, j):
    s = sum((x-y)**2 for x,y in zip(P[i],P[j]))
    return F(isqrt(s*B*B),B)
def inv(K):
    n = len(K)
    R = [list(row)+[F(i==j) for j in range(n)] for i,row in enumerate(K)]
    for i in range(n):
        k = next(j for j in range(i,n) if R[j][i])
        R[k],R[i]=R[i],R[k]
        a = R[i][i]
        R[i] = [x/a for x in R[i]]
        for j in range(n):
            if i!=j:
                b=R[j][i]
                R[j] = [x-b*y for x,y in zip(R[j],R[i])]
    return [row[n:] for row in R]
def fmt(x,prec=10**6):
    return int(x*prec//1)/prec
def table(S):
    m = len(S)
    K0 = [[floor_dist(i,j) for j in S]+[F(-1)] for i in S]+[[F(1)]*m+[F(0)]]
    C=inv(K0)
    x0=[row[-1] for row in C]
    Cnorm=max(sum(abs(t) for t in row) for row in C)
    r=Cnorm*F(m-1,B)
    assert r<1
    e=r*max(map(abs,x0))/(1-r)
    print('size / normC / err:',m,fmt(Cnorm),float(e))
    lows=[z-e for z in x0];highs=[z+e for z in x0]
    print('all weights + lambda:',[(fmt(a),-fmt(-b)) for a,b in zip(lows,highs)])
    return lows,highs
I=list(range(7)); S=[i for i in I if i!=2]
lo,hi=table(I)
assert hi[5]<F(-272,10**6)
lo,hi=table(S)
assert min(lo[:-1])>0
assert lo[S.index(5)]>F(1593,10**6)
Pup=sum((floor_dist(2,j)+F(1,B))*hi[k] for k,j in enumerate(S))
print('nonactive potential upper vs active lambda lower',-fmt(-Pup),fmt(lo[-1]))
assert Pup<F(11983,1000)<F(12638,1000)<lo[-1]
```

## Smooth closed curves, including an explicit radius
Embed each center p_i in the first coordinate plane of R⁴. Let C_i={(p_i,r cos θ,r sin θ):θ∈[0,2π)} and A=∪C_i. It is a compact smoothly embedded 1-manifold without boundary. Let σ_i be uniform probability measure on C_i, and let D^r_ij be the average of distance between independent uniform points on C_i and C_j. For a point of C_i, its potential under σ_j is precisely D^r_ij, independent of angle because simultaneous rotations of the common last coordinate plane are isometries and preserve σ_j. Hence the full signed equalization problem and the positive candidate supported on the same six circles are solved by the same two finite linear systems with D^r replacing D. Their corresponding signed or nonnegative component masses multiply the σ_i. Their optimality against *all* finite signed or probability measures, not just rotation-invariant ones, follows from the same energy inequality as above; strict conditional negative definiteness holds on compact Euclidean sets (Finch Lemma A.2).

Each entry difference |D^r_ij−D_ij|≤2r by the reverse triangle inequality (now also on the nonzero diagonal). For an explicit r=10⁻⁸, use the same rational K₀, test ||C||∞<15 and ||x₀||∞<13 (true for both systems directly from the script). The ∞-norm of K^r−K₀ is at most 2kr+(k−1)10⁻¹⁰<1.5×10⁻⁷. The same inverse defect bound gives ||x^r−x₀||∞<3×10⁻⁵. Thus the full signed target mass remains negative and all six positive weights remain positive, with active λ still above 12.638−3×10⁻⁵. For the omitted row, compare to the discrete positive solution v. Its rounded reference distance row has entries at most 25; its true perturbation by r is at most 2r+10⁻¹⁰ in each entry. The perturbed positive candidate has sum one, so the extra error from entries is ≤2r+10⁻¹⁰. The discrete and continuous weights are both within 3×10⁻⁵ of x₀, so the potential at point 2 increases by less than 6·25·6×10⁻⁵+2·10⁻⁸+10⁻¹⁰<0.01. It remains strictly below λ. Thus the whole circle C₅ lies in the support of the extremal probability measure and has strictly negative signed equilibrium density w₅/(2πr) at every point. No approximation of an unbounded signed density or a purported optimizer was used.

## Other witness and small-case observation
Independent numerical planar witness (integer rescaled) [(-100,-33),(-70,-12),(-20,-42),(50,39),(130,12),(140,9),(140,27)]. At index 1 its apparent signed mass is −0.000105751 and positive mass +0.001110448; index 4 is the excluded point. This is not needed and was not run through the interval checker; do not count separately.

For metric sets on at most four points the support inclusion does hold (not part of the disproof). If full signed optimum has negative coordinate i and the signed saddle on the deletion face i=0 is nonnegative, its extrapolation slope in adding i is nonpositive and it is also the full probability optimum. One direct proof: for any x with x_i≥0, rewrite the signed directional maximum along affine slices x_i=t as a strictly concave univariate quadratic with full optimum at w_i<0 (the Hessian restricted to zero total mass is negative definite). Over t≥0 the maximum is at t=0, where the unconstrained remaining saddle is feasible. A three-point Euclidean metric always has a nonnegative signed equilibrium (Finch §3), including collinear equality. Therefore on at most four points every negative coordinate is absent from the positive optimum. No assertion of minimality for seven; unresolved here are cases of five or six sites.

Primary: https://arxiv.org/html/2611.31045v1#S7. This is internal, no publication or external outreach.

## Optional strengthening: smooth closed curves already in R³
The same seven centers yield disjoint smooth circles in three dimensions, with a non-numeric small-radius existence proof. For each center choose an orthonormal basis a_i,b_i for a plane and let u_i(t)=a_i cos t+b_i sin t; the component is p_i+r u_i(t), all with a common r. Distances between components have uniform smooth expansion
k_ij(t,s)=d_ij+r e_ij·u_i(t)−r e_ij·u_j(s)+O(r²), e_ij=(p_i−p_j)/d_ij,
with remainder bounded by C_k r² in every C^k norm. This follows by Taylor expansion of the Euclidean norm on vectors bounded away from zero, differentiating on the two compact parameter circles. Within one circle the operator is rL, convolution with 2|sin((t−s)/2)| for normalized measure ds/(2π). Its Fourier multipliers are 4/π at frequency zero and −4/[π(4n²−1)] at nonzero frequencies. Thus L⁻¹ on zero-mean functions is bounded H³→H¹. All densities below are relative to normalized angular probability measure.

Write prospective signed equilibrium density at component i as m_i+h_i, with h_i zero mean. Project equalization onto zero-mean parts of output. For i≠j, the cross operator evaluated on h_j, then projected, is O(r²) from L² to H³: each constant and linear term of the kernel vanishes either by its input mean or by projection. The cross operator on a constant m_j has zero-mean part r m_j e_ij·u_i + O(r² |m_j|) in H³. Dividing by r and applying L⁻¹ therefore gives a finite-product H¹ equation h=h⁰(m)+B_r h+O(r)||m||, with ||B_r||≤C r and
h_i⁰(t)=(3π/4)(Σ_{j≠i}m_j e_ij)·u_i(t).
For sufficiently small positive r this uniquely solves by a Neumann inverse and has H¹ error O(r)||m||. The H¹→C⁰ embedding on the circle (or Fourier Cauchy–Schwarz) gives the same uniform convergence. Averaging potentials on each circle gives a finite system with effective matrix D+O(r), since cross constants are d_ij+O(r), intra-component terms are O(r), and cross contributions from h_j are O(r)||h_j|| using input mean zero. This augmented matrix is invertible for small r by continuity, giving m=w+O(r), where w is the discrete signed system above. These constructed densities have constant potential exactly and are hence the signed equilibrium, with no need for weak compactness of signed measures.

Now choose only the plane of component i=5 perpendicular to g=Σ_{j≠5} w_j e_{5j}, a fixed vector in R³ determined by the finite signed solution (if g=0 use any plane). Its leading h_i⁰ for m=w vanishes. The whole continuous signed density on component 5 tends uniformly to the strictly negative w₅. For any positive measure on the union, let z be its component mass vector. The same reverse triangle inequality gives |I(μ)−zᵀDz|≤2r, without any regularity requirement. By compactness of the probability simplex and the unique discrete optimum v, optimal positive cluster masses converge to v as r↓0: every subsequential limit maximizes the discrete energy using the uniform-per-circle candidate as a comparison. In particular their mass on component 5 is positive for small r. This proves a smooth R³ embedded compact 1-manifold example (without boundary, disconnected), not a smooth planar or connected example. The simpler R⁴ proof above gives explicit r and needs no Fourier argument.
