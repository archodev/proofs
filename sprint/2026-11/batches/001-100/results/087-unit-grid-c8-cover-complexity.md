# Induced grid square-outline coverage is NP-complete

**Primary source:** [original statement](https://cccg-wads-2025.eecs.yorku.ca/CCCG_2025_Open_Problems.pdf).

**Scope:** CCCG Question 4: exact or at-most-k 2×2 axis-aligned grid outlines; NP-complete for both induced vertex-grid inputs and arbitrary edge subgraphs. Include both template replays.

**Replay:** [087-verify-edge-subgraphs.py](../replay/087-verify-edge-subgraphs.py), [087-verify-induced-grid.py](../replay/087-verify-induced-grid.py). Code blocks below are kept with their original proofs; see the proof for dependencies and arguments.

Primary [Open Problems from CCCG 2025, Question 4, pp. 373–374](https://cccg-wads-2025.eecs.yorku.ca/CCCG_2025_Open_Problems.pdf), presented by Takumi Shiota. Covering all and only the input edges with induced axis-aligned 2×2 perimeter C8s is **NP-complete for both arbitrary unit-grid edge subgraphs and vertex-induced unit-grid graphs**. The first construction uses edge-subgraphs; the later induced construction also works for the general model and makes the complexity conclusion independent of any ambiguity in the source description.

Each horizontal unit edge has at most four potential covering anchors; scanning all such edges and checking the eight boundary edges of each candidate lists all permissible anchors in polynomial time. A 2×2 perimeter is automatically induced on its eight boundary points because there are no other unit adjacencies among those points. NP membership follows. For nonempty input, the minimum number of distinct valid blocks can be padded up to any k at most the number of allowable anchors, since adding other valid blocks introduces no new edges. If repetition is permitted, it can be padded to any larger k instead (a small distinct certificate plus a multiplicity handles binary-encoded k). Empty inputs can be handled directly.

## Reduction and geometric gadget catalogue for arbitrary edge subgraphs

Use planar maximum-degree-three Vertex Cover. Orthogonally draw its input graph on a polynomial integer grid in polynomial time (standard lemma used e.g. in [Chan and Hu, *Geometric Red-Blue Set Cover for Unit Squares and Related Problems*, CCCG 2013 §2](https://cccg.ca/proceedings/2013/papers/paper_24.pdf)). Delete isolated vertices, which do not affect its optimum. Scale the drawing by 128. Put an optional anchor H at every vertex and bend and every second unit on each line piece. On one straight piece of each original edge, make the two phase switches described below at longitudinal coordinates 32 and 65 measured from the start of that straight piece. Replace the usual coordinate sequences in between by 0,2,...,32,33,35,...,65,66,68,... up to the piece endpoint. This uses one more graph edge than the ordinary length/2 subdivision and returns to its starting coordinate parity. Because the scaling makes the ordinary length/2 count even along every source edge, every full subdivided edge has odd length.

Initially use guard anchors at distance exactly 2 in one cardinal direction from a member of H, excluding vertices of H (set F=N(H)\H for these offsets). There are the following modifications to F, expressed relative to canonical anchor coordinates and rotated/reflected with the feature as needed.

1. **Ordinary straight segment or leaf:** no modification. Include endpoint guard if the path ends.
2. **Bend:** canonical outgoing arms from (0,0) right and up, with H at 2-step intervals. Replace guards (2,4),(2,6) by (2,3),(2,5),(2,7).
3. **T-junction:** canonical arms right, left and up. Perform the bend replacement on *both* sides x=±2: replace (x,4),(x,6) by (x,3),(x,5),(x,7), independently for x=2 and x=−2.
4. **Phase switch:** canonical H on row y=0 at x even through 0 and thereafter x odd starting at 1. From its usual F remove (0,±2),(1,±2). This leaves central guards at (−1,0),(2,0) automatically: they guard the missing side of an endpoint of the shift (and each is forced by its other side). The constraints linking 0 to 1 are the central shared horizontal unit segments at lower x coordinate 1 on y=0,2.

Set the input edge set equal to the union of boundaries of all blocks anchored in S=H∪F. The exact local invariant is that the allowable anchors are precisely S; every F-block is forced by an edge it uniquely covers; no H-block is forced; after the forced blocks are selected, the distinct uncovered incidence clauses are precisely {u,v} for consecutive anchors along a path or arm (including the phase-switch link), with no others.

To verify this invariant it suffices to check the five finite templates in the supplied certificate: straight, leaf, bend, T and phase switch. Locality: whether an anchor is a valid candidate is determined by S within coordinate distance 2 of it, as any competing boundary edge intersects its own boundary at that range; after all candidates are known, edge incidence and singleton-forcing depend on candidates within range 2 of an incident anchor. Thus for each anchor and clause a radius-4 patch suffices. Every changed neighborhood agrees up to translation and square-lattice symmetry with the corresponding finite patch in the catalogue. Boundaries of the catalogue arms are at least 18 units from the junctions and switch changes; an interior straight section on an actual arm instead agrees with the middle of the straight template. Distinct nonincident drawing pieces are separated by at least 128 units before placing guards. Along an original piece the two switches are at least 32 units apart and at least 32 units from its endpoints; consecutive bend/vertex features are at least 128 units apart. Junction modifications are within distance 7 of the junction, and each switch modification within distance 2 of its marked pair. This proves no cross-feature interactions. Reflections/rotations act on anchor coordinates as ordinary lattice isometries followed by a translation of perimeter vertices; they preserve all edge incidence. The independent negative half of a degree-three junction is included in the T template. Degree-two straight source vertices can be treated as straight path locations; they still correspond to original graph vertices for the cost account.

Every remaining constraint is now exactly vertex cover on the graph H which is an even subdivision of the original graph (each edge replaced by an odd-length path). For a path with 2r+1 edges and its endpoints fixed, minimum additional internal vertices are r if at least one endpoint is chosen, and r+1 otherwise, by alternating along the internal path. Therefore the new minimum is
`|F| + τ(source graph) + sum_e r_e`.
Indeed, chosen originals plus one vertex per uncovered original edge form a source cover of size at most the cost beyond sum r_e; conversely a source cover realizes exactly the base addition. This gives the many-one reduction, and the threshold is at most |S| for source k no larger than its number of vertices. All coordinates and the number of anchors are polynomial.

## Exact local catalogue replay (arbitrary edge-subgraph model)

```python
from itertools import combinations
D = ((2,0),(-2,0),(0,2),(0,-2))
def perimeter(a):
    x,y=a
    return ({(0,x+i,y+j) for i in (0,1) for j in (0,2)}
          | {(1,x+i,y+j) for i in (0,2) for j in (0,1)})
def neighboring(H):
    return {(x+u,y+v) for x,y in H for u,v in D} - H
def expected(H):
    return {frozenset((a,b)) for a,b in combinations(H,2)
            if (a[0]-b[0],a[1]-b[1]) in D}
def candidate_anchors(E):
    A=set()
    for d,x,y in E:
        if d==0:
            for a in ((x,y),(x-1,y),(x,y-2),(x-1,y-2)):
                if perimeter(a)<=E:
                    A.add(a)
    return A
def verify(H,F,special=()):
    E=set().union(*(perimeter(a) for a in H|F))
    assert not (H&F)
    A=candidate_anchors(E)
    assert A==H|F
    C={e:set() for e in E}
    for a in A:
        for e in perimeter(a):
            C[e].add(a)
    assert all(C.values())
    forced={next(iter(c)) for c in C.values() if len(c)==1}
    assert forced==F
    R={frozenset(c) for c in C.values() if not c&forced}
    assert R==expected(H)|set(special)
def arms(ds,L=12):
    return {(0,0)}|{(i*u,i*v) for u,v in ds for i in range(1,L+1)}
for ds,shifts in [
    ([(2,0),(-2,0)],[]),
    ([(2,0)],[]),
    ([(2,0),(0,2)],[2]),
    ([(2,0),(-2,0),(0,2)],[2,-2])
]:
    H=arms(ds); F=neighboring(H)
    for x in shifts:
        F-={(x,4),(x,6)}
        F|={(x,3),(x,5),(x,7)}
    verify(H,F)
H={(-2*i,0) for i in range(13)}|{(1+2*i,0) for i in range(13)}
F=neighboring(H)-{(x,y) for x in (0,1) for y in (2,-2)}
verify(H,F,[frozenset(((0,0),(1,0)))])
```

Prior screen: Shiota's exact wording, author/publications, Diderot and recent boundary-cover papers. The nearest newer [Kundu et al., ESA 2026](https://drops.dagstuhl.de/storage/00lipics/lipics-vol388-esa2026/html/LIPIcs.ESA.2026.153/LIPIcs.ESA.2026.153.html) concern covering points with boundaries of freely variable rectangles, or discrete supplied rectangles. They do not imply this exact C8 edge-union theorem. The 2013 paper supplies orthogonal drawing and even-subdivision ingredients only; no prior geometric forced-guard implementation was found.

## Complete resolution for vertex-induced input as well

The following exact catalogue replaces the two separated edge-subgraph switches by a smaller **odd-subdivision patch**, and repairs bends and branches to ensure the same reduction works when the input graph must contain every unit edge joining two present grid vertices. Use the vertex-induced version with any standard definition; it also proves hardness for arbitrary edge-subgraphs. The complexity answer to the original question is therefore **NP-complete** in either model.

Keep planar subcubic Vertex Cover as the input and the cost argument above. Scale the orthogonal drawing by 256. Put H anchors at every second unit along each segment, including its endpoints. On one line segment of every original edge choose ordinary consecutive H anchors longitudinally at 96 and 98, and add one more H anchor between them at 97. It has no required equality to the other edges at a branch; it belongs to the indicated edge's subdividing path. The intended local path replaces 96–98 by 96–97–98, increasing each original edge's subdivision length by exactly one and making that length odd. All other H coordinates match the original ordinary paths (the phases on the two long ports are now the same).

As before, create initial support anchors S=H∪N(H) using displacements (±2,0),(0,±2). On each bend or T with canonical arms right and up or left/up/right, for x=2 (or x=±2 at T), replace (x,4),(x,6) by (x,3),(x,5),(x,7) and further add anchors (3s,8),(3s,2),(4s,3),(3s,7), for s=x/2. Straight sections and leaves have no changes. Take the union of the perimeter vertex sets of all support anchors. In each marked odd-subdivision patch use canonical H representatives (0,0),(1,0),(2,0) with left- and right-going ports on the even x values. To that vertex union **add (−1,3),(5,−1)** and **delete (1,−2),(1,−1),(2,−2),(3,3)**. At any rotated/reflected feature, the induced transformation on vertex positions is the transformation of anchors conjugated by the shift (1,1) from anchor to center: if anchors transform by a↦R a+p, vertices transform by v↦R(v−(1,1))+(1,1)+p. Finally take G to be the induced grid graph on these vertices.

For the exact local invariant, let A be the full set of permissible anchors and F0 the subset whose block uniquely covers some present edge. Every edge has a permissible block. All H anchors are permitted. The distinct incidence clauses of those edges not already covered by F0 are **exactly** the desired two-element clauses for consecutive H-path pairs and incident arms. In particular, the relatively close H anchors (0,0),(2,0) in the odd patch do NOT give a residual clause: those common vertical edges are already covered by forced blocks. The odd patch has two extra unforced anchors that occur in *no* residual clause; a minimum cover omits them. Count the actual singleton-forced set F0 in the budget, not the initial support anchors. It can be computed directly in polynomial time. The reduction threshold is |F0| + sum_e r_e + k, which is ≤|A|, since |F0|+|H|≤|A| and k≤the source vertex count. Exactly k distinct padding remains valid, and no benefit is gained by the unused extra anchors.

The checks are local on vertex sets: incidence of an input edge at integer position has all candidate anchors and boundary vertices within coordinate range 2; determining whether a candidate block has a private edge thus needs vertices within range 4 about its anchor. Consequently a residual incidence list needs at most Chebyshev radius 6 about its edge. All templates below have arms of geometric length 48, and each switched or junction modification is within radius 10 of its feature center. It is enough to consider edge locations within radius 16 of a feature as corresponding to that canonical template, and elsewhere they match an ordinary straight section, a leaf, or the empty region. Nonincident pieces have separation at least 256, consecutive original bend/junction centers separation at least 256, and the single odd patch is at least 96 units from its straight segment endpoints. The unchanged ports and identical radius-6 patterns therefore justify concatenation, with no unmodeled candidates or incident edge clauses. A finite local check is a proof certificate, not a reliance on an optimization run.

Append this independent verifier to the first catalogue code (it uses the existing `D`, `neighboring`, `expected`, `arms`, `perimeter`, and `candidate_anchors` helpers):
```python
def perimeter_vertices(a):
    x,y=a
    return {(x+i,y+j) for i in range(3) for j in range(3)
            if (i,j)!=(1,1)}

def verify_induced(ds,shifts=(),odd=False):
    H=arms(ds,L=24)
    if odd:
        H.add((1,0))
    S=H|neighboring(H)
    for x in shifts:
        S-={(x,4),(x,6)}
        S|={(x,3),(x,5),(x,7)}
        sign=x//2
        S|={(sign*t,y) for t,y in [(3,8),(3,2),(4,3),(3,7)]}
    V=set().union(*(perimeter_vertices(a) for a in S))
    if odd:
        V|={(-1,3),(5,-1)}
        V-={(1,-2),(1,-1),(2,-2),(3,3)}
    E={(d,x,y) for x,y in V for d in (0,1)
       if (x+(d==0),y+(d==1)) in V}
    A=candidate_anchors(E)
    assert H<=A
    C={e:set() for e in E}
    for a in A:
        for e in perimeter(a):
            C[e].add(a)
    assert all(C.values())
    F0={next(iter(c)) for c in C.values() if len(c)==1}
    assert not(F0&H)
    R={frozenset(c) for c in C.values() if not c&F0}
    T=expected(H)
    if odd:
        T.remove(frozenset(((0,0),(2,0))))
        T|={frozenset(((0,0),(1,0))),frozenset(((1,0),(2,0)))}
    assert R==T
    # The test for R==T also proves any unrelated unforced blocks are irrelevant.
    return len(H),len(E),len(A),len(F0),len(R)
assert verify_induced([(2,0),(-2,0)]) == (49,704,149,100,48)
assert verify_induced([(2,0)]) == (25,368,77,52,24)
assert verify_induced([(2,0),(0,2)],[2]) == (49,727,154,105,48)
assert verify_induced([(2,0),(-2,0),(0,2)],[2,-2]) == (73,1086,231,158,72)
assert verify_induced([(2,0),(-2,0)],odd=True) == (50,732,158,106,49)
```

The full vertex-induced proof, the broader edge-subgraph theorem, and the alternate separated-switch construction answer a single question and are not separate counts.
An independent global composition replay used the planar cube drawn as two concentric orthogonal squares with four midpoint spokes. It exercises 8 T-junctions, 8 bends, 12 odd-subdivision patches, and all rotations/reflections. The induced output has 7,176 relevant anchors, 78,976 grid vertices, 101,112 unit edges, 21,712 permissible anchors (14,512 singleton-forced), and exactly the 7,180 desired residual vertex-cover pairs. The remaining 24 permissible anchors are the two irrelevant extras per odd patch. This is a test of the prescribed composition, not a substitute for the locality proof.
