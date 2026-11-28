# Switching rook polynomial does not determine the rook polynomial (MO490272)

**Status:** Exact negative answer, already among two-row Ferrers boards. Five cells are necessary and sufficient. This is a different invariant and primary question from MO491249 (row/column projections).

## Source and precise scope

Chess, [`\\mathcal P`-rook polynomial and its generalization](https://mathoverflow.net/questions/490272/mathcalp-rook-polynomial-and-its-generalization), asks whether the coefficients of an ordinary rook polynomial can be recovered from the switching rook polynomial. The latter counts equivalence classes, where a move exchanges rooks on opposite corners of any filled subrectangle to its other opposite corners. Ordinary attacks in the question require a contiguous horizontal or vertical cell run. This equals the usual common-row or common-column convention on all explicit boards below. The counterexample holds even if the *entire* switching polynomial, not solely the same-index coefficient, is supplied.

## Smallest counterexample and infinite family

Draw two left-aligned Ferrers boards (filled cells shown as `#`):
```
P       Q
###.    ####
##..    #...
```
The constant coefficient is 1 and the linear coefficient is 5 for both definitions. No three rooks fit. On P the bottom rook has two choices, after which the top rook has two choices, so the ordinary quadratic coefficient is 4. Precisely the two opposite-corner placements in the left 2-by-2 square switch into one another; the other two remain separate. Thus its switching quadratic coefficient is 3. On Q the bottom rook is forced into column 1 and the top rook has three choices. There is no filled rectangle with two rows and two columns, so these three are all separate. Consequently
```
P: ordinary 1+5t+4t²; switching 1+5t+3t².
Q: ordinary 1+5t+3t²; switching 1+5t+3t².
```

For all b≥1, compare the two left-justified Ferrers shapes with row lengths (2b+2,b) and (2b+1,b+1). In general a two-row Ferrers shape (a,b), a≥b≥1, has r₂=b(a−1) and switching r₂=b(a−1)−binom(b,2). Indeed a switch preserves the unordered pair of columns, and there are precisely binom(b,2) column pairs that give two placements. These shapes therefore have identical switching polynomial 1+(3b+2)t+3b(b+1)t²/2, but their ordinary quadratic coefficients differ by b. In fact at fixed area N, distinct positive second-row lengths b and c with each ≤N/2 collide exactly if 2N−1=3(b+c), by subtracting the formulas.

To see that five is a minimum for all edge-connected polyominoes, equality of switching polynomial forces equal area (its linear coefficient). Up to three cells there is no switch and thus no discrepancy. At four cells, any board with a switch must be the unit 2-by-2 square O, whose nonattacking and switching pairs number 2 and 1. The other four free tetrominoes I,L,T,S have no switches and have respectively 0,2,2,3 nonattacking pairs. These values follow directly from the two rows, with lengths respectively (4,0), (3,1), (3,1), (2,2), and with overlaps 0,1,1,1. These are all shapes: a 4-cell adjacency-graph cycle is O, a degree-three vertex gives T, and the remaining adjacency graphs are paths with zero turns (I), one turn (L), or opposite turns (S); two same-direction turns give O. The O switching polynomial therefore has no other preimage at four cells, which proves minimality without enumeration code.

## Even knowing the ordinary lower coefficients is not enough at degree 3

These two row/column-convex boards have the same switching polynomial and the same ordinary coefficients through degree 2, but different ordinary cubic coefficients:
```
A       B
###.    ##.
.###    .##
.#..    .##
        .#.
```
Both have seven cells and eleven ordinary pairs (subtract the ten attacking pairs from binom(7,2)); both have exactly one filled two-by-two rectangle and therefore ten switching pairs.

In A a three-rook placement uses its last row in column 2; top-row choices are columns 1,3 and middle-row choices columns 3,4. Excluding the repeated column 3 gives three placements. A switch needs columns 2 and 3 in the first two rows and so is impossible among these placements. In B a three-rook placement uses all columns. The rook in column 1 is in the first row. The rook in column 3 can be in either middle row, and after either choice the column-2 rook can be in the other middle row or in the bottom row. These are four placements, the unique switch pairing the two with rooks in both middle rows. Hence the shared switching polynomial is 1+7t+10t²+3t³, with ordinary polynomials 1+7t+11t²+3t³ and 1+7t+11t²+4t³.

## Priority and verification

The canonical MO thread's only published answer, by Per Alexandersson, connects non-nesting placements to lattice paths and posets; in comments he agrees this does not resolve reconstruction. Max Alekseyev explicitly suggests a pair of equal switching polynomials and unequal ordinary polynomials, but supplies none. Relevant known non-nesting framework: Alexandersson–Jal, [Rook matroids and log-concavity of P-Eulerian polynomials](https://arxiv.org/abs/2410.00127). The related [MO498330 terminology question](https://mathoverflow.net/questions/498330/is-there-a-canonical-name-for-this-variant-of-the-rook-polynomial) and targeted public searches including LeftToSolve and same-invariant/different-ordinary for Ferrers shapes did not yield an explicit witness to this exact question. The No unconditional originality claim. Independently checked all 1,1,2,5,12 free polyominoes through area five by literal switch-component enumeration in JavaScript, but the proof above is self-contained and needs no execution.
