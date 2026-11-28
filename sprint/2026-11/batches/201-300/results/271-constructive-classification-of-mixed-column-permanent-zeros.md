# Constructive classification of mixed-column permanent zeros

**Source:** [Original problem](https://mathoverflow.net/questions/385948/bunch-of-matrices-with-vanishing-permanents).

**Exact source/scope.** [Seva, MathOverflow 385948 (March 2021)](https://mathoverflow.net/questions/385948/bunch-of-matrices-with-vanishing-permanents) asks for all nonsingular \(A,B\in M_n(\mathbb F_p)\), \(p\ge5\), for which \(\operatorname{per}(AL+BM)=0\) for every diagonal \(L,M\). It explicitly rejects a mere mixed-minor coefficient test and says a useful necessary condition is preferable to a formal characterization. The primary page had no posted answer in the checked version; exact ID/title and combined mathematical searches found no exact all-\(n\) answer. The question cites Akbari–Jamaali–Fakhari and Solymosi as background; the known permanental rank problem allows arbitrary columns from a concatenation (not one from each paired pencil) and is not this problem. [Seva's related MO390655](https://mathoverflow.net/questions/390655/subspaces-of-vanishing-permanent) and [arXiv:2512.03221](https://arxiv.org/html/2512.03221) concern a common column subspace or random rectangular matrices, not this exact paired-pencil classification.

The all-\(n\) result below is a **constructive parametrization by successive lines and planes in explicit linear spaces**, with no coupled polynomial solving or dead branches in the column-span stage. It does not claim a closed list of canonical equivalence classes or efficient time polynomial in \(n\). The \(n\le3\) results are fully explicit geometric classifications and counts, independent of whether one calls the all-\(n\) algorithm a structural classification.

## All dimensions: exact choice of independent linear directions

For columns \(a_j,b_j\), only \(U_j=\langle a_j,b_j\rangle\) matters; the family \(AL+BM\) consists of all choices of one vector from each \(U_j\). Identify a vector \(u=(u_i)\) with the degree-one form \(\sum_i u_i x_i\) in the square-zero algebra
\[
 R=\mathbb F_p[x_1,\ldots,x_n]/(x_1^2,\ldots,x_n^2).
\]
For \(n\) column forms \(c_j\), the coefficient of \(x_1\cdots x_n\) in \(\prod_j c_j\) is the permanent. The top-product pairing \(R_1\times R_{n-1}\to\mathbb F_p\) is nondegenerate: \(x_i\) is paired with the square-free monomial missing \(x_i\).

Start with any nonsingular \(A=(a_1,\ldots,a_n)\) of permanent zero; below is a freely constructible parametrization of all such \(A\). Set
\[
 P_0=\mathbb F_p\,1,\qquad S_k=\prod_{j>k}a_j\in R_{n-k}\quad(1\le k\le n).
\]
For \(k=1,\ldots,n\), perform this step:
1. Compute the cofactor span \(H_k=S_kP_{k-1}\subset R_{n-1}\) and its orthogonal complement \(K_k=H_k^\perp\subset R_1\).
2. Choose freely any line or plane \(U_k\) containing \(a_k\) within \(K_k\).
3. Update \(P_k=U_kP_{k-1}\subset R_k\), where the right side denotes the span of products.

At the end choose any independent transversal \(b_k\in U_k\), with the additional condition \(\langle a_k,b_k\rangle=U_k\) for an exact classification of the span tuple. The at-most-one-line-per-plane exclusion does not cause a dead end: any constructed span tuple has one transversal already, \(A\). Choose \(b_j=a_j+t_jv_j\) for each plane, where \(v_j\in U_j\setminus\langle a_j\rangle\) and \(t_j\ne0\). While modifying columns sequentially in this form, the current determinant is affine as a function of the new \(t_j\), nonzero at \(t_j=0\), and at most one nonzero \(t_j\) is forbidden. Since \(p\ge5\), there is always an independent transversal with every chosen plane genuinely spanned; every other such transversal is also permitted and gives a valid pair.

**Proof and distinction from a coefficient test.** Inductively \(P_{k-1}a_k S_k=0\), including the initial assumption \(\operatorname{per}A=0\). Therefore \(a_k\in K_k\). Exactly the choices in step 2 preserve the zero invariant \(P_k S_k=0\); every prefix of choices can always be completed by later \(U_j=\mathbb F_p a_j\). At \(k=n\), \(P_n=0\) is precisely universal vanishing. Conversely, if the final tuple is valid then every prefix has zero product with the remaining \(a_j\), so each target \(U_k\) is among the permitted choices at its step. This gives finite-field **free linear-space fibers for generating all solutions**, not just checking the author's simultaneous mixed-minor equations on a given pair.

There are exactly \(1+(p^{n-h_k-1}-1)/(p-1)\) options for \(U_k\), where \(h_k=\dim H_k\), the one accounting for the line. In particular \(h_k=n-1\) forces \(b_k\) proportional to \(a_k\) in that prefix. If a prefix \(P_k\) itself becomes zero, every later line/plane containing the respective \(a_j\) is freely available. The computational rank governing each step is a subspace rank in dimension \(n\). One can compute all generators without separately evaluating a permanent for every mixture: multiply linear forms in square-free degree by tracking row subsets. The number of coefficients across a prefix recursion with at most two basis vectors per \(U_j\) is bounded by \(\sum_{k=0}^n\binom nk 2^k=3^n\). Each update and each suffix-contraction per column takes at most a polynomial factor in \(n\) per coefficient. This gives an \(O(\operatorname{poly}(n)3^n)\) arithmetic implementation along each generated branch, and helps when only a few columns vary. An elementary necessary condition is obtained with any small selected collection of cofactor products: if their span already has dimension \(n-1\), the corresponding column pair is forced to be proportional, regardless of all uncomputed choices.

**Generating the starting \(A\).** For \(n\ge2\), choose its first \(n-2\) independent columns freely, with span \(W\). Fixing those columns gives a symmetric bilinear pairing \(\beta(u,v)\) on the two remaining columns by permanent multilinearity. For each \(u\notin W\), choose \(v\in \ker\beta(u,\cdot)\setminus(W+\mathbb F_pu)\); this generates exactly all admissible \(A\). There is at least one such \(u\) for every independent prefix: if \(\beta=0\) this is immediate, and otherwise \(\beta(u,u)\) is a nonzero quadratic polynomial in characteristic not 2. Over \(p\ge5\) it has a nonzero value, and one may take the witness outside \(W\): if \(u_0\in W\) has \(\beta(u_0,u_0)\ne0\), vary \(u_0+t z\) for \(z\notin W\) and \(t\ne0\); a degree-2 polynomial cannot vanish at all \(p-1\) choices. For such \(u\), \(\ker\beta(u,\cdot)\) is a hyperplane different from \(W+\mathbb F_pu\), so it offers admissible \(v\). For \(n=1\) no pair exists.

## Explicit dimension two and three

For \(n=2\), the bilinear permanent pairing has matrix with zero diagonal and ones off-diagonal, so nonsingularity of the pairing forces both \(U_1,U_2\) to be lines. Their generators have both entries nonzero (a coordinate generator forces the other into the same line). All solutions are row/column-scale equivalent to \(A=\begin{pmatrix}1&1\\1&-1\end{pmatrix}\), \(B=A\operatorname{diag}(\lambda_1,\lambda_2)\), \(\lambda_i\ne0\). Directly, \(A\) has \(p-1\) choices for each of the first two entries and \(p-1\) choices for the scaling of the perpendicular second column, so there are \((p-1)^5\) ordered pairs.

For \(n=3\), with \(T(x,y,z)=\operatorname{per}[x\,y\,z]\), define
\[
 Q(z)=\begin{pmatrix}0&z_3&z_2\\z_3&0&z_1\\z_2&z_1&0\end{pmatrix},
 \qquad T(x,y,z)=x^\top Q(z)y,\quad \det Q(z)=2z_1z_2z_3.
\]
We work only with tuples admitting independent transversals; the input condition \(A,B\) nonsingular enforces this.

- **Two fixed lines.** After permuting columns, let \(U_2=\langle y\rangle,U_3=\langle z\rangle\) with \(y,z\) independent. The single line or plane \(U_1\) can be any inside \(H=(Q(z)y)^\perp\), not contained in \(\langle y,z\rangle\). If \(Q(z)y=0\), this means any line/plane meeting that transversality restriction. The exceptional zero occurs exactly when \(y,z\) have the same two-coordinate support and their two nonzero coordinate ratios differ by a minus sign. To see this, the equations are \(y_i z_j+y_j z_i=0\) for all \(i<j\). A mismatch in supports forces one vector to be zero; three common nonzero coordinates would force each pair of ratios opposite, impossible in odd characteristic; a one-coordinate support is inconsistent with independence.
- **Exactly two planes.** Let \(U_3=\langle z\rangle\). The pairing \(Q(z)\) must be singular or it cannot annihilate the product of two planes. Thus \(z\) has a zero coordinate. Every nonzero \(z\) with a zero coordinate has \(\operatorname{rank}Q(z)=2\). Each plane must contain the one-dimensional radical \(R_z\) (the restriction maps into the other plane's one-dimensional annihilator). In the two-dimensional nondegenerate quotient by \(R_z\), the two projected lines have to be perpendicular; this condition is sufficient. Retain exactly the independent transversals in those planes and the fixed line.
- **Three planes impossible.** Singularity of \(Q(z)\) for every \(z\in U_3\) forces \(U_3\) to be one coordinate plane. For if all three coordinate functionals restrict nontrivially to the plane, their zero lines have union at most \(1+3(p-1)<p^2\). Say \(z_3=0\) throughout \(U_3\); then \(\ker Q(z)=\langle(z_1,-z_2,0)\rangle\) for nonzero \(z\). These lines span \(U_3\) and both \(U_1,U_2\) contain all of them, so \(U_1=U_2=U_3\), contradicting independence.

### Closed \(n=3\) counts

Put \(q=p\), \(t=q-1\), \(d=q^2-q\), \(e=q^3-q^2\), and define
\[
 P=(q^3-1)(q^3-q),\quad W_0=3(q^2-1)d,\quad
 W_1=2t^4\mathbf1_{3\mid q-1},\quad Z=3t^3,\quad G=P-W_0-W_1.
\]
The exact counts of ordered pairs with \(j\) planes among \(U_1,U_2,U_3\) are
\[
 \begin{aligned}
 M_0&=t^3(dG+eZ),\\
 M_1&=3t^2\big[d(d-t)G+e(e-t)Z\big],\\
 M_2&=3t\left[3t^2(dt^2)^2+3t^2\left((q^2-1)d(td+t^4)+t^5(q^4+q)\right)\right],\\
 M_3&=0.
 \end{aligned}
\]

For \(M_0,M_1\), \(P\) counts all ordered independent \(y,z\). In the exceptional \(Z\) cases the hyperplane is the entire ambient space, so there are \(e\) choices for \(a_1\) and \(e-t\) nonproportional choices for \(b_1\). For \(G\) cases, \(H\) is a genuine plane different from \(\langle y,z\rangle\); there are \(d\) and \(d-t\) analogous choices. The other cases have \(H=\langle y,z\rangle\) and are unusable. To check the counts, \(W_0\) counts independent pairs lying in some coordinate plane, including the \(Z\) exceptional zero cases. If the union of supports is all three coordinates and neither vector has full support, then whichever vector has support two has nonzero \(T(y,y,z)\) (swapping the vectors if needed), because the other has a nonzero entry in the missing coordinate. If one vector \(y\) has full support, let \(r_i=z_i/y_i\). The plane equality is precisely \(\sum r_i=\sum_{i<j}r_ir_j=0\). If any \(r_i=0\) these two equations force every ratio to vanish. Otherwise the ratios must be the three distinct elements \(r,r\omega,r\omega^2\) for a primitive cube root of unity, giving \(W_1\) ordered pairs. The projected cofactor is nonzero in those cases by the preceding characterization of zero. Multipliers \(t^3\) for \(M_0\), or \(3t^2\) for \(M_1\), come from scalar choices in the fixed lines and the choice of active column.

For \(M_2\), fix the single line column \(z\). In the quotient of \(Q(z)\) by its radical the symmetric pairing is hyperbolic: when \(z_3=0\), use the image of \(e_3\) and a vector in the first two coordinates outside the radical, each isotropic and with nonzero mutual pairing. There are two isotropic lines, and \(t=q-1\) ordered choices of a nonisotropic line with its distinct perpendicular line. If \(z\) has one nonzero coefficient (there are \(3t\) choices), then \(z\) is in the radical. The planes must be different, and each of \(a_j,b_j\) projects nontrivially; per active slot there are \(d(d-t)=dt^2\) choices. If \(z\) has two nonzero coefficients (there are \(3t^2\) choices), its image is nonzero and isotropic. An equal-plane pair is possible only for the *other* isotropic line. For that pair choose an ordered basis \((a_1,a_2)\) of the common plane in \((q^2-1)d\) ways and a basis \((b_1,b_2)\) with \(b_j\) not proportional to \(a_j\) in \(td+t^4\) ways (split according as \(b_1\) is or is not in the line of \(a_2\)).

Finally for a distinct perpendicular pair when \(z\) has support two, its quotient has nonzero projected components in both lines. Each plane has \(q+1\) projective points, radical at \(\infty\) plus affine slopes \(x\in\mathbb F_q\). The pairs giving dependent transversals with \(z\) are one bijective matching of the projective point sets: \(\infty\) matches \(\infty\); finite slopes match by \(x\mapsto c-x\) for some \(c\in\mathbb F_q\). See coordinates \(z=(c,1,1),\,u=(x,s,0),\,v=(y,0,r)\) in a basis spanning the common radical and the projected directions. Relabeling colors by this bijection leaves exactly a proper four-cycle coloring condition: the two A-points and the two B-points differ across planes, and within each plane the A- and B-point differ. There are \(q^4+q\) colorings and \(t^4\) scalar choices, times \(t\) choices of distinct perpendicular pair. The outside multiplier \(3t\) chooses the position of the fixed column and B's nonzero scalar on it.

Independent C++ exhaustive projective-subspace enumeration matches these formulas at \(p=5,7,11\):
- \(p=5\): \(18432000,\ 294912000,\ 523468800,\ 0\).
- \(p=7\): \(1005250176,\ 23279477760,\ 46911674880,\ 0\).
- \(p=11\): \(192390000000,\ 6969600000000,\ 15594480000000,\ 0\).

## Structural limits and a low-dimensional rank obstruction

1. A proportional column pair is **not** necessary in dimensions \(n\ge4\). For \(n=4\) take the invertible permanent-zero Hadamard block \(H=\begin{pmatrix}1&1\\1&-1\end{pmatrix}\) and \(A=\operatorname{diag}(H,I_2)\), \(B=\begin{pmatrix}H&0\\I_2&H\end{pmatrix}\). Each paired column spans a plane. Every mixed choice remains block-lower-triangular with permanent-zero upper-left block, so the total permanent is zero. Denseness of input support also does not help by itself: in dimension 6 take \(H=I_3+J_3\), \(A=\begin{pmatrix}H&H\\H&-H\end{pmatrix}\), and \(B=A\operatorname{diag}(P,P)\) for a cyclic permutation of the three columns. These are invertible, all entries are nonzero, and each paired column spans a plane. Applying the row permutation swapping the two groups of three rows leaves the first three mixed columns invariant and negates the last three. The permanent is unchanged by row permutation, and is simultaneously negated by column multilinearity, so vanishes. More generally any monomial row symmetry gives this type of necessary-character comparison when each \(U_j\) lies in a single eigenspace: the product of the eigenvalues on the slots, if different from the permanent multiplier of that row symmetry, forces zero. This is a sufficient mechanism, not an exhaustive family.

2. There is no universal bounded number of replacements from each end whose mixed tests suffice. For \(m\ge2\) form a \(2m\)-square signed matrix \(C\) as the adjacency matrix of two disjoint directed \(m\)-cycles, with extra arcs from the last vertex of each cycle to the first vertex of the other. Give one cross arc weight \(-1\) and every other arc weight \(+1\). The only full cycle covers are the pair of \(m\)-cycles (weight \(+1\), even sign) and the spanning \(2m\)-cycle (weight \(-1\), odd sign). Thus \(\operatorname{per}C=0\), \(\det C=2\). The only nonempty proper induced vertex sets with a cycle cover are exactly the two \(m\)-cycle vertex sets; a cycle using any cross arc must use both extra arcs and all vertices. Replacing designated columns of \(C\) by their identity columns evaluates the principal permanent on the remaining vertices. Now let \(A=C\oplus I_{2m}\) and \(B=I_{2m}\oplus C\). Each end and every mixture within \(m-1\) replacements of either end has permanent zero, but at \(m\) replacements from \(A\) one can retain an entire single \(m\)-cycle in the first block and keep the second block unchanged, giving permanent \(1\). Thus even knowing both end permanents and all bounded-order cofactor/Hessian analogues is not generally sufficient.

3. In dimension four, partition the slots into unordered pairs \(ij\,|\,kl\). In square-free degree two let \(P_{ij}=U_iU_j\subset R_2\). The perfect pairing \(R_2\times R_2\to R_4\cong\mathbb F_p\) pairs each two-index set with its complement. Thus the dimensions must obey \(\dim P_{ij}+\dim P_{kl}\le6\), immediately excluding two full rank-four pairs or a rank-four pair opposite a rank-three pair. These dimensions use only \(2\times2\) permanents. There is an explicit structural description for two disjoint planes \(U,V\) to have \(\dim UV<4\): either they contain vectors with the same two-coordinate support and opposite coordinate ratios, or \(U+V\) is a coordinate four-space and both planes are totally isotropic for some invertible diagonal bilinear form on that space. This local classification works in every ambient dimension. Indeed in ordinary symmetric degree two, \(U\otimes V\) embeds as products with symmetric matrices of block form \(\begin{pmatrix}0&C\\ C^\top&0\end{pmatrix}\) in a basis of \(U+V\), after a harmless factor of \(2\). Square-free degree two forgets diagonal squares. A nonzero diagonal product matrix must have rank \(2\operatorname{rank}C\). If this is two, it is a single product \(uv\) and the two-coordinate ratio argument above applies. If it is four, its image is exactly \(U+V\), a coordinate four-space; inverting the off-block matrix again gives an off-block matrix, so the inverse diagonal form restricts to zero on \(U\) and on \(V\) individually. Conversely that diagonal form, when inverted, gives a diagonal matrix of the required off-block product type. This is a usable rank-defect obstruction but is not separately claimed as a geometric classification in dimension greater than three.

## Independent projective census replay

Compile with `g++ -O3 replay.cpp -o replay`; run `./replay 5`, `./replay 7`, `./replay 11`. It tests only products of basis representatives by multilinearity and counts field-vector lifts by inclusion-exclusion on pairs of projective choices.

```cpp
#include <array>
#include <cassert>
#include <iostream>
#include <map>
#include <vector>
using namespace std;
using V=array<int,3>;
int Q;
int mod(int x){x%=Q; return x<0?x+Q:x;}
int dot(V a,V b){return mod(a[0]*b[0]+a[1]*b[1]+a[2]*b[2]);}
V cof(V b,V c){return {mod(b[1]*c[2]+b[2]*c[1]),mod(b[0]*c[2]+b[2]*c[0]),mod(b[0]*c[1]+b[1]*c[0])};}
int per(V a,V b,V c){return dot(a,cof(b,c));}
int det(V a,V b,V c){return mod(a[0]*(b[1]*c[2]-b[2]*c[1])+a[1]*(b[2]*c[0]-b[0]*c[2])+a[2]*(b[0]*c[1]-b[1]*c[0]));}
struct U {vector<int> all; vector<int> basis;int plane;};
int main(int argc,char**argv){
 Q=stoi(argv[1]);
 vector<V> v;
 for(int a=0;a<Q;a++)for(int b=0;b<Q;b++)for(int c=0;c<Q;c++)
 if((a==1)||(!a&&b==1)||(!a&&!b&&c==1))v.push_back(V{a,b,c});
 int N=v.size();
 vector<U> S;
 for(int i=0;i<N;i++)S.push_back(U{{i},{i},0});
 for(int i=0;i<N;i++){
  vector<int> z;
  for(int j=0;j<N;j++)if(dot(v[i],v[j])==0)z.push_back(j);
  S.push_back(U{z,{z[0],z[1]},1});
 }
 long long total[4]={};
 for(const auto& X:S)for(const auto& Y:S)for(const auto& Z:S){
  bool ok=true;
  for(int x:X.basis)for(int y:Y.basis)for(int z:Z.basis)if(per(v[x],v[y],v[z]))ok=false;
  if(!ok)continue;
  vector<V> feasible;
  for(int x:X.all)for(int y:Y.all)for(int z:Z.all)if(det(v[x],v[y],v[z]))feasible.push_back(V{x,y,z});
  if(feasible.empty())continue;
  int bits=X.plane+2*Y.plane+4*Z.plane;
  for(int sub=bits; ;sub=(sub-1)&bits){
   map<V,int> M;
   for(V u:feasible){
    for(int t=0;t<3;t++)if(!(sub&(1<<t)))u[t]=0;
    M[u]++;
   }
   int ss=__builtin_popcount(sub)%2?-1:1;
   for(auto [u,c]:M)total[X.plane+Y.plane+Z.plane]+=ss*c*c;
   if(!sub)break;
  }
 }
 long long f=1;for(int k=0;k<6;k++)f*=Q-1;
 for(int k=0;k<=3;k++)cout<<total[k]*f<<' ';
 cout<<endl;
}
```
