# A bijection at the level of two-stack machine operations

**Primary source:** [original statement](https://arxiv.org/html/2602.16355v4#S5).

**Scope:** Problem 5.7 as posed in v4: explicit invertible linear-time translation of canonical machine histories between Av(4213) generator and two increasing stacks, beyond prior permutation-level correspondence.

**Replay:** [094-verify-histories.py](../replay/094-verify-histories.py). Code blocks below are kept with their original proofs; see the proof for dependencies and arguments.

**Complete operation-level solution.** At every length n, canonical histories of the Av(213)-generator are in explicit correspondence with the canonical successful histories of two increasing stacks in series. The transform and its inverse each require linear time and only manipulate a stack of positive integers plus the operation records. No permutation enumeration, Ferrers diagram, generating function, or previous permutation-level bijection is used in the proof.

The exact target is Vincent Vatter, *An Assortment of Problems in Permutation Patterns*, arXiv:2602.16355v4 (25 November 2026), §5, Problem 5.7, https://arxiv.org/html/2602.16355v4#S5. The Av(4213) class in this latest statement is generated from increasing input by the Av(213)-container of Theorem 5.6. Do not replace it with the distinct two-pass West stack model. The 2016 Bloom–Vatter https://ajc.maths.uq.edu.au/pdf/64/ajc_v64_p077.pdf constructs a bijection via reversed permutations, Ferrers-board rook placements, and longest-increasing-subsequence labels on a Dyck path, with a last-stage four-case translation to stack words. That is credited. It does not give the direct local correspondence between legal Av(213)-container moves (including insertion positions) and two-stack moves established below; §5 in Vatter v4 expressly distinguishes the desired machine-level explanation from ordinary prior Wilf-equivalence. The translation here shares the local four-letter behavior after leaves are identified with their LIS labels, and can induce the same permutation map; no claim of a different ordinary map is made. Exact phrase/source searches including Vatter FAQ/updates, Davis, Diderot, MathDB and TruReTuring located no earlier first-part splitting/merging trace correspondence.

## 1. Canonical generator histories

A generator consumes input 1,2,…,n. A load L_d inserts the next unread value into the container after its first d entries; an output O removes the leftmost container entry. Every container must avoid 213. A bypass of the unread value can be expanded as L_0 O. This is permitted: the incoming value is the largest currently seen, and a largest element at the start cannot take part in 213. Use canonical histories in which every consecutive load–output pair L_d O is an expanded bypass L_0 O; all other outputs are ordinary pops. The empty history is allowed.

These histories are in bijection with Av(4213), independently of any stack result. Any occurrence of 4213 in an output has its three smaller entries already read and still in the container in their 213 output order when its first (largest) entry leaves. Insertion and removal cannot change the relative order of those existing entries, a contradiction. Conversely, for an avoider bypass each left-to-right maximum. Before bypassing it, load all intervening input values, inserting into eventual output order; between bypasses pop the necessary leftmost entries. Immediately before a bypass, the actual pending container is precisely the entries lower than this maximum that will be output after it. It avoids 213 or else the maximum would start 4213, and before then every intermediate loading state is a subsequence of it. The chosen insertion ranks are determined, since pending entries must remain in their eventual output order.

For uniqueness of the canonical convention, every raw load block must be followed by an output, and the last load and first output of such a block form a bypass. Each bypass outputs the new input maximum and hence a left-to-right maximum. Subsequent ordinary outputs before the next loading block use only previously read smaller entries, so every left-to-right maximum is a bypass. Consequently any legal trace with the stated peak convention follows the canonical procedure, with a unique insertion rank at each load.

## 2. Generator state as a composition

A 213-avoiding list has a unique decomposition as its ordered sequence of maximal skew-indecomposable factors: each earlier factor has all its values greater than all those in every later factor. Each factor begins at its own minimum, because if the minimum lies between a nonempty prefix A and suffix B, avoidance of 213 forces every entry of A to exceed every entry of B, making a skew cut. Conversely an initial minimum precludes a nontrivial skew cut. Regard a factor's minimum as a tree root, and recursively take its remaining skew factors as its ordered children. Thus the list is the preorder of a canonical ordered forest. The initial increasing run is exactly its first-root-to-leftmost-leaf path: labels increase down the path; a next node after the leaf is from a right sibling subtree, or a later root, with smaller labels.

Cut this preorder into portions ending at consecutive leaves; let b=(b_1,…,b_k) be their positive lengths, with k=0 for an empty forest. Thus m=Σ b_i is the active container size. A longest decreasing subsequence has length k: decreasing length adds across skew factors, and on a tree with at least one child the initial minimum cannot precede a child on a decreasing chain, so the length is the sum for the children; on a singleton it is one. This is an interpretation, not needed to compute the composition.

A new maximum can be inserted precisely after an increasing prefix: otherwise an earlier inversion and the new maximum make 213. Therefore the legal insertion ranks in a nonempty container are 0≤d≤b_1. Its forest action, and the output action, give exactly the following arithmetic:

- L_0 on empty: create (1).
- L_d with d<b_1: insert a new first leaf, either as a new first root (d=0) or as the first child of the d-th node on the first path. The first part b_1 splits into (d+1,b_1−d).
- L_d with d=b_1: attach the new maximum as the only child of the first leaf; extend b_1 to b_1+1.
- O with b_1=1: pop a singleton first root, deleting the first part.
- O with b_1>1: remove the internal first root and promote its children in place, shortening b_1 by one.

In particular the composition can be maintained without a forest or the labels of the permutation values.

## 3. Forward transform and legality

Annotate each expanded generator operation as below, then **reverse the order of the blocks but do not reverse letters within a block**.

| Chronological generator action | Stack block in reverse-time transform |
| --- | --- |
| Load creating a first leaf (split, or empty) | p |
| Load extending the first leaf (increment b_1) | pt |
| Output deleting a leaf (delete part 1) | st |
| Output removing an internal root (decrement b_1) | s |

Thus an expanded bypass L_0 O becomes st·p = stp. On the stack side s pushes the next input onto stack A, t transfers its top to stack B, and p outputs the top of B. Use the usual stack-word criteria (Atkinson–Murphy–Ruškuc, https://doi.org/10.1016/S0304-3975(01)00270-5, and Bloom–Vatter §3): a *valid* word has equal counts and prefix counts #s≥#t≥#p. An increasing-stack word additionally has no factor t u t with u a possibly empty valid word; it is greedy when in addition it has no factor sp and no factor u t with u a nonempty valid word. There is precisely one greedy word per sortable permutation, with output 1,…,n. §6 below proves these familiar criteria again for completeness.

At each stack-block boundary the stack heights are (m−k,k), read from the corresponding reverse generator state. The table changes those heights by the amounts of the indicated macros. A single p has a nonempty second stack because it removes a leaf. Within pt, p has a leaf and the t has a first-stack item, because the forward load had converted a leaf into an internal node, so before undoing it b_1≥2. Within st, s supplies a first-stack item for the t. Hence both heights are nonnegative at every prefix (W2). The stack heights return to zero, and each of the n loads and n outputs contributes exactly one p or s, respectively, so there are exactly n transfers too (W1).

No block begins t, so there is no tt. An sp could only cross an s-block followed by a p-starting block. In chronology these correspond to a load immediately followed by an output, which is necessarily an expanded bypass; the emitted blocks would be st then p rather than bare s then p. This proves W4.

For any chronological segment of the generator trace starting and ending with the same size m and never having size below m, the number k of parts cannot decrease. For m=0 both endpoints are empty. For m>0, write its starting composition (b_1,…,b_k). No operation can touch the trailing parts b_2,…,b_k until the whole evolving first-part prefix has disappeared, which would leave size m−b_1<m. Thus these k−1 trailing parts remain unchanged and some prefix part remains as well. Reversing time, the number of parts cannot increase across such a segment. Were u t a factor of the stack word for a nonempty valid u, u would start s and end p, so this factor begins at a block boundary and its trailing t is the second character of its final pt block. Thus it is an entire reverse segment. The stack sum m=#s−#p starts and ends equal and never falls below the initial value, by valid-prefix counts. Yet k=#t−#p increases by one because of the final t. This is a contradiction, proving W5. Any t u t with nonempty u contains a forbidden u t, and with empty u it is tt. This also proves W3.

## 4. Inverse from bare s/t/p words, with domains proved

Every greedy word has a **unique tokenization** into s,st,p,pt: read each s or p together with the following t if present. A t can never be initial (W2) or follow another t (W3); the four alternatives are therefore exhaustive and unique. Do **not** parse stp as a fifth token at this stage; it is uniquely st followed by p.

Read these blocks left to right (reverse chronology of the generator), starting with empty composition, and record generator moves as follows.

| Stack block | Reverse composition update | Generator move to record |
| --- | --- | --- |
| st | Prepend a new part 1 | O |
| s | Increase first part by one | O |
| pt | Decrease first part by one | L_d, with d the *new* first part |
| p | Merge first two parts (r,s) into r+s−1, or erase a sole part 1 | L_{r−1}, with r the old first part |

Then read the records in reverse order and compress every consecutive load–output peak into one bypass. Here is why every inverse update is defined for every greedy word, without using equal cardinalities or a prior ordinary bijection.

First observe that at any **block boundary** in an actual greedy stack word, if B is empty then A is empty. Otherwise its top z waits for its own later transfer. The next operation cannot be t, since at a boundary any t would belong to the previous block, nor can it be p from empty B. All later-pushed items until z transfers are smaller than z (A is increasing top to bottom) and must already have been output when z transfers (if any remained in B its top would be smaller than z, blocking the transfer). None of the original A items below z can move. Since B began empty, the nonempty factor before z transfers thus operates on new items only and finishes them, so it is a valid word immediately followed by t, violating W5.

By induction the block simulation agrees with actual heights A=m−k,B=k after each block. A bare s from empty composition would give a boundary with B=0<A, so it is impossible. A bare p with only one part leaves B empty; hence A is also empty and that part must have length one. With two or more parts the merge is always legal. For pt, suppose the first part has length one. Trace this part back to its birth in some st. Under merges retain the identity of the *second* part and discard the first; under changes of a part's size retain its identity. All parts below this tracked part have stayed unchanged since its birth. The factor from its birth st through the p half of this pt acts above that fixed lower suffix, with nonnegative relative stack heights. This follows from the already verified updates on the prefix above the suffix: prepending 1, increment, merge that does not erase the tracked part, and pt on a part of length at least two preserve nonnegative relative heights at each elementary letter. At the end of this factor the sole remaining part above the suffix had length one and has just been removed, so both relative heights return to zero. This is a nonempty valid factor immediately followed by t, again violating W5. Thus pt always starts with first part at least two. This proves all domains by induction. The composition ends empty.

Reversing the produced records gives legal generator moves: the updates are exact inverses of §2, with the written insertion ranks. It remains to enforce the peak/bypass convention. Any chronological load immediately followed by output is a p-starting block immediately after an s-starting block in the stack word. A bare s before either p-block gives forbidden sp. An st followed by pt gives stpt, forbidden because stp is a nonempty valid word followed by t. Thus the blocks must be st then bare p. The st prepends a part 1 and the p records L_0, so in chronological time that fresh input is immediately the leftmost output: a genuine bypass. This proves the canonical criterion, and all moves are reversible. Conversely every bypass in the forward translation produces st·p, so compression loses no information. The two procedures are mutual inverses on the entire languages.

## 5. Result, example, and prior distinction

An operation word uniquely determines its sortable input: push chronological identifiers 1,…,n, follow transfers/pops, and assign each input identifier its emitted rank. The raw canonical generator trace uniquely determines its generated Av(4213) permutation by simple replay. Thus this operation-level bijection induces the requested permutation bijection, and its code touches only the compositions, not the output until replay. For example, canonical output 31524 yields expanded trace
```
L0 L1 L0 O O L1 L0 O O O
```
(with the third and seventh loads expanded bypasses), and stack blocks
```
st | s | st | p | pt | s | st | p | pt | p
```
which sort input 24153. The ordinary permutation map may agree with Bloom–Vatter's 2016 bijection: reverse the Av(4213) plot to Av(3124), and the active container reversed is the rectangle below/left of the current minimal-board boundary vertex; its longest increasing rook label equals the original container's number of forest leaves. This explains the shared four-case stack blocks and explicitly credits the prior map. The new correspondence lives entirely at operation level in both directions, recovers every insertion rank, and proves legality without leaving the machine languages; the previous paper never treats the Av(213) generator or its insertion positions.

## 6. Independent proof of the classical stack-word criteria

Balanced prefix counts let us run the word on input identifiers and assign their values by pop order. The second stack is automatically increasing top to bottom: entries higher in it pop earlier. For the first stack, any pair Y above X while both are present transfers in order Y then X. The pair is incorrectly ordered in the first stack exactly when Y is still in the second stack at the transfer of X (then X is emitted first). If t u t occurs for a valid u, the intervening u processes only new items relative to the two current heights, so the first transferred Y remains in B, the second X was directly below Y before the first t, and the order is wrong.

Conversely, take the earliest transfer of an X having any such surviving Y. Make each input token's parent the token immediately below it at its first-stack push, if any. A surviving Y is a descendant of X. It must be a *direct* child: its own parent, if different from X, would have transferred earlier with descendant Y still in B, contradicting the first choice of X. Choose the latest-transferred surviving child Y. At its transfer A again has X on top. Between this transfer and X's, the lower stack-A baseline is unchanged, B never drops below Y, and no later transferred item remains above Y by the choice and the first-failure argument. Thus the intervening operations form a valid u with both endpoints at the same heights relative to these baselines. This proves W3 is equivalent to increasing first-stack legality.

Starting from any successful sort, swap adjacent sp to ps (independent moves) or move any t preceding which is a nonempty valid factor u to the beginning of that factor (replace u t by t u). For the latter rewrite, the transferred x was on top of A before u and persists during it. All newly pushed items in u are smaller than x and are fully processed within u; moving x to B earlier leaves the order of the remaining A intact, and the new smaller items can pass above x on B. The moved transfer itself is legal because u restores both baseline stacks. Both rewrites decrease lexicographic order with p<t<s, so eventually W4 and W5 hold. Each retains the same input and sorted output.

Finally the normalized word is unique because it always prefers a legal p, then a legal t, then s. If p is currently possible, its next output value x is on top of B. No item can transfer onto x before x pops in any successful sorting (it would be smaller but x is the next required value); any delayed pushes would therefore put an s directly before the p, contrary to W4. If p is not currently possible but x at top of A can transfer legally, all existing B entries are larger than x and cannot pop before it. Every later-pushed item before x transfers is smaller than x and must have fully exited by that transfer. Thus a delay would be a nonempty valid factor immediately preceding its t, forbidden by W5. If neither p nor t is legal, s is forced. This proves the canonical greedy assertion independently.

## 7. Exact finite audit

The proof above is unbounded. The following independent checks agree through n=8 (1,1,2,6,23,103,512,2740,15485 for n=0,…,8): enumerate all permutations, check literal 4213 avoidance by 4-index scans, generate their canonical traces, and separately run the physical greedy stacks on all permutations. Also enumerate all greedy words solely from W1–W5 and verify both round trips and the exact reconstructed sortable inputs. From this batch directory, run `python replay/094-verify-histories.py 8`.

```python
from itertools import permutations,combinations
from collections import deque
import sys

def avoid(seq,indices):
 return not any(seq[i]>seq[l]>seq[j]>seq[k] for i,j,k,l in indices)

def canonical(pi):
 pos={v:i for i,v in enumerate(pi)}
 c=[]; records=[]; last=0
 for x in pi:
  if x>last:
   for z in range(last+1,x):
    d=sum(pos[y]<pos[z] for y in c)
    c.insert(d,z); records.append(('L',d))
   records.extend((('L',0),('O',None))) # expanded bypass
   last=x
  else:
   assert c.pop(0)==x
   records.append(('O',None))
 assert not c
 return records

def forward(trace):
 b=deque(); rev=[]
 for op,d in trace:
  if op=='O':
   assert b
   if b[0]==1:
    b.popleft();rev.append('st')
   else:
    b[0]-=1;rev.append('s')
  elif not b:
   assert d==0
   b.appendleft(1);rev.append('p')
  else:
   r=b.popleft()
   assert 0<=d<=r
   if d==r:
    b.appendleft(r+1);rev.append('pt')
   else:
    b.appendleft(r-d);b.appendleft(d+1);rev.append('p')
 assert not b
 return ''.join(reversed(rev))

def tokenize(w):
 i=0
 while i<len(w):
  assert w[i] in 'sp'
  j=i+1+(i+1<len(w) and w[i+1]=='t')
  yield w[i:j];i=j

def inverse(w):
 b=deque(); rev=[]
 for g in tokenize(w):
  if g=='st':
   b.appendleft(1); rev.append(('O',None))
  elif g=='s':
   assert b
   b[0]+=1;rev.append(('O',None))
  elif g=='pt':
   assert b and b[0]>=2
   b[0]-=1;rev.append(('L',b[0]))
  else:
   assert g=='p' and b
   r=b.popleft()
   if b:
    b[0]+=r-1
   else:assert r==1
   rev.append(('L',r-1))
 assert not b
 return list(reversed(rev))

def run(trace):
 c=[]; out=[]; j=0
 for op,d in trace:
  if op=='L':
   assert 0<=d<=len(c)
   assert all(c[i]<c[i+1] for i in range(d-1))
   j+=1;c.insert(d,j)
  else:out.append(c.pop(0))
 assert not c
 return tuple(out)

def input_of(w):
 A=[]; B=[]; out=[]; k=0
 for x in w:
  if x=='s':k+=1;A.append(k)
  elif x=='t':B.append(A.pop())
  else:out.append(B.pop())
 assert not A and not B
 code={a:j for j,a in enumerate(out,1)}
 return tuple(code[i] for i in range(1,k+1))

def greed(p):
 A=[]; B=[]; w=[]; i=0; j=1
 while j<=len(p):
  if B and B[-1]==j:
   B.pop();j+=1;w.append('p')
  elif A and (not B or A[-1]<B[-1]):
   B.append(A.pop());w.append('t')
  elif i<len(p) and (not A or p[i]<A[-1]):
   A.append(p[i]);i+=1;w.append('s')
  else:return None
 assert not A and not B and i==len(p)
 return ''.join(w)

def greedy_words(n):
 pref=['']; path=[(0,0)]
 def dfs(s,t,p):
  a,b=path[-1]; last=pref[-1]
  if p==n:
   yield ''.join(pref);return
  if s<n:
   pref.append('s');path.append((a+1,b))
   yield from dfs(s+1,t,p)
   path.pop();pref.pop()
  if p<t and last!='s':
   pref.append('p');path.append((a,b-1))
   yield from dfs(s,t,p+1)
   path.pop();pref.pop()
  if t<s and last!='t':
   for a0,b0 in reversed(path[:-1]):
    if a0<a or b0<b:break
    if a0==a and b0==b:return
   pref.append('t');path.append((a-1,b+1))
   yield from dfs(s,t+1,p)
   path.pop();pref.pop()
 yield from dfs(0,0,0)

if __name__=='__main__':
 for n in range(int(sys.argv[1])+1):
  idx=list(combinations(range(n),4))
  mp={}
  stk={}
  for p in permutations(range(1,n+1)):
   if avoid(p,idx):
    trace=canonical(p);w=forward(trace)
    assert inverse(w)==trace and w not in mp
    mp[w]=p
   g=greed(p)
   if g is not None:
    assert g not in stk;stk[g]=p
  seen=set(greedy_words(n))
  assert seen==set(mp)==set(stk)
  assert all(input_of(w)==stk[w] and run(inverse(w))==mp[w] for w in seen)
  print(n,len(seen),flush=True)
 p=(3,1,5,2,4)
 a=canonical(p);w=forward(a)
 print('example',p,a,w,list(tokenize(w)),input_of(w))
```
