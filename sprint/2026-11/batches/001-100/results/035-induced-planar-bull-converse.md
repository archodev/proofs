# The bull is a counterexample to an induced planar Turán converse

**Primary source:** [original statement](https://arxiv.org/html/2604.25829#S1).

**Scope:** Converse after Proposition 1.2: the bull meets the listed necessary conditions but is absent as an induced graph in the arbitrarily large double-fan triangulations.

Exact primary statement: paragraph immediately following Proposition 1.2 in https://arxiv.org/html/2604.25829#S1 (Győri and Karim, Induced planar Turán numbers). They conjecture the sufficient conditions listed in Proposition 1.2 also characterize the forbidden graphs F with planar induced Turán number 3n−6 for every n≥3. This is not their Conjecture 5.1 about the induced six-vertex path, which is already in the pilot tally.

Let F be the bull graph: a triangle on a,b,c with one pendant at a and a different pendant at b. It contains no K4, no induced cycle of length ≥4 (the pendants belong to no cycle), no induced claw (only a,b have degree 3, and each has two mutually adjacent neighbors), and no induced disjoint union of two triangles (it has only one triangle). It has no universal vertex.

For every n≥3, take T_n=K_2 ∨ P_{n−2}, where the two K_2 vertices are adjacent, both are joined to every path vertex, and the path has only its consecutive edges. It is a triangulation: start with a triangle formed by the two hubs and p_1, then for j=2,…,n−2 stack p_j into the available triangular face containing the two hubs and p_{j−1}. Thus T_n has 1+2(n−2)+(n−3)=3n−6 edges. An induced subgraph using either hub has a universal vertex in its own vertex set and cannot equal F. An induced subgraph using neither hub is a subgraph of a path and contains no triangle, so again cannot equal F. Consequently ex_planar(n,F_ind)=3n−6 for every n≥3, while F satisfies none of the four conditions. The conclusion follows purely combinatorially, for all n, without a finite size cutoff or numerical premise.

Priority: current source still explicitly conjectures the converse. Exact author/title/arXiv searches with bull, double fan, converse and counterexample, including MathDB, CrabResearch, TruReTuring, aiXiv, Zenodo and EvidencePress, did not locate a prior resolution. The graph itself is standard, and priority remains provisional.
