# Three triangle tiles suffice for both three and four different hosts

**Source:** [Original problem](https://mathoverflow.net/questions/501101/to-choose-a-set-of-n-triangles-which-together-form-the-largest-number-of-diffe).

[Nandakumar, MathOverflow 501101](https://mathoverflow.net/questions/501101/to-choose-a-set-of-n-triangles-which-together-form-the-largest-number-of-diffe) asks for the fewest fixed triangular pieces that can be rearranged, using all pieces every time, into m pairwise noncongruent triangles. Repeated types are permitted by the question's own two-piece example. The three- and four-layout conjectures are implicit in the author's October 3 comment that Ilya Bogdanov's median-based four- and six-piece upper bounds look optimal. **Both are false: the sharp minimum is 3 pieces for m=3 and m=4, and the very same three-piece inventory achieves both.** These inventory counterexamples use pairwise distinct piece shapes and only integer-coordinate cuts. They allow rotation and reflection, as ordinary congruence does.

## Exact m=3 and m=4: the same three pieces suffice

Use one piece of each sorted squared side triple:
```
(1,1,2), (1,2,5), (1,4,5).
```
In the first three layouts set O=(0,0), B=(0,2), and use the host triangle OBC. In the table, a cut connects the specified vertex of the indicated current triangle to the specified point in the relative interior of its opposite side. The final triangles therefore cover their host with disjoint interiors.
```
C          First cut             Second cut                         Host squared sides
(2,−2)    O→P=(1,0) on BC       P→R=(1,−1) on OC in triangle OPC    (4,8,20)
(2,0)     B→P=(1,0) on OC       P→R=(1,1) on BC in triangle BPC     (4,4,8)
(2,1)     C→P=(0,1) on OB       B→R=(1,1) on PC in triangle PBC     (4,5,5)
```
In the first two rows triangle OBP has squared sides (1,4,5). The small tiles in the first row are OPR=(1,1,2), PCR=(1,2,5); in the second row they are PCR=(1,1,2), PBR=(1,2,5). In the third row OPC=(1,4,5), BPR=(1,1,2), and BRC=(1,2,5). Thus all three rows have exactly the same inventory. Noncongruence follows immediately from the host triples.

The fourth layout uses O=(0,0), B'=(0,4), C'=(1,2), with squared host sides (5,5,16). Cut from C' to (0,1) and (0,2) on OB'. The three pieces in successive order along OB' have the squared triples (1,2,5), (1,1,2), and (1,4,5). Thus the same inventory produces four different hosts. Each host has area 2.

## Two pieces can yield at most two triangular hosts

A dissection of a triangle into exactly two triangles must cut from one original vertex to the relative interior of its opposite side. The interface is a straight chord by convexity; both endpoints in original side interiors would give a triangle and quadrilateral, and a chord between two original vertices could not split. Thus the pieces meet on a whole side of each. In restoring the host triangle from the pieces, at one endpoint of the matched sides the two angles must sum to π (flatten); all other original tile corners remain genuine or contribute to a host corner.

For a fixed shared side length, choices among equal-length sides in either tile are equivalent by its own symmetry. Let the corresponding two side-end angles be α,β in one piece and γ,δ in the other. Endpoint matchings can be α↔γ,β↔δ or α↔δ,β↔γ. Within a matching at most one endpoint flattens because α+β<π and γ+δ<π. If both matchings work, their two supplementary-angle equalities share one angle, so the other triangle's two side-end angles are equal. Reflecting that isosceles triangle in the perpendicular bisector of the shared side then identifies the two layouts up to congruence. There is at most one output per distinct matched side length.

Noncongruent triangles have at most two shared distinct side lengths, since sharing three would give identical length triples. For congruent triangles, matching opposite endpoint angles gives α+β<π, so flattening requires a repeated right angle at matching ends. There is at most one right angle per tile, hence at most two eligible lengths (the legs). This proves the desired lower bound, including nonconforming arrangements since a two-piece tiling has no possible extra junction. Three is therefore the sharp minimum for m=3 and m=4.

## Four pieces yield four different triangular hosts

The four piece types have sorted squared side triples (indexed t=0,1,2,3)
```
T_t = (1, 4+t², 4+(t+1)²).
```
Set O=(0,0), B=(0,2) as before, and C_j=(4,−2j) for j=0,1,2,3. Each host OBC_j has area 4 and they have respective squared side triples (4,16,20), (4,20,32), (4,32,52), (4,52,80), all distinct. The partition instructions and direct SSS certificates are as follows. Letters P,Q,R are local to each row.

- **j=0**: connect B to the three interior integer points of OC_0. The tile with horizontal base [(t,0),(t+1,0)] has type T_t.
- **j=1**: put P=(2,0), the midpoint of BC_1, and cut OP. Put Q=(1,0), the midpoint of OP, and cut BQ and C_1Q on the respective sides. The tile list in type order T_0,T_1,T_2,T_3 is OBQ, BQP, C_1QP, C_1OQ.
- **j=2**: put P=(2,−2), the midpoint of OC_2, and cut BP. Put Q=(1,0), midpoint of BP, and cut OQ in OBP. Put R=(2,−1), midpoint of BC_2, and cut PR in BPC_2. The tile list in type order is OBQ, OQP, PRC_2, BPR.
- **j=3**: put P=(1,0), Q=(2,−2) at the quarter and half points of BC_3. Cut OP, OQ. Put R=(2,−3), midpoint of OC_3, and cut QR in OQC_3. The tile list in type order is OBP, OPQ, OQR, QRC_3.

Each listed piece has a unit edge; the two other squared distances are consecutive terms of 4,5,8,13,20 in the stated order. The splits are by whole chords of current triangles, not an unverifiable packing diagram. This is a supplementary construction: the three-piece inventory above is strictly smaller.

## Priority, search and scope

The canonical thread shows Bogdanov's correct upper bounds and the author's sharpness guess, but no posted answer. Wlod AA's comment gives three isosceles pieces making two shapes, not three shapes from one inventory. Prior [Żak, Dissection of a triangle into similar triangles](https://home.agh.edu.pl/~zakandrz/Publikacje/zak.pdf) restricts to mutually similar pieces and does not cover these examples. The older [two-input-triangle dissection question](https://mathoverflow.net/questions/350735/on-dissecting-a-triangle-into-another-triangle) compares a prescribed pair and is distinct. Targeted exact searches found no same counterexamples; this is not a novelty guarantee.

Discovery used exact integer enumeration: enumerate lattice hosts with bounded edge length; recursively split a host triangle from each vertex to each lattice point strictly inside its opposite side; store the sorted inventory of sorted squared triples; then find one inventory whose hosts have at least the target number of distinct squared triples. The explicit coordinates above independently certify the results; no computational exhaustion is relied on for a lower bound except the separate elementary two-piece theorem. Arbitrary-m growth and the maximum number of layouts for three pieces beyond the demonstrated four remain open in this note.
