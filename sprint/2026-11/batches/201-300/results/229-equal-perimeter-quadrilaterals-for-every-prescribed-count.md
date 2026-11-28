# Equal-perimeter quadrilaterals for every prescribed count

**Source:** [Original problem](https://mathoverflow.net/questions/507637/cutting-triangles-into-convex-quadrilaterals-with-equal-perimeter).

**Source and priority.** [Nandakumar R, MO507637, 31 January 2026](https://mathoverflow.net/questions/507637/cutting-triangles-into-convex-quadrilaterals-with-equal-perimeter) asks about prescribed n and explicitly excludes degenerate triangular tiles. The canonical page's two displayed answers were checked. Matt F.'s initial all-n argument depends on a circumcenter step for n=3 for which his own update gives a counterexample; Wlod AA's displayed answer only develops an auxiliary circle lemma. In a comment, Yaakov Baruch suggests transverse perpendicular-strip cuts for n≥5 if a three-piece seed exists, but subsequently identifies a possible loss of feasibility as the strip thickens. The exact recurrence below uses radial cuts instead and rules out that failure. Our n=4 argument has different cut topology and does not require a three-piece common perimeter exceeding twice the shortest side. Exact-title, author, related questions and arXiv searches did not locate a complete later proof. [Akopyan–Avvakumov–Karasev](https://arxiv.org/abs/1804.03057) concerns arbitrary convex cells, not four-sided pieces. The earlier equal-perimeter arbitrary-polygon theorem with unspecified tile count and its triangle seed are documented separately in equal-perimeter-convex-quadrilateral-partitions.md. This note solves the stronger exact count question, not the already treated diameter or least-width variants, and does not claim to maximize or minimize the common perimeter.

**Theorem.** For every nondegenerate Euclidean triangle T and integer n≥3, T has a tiling by exactly n strictly convex quadrilaterals, all of one perimeter. Tiles have disjoint interiors and cover T; T-junctions between their sides are permitted.

## Convex fan and n=3 seed

For points M,X,Y in the open sides AB, AC, BC respectively and O in the interior of triangle MXY, the spokes OM, OX, OY give the proper quads A-M-O-X, B-Y-O-M, C-X-O-Y. All turns at side-split points are strict since O lies in the interior of ABC, and all turns at O are strict since O lies in the interior of MXY.

Use M_i to denote the midpoint of side i of the original triangle, and 2w_i the length of that side (hence w_i is the length of the side opposite M_i in the medial triangle). On the medial triangle set g_i(O)=w_i+|OM_i|. Interior to side M_jM_k, the strict triangle inequality gives |OM_i|>w_k−|OM_j|, and w_i−|OM_j|=|OM_k|. Thus g_i>g_k there (and g_i>g_j similarly). At endpoint M_j, g_i=w_i+w_k>w_j=g_j, and similarly at M_k. In particular index i cannot minimize g on its opposite side, including its endpoints. On successively finer triangulations color each mesh vertex by a minimizing index of g. The boundary exclusion is the Sperner rule; a tricolored mesh triangle, compactness, and continuity give O where all g_i agree. It is strictly interior by the same exclusion. Every corner quad has perimeter the sum of the g_i for its two incident sides, so all three perimeters are a common p. Also 3p=per(T)+2Σ_i |OM_i|>per(T).

## Exactly four: the two small corners crossover against a bisected larger corner

Let AB be any shortest side, length a, with coordinates A=(0,0), B=(a,0), C=(c,H), H>0 (c need not lie in the base's projection range). Write b_A=AC and b_B=BC. For each t∈(0,1) set X=(1−t)A+t C, Y=(1−t)B+t C, K=(X+Y)/2. For M=(m,0) on AB choose O=(M+K)/2. If 0<m<a then O is strictly interior to MXY, so this gives the convex fan above.

Denote by P_A,P_B,P_C its corner perimeters. The difference of the first two is
[
F_t(m)=P_A-P_B=2m-a+t(b_A-b_B)+|OX|-|OY|.
]
The absolute value of the last three terms after 2m−a is at most t|b_A−b_B|+|XY|<ta+(1−t)a=a, by the strict triangle inequality. So F_t(0)<0<F_t(a). It is strictly increasing: if m increases by δ>0 then 2m increases by 2δ while O moves by only δ/2, so the change of the difference of distances is at least −δ by the reverse triangle inequality. The unique root m(t) therefore defines a continuous interior point, by continuity and uniqueness on the compact interval [0,a]. This also extends to the endpoints t=0,1: for t=0 the formula gives F_0(m)=3m−3a/2 and for t=1 gives F_1(m)=2m−a+b_A−b_B, both with a unique interior root. Thus at t=0, M and O are both the midpoint of AB; at t=1, O is the midpoint of M and C.

We now split Q=C-X-O-Y into two equal-perimeter proper quads. For u∈[0,1] let U=C+u(X−C) and V=Y+u(O−Y). The perimeters of C-U-V-Y and X-O-V-U are respectively
[
CY+u(CX+OY)+UV,qquad XO+(1-u)(CX+OY)+UV.
]
They agree for u=(XO+CX+OY−CY)/(2(CX+OY)). This parameter is in (0,1) by the strict polygon inequalities CY<CX+XO+OY and XO<CX+CY+OY. The cut joins interior points of opposite edges of a proper quad, so both pieces are proper convex quadrilaterals. Their common perimeter S(t) is continuous; moreover P_C/2≤S(t)<P_C. The lower bound follows by summing both new perimeters (P_C+2UV), and the upper bound by replacing UV by the longer complementary boundary chain.

At t↓0, P_A=P_B→a and P_C→per(T), since X,Y tend to A,B and M,O both tend to the midpoint. Thus liminf S(t)≥per(T)/2>a, using the strict triangle inequality. At t↑1, X,Y,K approach C and O approaches the midpoint of M and C; consequently P_C→|MC| and P_A→m(1)+b_A+|MC|>|MC|. Here M is its limiting value. The upper bound on S gives S(t)<P_A(t) near 1. The intermediate value theorem therefore supplies interior t with P_A=P_B=S, yielding four proper quads. The segment UV ends in the interior of the uncut adjacent tile's side OY, an allowed T-junction.

## All n≥5: an exact radial-strip recurrence

Take AB to be shortest, length a, with A assigned the endpoint farther from C and arclength x∈[0,a] measured from A. Let d(x)=|C-(A+x(B-A)/a)| on [0,a], and extend d constantly to x≥a. Then d is 1-Lipschitz and has maximum d(0) on [0,∞), because Euclidean distance is convex on the base and A is a farther endpoint. Set k=n−3≥2. Let p be any three-piece seed perimeter on T from above; p>per(T)/3≥a.

A cut parallel to AB at fraction t of the altitude leaves an upper similar triangle of scale 1−t. Its three quadrilaterals can be assigned common perimeter L_t=(1−t)p. The lower base trapezoid is subdivided with edges joining a base point x to its image at fraction t along the segment from x toward C. The trapezoid between two such radial cuts at p_0 and q_0, with 0≤p_0<q_0≤a, has perimeter
[
G_t(p_0,q_0)=(2-t)(q_0-p_0)+t[d(p_0)+d(q_0)].
]
Indeed its bottom and top lengths are q_0−p_0 and (1−t)(q_0−p_0); both remaining lengths are t times distance to C. Distinct ordered cuts are disjoint and produce nondegenerate proper trapezoids whenever 0<t<1.

Set t_max=p/(p+2d(0))<1. For any t∈[0,t_max] and p_0≥0, G_t(p_0,p_0)=2t d(p_0)≤L_t. For fixed t,p_0, G_t(p_0,q_0) is continuous, unbounded and strictly increasing in q_0≥p_0, with increment at least 2(1−t)(q_0−q'_0) when q_0>q'_0. Thus the equation G_t(p_0,q_0)=L_t has a unique q_0≥p_0, continuous in (t,p_0). Continuity follows by the uniform lower increment bound 2(1−t_max)>0, or by subsequential compactness and uniqueness (q_0≤p_0+L_t/(2−t)). Use this equation recursively to define x_0=0 and x_1(t),…,x_k(t).

At t=0 the recursion yields x_k(0)=kp/2>a. At t=t_max the first step stays at zero because L_t=2t d(0), and hence every step stays at zero. The continuous x_k therefore equals a at some interior t. At this t, L_t>2t d(0), so each step increases strictly. In particular all intermediate x_i lie in (0,a), none uses the artificial extension of d, and all k actual base trapezoids have perimeter L_t, as do the three top pieces. This finishes all n≥3.
