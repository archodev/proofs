# Counting Stirling permutations with a prescribed lucky index set

**Primary source:** [original statement](https://arxiv.org/html/2410.08057).

**Scope:** Introduction's exact enumeration question: counts for every n and prescribed lucky set by O(n3^n) arithmetic recurrence, not claimed to be a product formula.

**Replay:** [054-verify-recurrence.py](../replay/054-verify-recurrence.py). Code blocks below are kept with their original proofs; see the proof for dependencies and arguments.

**Full exact enumeration by a compressed-state recurrence for every n and every prescribed set I**, with an O(n·3ⁿ) arithmetic algorithm and compact multivariate generating circuit. This is not a product formula or a closed-form characterization of the support. The question is [Harris–Martinez, Parking functions with a fixed set of lucky cars, arXiv:2410.08057, introduction](https://arxiv.org/html/2410.08057), which points to the remaining Stirling enumeration question. The underlying model and special cases are in [Colmenarejo et al., arXiv:2403.03280](https://arxiv.org/html/2403.03280), particularly §§2–4. The requested count is the number of **words** with a given **set of car indices**, not the number of sets, the number of occupied positions with a property, or ordinary parking outcomes.

## 1. Parking of a prefix is abelian

For a finite occupied set A on the infinite positive street and a preference x, define T_x(A) by adjoining its least currently empty spot ≥x. The maps T_x and T_y commute for their effect on occupied sets (not on individual drivers). Assume x≤y, and let p,q be their respective first empty spots in A, so p≤q. If p<q, then necessarily p<y, and filling either of the two distinct spots leaves the other car's first empty spot unchanged. If p=q, the first arrival in either order takes p and the second takes the same next empty spot strictly above p. This proves commutation in either case, and adjacent swaps show that any prefix's occupied set depends only on its preference multiplicities.

To recover occupancy from those multiplicities, sweep spot indices in increasing order. Let m_j be the number of prior cars of preference j and let R₀=0. At spot j, R_(j−1)+m_j cars need to park at j or later and prefer a spot at most j. If this is positive, one takes j, and the others carry past j. No later preference can take j. Thus
```
R_j = max(0, R_(j−1)+m_j−1),
spot j is occupied iff R_(j−1)+m_j > 0.
```
One can derive the same recurrence by running the sorted order: the cars eligible for each spot fill that spot whenever possible. Commutation just proved makes this apply regardless of arrival order. There is no conflict between the infinite and original 2n-spot versions: for the full sorted multiset (1,1,2,2,…,n,n), the r-th preference ⌈r/2⌉≤r, so the full occupied set is [2n] in every order. Each prefix's occupied set is contained in its full occupied set. In the recurrence, we only need to sweep j≤n, where all preferences occur.

## 2. Stirling-prefix legal moves also depend only on multiplicities

Let m=(m₁,…,m_n)∈{0,1,2}ⁿ be the state of a prefix, of length |m|=Σm_j. A label never seen has m_j=0, an **open** pair has m_j=1, and a closed pair m_j=2. In a valid Stirling word pair intervals cannot cross: i…j…i…j would require j>i from the first interval and i>j from the second. They are therefore disjoint or nested. Open pair labels, in stack order, are strictly increasing, since a new pair started inside an old pair has a larger label. The stack is consequently determined by the multiplicity vector, not by extra prefix information. Let h(m)=max{j:m_j=1}, or 0 if empty. The legal next labels are
```
A(m) = {j:m_j=0 and j>h(m)} ∪ {h(m) if h(m)>0}.
```
The first class opens a new pair; the second closes the top of the stack. Conversely, a path obeying these rules from all zeroes to all twos is a Stirling word: while j is open, any opening interior to its pair is of a larger label, and any closing interior is of a larger label because j cannot close until inner pairs close. Each path recovers a unique word from its changed coordinate, so there is no overcounting factor. Combine this with §1: the next car is lucky exactly when
```
ell_j(m) = 1_{R_(j−1)+m_j=0}
```
for its chosen j. A closing move is never lucky, as expected.

## 3. The exact recurrence and generating function

Fix n and I⊆{1,…,2n}. Define F_I(m) in reverse order of |m|:
```
F_I((2,…,2))=1,
F_I(m)=Σ_{j∈A(m): ell_j(m)=1_{|m|+1∈I}} F_I(m+e_j)   otherwise.
```
The exact answer is F_I((0,…,0)). This holds for every prescribed set, including inadmissible ones (answer zero) and empty n=0 (answer one iff I is empty). It follows by conditioning on the next legal label. Alternatively store the entire refined generating polynomial as the following arithmetic recurrence:
```
P_{(2,…,2)}=1,
P_m(x₁,…,x_{2n}) = Σ_{j∈A(m)} x_{|m|+1}^{ell_j(m)} P_{m+e_j}(x₁,…,x_{2n}).
```
Then P_{(0,…,0)}=Σ_w∏_{i∈Lucky(w)}x_i, and the coefficient of ∏_{i∈I} x_i is the answer. Substituting all x_i=q specializes to the total-lucky-number polynomial; no assertion about unimodality, real-rootedness, or a closed form is made.

The ternary state code T(m)=Σ m_j3^(j−1) permits constant-arithmetic-operation movement T(m+e_j)=T(m)+3^(j−1). Decode and sweep one state in O(n) arithmetic operations including its outgoing transitions, with at most 3ⁿ states. The fixed set computation is therefore O(n·3ⁿ) arithmetic additions/digit operations and O(3ⁿ) stored counts; all result integers have O(n log n) bits by the classical total (2n−1)!!. Retaining two layers at a time can further restrict stored states to the two consecutive coefficients of (1+q+q²)ⁿ. The multivariate recurrence also has an O(n·3ⁿ)-size arithmetic circuit before expanding the polynomial, whose coefficient count may itself be large. This improves asymptotically over simulating all (2n−1)!! words. It merges many prefixes with the same m even if they had different internal orders, and does not retain their occupied sets as extra states.

## 4. Independent maximum-insertion recurrence and structural explanation

For a Stirling word of order n, record the symbol L at each lucky car, O at each car parking strictly beyond n, and U at every other car. Thus L/O never overlap. A word of order n+1 is uniquely obtained by inserting two adjacent (n+1)'s into one of the 2n+1 gaps of a smaller word (they must be adjacent, since nothing is larger).

The two new cars cannot change the parking of old cars in spots ≤n: they cannot enter those spots, and inductively the old cars see the same occupied subset of these spots. Therefore every old lucky status remains unchanged, aside from shifted indices. The old O cars and the two new cars are exactly the ones reaching spots n+1 and higher, and these spots are filled consecutively in arrival order. The earliest such event takes n+1, becoming L if it is the first of the newly inserted pair (the preference is n+1) and U otherwise. The others remain O relative to the new cutoff. Thus the **exact profile update** is: insert OO at the chosen gap, find the earliest O in the resulting string, change it to L if it was inserted at the gap, else change it to U. From the empty word give each gap contribution one and add counts of identical profiles. The output L-position set is exactly Lucky. This is independently exact for all n, though keeping all full L/U/O profiles is not the faster bound of §3. It can be used for checking, or for simple statistics such as the fact that inserting the new maximum pair never destroys an old lucky bit.

## 5. Replay and exhaustive independent checks

The Python 3 script below compares every coefficient of the full multivariate profile for n≤7: (1) generate the actual Stirling words by maximum-pair insertion and run the original sequential first-free parking algorithm, (2) use the ternary prefix multiplicity recurrence, (3) use the independent L/U/O profile insertion recurrence. Every nonzero count is also checked via the fast encoded fixed-set routine. Equality of the full maps also verifies that unlisted masks have zero coefficient. The totals and the known one-lucky / maximally-lucky special cases are independently checked. The prefix DP reports, for n=0,…,7, the number of distinct admissible I as 1,1,3,9,31,111,409,1529. For n=7 this crosschecks all 135,135 Stirling words.

```python
from collections import Counter
from functools import lru_cache
from itertools import product
from math import comb, factorial,prod

def choices(m):
    # Each entry gives how many copies have appeared (0, 1, or 2).
    top = max((j for j,t in enumerate(m) if t == 1), default=-1)
    carry=0
    for j,t in enumerate(m):
        if (t==0 and j>top) or j==top:
            nxt=list(m)
            nxt[j]+=1
            yield tuple(nxt), carry+t==0
        carry=max(0,carry+t-1)

def exact(n,lucky):
    # Lucky indices are 1-based. Reject any out-of-range index.
    lucky=frozenset(lucky)
    if not lucky <= set(range(1,2*n+1)):return 0
    @lru_cache(None)
    def step(m):
        j=sum(m)+1
        if j==2*n+1:return 1
        return sum(step(w) for w,flag in choices(m) if flag == (j in lucky))
    return step((0,)*n)

def all_by_dp(n):
    # The unexpanded recurrence is compact; this routine expands it
    # for small n to compare every coefficient with direct generation.
    prev={(0,)*n:Counter({0:1})}
    for j in range(2*n):
        nxt={}
        for m,counts in prev.items():
            for w,flag in choices(m):
                out=nxt.setdefault(w,Counter())
                bit=(1<<j) if flag else 0
                for mask,count in counts.items():
                    out[mask|bit]+=count
        prev=nxt
    return prev[(2,)*n]

def direct(n):
    def words(n):
        if n==0:
            yield (); return
        for w in words(n-1):
            for g in range(len(w)+1):
                yield w[:g]+(n,n)+w[g:]
    out=Counter()
    for w in words(n):
        occupied=set(); mask=0
        for i,x in enumerate(w):
            y=x
            while y in occupied:y+=1
            assert y<=2*n
            occupied.add(y)
            if x==y: mask|=1<<i
        out[mask]+=1
    return out


def fast(n,I):
  I=frozenset(I)
  if any(i<1 or i>2*n for i in I):return 0
  p=[3**i for i in range(n)]
  layer={0:1}
  for car in range(1,2*n+1):
    new={}
    expected=(car in I)
    for code,number in layer.items():
      st=code
      digits=[]
      top=-1
      for j in range(n):
        st,d=divmod(st,3)
        digits.append(d)
        if d==1:top=j
      carry=0
      for j,d in enumerate(digits):
        if (j==top or (d==0 and j>top)) and (carry+d==0)==expected:
          nxt=code+p[j]
          new[nxt]=new.get(nxt,0)+number
        carry=max(0,carry+d-1)
    layer=new
    if not layer:return 0
  return layer.get(3**n-1,0)

def profile_by_insertion(n):
  current=Counter({"":1})
  for k in range(n):
    new=Counter()
    for code,number in current.items():
      for p in range(len(code)+1):
        z=code[:p]+"OO"+code[p:]
        first=z.index("O")
        z=z[:first]+("L" if first==p else "U")+z[first+1:]
        new[z]+=number
    current=new
  by_lucky=Counter()
  for z,c in current.items():
    m=sum(1<<i for i,v in enumerate(z) if v=="L")
    by_lucky[m]+=c
  return by_lucky

if __name__=="__main__":
    for n in range(8):
        d=direct(n)
        c=all_by_dp(n)
        assert d==c==profile_by_insertion(n),(n,d,c)
        assert sum(d.values())==prod(range(1,2*n,2))
        if n:
            assert d[1]==factorial(n-1)
            assert sum(z for m,z in d.items() if m.bit_count()==n)==comb(2*n,n)//(n+1)
            assert all(fast(n,[i+1 for i in range(2*n) if m>>i&1])==z for m,z in d.items())
        print(n,len(d),sum(d.values()),flush=True)
    assert fast(4,{1,4,8})==0
    print("Examples:",fast(4,{1,3,6}),fast(4,{1,4,8}),fast(7,{1,2,5,8}),flush=True)
```

## Prior scope and attribution

[Hexagon: Three-Element Lucky Sets of Stirling Permutations](https://hexagonmath.org/pdf/2610.00324v1), pp. 1–2, explicitly counts the **number of distinct 3-element sets**, not the number of words realizing each set, and asserts no characterization for higher cardinalities. [TruReTuring P48](https://the-omega-institute.github.io/trureturing-mdbook/Blueprint/D5/S3/Combinatorics/StirlingLuckyDisplacementSpectrum.html) proves that every permitted **number** of unlucky cars occurs; it gives no fiber enumeration by index set. [arXiv:2508.13917](https://arxiv.org/abs/2508.13917) treats ordinary parking outcomes, which are not Stirling preference words. No exact earlier general recurrence was found in this bounded search, not a guarantee of worldwide priority.
