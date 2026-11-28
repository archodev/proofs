# Counterexample to the Catalan forward-stability constant

**Primary source:** [original statement](https://arxiv.org/html/2604.02964#S7).

**Scope:** Conj. 7.9(a,b): already-equivalent 231- and 132-avoider claims counted once; disproves offset 5 by a strictly positive limiting extra contribution.

Source: Hardt, Hodges and Yin, https://arxiv.org/html/2604.02964#S7, Conjecture 7.9(a) (231 avoidance) and 7.9(b) (132 avoidance), both predict E FS = 2n − 5 + o(1). Their Corollary 8.7 already makes the two statements equivalent; count only one resolution. A targeted exact title/ID/phrase and catalog search found no prior exact disproof, not a priority guarantee.

For either Catalan class, Proposition 8.1 gives the weight ∏ C_{g_j} for the sequence of record gaps, where a record and its following g_j nonrecords occupy g_j+1 places. Thus the generating function marking record count R by y is 1/(1−yzC(z)), where C is the Catalan series and (1−zC)^{-1}=C. Differentiating in y at 1 gives zC³=C²−C. Hence E R = C_{n+1}/C_n−1 → 3. Also for n≥2 the set of permutations with a record at position 2 is precisely those with first gap zero, so its probability is C_{n−1}/C_n → 1/4.

By the original Hardt–Wallach formula, writing R_u,R_v for the total record counts, FS is the maximum over allowed prefix lengths j=i−1 of
    2n − R_u − R_v + [number of records of u and v in their first j positions − j].
The lengths 0≤j≤max(FS(u),FS(v)) are allowed. The bracket is always 1 at j=1. If both permutations have a record at position 2 and are not both identity, j=2 is allowed and the bracket is 2. The probability of the identity exception is exactly C_n^(−2). Therefore for all n≥2,
    E FS ≥ 2n − 2(C_{n+1}/C_n−1) + 1 + (C_{n−1}/C_n)^2 − C_n^(−2)
         = 2n − 5 + 1/16 + o(1).
In particular liminf(E FS − 2n + 5) ≥ 1/16, contradicting the asserted +o(1). No assumptions about a limiting maximum or unbounded support are needed.

Independent exact enumeration for n=1..7 confirmed the Catalan counts (1,2,5,14,42,132,429), record totals (1,3,9,28,90,297,1001), record-at-2 counts (0,1,2,5,14,42,132), and evaluated the actual support cutoff for each pair. This finite enumeration is auxiliary only; the argument above is unbounded.
