# A homology vanishing bound for avalanche complexes of binary paths

**Primary source:** [original statement](https://arxiv.org/html/2606.26786v2#S3.SS1).

**Scope:** Conj. 3.17 (v1 numbering 3.11): for every binary configuration on a directed n-vertex path and every coefficient ring, Betti numbers vanish above floor(n/2)−1.

**Full proof** of Riihimäki–Smith, [arXiv:2606.26786v2 Conjecture 3.17](https://arxiv.org/html/2606.26786v2#S3.SS1) (numbered 3.11 in v1). For every binary initial configuration on the directed path with n>1 vertices, all Betti numbers in degree i>floor(n/2)−1 vanish. Works over any coefficient ring.

Along the directed path v_1→⋯→v_n, each vertex fires exactly when occupied (including the last vertex, which drains to the auxiliary sink and has threshold one under the paper's convention). From a binary configuration, a parallel round simply shifts each occupied position one step toward the sink, with an initial zero and discarded final bit. Thus at time t the firing set F_t is supported on {v_(t+1),…,v_n}; it is empty at t≥n. The avalanche complex is the union of simplices on the F_t.

Put h=floor(n/2), separate this union as X consisting of the first h+1 simplices (t=0,…,h) and Y consisting of the others. Every nonempty intersection of simplices covering X is a simplex, so X is homotopy equivalent to the nerve of this cover (or X is empty). The nerve has at most h+1 vertices. A simplicial complex with at most d vertices has no reduced homology in degrees ≥d−1, since a top-dimensional simplex of dimension d−1 uses the entire vertex set and then the complex is contractible, while without such a simplex the dimension is smaller. It follows that H_i(X)=0 for all i≥h.

All remaining F_t use only the last n−h−1≤h vertices, so Y and X∩Y have at most h vertices. Consequently H_i(Y)=0 for i≥h, and reduced H_(i−1)(X∩Y)=0 for i≥h. Reduced Mayer–Vietoris for the two subcomplexes yields H_i(X∪Y)=0 for every i≥h as desired. Empty subcomplexes and intersections cause no issue since h≥1 and only nonnegative-degree homology of the intersection is used.

The separation argument needs only that the first h+1 firing sets are simplices and that every later one shares a common support of at most h vertices. It does not assume consecutive ones or any genericity of the binary word. Proof uses only the elementary nerve theorem and Mayer–Vietoris, not unbounded computation. Exact scope check: v2 continues to state this as Conjecture 3.17; Alex Chengyu Li's [nearby public realization paper](https://crabresearch.com/research/avalanche-realization?lang=en) explicitly does not address the fixed binary path conjecture. Focused arXiv ID/statement/site searches found no exact prior; priority not guaranteed.
