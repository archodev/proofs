# Exact Rule 115 periods for the even alternating family

**Primary source:** [original statement](https://arxiv.org/html/2606.13159#S6.SS3).

**Scope:** Conj. 3: full-line, source's centered even alternating indices k=2i, exact period (2·4^(2i+2)−7·4^(i+1)+5)/3 for each i≥0.

**Status: complete proof of Formenti–Kamilya Conjecture 3, for every i≥0, and of the neighboring exact Conjecture 2 as well.** Source: [The Curious Case of Reversible Elementary Second Order Cellular Automaton 115, arXiv:2606.13159, §6.3](https://arxiv.org/html/2606.13159#S6.SS3), EPTCS 445 (2026), DOI 10.4204/EPTCS.445.12. Use Kamilya as in the article byline (the arXiv metadata gives Kamylia). We use the source's full integer-line update of ordered memory/current pairs, not a finite ring and not the elementary first-order automaton. The initial memory is 1 only at position 0. For family index k the current word 1(01)^k of length 2k+1 is centered on positions −k,…,k, and is zero elsewhere (§6). Any inclusive endpoint typo in the prose word indexing merely reads as the word followed by background zero; it does not affect the argument.

## Local rotation and a moving color frame

At a site write the actual pair states as 0=00, 1=01, 2=10, and *=11 (past bit first). Table 1 gives the local elementary rule on current bits 1 XOR center XOR (left AND center AND NOT right). In the second-order update, the new past bit is the old current, and the new current is old past XOR this elementary output. Consequently, unless the triple of current bits is 110 in left-to-right order, the site's update is 0→1→2→0 and *→*. At a 110 trigger, the center has actual state 1 or *, and its update is instead 1→* or *→2, respectively. The proof uses no other exceptions.

At time t give each nonstar actual state j∈{0,1,2} the moving color j−t mod 3; a star stays a star. An untriggered moving color never changes. A site has current bit 1 iff it is a star or has moving color a_t=1−t mod 3. A trigger changes color a_t to a star or a star to color a_t. The all-zero initial background rotates through the three actual oscillator states; it is constant color 0 in the moving frame.

## A periodic block is a colored tree walk

For block width L≥0, impose moving color 0 immediately outside both ends at each time. Inside the block consider words of the form *^(L−m) w, where w has length m, consists of colors 0,1,2, has no adjacent equal colors, and, if nonempty, ends in a nonzero color. If m=L>0 (no star prefix), also require the first color of w to be 0. The empty suffix is allowed, including for L=0. Let W_L be the set of these suffix words.

The rooted graph on W_L joins each nonempty word to the parent obtained by deleting its first letter, and gives that edge the deleted letter's color. Deletion preserves admissibility (the condition on the first letter disappears when the length becomes less than L), so this is a tree. Edges of each color form a matching: a word has at most one child of that color, and an adjacent-equal prohibition ensures that any parent edge has another color than every child edge.

A single Rule 115 step in the moving frame is exactly the permutation that transposes the endpoints of all edges of color a_t and leaves other vertices fixed. To check this, the only possible triggering sites are at the star/suffix junction:

* A nonstar site with an earlier nonstar immediately to its left cannot trigger. Its center would need color a_t, but because the preceding color differs, the preceding current bit is zero. Thus only the first suffix site could be triggered as a nonstar. If its letter is a_t, its left neighbor is a star or (if the word is full width) a color-zero sentinel with a_t=0. In either case the left current is 1. Its right neighbor has a different color by proper coloring, or is the right sentinel and differs because the last suffix letter is nonzero. Thus the trigger occurs exactly when its first letter is a_t, and it pops that letter by turning the site to a star.
* No star with a star immediately to its right can trigger, so only the last star is a candidate. If there is a star prefix, its last site triggers exactly when its right neighbor is not color a_t and its left neighbor has current 1. The first condition is the requirement that prepending a_t gives a different adjacent letter, or that a_t≠0 if the suffix was empty (the right neighbor is then the color-zero sentinel). The second condition is automatic if at least two stars were present; if exactly one star was present, its left neighbor is the color-zero sentinel, so it requires a_t=0, exactly the condition that a new full-width suffix start with 0. Hence a trigger at the last star appends the color a_t at the left of the old suffix, precisely when that child exists.
* Push and pop cannot both occur: they have opposite conditions on whether the first suffix letter equals a_t. With neither trigger, the moving suffix word is unchanged. Empty blocks are the trivial case.

These checks prove both invariance of the word class and the stated permutation at every phase. Three consecutive steps apply each color once and therefore apply each tree edge transposition exactly once, in some order. The product of all edge transpositions of a finite tree, in any order, is a single cycle on its vertices. Induct on tree order: choose a leaf x with incident edge (x,y). If the product is A (x,y) B, then A and B fix x, and it equals (x,A(y)) AB. The product AB on the smaller tree is one cycle by induction, and a transposition linking x to a vertex of that cycle inserts x into that cycle. The singleton case is immediate. In particular the exact number of three-step returns of any allowed block state is |W_L| as a least period.

For L≥1, there are 2^m suffixes of each length 1≤m<L: two choices for the last letter and two choices for each letter added on the left. At full length let s_L count proper color words starting at 0 and ending nonzero. Of the 2^(L−1) proper words starting at 0, ending at 0 permits two next nonzero colors while ending nonzero permits one, so s_1=0 and s_(L+1)=2^L−s_L. Thus s_L=(2^L+2(−1)^L)/3 and

    |W_L| = 1 + Σ_{m=1}^{L−1} 2^m + s_L
          = (2^(L+2)−3+2(−1)^L)/3.

For L=0 the only state is empty and the same final formula gives 1.

These independent forced-boundary block dynamics realize actual integer-line dynamics when multiple blocks are separated by at least one background site and all outside sites initially are background. Indeed, a nonempty admissible block's first site is either a star or color 0: at phase t≡1 it has current bit 1 in either case. Any background site at that phase has current 1 and its next-right site has current 1 (either a background site or the first site of an adjoining block), so its triple cannot be 110. At the other two phases the background center has current zero. Thus all imposed background sites really update as background, regardless of all left neighbors. This constructs the line evolution by deterministic update with the correct initial pairs. In particular any whole-line return must occur after a multiple of three, and the least return is 3 times the lcm of the block sizes |W_L|.

## Conjecture 3, exact even-index periods

For k=2i, the one-site left margin and alternating cells at positions −k−1,…,−2 form a block of width 2i and initial pair word (01)^i, which starts with moving color 0 and ends in 1 when nonempty. Position −1 is background and stays so. Positions 0,…,k form a block of width 2i+1 and pair word * (01)^i: the centered site 0 has both past and current 1; the following alternating sites have past 0. Both words are admissible. By the block count their respective synchronized least periods in single time steps are

    A=3|W_(2i)|=4^(i+1)−1,
    B=3|W_(2i+1)|=2·4^(i+1)−5.

The least period of the full initial pair is lcm(A,B). Since B−2A=−3 and 3 divides A, gcd(A,B)=3, and therefore

    P(2i) = AB/3 = (2·4^(2i+2)−7·4^(i+1)+5)/3.

This holds including i=0 (empty left block and starred width-one right block, giving P(0)=3) and i=1,2 (135, 2583). The base-4 digit pattern in the source is a heuristic for larger indices only, not an additional condition on the formula.

## Conjecture 2, exact odd-index periods

For odd k=2i+1 the entire interval from −k−1 through k is one block of width 2k+2. Without the initial memory its pair word would be (01)^(k+1), with the first 0 the one-site left margin. At position 0 the initial current is zero, because the 1s of the centered word have odd positions; the memory 1 changes that one pair symbol from 0 to 2, with neighboring pair symbols both 1. Thus the actual initial pair word still has no adjacent equal colors and starts at 0 and ends at 1, with no star prefix. It is admissible. As its width is even, its exact period is

    3|W_(2k+2)| = 2^(2k+4)−1 = 4^(2i+3)−1.

## Reproduction and priority

The proof is analytical and not restricted to computable simulation ranges. For an independent simulation, encode current row b and previous row a on the interval −k−1,…,k as integers with increasing spatial indices given increasing bit indices. For width M=2k+2, mask B=(1<<M)−1, high bit H=1<<(M−1), and g=(t mod 3 == 1), update

    left=(b<<1)|g; right=(b>>1)|(g*H);
    (a,b)=(b,(a XOR (~b) XOR (left AND b AND (~right))) AND B).

The initial values are a=1<<(k+1), b with bits 1,3,…,2k+1 set. Compare the entire ordered pair only at times divisible by three, and use the least return. This is safe because the external lines were proved background and the background itself has exact phase length three. The results through i=7 for the even indices are 3, 135, 2583, 43095, 696663, 11175255, 178918743, 2863158615, in agreement with the formulas.

A bounded exact-priority search on the paper identifier, proceedings DOI, title, authors, Conjectures 2/3 and exact formula found the source and derivative summaries. A [TruReTuring library entry](https://the-omega-institute.github.io/trureturing-mdbook/Library/Automata/formentikamilya2026resoca115.html) links resolutions of the paper's separately named Questions 1 and 2 (finite realization of period 9 / square closure), not Conjectures 2 and 3 about the alternating family.
Additional exact replays: the whole-line-width bitpack gave least even-family return 45,812,372,823 for i=8, also matching the formula. Separately, for each width 0≤L≤14, generate W_L recursively from the root by prepending all admissible letters. At each of the three phases, convert every allowed word to actual pair bits, use the direct Rule 115 update above, and compare with the one colored tree-edge transposition prescribed by the proof, or a stay if no such edge exists. All 131,025 exact word/phase cases agreed. These checks are independent sanity tests, not the proof.
