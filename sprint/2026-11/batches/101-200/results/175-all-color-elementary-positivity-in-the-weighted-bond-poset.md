# All-color elementary positivity in the weighted bond poset

**Primary source:** [Original problem](https://arxiv.org/html/2608.08692v2#S6).

**Verified scope:** Entire C6.21(1),(2), hence C4.12(1),(2), in one bundle: all-graph alternating e-positivity and rankwise edge monotonicity of Ψ.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

---

# Weighted-bond gamma monotonicity under adding edges

**Full proof of González D’León–Wachs Conjecture 4.12(2); the same proof also gives their companion C4.12(1), one theorem bundle.** It proves coefficientwise monotonicity by an exact new deletion–contraction recursion in the gamma variable. The initial two-variable proof is followed by a separate all-variable argument below.

## Exact scope and priority
R. S. González D’León and M. L. Wachs, *Weighted bond posets and a new chromatic symmetric function*, current [arXiv:2608.08692v2](https://arxiv.org/abs/2608.08692), revised November 19, 2026. [Conjecture 4.12](https://arxiv.org/html/2608.08692v2#S4) asks that (-1)^(n-k) μ_G(t) and the analogous difference for a spanning subgraph H with the same component count be gamma-positive. Their Corollary 4.7 (and stronger Corollary 6.20) only compare graphs under a simultaneous perfect labeling. Searches of exact numbered statement, DOI and relevant terms in authors/later papers, TruReTuring, Hexagon, Diderot, and MathDB surfaced no exact prior solution as of November 28. [TruReTuring](https://www.trureturing.org/research/gonzalez-dleon-wachs-conjecture-4-13-2-refutation/) refutes **different** C4.13(2), real-rootedness of the same difference, via a gamma-positive difference. The Avila–Carrillo–González D’León [weighted hypergraph/nestohedron paper](https://arxiv.org/abs/2609.15784) is different; it computes an h-polynomial and implies the tree specialization, not gamma monotonicity. Drilling to a distinct public resolution should continue before claiming novelty externally.

## Definitions and exact inversion
Use a polynomial variable z. Let h_{-1}=0, h_0=h_1=1, and h_j=h_{j−1}−z h_{j−2} for j≥2. These are the complete homogeneous symmetric functions in two variables after e_1=x+y is set to 1 and e_2=xy to z. Equivalently h_j is h_j(1,t)/(1+t)^j under z=t/(1+t)^2. For a graph Q let P_Q be its ordinary bond poset, the connected-block set partitions ordered by refinement; all graphs here are finite simple, with contraction simplifying loops and parallel edges. Write 0 for singleton partition. Define the incidence-algebra kernel
  Z_Q(ρ,σ)=Π_{B∈σ} h_{r_B(ρ)−1},   ρ≤σ,
where r_B(ρ) is the number of ρ-blocks contained in B, and zero if incomparable. The diagonal is 1, so let m_Q=Z_Q^−1. The interval [0,σ] is a product of the bond lattices of Q[B], with factored kernel; hence m_Q(0,σ)=Π_{B∈σ} m_{Q[B]}(0,1). For connected Q on n vertices, the identity (m_Q Z_Q)(0,1)=δ_{0,1} is precisely the source recurrence (5.3), with the trivial singleton base. Therefore m_Q(0,1) equals the source top weighted Möbius symmetric function after this two-variable normalization. For connected Q put
  Γ_Q=(-1)^(n−1) m_Q(0,1),   S_Q=Σ_{π∈P_Q} m_Q(0,π) h_{|π|−2},
  R_Q=(-1)^(n−2) S_Q.
Use the same (unnormalized) S_Q definition even when Q is disconnected. For a singleton Γ=1 and R=S=0. Each source normalized top is homogeneous in x,y of degree n−1 and symmetric. Writing it in e_1,e_2, setting e_1=1 and e_2=z retains exactly the gamma coefficients: e_1^(n−1−2j)e_2^j becomes (1+t)^(n−1−2j)t^j before normalization. Thus the sought gamma positivity is exactly Γ-difference coefficient positivity.

## Exact edge recursions
Let G be connected and choose an edge e=uv; H=G−e may be disconnected for this intermediate lemma, and K=G/e. In P_G divide the elements into the down-closed set L of partitions with u,v in separate blocks and the complementary up-closed set U. The set L, with all its relations, is identical in P_H: such blocks cannot use e. The poset U is identified with P_K by contracting e. The set U∩P_H is an upper filter in U. Indeed, if an H-connected block already contains u,v, replace any use of e by an H-path in that block when verifying connectivity of a coarser block. The other blocks cannot use e.

Put J=U\P_H, the set of new partitions. For π∈U interpret m_H(0,π)=0 when π∉P_H. Partitioning the matrix of Z into L and U gives an upper block-triangular matrix; its inverse has cross block −Z_LL^−1 Z_LU Z_UU^−1. The inverse entries on U∩P_H agree with those on U because this is an upper filter (every interval above a member stays within it). The L entry is unchanged because L is the same down-set in both. Subtracting the two cross-block formulas gives
  m_G(0,π)−m_H(0,π) = − Σ_{σ∈J,σ≤π} I_σ m_G(σ,π),
  I_σ=Σ_{ρ∈L,ρ≤σ} m_G(0,ρ) Z_G(ρ,σ).
Outside U the difference vanishes. This argument remains valid when H is disconnected, since P_H then simply has no U part if e was a bridge in G.

For σ∈J its one block B containing u,v splits in H[B] into exactly two connected components U_0,V_0, distinguished by their endpoint. Any admissible ρ∈L with ρ≤σ splits over these two components. Each other block C of σ contributes the factor Σ_{ρ_C}m_{G[C]}(0,ρ_C) h_{|ρ_C|−1}=(mZ)(0,1), which vanishes unless C is a singleton. Therefore only σ with all remaining blocks singletons contribute. For its distinguished block, write a,b for the block counts of the two lower partitions. The recurrence for h_j gives the identity
  h_{a+b−1}=h_{a−1}h_{b−1}−z(h_{a−2}h_{b−1}+h_{a−1}h_{b−2})
for a,b≥1 (use h_{p+q}=h_p h_q−z h_{p−1}h_{q−1} and h_b=h_{b−1}−z h_{b−2}). In each product the unshifted term again sums to zero unless its component is a singleton. Consequently I_σ is:
* 1 if B={u,v};
* −z S_D if H[B] has exactly one singleton component and the other component is a connected induced graph D of size ≥2;
* 0 otherwise.

Let W_e be the finite set of B of the second kind. Each contributes once with D the nonsingleton H[B] component. The interval of coarsenings of σ with unique nonsingleton block B is the bond poset of G/B with unchanged kernels and unchanged block counts, because each contraction replaces its whole lower block by one vertex. Taking π=1 for G gives, if H connected,
  Γ_G−Γ_H = Γ_K + z Σ_{B∈W_e} R_D Γ_{G/B}.
If H is disconnected, take the left side to be Γ_G instead, since the raw m_H(0,1_G) was zero by convention. The signs match: d=|D|, n=|G|, |G/B|=n−d, and the sign of S_D m_{G/B}(0,1) is (-1)^((d−2)+(n−d−1))=(-1)^(n−1). The leading minus m_K becomes Γ_K since K has n−1 vertices.

Alternatively multiply the same Δm formula by h_{|π|−2}, sum over all π, and swap sums using the same contraction. This gives, whether H is connected or not,
  S_G−S_H = −S_K + z Σ_{B∈W_e} S_D S_{G/B}.
If H connected, after normalization this reads
  R_G−R_H = R_K + z Σ_{B∈W_e} R_D R_{G/B},
because (d−2)+(n−d−2)=n−4 has the parity of n−2. For a singleton quotient S=R=0 avoids the negative-index case.

## Induction and conclusion
Prove Γ and R coefficientwise nonnegative for all connected graphs, with induction first on vertex count, then edge count among graphs of the same size. For one vertex they are 1 and 0. For K2 they are 1 and 1 directly. For any tree T on ≥3 vertices choose a leaf edge. Its deletion leaves an isolated vertex and a connected graph Q with |Q|≥2. Every partition of T−e has one more block than the corresponding partition of Q, so S_{T−e}=Σ_{π∈P_Q}m_Q(0,π)h_{|π|−1}=(m_Q Z_Q)(0,1)=0. Thus both displayed edge recursions express Γ_T and R_T themselves as sums of products of nonnegative polynomials on strictly smaller connected graphs. If G is not a tree, choose a nonbridge edge e so H remains connected and has fewer edges. Both differences are coefficientwise nonnegative by the induction on vertices: K, D and G/B all have strictly fewer vertices and are connected. Reinstating H proves nonnegativity for G. In fact this argument proves positivity of the two edge differences for **every** nonbridge edge, not merely the chosen inductive edge.

For general G and its spanning subgraph H with the same number of components, their component vertex sets coincide. Each connected component pair is joined by single-edge additions maintaining its fixed vertex set and connectivity, and telescoping the Γ differences gives coefficientwise monotonicity. Both Γ and the source polynomial multiply over distinct components; hence the products for G and H are ordered coefficientwise, since all factors are nonnegative and the individual differences are nonnegative. The normalization of every product agrees with the source sign (-1)^(n-k) and total gamma degree normalization n−k. This proves C4.12(2) without extra restrictions, and by the same induction C4.12(1).

# General all-variable strengthening (supersedes the opening limitation)

The full all-variable argument below proves **González D’León–Wachs Conjecture 6.21(1),(2)**. Its two-variable specialization proves **both clauses of Conjecture 4.12**, so these are one closely related theorem bundle. It also extends source Theorem 7.2 (alternating elementary positivity) to every graph and makes every signed homogeneous component monotone under edge addition. This is entirely separate from their Schur-log-concavity C7.3, which is false even for stars.

**Exact priority:** [C6.21](https://arxiv.org/html/2608.08692v2#S6.SS3) in v2 (last revised November 19, 2026) explicitly asks for all graphs in both clauses; the preceding Corollaries 6.19 and 6.20 establish only chordal and simultaneously perfectly labeled graphs, respectively. Author Wachs's [November 18 seminar listing](https://math.washington.edu/events/2026-11-18/weighted-bond-posets-and-new-chromatic-symmetric-function) likewise distinguishes the known chordal result and conjectural all-graph assertion. Exact-number/DOI/title and author searches including later literature, MathDB, Hexagon, TruReTuring, and Diderot did not locate a previous resolution as of November 28. The two related TruReTuring papers cover C4.13(2) and Q7.1, not C6.21.

## 1. Incidence kernel, unnormalized shifts
Work now in the ring Λ_Z of symmetric functions, with complete and elementary generators h_j,e_j. Conventions are h_j=0 for j<0 and h_0=e_0=1. For a graph Q let P_Q be the poset of connected-block set partitions and bottom 0. Use the same kernel as before:
  Z_Q(ρ,σ)=∏_{C∈σ} h_{r_C(ρ)−1} for ρ≤σ,
where r_C(ρ) counts the ρ-blocks inside C; put zero otherwise. Diagonal entries are 1, so C_Q=Z_Q^−1 exists. In particular:
* On [0,σ], the poset and kernel factor over induced subgraphs Q[C]. Therefore C_Q(0,σ)=∏_{C∈σ} M_{Q[C]}: for connected Q the inverse identity at (0,1) and this factorization give exactly recursion (5.3) and the base M_{singleton}=1. This identifies the source invariant without further assumptions on Q.
* If [σ,1] is nonempty, replace each block of σ by one vertex. Its bond poset and kernel become those for the simple contracted graph Q/σ; the subblock counts in each coarser block are unchanged.
* For arbitrary Q define S_r(Q)=Σ_{π∈P_Q} C_Q(0,π)h_{|π|−1−r}, for integer r≥0. If Q is connected of order n define R_r(Q)=(-1)^(n−1−r) S_r(Q) and F(Q)=(-1)^(n−1) M_Q. The inverse identity gives R_0(Q)=0 for n>1 and R_0(singleton)=1. On a singleton all R_r for r>0 vanish and F=1. For any connected Q, R_r(Q)=0 for r≥n.

## 2. Edge cross-block formula
Let G be connected, e=uv any edge, H=G−e. The lower ideal L consisting of partitions separating u,v is identical in P_G and P_H. Its complement U in P_G is the upper filter joining u,v, naturally P_{G/e}. The old part U∩P_H is an upper filter in U: if an H-connected block already contains both endpoints, replacing occurrences of e by an H-path in that block shows that any coarser G-connected block containing it is H-connected as well. New partitions J=U\P_H therefore contain a unique block B whose G-connectivity needs e. The graph H[B] has exactly two connected components, say A and D, with u∈A and v∈D, because deleting one edge from connected G[B] splits it in at most two.

The cross block of the inverse of an upper triangular block matrix is −Z_LL^−1 Z_LU Z_UU^−1. Applying it to P_G and P_H and subtracting yields, with C_H(0,π)=0 for a new π,
  C_G(0,π)−C_H(0,π) = − Σ_{σ∈J,σ≤π} I_σ C_G(σ,π),    π∈U,
  I_σ = Σ_{ρ∈L,ρ≤σ} C_G(0,ρ) Z_G(ρ,σ).
Why subtraction removes exactly the old σ terms: L has the same entire restricted kernel on both graphs; whenever σ∈U∩P_H, its whole upper filter is unchanged and its inverse entries above it coincide. If π is new, no old σ≤π is possible, so the same expression remains valid. Outside U all bottom inverse entries agree.

For σ∈J, every lower ρ∈L splits over A,D and over all other σ-blocks. Every other block C supplies a multiplicative factor (C_{G[C]}Z_{G[C]})(0,1), so I_σ vanishes unless every other block is a singleton. The surviving σ are therefore canonically indexed by subsets B⊆V(G) containing u,v for which H[B] has exactly two connected components A,D separating them. Each such B contributes once. For lower partitions on A and D with a and b blocks, respectively, the root factor is h_{a+b−1}.

## 3. Divided difference is the sign cancellation
Let H_series(w)=Σ_{j≥0}h_j w^j and E_series(w)=Σ_{j≥0}e_j w^j. They satisfy H_series(w) E_series(−w)=1. Thus
  (H_series(s)−H_series(t))/(s−t)
  =H_series(s)H_series(t) (E_series(−t)−E_series(−s))/(s−t).
Compare the coefficient of s^(a−1)t^(b−1) for a,b≥1:
  h_{a+b−1}=Σ_{i,j≥0} (-1)^(i+j) e_{i+j+1} h_{a−1−i} h_{b−1−j}.
Consequently every surviving I_σ equals
  Σ_{i,j≥0} (-1)^(i+j) e_{i+j+1} S_i(H[A]) S_j(H[D]).
Only finitely many shifts survive by h_{negative}=0.

Inserting this into the cross-block formula first at the top π=1, then after summation against h_{|π|−1−r}, yields the two recursions
  F(G) − F(H) = Σ_{B} Σ_{i,j≥0} e_{i+j+1} R_i(H[A])R_j(H[D]) F(G/B),
  R_r(G) − R_r(H) = Σ_{B} Σ_{i,j≥0} e_{i+j+1} R_i(H[A])R_j(H[D]) R_r(G/B).
For the first equation use F(H)=0 for purposes of this equation only when H is disconnected, since the top of P_G is then an absent old entry. In the second equation if H is disconnected use the extension R_r(H)=(-1)^(n−1−r)S_r(H), not a component product. In the summation for the second formula, inverse entries from σ to all π are the bottom inverse entries for G/B and |π| is unchanged by contraction, giving S_r(G/B) before sign normalization. In both formulas all signs cancel: if a=|A|, b=|D|, q=|G/B|=n−a−b+1, the total sign exponent in the first is
  n−1+1+(i+j)+(a−1−i)+(b−1−j)+(q−1)=2n−2,
and in the second both n−1 and q−1 are shifted by −r, so the exponent is 2n−2−2r. These equations apply to every edge, including bridges under the just-stated conventions. In particular B={u,v} gives initial term e_1 F(G/e) or e_1 R_r(G/e).

## 4. Positive induction and consequences
Simultaneously induct on n, and within n on edge count for connected graphs, to prove that F and all R_r are e-positive. For n=1 use the explicit base. For trees with n≥2 choose a leaf edge; deleting it leaves H=Q⊔{leaf} for connected Q with n−1 vertices. F(H) on the left of the special first equation is zero. For r≥1, h-indexing over an added singleton block shows S_r(H)=S_{r−1}(Q), and the two sign exponents coincide, so the extended R_r(H)=R_{r−1}(Q), e-positive by induction. For r=0 use the exact identity R_0(G)=0. Every H[A], H[D] and G/B in the positive expressions has strictly fewer vertices and is connected. Thus the tree induction closes, including n=2. For any connected non-tree G choose a nonbridge edge. The old connected H has fewer edges, and every term on the right is e-positive by induction on size. This concludes the induction. Now apply the edge formula to **any** nonbridge edge, so every connected same-vertex spanning edge addition is e-positive in difference.

For a general spanning subgraph H⊆G with the same component count, components coincide as vertex sets. Each component's change telescopes over nonbridge single-edge deletions. The source M multiplies over components; the normalized signed F factors do as well. Since products preserve e-positivity, the product difference is e-positive by the standard product telescoping identity. This proves both clauses of C6.21. In two variables only e_1=1+t and e_2=t remain under (1,t), hence the degree-(n−k) elementary basis collapses to the gamma basis t^j(1+t)^(n−k−2j), proving both clauses of C4.12.

Finally, write the sign-normalized rank-d contribution to Ψ_G as the sum of the products F(G[B]) over connected partitions π of rank d. The terms are all e-positive by the theorem. For any spanning H⊆G, not necessarily with the same component count, every connected partition for H also appears for G, with an e-positive product increase by the connected-block theorem; the extra partitions for G are e-positive. Therefore every signed homogeneous rank term of Ψ_G is e-positive and monotone under adding edges.

## Replay status
An independent check implemented exact elementary-basis comparisons for all shifts and checked formulas on 4,294 connected labeled edge deletions through five vertices. This is supplemental to the fully algebraic proof. The separate gamma sieve on unlabeled graphs through eight vertices attempted 172,844 distinct (representative, candidate-edge) pairs, some component-merging and excluded, with no negative tested difference. Proof does not rest on a finite bound.

Independent subagent replay also checked the exact arbitrary-variable formulas for the top and every shift on 974 connected labeled edge deletions sampled over graph orders 2–8, including bridges, against the source connected-subset partition DP evaluated in the independent h basis. In particular the nonchordal C5 minus its spanning P5 gives exactly 3 e_1^4 + 12 e_1² e_2 + 4 e_1 e_3 + 2 e_2².
