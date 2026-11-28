# A non-real-rooted non-nesting rook polynomial on a skew Ferrers board

**Primary source:** [original statement](https://kth.diva-portal.org/smash/get/diva2%3A1958137/FULLTEXT01.pdf).

**Scope:** Thesis Question 3.1.2: exact 10×10 skew Ferrers counterexample avoiding (3,3,2)/(1), with an exact negative Laguerre certificate at −2.

**Replay:** [061-verify-rook-polynomial.py](../replay/061-verify-rook-polynomial.py). Code blocks below are kept with their original proofs; see the proof for dependencies and arguments.

Status: exact refutation of Aryaman Jal, *Topics in matroid and positroid theory: Enumeration, polytopes and excitations* (KTH, 2025), printed p. 52, Question 3.1.2, [thesis PDF](https://kth.diva-portal.org/smash/get/diva2%3A1958137/FULLTEXT01.pdf). The question asks whether the non-nesting rook polynomial is real-rooted for every skew Ferrers board avoiding (3,3,2)/(1) as a subshape. "Subshape" means deleting arbitrary rows and columns, not merely contiguous cropping, as defined in [Alexandersson–Jal, arXiv:2410.00127v2, §2.1](https://arxiv.org/html/2410.00127v2#S2.SS1).

## Exact counterexample

Take λ = (10,9,7,7,7,7,7,2,1,1) and μ = (3,3,2), padding μ by zeros. In English order, with rows numbered down and columns right, the row intervals are [4,10], [4,9], [3,7], [1,7] four times, [1,2], [1,1] twice. Equivalently:

    0001111111
    0001111110
    0011111000
    1111111000
    1111111000
    1111111000
    1111111000
    1100000000
    1000000000
    1000000000

Write L_i = μ_i+1 and R_i = λ_i. Both sequences are weakly decreasing. To occur on rows i<j<k and columns a<b<c, the required pattern is 011 / 111 / 110. Since a is occupied in row j but not in row i while b is occupied in row i, L_i>L_j, and hence j≥3 and L_i≥3 in this board. Since c is occupied in row j but not in row k while b is occupied in row k, R_j>R_k; from j≥3 this forces k≥8 and R_k≤2. But b being occupied in both i and k requires L_i≤b≤R_k, a contradiction. This covers arbitrary deletions.

The polynomial, ascending by degree, is

    1 + 50 t + 722 t^2 + 4237 t^3 + 11395 t^4
      + 14566 t^5 + 8793 t^6 + 2428 t^7 + 256 t^8 + 6 t^9.

Coefficient verification: nonattacking and non-nesting means that selected columns are strictly decreasing when selected rows are strictly increasing. Hence each size-k row set/column set contributes one exactly when its order-reversed pairing lies in the board. The direct verifier below enumerates these pairs. An independent recurrence used for discovery: take F(i,j) to enumerate placements restricted to top i rows and rightmost j columns, with F(i,0)=F(0,j)=1. Then F(i,j)=F(i-1,j)+F(i,j-1)-F(i-1,j-1)+t b F(i-1,j-1), where b is the indicator of cell (i,11-j). Indeed when both newly included coordinates occur, they must occur together at that cell (both are last in the order of rows downward and columns leftward). The two counts agree exactly.

The nonreal-root certificate uses only integer arithmetic. For a real-rooted f, at any real x not a root,
`f'(x)^2-f(x)f''(x)=f(x)^2 sum_r 1/(x-r)^2 ≥ 0`, with multiplicities, by differentiating f'/f. Here f(-2)=-467, f'(-2)=-186, and f''(-2)=-13384, giving f'(-2)^2-f(-2)f''(-2)=-6,215,732<0. Thus f has nonreal roots. No numerical or Sturm test is needed for the conclusion.

## Standalone checker

```python
from itertools import combinations

lam = (10,9,7,7,7,7,7,2,1,1)
mu  = (3,3,2,0,0,0,0,0,0,0)
B = [[mu[i] < j <= lam[i] for j in range(1,11)] for i in range(10)]
target = ((False,True,True),(True,True,True),(True,True,False))
triples = list(combinations(range(10),3))
assert all(tuple(tuple(B[i][j] for j in J) for i in I) != target
           for I in triples for J in triples)

# Direct subset-pair enumeration, independent of the recurrence.
a = []
for k in range(11):
    S = list(combinations(range(10),k))
    a.append(sum(all(B[i][j] for i,j in zip(I, reversed(J)))
                 for I in S for J in S))
assert a == [1,50,722,4237,11395,14566,8793,2428,256,6,0]

def at_minus_two(d):
    coeff = a[:]
    for _ in range(d):
        coeff = [i*coeff[i] for i in range(1,len(coeff))]
    return sum(c*(-2)**i for i,c in enumerate(coeff))
f,d,dd = (at_minus_two(k) for k in range(3))
assert (f,d,dd) == (-467,-186,-13384)
assert d*d-f*dd == -6215732
print(a,(f,d,dd),d*d-f*dd)
```

## Scope and precedence

This does not disprove real-rootedness of ordinary straight Ferrers boards, nor the separate real-rootedness theorem for generalized snake posets ([Braun–Jal, arXiv:2607.00922](https://arxiv.org/html/2607.00922)). The older known Stembridge counterexample has the forbidden subshape and was the motivation for the thesis question; it does not answer it. The multivariate half-plane counterexample in Alexandersson–Jal §4.2 is for a different specialization (some row variables and some column variables are t); it is not a non-nesting rook polynomial counterexample on its given shape. The separate 2502.05939 rook-Eulerian questions count ascents of complete ordinary rook placements, not the rook statistic here. Search by exact thesis question, avoidance, title/keywords and witness coefficients did not find an exact earlier answer; this is not an exhaustive priority guarantee. The witness is deletion-minimal along its greedy reduction; no global minimality claim.
