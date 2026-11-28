# Even ranks in CRIM

**Primary source:** [original statement](https://arxiv.org/html/2606.16828).

**Scope:** Conj. 1: even-rank losing property follows from a complete normal-play losing-position classifier. No claim to determine the full nonzero Sprague–Grundy function.

**Replay:** [023-proof-block-1.py](../replay/023-proof-block-1.py). Code blocks below are kept with their original proofs; see the proof for dependencies and arguments.

**Status: both Conjecture 8 and Conjecture 1 are proved.** This is a purely deductive proof. It gives an exact criterion for all normal-play losing positions, not an assertion about nonzero Sprague–Grundy values or misère play. The [Bašić–Gottlieb–Krnc paper](https://arxiv.org/html/2606.16828) defines a normal-play CRIM move as deleting one row or one column of an integer partition, then closing the gap and ignoring empty parts. [Conjecture 8](https://arxiv.org/html/2606.16828#S5.SS1) states that stacking a losing hook around a losing partition, when the stack is defined, preserves losing status. [Conjecture 1](https://arxiv.org/html/2606.16828#S5) states that all losing partitions have even Dyson rank.

## Binary words and the criterion

Encode a nonempty partition as a word beginning in 1 and ending in 0, with one 1 per row, such that the number of 0s to the right of its \(i\)-th 1 is the length of row \(i\). Equivalently, for \(\lambda=(\lambda_1,\ldots,\lambda_r)\) and \(\lambda_{r+1}=0\), the word is the concatenation of \(1\,0^{\lambda_i-\lambda_{i+1}}\) for \(i=1,\ldots,r\). Its length is rows plus columns, which has the parity of \(|r-\lambda_1|\). The empty position has the empty word.

Each row move deletes its 1; each column move deletes its 0, since removing a 0 shortens each row with that 0 to its right. Normalize any resulting word by trimming leading 0s and trailing 1s; these symbols are precisely empty columns or rows. Thus CRIM on the word deletes any one bit and then normalizes. Reversal followed by exchanging 0 and 1 preserves moves (and corresponds to conjugating the partition).

Write the word as \(m\) consecutive run pairs \((a_i,b_i)\), each representing \(1^{a_i}0^{b_i}\) with \(a_i,b_i\ge1\). Say a pair is *left-eligible* if \(a_i=1\) and \(b_i\) is odd; it is *right-eligible* if \(b_i=1\) and \(a_i\) is odd. Let \(L\) be the number of consecutive left-eligible pairs at the beginning, and \(R\) the number of consecutive right-eligible pairs at the end. Set \(h=\min(m,L+R)\), with \(h=0\) for the empty word.

**Outcome theorem.** A word is losing if and only if its length and \(h\) are both even.

Every deletion except that of the first bit or the last bit deletes exactly one symbol after normalization. At the first bit, if the initial 1-run has size greater than one, this is also a one-symbol move. Otherwise one deletes the entire first pair, by deleting its 1 and then trimming the following 0s. Thus the only even-decrement move from the left deletes the first pair when left-eligible; symmetrically the only even-decrement move from the right deletes the last pair when right-eligible. These moves lower \(h\) by one. For example, deleting the first left-eligible pair decreases \(L\) by one and leaves \(R\) unchanged unless every pair had been right-eligible, in which case the new \(R\) is the entire remaining sequence. The formula \(h=\min(m,L+R)\) in either case decreases by exactly one. There is an even-decrement move if and only if \(h>0\).

So from an even-length word with \(h\) even, all options either have odd length or have \(h\) odd. From an even-length word with \(h\) odd, any even-decrement move gives an even-length word with \(h\) even. It remains to verify the following odd-length move lemma to complete the induction on length.

## Odd-length move lemma, with all cases

**Lemma.** Every odd-length canonical word has a move to an even-length word with \(h\) even.

Since each eligible pair has even size, in an odd-length word the initial \(L\) pairs and final \(R\) pairs are disjoint and leave a nonempty odd-length *core*. Its first pair is not left-eligible and its last pair is not right-eligible. In particular \(h=L+R\) before the move. Conjugation interchanges all left and right statements below.

### A. Moves in a nonempty left or right strip

If \(1\le i\le L\), delete a 0 from pair \(i\). This is not the word's last bit, because the core follows this strip, so it is always a one-symbol deletion. If \(b_i>1\), the changed pair now has a positive even 0-run and is not left-eligible. If \(b_i=1\), its sole 0 disappears and the surrounding 1-runs merge; the changed pair has at least two 1s and is not left-eligible. Thus the new left streak has length \(i-1\). The right streak stays unchanged *except* in the following fully described circumstance: \(i=L\), the core has just one pair \((a,1)\) with \(a\) even, and the final left pair is \((1,1)\). Indeed, the right boundary of the core can be affected only when the merge is with that single core pair. Such a merge adds one to its 1-run, so it becomes right-eligible exactly under the stated condition. In this exceptional case the entire shorter pair sequence is covered by the new left and right streaks, and \(h'=L+R\). Otherwise \(h'=i-1+R\). The right-hand rule is symmetric: delete a 1 from a right-strip pair, giving the number of pairs following it plus \(L\), except for the mirror case of a single core pair \((1,b)\) with \(b\) even and the adjacent right pair \((1,1)\).

Use this rule as follows.

| Conditions (or their reflected versions) | Move giving even \(h'\) |
| --- | --- |
| \(L\ge3\) | Choose \(i=1\) or 2. Both are strictly earlier than the last left pair, hence nonexceptional, and the two resulting \(h'\) have opposite parities. |
| \(L=2, R\) even | Choose \(i=1\), giving \(h'=R\). |
| \(L=2,R=1\) | Choose \(i=2\), giving \(h'=2\), unless exceptional. In the exception the core is \((a,1)\), \(a\) even, so the mirrored exception is impossible; instead delete a 1 in the only right-strip pair, giving \(h'=L=2\). |
| \(L=1,R=0\) | Choose \(i=1\), giving \(h'=0\), unless exceptional. In the exception the word is \((1,1)(a,1)\) with \(a\) even; delete a 1 from the second pair. The new first pair is L-eligible, the new second pair is R-eligible, and \(h'=2\). |

The first row and its reflection dispose of any strip of length at least 3, so the row \(L=2,R=1\) covers the only remaining odd \(R\) for \(L=2\). Apply the reflected cases too. The only remaining possibilities are \(L=R=0\) and \(L=R=1\).

### B. Making an odd core even when \(L=R\in\{0,1\}\)

Let \(s\) be the number of core pairs. For \(s\ge2\) the following choices delete one bit while keeping the core nonempty and its first pair not left-eligible and its last pair not right-eligible. Consequently the outer streaks are unchanged and \(h'=L+R\) is even.

* **\(s\ge4\).** Delete a 0 of the second core pair. If it is the sole 0, it merges this pair's 1-run with the third pair's; otherwise only its 0-run shortens. Neither boundary pair of the core is affected.
* **\(s=3\).** If the middle pair has a run of size at least two, shorten it without erasing it. Otherwise the middle is \((1,1)\). Deleting its 0 merges its sole 1 with the last pair's 1-run; this changes the last pair from right-ineligible to right-eligible only if that last pair was \((a,1)\), \(a\) even. Deleting the middle 1 instead merges the first pair's 0-run with its sole 0; this changes the first pair to left-eligible only if it was \((1,b)\), \(b\) even. Both hazards would make the core even in length (odd first and last sizes, even middle size). Thus at least one of the two deletions is safe.
* **\(s=2\).** A left-ineligible first pair has a safe shortening that keeps its runs positive and is still left-ineligible except possibly when it is \((2,1)\) or \((1,b)\) with \(b\) even. To verify the claim, if both runs have size at least two, shorten the 0-run; if the 0-run has size one and the 1-run has size at least three, shorten the 1-run. All left-ineligible cases not handled by these two rules are the listed exceptions. The symmetric exceptions for the last pair are \((1,2)\) and \((a,1)\) with \(a\) even. All exceptional types have odd size, so the odd core cannot have both its pairs exceptional. Shorten the safe boundary pair.

If \(s=1\), the core is a pair \((a,b)\) of odd total size. When \(a,b\ge2\), shorten the odd run, which has size at least three; both runs remain at least two, so the core stays ineligible on both sides. Otherwise, up to symmetry, \(a=1\), \(b\) even. If \(L=R=0\), deleting the only 1 gives the empty word, with \(h'=0\). If \(L=R=1\), delete the core's only 1; its even 0-run merges into the preceding odd 0-run. The first remaining pair stays left-eligible and the last remains right-eligible, so the two remaining pairs give \(h'=2\). This covers all cases and proves the lemma.

By induction, the outcome theorem follows. In particular every losing partition has even Dyson rank, settling Conjecture 1; and the criterion can be checked in one pass through the run-pair list.

## Application to stacking, Conjecture 8

For a nonempty partition \(\lambda=(\lambda_1,\ldots,\lambda_k)\) represented by \(w\), the specified stack with \(\Gamma_{r,c}=(c,1^{r-1})\) is
\[
(c,\lambda_1+1,\ldots,\lambda_k+1,1^{r-1-k}).
\]
Its binary word is \(W=1\,0^a\,w\,1^b\,0\), where \(a=c-\lambda_1-1\), \(b=r-k-1\) are nonnegative. The hook is losing, so \(r+c\) is even by the outcome theorem (or the paper's Proposition 7). The inner word is losing, so \(|w|\) and \(h(w)\) are even. Since \(|W|=r+c=|w|+a+b+2\), \(a\) and \(b\) have the same parity.

* If both are even, there is no even-decrement endpoint move from \(W\). At the left, either \(a>0\) is an even zero-run after the single 1, or \(a=0\) and the first one-run has size at least two because \(w\) begins with 1. The analogous argument handles the last bit. Thus \(h(W)=0\).
* If both are odd, the added first pair \((1,a)\) and last pair \((b,1)\) are left- and right-eligible respectively. Deleting both by even-decrement endpoint moves leaves \(w\). Each move lowers \(h\) by one, so \(h(W)=h(w)+2\) is even.

The theorem now makes \(W\) losing in both cases. A convention allowing an empty inner partition is immediate, since the stack is the original losing hook. This settles Conjecture 8.

## Checks and prior work

The proof does not depend on computation. A standard-library replay below independently compares the word moves with direct geometric row/column deletion and then exact normal-play recursion. It tested all 32,767 nonempty words of perimeter at most 16, recovering 13,653 losing positions and verifying all 7,547 applicable losing-hook/losing-inner stacks through that perimeter. A separate C++ bit recurrence checked 16,777,215 nonempty words of perimeter at most 25; no odd loss was found and all 1,941,731 tested stacks were losing. Root independently matched the full classification on all 262,143 words through perimeter 19.

Targeted searches for these exact statements found no prior proof. Separate public work on Conjectures 2 and 3 and on the four-row classification does not settle these statements.

## Independent finite replay

```python
from functools import cache
from itertools import product, groupby
from collections import Counter

def partition(word):
    cols=word.count('0')
    rows=[]
    for c in word:
        if c=='1':
            rows.append(cols)
        else:
            cols-=1
    return tuple(rows)

def word(lam):
    return ''.join('1'+'0'*(a-b) for a,b in zip(lam,lam[1:]+(0,)))

def direct_moves(lam):
    if not lam:
        return set()
    return ({lam[:i]+lam[i+1:] for i in range(len(lam))} |
            {tuple(n for z in lam if (n:=z-(z>=j)))
             for j in range(1,lam[0]+1)})

@cache
def losing(lam):
    return not any(losing(q) for q in direct_moves(lam))

def prediction(w):
    a=[len(list(g)) for _,g in groupby(w)]
    b=list(zip(a[::2],a[1::2]))
    L=next((i for i,(x,y) in enumerate(b) if x!=1 or y%2==0),len(b))
    R=next((i for i,(x,y) in enumerate(reversed(b)) if y!=1 or x%2==0),len(b))
    return len(w)%2==0 and min(len(b),L+R)%2==0

perimeters=16
count=0
S=[()]
for n in range(2,perimeters+1):
    for z in product('10',repeat=n-2):
        w='1'+''.join(z)+'0'
        lam=partition(w)
        assert word(lam)==w
        assert {word(q) for q in direct_moves(lam)}=={
          (w[:i]+w[i+1:]).lstrip('0').rstrip('1') for i in range(n)}
        assert prediction(w)==losing(lam),lam
        if losing(lam):
            S.append(lam)
        count+=1
nstack=0
for lam in S[1:]:
    m=len(lam)+lam[0]
    for a in range(perimeters-m-1):
        for b in range((a+m)%2,perimeters-m-a-1,2):
            r=len(lam)+b+1;c=lam[0]+a+1
            X=(c,)+tuple(x+1 for x in lam)+(1,)*b
            assert r%2==c%2 and losing((c,)+(1,)*(r-1))
            assert losing(X)
            nstack+=1
print(count,'positions; losing:',len(S)-1,';',nstack,'stacks')
```

## Bonus: Conjecture 9 also follows

For a parity self-conjugate partition, all corresponding differences \(\lambda_i-\lambda_{i+1}\) and \(\lambda'_i-\lambda'_{i+1}\) have the same parity (pad by zeros), so \(L=R\). Indeed \(L\) is precisely the length of the initial sequence of odd row differences, and conjugation interchanges \(L,R\). The perimeter is even. The characterization above says that such a word is winning exactly when \(m\) is odd and \(2L>m\). In that case, writing \(m=2k+1\), the first \(k+1\) pairs are left-eligible, and the last \(k+1\) are right-eligible. Thus all run lengths are odd and the central pair is \((1,1)\). The row-length parity sequence alternates in runs of lengths \(a_1,\ldots,a_m\), starting and ending at parity 1 because there are \(m\) odd column runs. Similarly the column-height parity sequence alternates in runs of lengths \(b_m,\ldots,b_1\), starting and ending at 1. Equality with zero padding forces the same actual lengths, and then \(a_i=b_{m+1-i}\) by unique run decomposition. Thus the word consists of paired outer blocks \((1,b_i),(b_i,1)\) with odd \(b_i\), wrapped around \((1,1)\). This is exactly an iterated stack of odd self-conjugate hooks around \([1]\): wrapping an odd square-sized partition with one such pair raises the two dimensions by the same even amount \(b_i+1\). Conversely those stacks have this run pattern, are self-conjugate, have even perimeter and \(h=m\) odd, hence are winning. This proves Conjecture 9 as well; priority check still separate.
