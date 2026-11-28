# Degree-cost optimization is strongly NP-hard on complete hosts

**Primary source:** [Original problem](https://arxiv.org/html/2011.09932v1#S1).

**Verified scope:** Koutecký–Onn conjectural sentence: strong NP-completeness on complete bipartite and ordinary complete graph hosts with explicit vertex costs; one bundle.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

---

# Strong NP-completeness of nonuniform line-sum and complete-graph degree optimization

**Status: complete resolution of the target, subject to focused priority search.** The threshold decision version is strongly NP-complete for explicit nonnegative integer tables on a complete bipartite host, already under prescribed column sums. The same result holds for the complete ordinary graph host. Thus both clauses in the conjectural sentence in §1 of Martin Koutecký and Shmuel Onn, *Uniform and Monotone Line Sum Optimization*, [arXiv:2011.09932v2](https://arxiv.org/pdf/2011.09932), [Discrete Applied Mathematics 298 (2021), DOI 10.1016/j.dam.2021.04.008](https://doi.org/10.1016/j.dam.2021.04.008), fail unless P=NP. This does not contradict their algorithms for uniform objectives, or for the distinct promise that row and column labels already appear in nonincreasing degree order.

## 1. Bipartite hardness, even with prescribed column sums

Reduce from strongly NP-complete 3-PARTITION: the input is \(a_1,\dots,a_{3k},B\) with \(\sum_i a_i=kB\), each \(B/4<a_i<B/2\). The question is whether the items can be assigned to \(k\) disjoint triples of total weight \(B\). Take the strongly NP-complete restriction with \(B\) polynomially bounded in \(k\). The case \(k=1\) causes no difficulty but is unnecessary.

Use \(m=3k\) rows and bands \(j=0,\ldots,k-1\), with \(b_j=j(B+2)\). Let \(n=b_{k-1}+B\) be the number of columns. Row \(i\) has an allowed target set \(A_i=\{b_j+a_i:0\le j<k\}\). It represents item \(i\) in the band of its chosen degree. Define \(d\) to be the sorted length-\(m\) vector containing the following triple for every band:
\[
 (b_j+B,b_j,b_j).
\]
Prescribe column sums \(c_\ell=|\{i:d_i\ge\ell\}|\) for \(1\le \ell\le n\); these are the Ferrers conjugate of \(d\). The Gale–Ryser theorem says that a vector \(r\) of labeled row sums can be realized with these prescribed column sums if and only if \(r^\downarrow\prec d\), i.e. all sorted prefix sums of \(r\) are at most those of \(d\), and the total sums match. This follows from \(\sum_{\ell}\min(p,c_\ell)=\sum_{i=1}^p d_i\).

For the gap between bands \(j\) and \(j+1\), put \(\tau_j=b_j+B\). Let \(S\) consist of the two adjacent integers \(\tau_j,\tau_j+1\) for each \(0\le j<k-1\). Define
\[
 h(x)=\sum_{\tau\in S}(x-\tau)_+,\qquad W=|S|n,\qquad
 f_i(x)=W-h(x)+{\bf1}_{x\notin A_i}.
\]
All row table entries are nonnegative integers. Use threshold
\[
 T=mW-\sum_{i=1}^m h(d_i).
\]
For any feasible vector \(r\) with the fixed column sums, and each \(\tau\), majorization gives
\[
 \sum_i(r_i-\tau)_+\le \sum_i(d_i-\tau)_+.
\]
For a direct proof, either side is the maximum over \(p\in\{0,\ldots,m\}\) of the corresponding sum of the largest \(p\) entries minus \(p\tau\). Therefore
\[
 \sum_i f_i(r_i)-T
 =\sum_{\tau\in S}\left(\sum_i(d_i-\tau)_+-\sum_i(r_i-\tau)_+\right)
  +|\{i:r_i\notin A_i\}|\ge0.
\]
Cost at most \(T\) means that all target sets are respected and both hinge inequalities in every gap are equalities. Subtract the two equalities for \(\tau_j,\tau_j+1\). Since \((x-\tau_j)_+-(x-\tau_j-1)_+={\bf1}_{x\ge\tau_j+1}\) for integer \(x\), the number of row degrees in bands \(j+1,\ldots,k-1\) equals the same number for \(d\), exactly \(3(k-j-1)\). Then equality for \(\tau_j\) itself makes their sum equal that for \(d\) as well. Thus all successive band counts and sums are fixed, by subtraction and the known whole-vector count and sum (and for \(k=1\) by those whole-vector identities alone). Band \(j\) contains exactly three items with degrees summing to \(3b_j+B\). Their original weights consequently sum to \(B\), giving a 3-partition.

Conversely, given a 3-partition, place its triples in the \(k\) bands and set \(r_i=b_j+a_i\) accordingly. Its three row degrees in each band are majorized by that band's reference triple \((b_j+B,b_j,b_j)\): the largest is at most \(b_j+B\), the largest two sum to at most \(2b_j+B\) because the third is at least \(b_j\), and the total is \(3b_j+B\). Sorting by bands and concatenating these comparisons gives \(r^\downarrow\prec d\), so a 0–1 matrix with these line sums exists. All hinge comparisons in the gaps are tight because the counts and sums in each band match. No row incurs a target-set penalty, so the objective is \(T\). This proves the if-and-only-if.

To remove the prescribed-column condition and obtain exactly the original complete-bipartite problem, add the column table \(g_\ell(y)=0\) for \(y=c_\ell\) and \(g_\ell(y)=m(W+1)+1\) otherwise. A wrong column alone costs more than \(T\), since every row and column cost is nonnegative and \(T\le mW\). Consequently the same threshold works. All \(m(n+1)+n(m+1)\) table entries can be written in polynomial time because \(m=3k,n=O(kB)\) and \(B\) is polynomially bounded. Every numeric cost and the threshold is bounded by a polynomial in \(m,n\) (\(|S|\le 2k,\ W=|S|n\)), so this is strong hardness, not a binary-encoded PARTITION trick. Membership in NP is immediate from a matrix witness. The fixed-total-number-of-ones variant is also hard by setting the total to \(\sum_\ell c_\ell\), since all yes witnesses already have this total.

## 2. Complete ordinary graph host

Take the bipartite instance with the nonnegative row/column tables just constructed, labeled parts \(U,V\) of sizes \(m,n\) and threshold \(T\). Make the host the complete graph on \(U\sqcup V\). For \(u\in U\) use the original row cost at degree \(d_u\) if \(d_u\le n\), and zero otherwise; call this extended cost \(\widetilde f_u(d_u)\). For \(v\in V\), use the original column cost at \(d_v-(n-1)\) when this argument is between 0 and \(m\), and zero otherwise; call it \(\widetilde g_v(d_v)\). These base costs are nonnegative.

Let \(N=m+n,\ L=T+1\). Add \(L d_u\) to the table of each \(u\in U\) and \(L(N-1-d_v)\) to that of each \(v\in V\), keeping the tables nonnegative. For any chosen simple subgraph, the linear addition is
\[
 L\left(\sum_{u\in U}d_u+\sum_{v\in V}(N-1-d_v)\right)
 =Lmn+2L\left(e(U)+\binom n2-e(V)\right),
\]
as cross edges cancel in the signed difference of the two degree sums. Use threshold \(Lmn+T\). Having any edge in \(U\) or missing any edge in \(V\) makes the linear addition alone exceed this threshold. In every eligible subgraph \(U\) is independent and \(V\) is a clique, so only cross edges vary, base degrees in \(V\) are shifted by exactly \(n-1\), and linear addition is exactly \(Lmn\). Hence the ordinary complete-graph threshold instance is equivalent to the original complete-bipartite one. All numeric entries and dimensions again have polynomial bounds; membership in NP is immediate. Fixed total edge count can be imposed as \(\binom n2+\sum_\ell c_\ell\) if desired.

## 3. Scope and priority

Primary §1 is [Koutecký–Onn, arXiv:2011.09932v2](https://arxiv.org/pdf/2011.09932), not a Deza–Levin–Meesum paper. Shmuel Onn's companion [*On Line Sum Optimization*, arXiv:2012.02617](https://arxiv.org/pdf/2012.02617) also states the conjecture and explicitly says its prescribed-row/arbitrary-column case is unresolved there; our fixed-column theorem is precisely its transpose. The known algorithm in that paper assumes uniform functions or a constant bound on the prescribed row sums. Onn and Deza's [*Degree sequence optimization and extremal degree enumerators*, DOI 10.1016/j.dam.2025.02.008](https://doi.org/10.1016/j.dam.2025.02.008) treats objectives uniform within each part (look at the pair of input functions \(f,g\)), not per-vertex tables. The older NP-hard General Factor results for incomplete bipartite hosts, and NP-hard optimization over general graphs, do not establish the target. The 2023 paper [*Degree Sequence Optimization in Bounded Treewidth*, arXiv:2303.12560](https://arxiv.org/abs/2303.12560) explicitly lists both complete-host cases as open. Exact title/conjecture, author, “column sum optimization + 3-partition,” and “line sum optimization + complete bipartite + NP-hard” searches found no prior proof of the exact complete-host statements as of 2026-11-28. Focused negative screen, not certification of novelty.

The construction uses small integer objective values, but it does not claim hardness for 0/1-only table values, or for zero-cost feasibility with degree lists only. The hinge penalties, not just the allowed lists, make all the band sums saturate. Likewise no claim about the separate unlabeled bipartite-realizability question is needed.


Independently replayed the band test by enumerating every labeled band assignment of every sorted valid item multiset for \(k\in\{2,3\}\) and \(10\le B\le17\): all 56 source instances matched the hinge-saturated Gale–Ryser criterion (19 yes, 4 no for \(k=2\); 26 yes, 7 no for \(k=3\)). This is only a sanity check; the proof is the reduction above. The initial 3-PARTITION fact is in Garey–Johnson, *Computers and Intractability*, §4.2 and SP15 (see https://perso.limos.fr/~palafour/PAPERS/PDF/Garey-Johnson79.pdf).
