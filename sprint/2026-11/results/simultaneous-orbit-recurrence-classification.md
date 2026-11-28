# Complete classification for the simultaneous orbit equations (MO446561)

**Status:** The explicit classification question is resolved. A nonconstant example was already supplied in the source comments; only the classification is a new result of this sprint.

## Source and convention

TheSimpliFire, [Existence of integer sequence under simultaneous constraints](https://mathoverflow.net/questions/446561/existence-of-integer-sequence-under-simultaneous-constraints) (May 2023), asks for all functions f:ℕ→ℕ for which the simultaneous identities
```
a_{n+1} = f(a_n),       a_{f(n)+1} = a_n
```
give a nonconstant positive integer sequence (a_n)_{n≥0}. Take ℕ to contain 0 and both identities to hold for n≥0, as in Wojowu's explicit f(0) example. The source is ambiguous about requiring that every nonnegative solution automatically be positive; both readings follow below.

## Exact theorem

For a given f:ℕ₀→ℕ₀ set
```
D = gcd { f(n)+1−n : n≥0 }.
```
Use the positive gcd of the signed defects; it is well-defined and positive because the first defect f(0)+1 is positive.

**All nonnegative solutions are exactly the orbits starting at points on directed f-cycles of length D.** In particular:
* A nonconstant, everywhere-positive solution exists if and only if D≥2 and f has a directed length-D cycle using only positive integers.
* If a positive nonconstant solution exists then every positive solution is nonconstant. Other nonnegative solutions may visit 0.
* If the requirement is instead that there be at least one solution and *every nonnegative solution* be positive and nonconstant, the exact additional condition is that 0 not belong to any length-D cycle, equivalently f^D(0)≠0.
* For an intended universal implication allowing vacuity, also include all functions having no appropriate solution in the domain being universally quantified. For D=1 the solutions are fixed-point orbits, and only positive fixed points give positive solutions.

**Proof.** Take n=0 in the second identity. Since f(0)+1>0, an iterate of a₀ returns to a₀ and a₀ is on a cycle of some length p. The first identity says the sequence is that orbit and no transient prefix is possible. Along a p-cycle, equality of a_i and a_j is exactly i≡j mod p; thus the second identity at every n is exactly p | f(n)+1−n, or p | D. Conversely, independently of whether a cycle gives a solution, summing the defects over its p vertices telescopes to p, hence D | p. Therefore p=D, and every start on a length-D cycle indeed satisfies both identities. The statements on positivity and vacuity follow. In particular, a fixed point forces D=1; the source comment allowing a nonconstant transient prefix does not hold when the identities include n=0.

## Constructive parameterization

Choose any d≥2, choose a positive representative c_r of each residue r mod d, and prescribe f(c_r)=c_{r−1} with indices mod d. For every other n≥0 choose f(n) arbitrarily among the nonnegative integers of residue n−1 mod d. These and only these functions admit a positive nonconstant solution: the residues necessarily decrease by one on every valid cycle, so it has one representative of each residue. The constructed functions have D=d because every defect is divisible by d and their chosen cycle has length d.

For every d the simple example f(n)=1+((n−2) mod d) gives the positive cycle on {1,…,d}, never visits 0, and meets even the strong nonvacuous reading. For an explicit distinction between readings, define a cyclic decrement on {0,…,d−1} and another on {d,…,2d−1}, and extend by any choices in the correct residue classes. The second cycle gives positive nonconstant solutions, but the first gives a nonnegative solution visiting 0.

## Positive-index variant

If f:ℕ_{>0}→ℕ_{>0} and both equations are imposed for n≥1, the identical proof starts at n=1, since f(1)+1>1; the orbit from a₁ is a cycle of length D₊=gcd{f(n)+1−n:n≥1}. For sequences indexed at 1 this is the complete answer, with nonconstancy iff D₊≥2 and a length-D₊ cycle exists. If a positive a₀ is also required and linked by a₁=f(a₀), it can be any preimage of the cycle point a₁. A nonconstant sequence then either uses D₊≥2 or has D₊=1 and an off-cycle preimage of a fixed point. If the equations start at 1 but a₀ is included without any link, a₀ is of course unconstrained.

## Priority

The canonical MO page currently has zero answers. Comments by Wojowu provide a d=2 example and explicitly do not address classification; Peter Taylor observes what a fixed point entails for a later iterate, without the full orbit analysis. The all-project exact searches by source ID, title and equation found no earlier private work. Public searches by title, exact equation and ID, including LeftToSolve, MathDB and ProbXiv, found no prior classification. The result is elementary and self-contained; no unconditional originality claim.
