# Polynomial degree bound under weak local topological-clique exclusions

**Primary source:** [Original problem](https://arxiv.org/html/2611.33694v1#S7).

**Verified scope:** Lu's two positive-curvature local cases have Δ=O(t⁸); not a polynomial-order claim.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

---

# Polynomial degree under local topological clique exclusion in positively curved graphs

Complete proof of the principal §7 polynomial-dependence question in [Linyuan Lu, arXiv:2611.33694v1](https://arxiv.org/html/2611.33694v1#S7), for both weaker exclusions. Let t≥5 and G be simple and locally finite, with positive Lin–Lu–Yau curvature on each edge. Then Δ(G)=O(t⁸) under either:
(A) δ(G)≥t−1 and no subdivision of K_t whose replacement paths all have length one or two;
(B) δ(G)≥t and no subgraph K_t^(2), the once-subdivided clique in which every replacement path has length two.
Noninduced subgraphs are meant. Connectivity is not needed for the degree statement. The two hypotheses have different minimum degree requirements and different forbidden families; the central mechanism is shared, so this is one result bundle. The source gives only exp(O(t log t)) for each and explicitly poses polynomial dependence. Its ordinary topological and minor versions are already solved and not claimed here. Initial and targeted exact priority searches by arXiv number, title, polynomial local exclusion, and public registries found no full same result.

## 1. Replace the Ramsey bound by Turán inside each witness neighborhood

Use Lu’s setup: fix an arbitrary x∈V(G), write D=d(x), A=N(x), fix ε>0, and put U={u≠x : |N(u)∩A|≥εD}. This is finite even in an infinite graph, as it is contained in the union of neighborhoods of the finite set A. Put Q=binom(t+1,2), and on U define J by joining two vertices when their number of common neighbors in A is at least Q.

Assume εD≥2t. Then J is K_(t−1)-free in both cases, as in Lu Lemma 5.1. For if u₁,…,u_(t−1) form a clique in J, take x and these as the branch vertices, first routing the t−1 x–u_i pairs through different members of N(u_i)∩A, excluding all branches. The number forbidden before each choice is at most (t−1)+(t−2)<2t, since x∉A. For all remaining branch pairs use their at least Q common neighbors in A greedily: at worst exclude t−1 branches in A, t−1 earlier x-path witnesses, and binom(t−1,2)−1 earlier pair witnesses, fewer than Q. These paths give K_t^(2), forbidden in both (A) and (B).

Here is the new incidence bound. Write N=|U|, r=t−2, and for a∈A let U_a=N(a)∩U and d_a=|U_a|. The sum S=∑_{a∈A} d_a is at least εDN. Turán’s bound in the K_(r+1)-free induced graph J[U_a] says that there are at least d_a²/(2r)−d_a/2 pairs of distinct vertices in U_a nonadjacent in J. Sum over a and apply Cauchy–Schwarz: the total is at least S²/(2Dr)−S/2. On the other hand, a fixed J-nonedge occurs in at most Q−1 of the sets U_a, by the very definition of J. The total is therefore at most (Q−1)binom(N,2)≤(Q−1)N²/2. If N≥2r/ε, then S≥2Dr, and
ε²DN²/(4r) ≤ S²/(4Dr) ≤ S²/(2Dr)−S/2 ≤ (Q−1)N²/2.
Thus whenever D>2r(Q−1)/ε² we have N<2r/ε. This is polynomial with no Ramsey argument. It only assumes the already verified J-clique upper bound, not a bounded density of G.

## 2. Charge the intermediate W set (both cases)

In case (A) put W={y∈A−U: |N(y)∩U|≥t−2}. Each such y can be charged to a J-nonedge between two of its U-neighbors. In fact if a chosen t−2 of those neighbors form a clique in J, take them, x and y as branches. The x–y and y–u edges are actual graph edges. Route x–u through distinct N(u)∩A, then all u–u pairs through distinct common neighbors in A, avoiding branches and previously used subdivision vertices just as in §1. This gives a forbidden subdivision with lengths at most two. In case (B) put W={y∈A−U: |N(y)∩U|≥t−1}. A chosen t−1 set of U-neighbors cannot be a J-clique by §1, so charge to a J-nonedge again. For either W a charged pair has at most Q−1 common neighbors in A and can receive at most that many charges. Therefore
|W| ≤ (Q−1)binom(|U|,2).
Write Z=A−(U∪W), B=|A−Z|≤|U|+|W|.

Already this yields the clean O(t¹⁰) proof: choose ε=1/(32t³), as in the source. If D is at most max{2t/ε, 2r(Q−1)/ε²} then D=O(t⁹). Otherwise §1 gives |U|=O(t⁴) and §2 gives B=O(t¹⁰). If D≥2B+32t³, Lu Lemma 3.3 for case (A) or 6.2 for case (B) gives the forbidden K_t^(2). In all remaining cases D=O(t¹⁰).

## 3. Improve to O(t⁸) by sampling surplus branches and removing conflicts

For completeness both curvature expansions can be derived directly using the Lu–Wang test inequality (Lu Lemma 2.2). For xy∈E(G), write d=d(y), c=|N(y)∩A|; for nonempty P⊆N(y)−{x} put s=|P|, k=|P∩A|. Then
|N(P)∩(A−N(y))| > Ds/d−(k+c+1).
The standard LLY Laplacian formula proves this without planarity or degree-order assumptions. Assign a test function f=−1 to A−(N(P)∪N(y)), f=1 at y and P, and zero elsewhere. The sets are disjoint as P⊆N(y), and there is no edge from −1 to 1 by construction. Thus f is 1-Lipschitz with f(y)−f(x)=1. Then Δf(x)=[k+1−D+c+|N(P)∩(A−N(y))|]/D and Δf(y)=s/d−1, giving the stated inequality as Δf(x)−Δf(y)≥κ(x,y)>0. This test is the one in [Lu–Wang, arXiv:2010.03716, Lemma 3](https://arxiv.org/html/2010.03716#S2).

For y∈Z put R_y=N(y)−({x}∪U), and C_y={v∈A−{y}: N(v)∩R_y≠∅}. In case (A), |N(y)∩U|≤t−3 and d(y)≥t−1, and in (B) these are respectively t−2 and t; hence R_y≠∅ in both. For z∈R_y, |N(z)∩A|<εD, and |N(y)∩A|<εD because y∉U. Applying the test inequality to P={z} gives D/d<2εD+2. Applying it to P=R_y, using d−|R_y|≤t−1 and k≤c<εD, gives
|N(R_y)∩(A−N(y))| > D−(t−1)(2εD+2)−2εD−1 = (1−2tε)D−2t+1.
Removing y (which is in the left set) yields |C_y|>(1−2tε)D−2t.

Let F have vertex set Z; join y,y′ whenever one vertex z∉{x}∪U is adjacent to both in G. Each edge is assigned one such witness z as its color, and each vertex color is its identity. Every color z has supporting clique Q_z=N_G(z)∩Z, of size <εD; in particular all edges of color z have endpoints in Q_z. Let n=|Z|=D−B. When D≥2B, we have n≥D/2, every support has size ≤σ n with σ=2ε, and each F-vertex has at most ρ n nonneighbors counting itself, with ρ=4t(ε+1/D) (by the |C_y| inequality).

Choose 2t indices independently uniformly from Z, with replacement. Count duplicate pairs, distinct nonedge pairs, bad triples with an edge whose witness support contains the third vertex, and bad triples with an edge whose witness color equals the third vertex. For each triple use the three choices of distinguished edge. Conditional on the chosen endpoints of an actual edge, the third vertex lies in its support with probability ≤σ, or equals its color with probability ≤1/n; we count only triples of distinct vertices and upper bound by these unconditional conditions. The expected total bad configurations is at most
binom(2t,2)(1/n+ρ)+3binom(2t,3)(σ+1/n)
≤ 16t³ ε+20t³/D,
since binom(2t,2)≤2t², 3binom(2t,3)≤4t³ and n≥D/2. Take ε=1/(64t²), and suppose D≥80t². The upper bound is at most t/2. There is a sample with fewer than t bad configurations; delete one index for each configuration (discarding all initially designated deletions destroys every bad configuration). At least t remain, forming a clique with distinct vertices, pairwise distinct edge colors, and no branch color equal to any edge color. Indeed any repeated edge color makes another endpoint in the common supporting clique, a bad triple. An edge color cannot equal its own endpoint by definition of a common neighbor; all other edge-to-vertex color coincidences are bad triples. Replacing edges by their colored two-step paths gives the forbidden K_t^(2).

With this ε, the D thresholds in §1 are O(t⁷), above which |U|=O(t³), so B=O(t⁸) by §2. If D also exceeds 2B and 80t², the last argument gives a contradiction. Thus D=O(t⁸) uniformly for every vertex, in both cases. For example take D>40000 t⁸: Q−1≤t², r≤t, the incidence threshold is at most 8192t⁷, and then |U|<128t³, B<128t³+8192t⁸, sufficient for all thresholds. For connected G the source’s Bonnet–Myers/volume bound consequently gives |V(G)|≤exp(O(t¹⁶ log t)), a single exponential but not a polynomial order claim.
