# Thick-hook melding in CRIM

**Primary source:** [original statement](https://arxiv.org/html/2606.16828#S5.SS1).

**Scope:** Conj. 7: the proposed thick-hook melding outcome follows from the run-pair classifier; pair with its core proof in serial 23's note.

Source: Bašić–Gottlieb–Krnc [arXiv:2606.16828 §5.1](https://arxiv.org/html/2606.16828#S5.SS1). These are two separate source-numbered conjectures, beyond the Conjectures 1 and 8 proved in [the core CRIM proof](023-crim-stacking.md). Targeted searches for each statement found no prior exact proof.

Use the audited criterion in [the core CRIM proof](023-crim-stacking.md): the word of a partition is losing iff its perimeter and h=min(number of run pairs, L+R) are even, where L is the length of the initial run-pair streak (1,odd) and R the final streak (odd,1).

## Conjecture 7: meld of losing thick hooks

In the paper's convention a thick hook is [c^a,b^(r−a)] with r>a≥2 and c>b≥2. Its first run-pair has a≥2 ones and its last run-pair has b≥2 zeros. For a general meld μ⋄λ the word is the concatenation w(λ)w(μ): every upper λ row is lengthened by the width of μ, the number of zeros in w(μ), and each lower μ row unchanged. A nonempty concatenation of losing thick-hook words has even perimeter, its first pair is not left-eligible and its last is not right-eligible. Thus h=0, so the meld is losing. This proves the exact conjecture for any finite number of thick hooks; empty meld is the terminal game.

## Conjecture 9: winning parity self-conjugate partitions

Parity self-conjugacy means the row-length and column-height sequences agree mod 2 after zero padding. It implies equal parities of height and width (the first entries of those two sequences), hence even perimeter. In the word, L counts consecutive initial *odd row-length differences*: precisely each such adjacent difference is nonzero and the corresponding row ends a one-element run, so the pair is (1,odd). By conjugation, R counts consecutive initial odd column-height differences. Hence L=R.

The criterion now says winning iff the number m of run pairs is odd and 2L≥m (the empty case is losing). Then the first half including the middle pair is left-eligible, and the last half including the middle pair is right-eligible. Consequently every a_i,b_i is odd and the middle pair is (1,1). The row parity sequence is alternating constant blocks with respective lengths a_1,…,a_m, starting and ending in 1 because all b_i are odd and m is odd. Similarly, the column parity sequence has block lengths b_m,…,b_1, starting and ending in 1. Equality after zero padding forces a_i=b_(m+1−i) for all i. The first/last pairs therefore form a wrapper 1 0^a (…) 1^a 0 with positive odd a; the internal word has the same symmetry and an odd number of pairs until reaching central (1,1). This is exactly an iterated stack of odd self-conjugate hooks around [1], because the interior width and height coincide and the outer hook dimensions both equal that odd interior size plus a+1. Each stack has sufficient padding and is defined. Conversely each permitted stack of odd self-conjugate hooks over [1] has the displayed symmetric odd run-pair form (odd hook/interior sizes give odd wrapper exponents). Its first/last streaks cover all pairs, and its odd number of pairs makes h odd, so it is winning. This proves both directions, including the bare [1] as a zero-hook stack.
