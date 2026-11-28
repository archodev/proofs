# A five-vertex chordal graph with nonreal graphical cycle roots

**Primary source:** [Original problem](https://arxiv.org/html/2602.02046v1#S6).

**Verified scope:** Yaqubi–Mirzavaziri Conjecture 6.2 is false; a chordal triangle with ears on two edges gives an exact negative quartic discriminant.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

**Archive status:** alias of result 001; supporting proof or refinements below. This row is not an additional result.

---

# Yaqubi–Mirzavaziri: five-vertex chordal cycle polynomial with nonreal zeros

Full negative answer to [arXiv:2602.02046v1, Conjecture 6.2](https://arxiv.org/html/2602.02046v1#S6). Their Section 2 treats cycles of length at least three as oriented (hence the two directions count separately), and doubletons as edges. Their Theorem 3.7 confirms both conventions explicitly.

Take vertices A,B,C,D,E; start with triangle ABC and attach D to both A,B and E to both A,C. Elimination D,E,A,B,C witnesses chordality. The cycle polynomial is
`x^5+7x^4+13x^3+8x^2+2x`.
For five or four blocks, count the singleton partition or one of seven edges. For three blocks, there are three triangles (six directed versions) and seven two-edge matchings: choose two of seven edges and subtract overlapping pairs at degree sequence (4,3,3,2,2), giving 21−(6+3+3+1+1)=7. For two blocks, there are two undirected 4-cycles (the two pairs of triangles sharing an edge) with singleton complement, and two triangle-plus-edge partitions (ABD with CE and ACE with BD). This gives four directed options in each type. The unique undirected Hamiltonian cycle is A-D-B-C-E-A, forced by the degree-two vertices; two orientations.

The discriminant of the monic quartic factor `f=x^4+7x^3+13x^2+8x+2` is −2068. For a completely transparent certificate, its Sturm chain, with positive rescaling permitted, is f, f', (43x²+86x+24)/16, (96x−32)/43, −517/144. Signs at negative infinity are +,−,+,−,− (three changes) and at positive infinity +,+,+,+,− (one); exactly two real roots, so it has a nonreal conjugate pair. The source conjecture is false.

This is minimal in order. At order ≤4 directly: P4 has x²(x²+3x+1), K1,3 has x³(x+3), P3 has x²(x+2), and K2 has x(x+1). Of connected chordal graphs on four vertices with cycles, the triangle-and-leaf has x²(x+1)(x+3), the diamond has x(x+1)(x²+4x+2), and K4 has x(x+1)(x+2)(x+3). K3 has x(x+1)(x+2). Disconnected graphs multiply the component polynomials. Independently enumerated all supported permutations of the named five-vertex example and matched coefficients; a separately coded subset DP first found the same result. No exact prior found in source, MathDB, relevant release/AI indices or exact-phrase web searches; MathDB's separate Conjecture 6.1 planar unimodality counterexample is prior and explicitly not counted.


