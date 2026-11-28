# An efficient universal-prefix binary sequence not decomposable into de Bruijn words (MO455218)

**Exact result:** All three conditions hold. A single infinite binary word contains every n-bit word linearly by bit 2^(n+1), is generated in O(m) word-RAM time for an output prefix of length m, and has **no** de Bruijn prefix of any positive order, cyclic or linear. It therefore cannot be a concatenation of de Bruijn words in any order.

## Source and construction

Lyrically wicked, [MO455218](https://mathoverflow.net/questions/455218/a-non-trivial-not-a-concatenation-of-de-bruijn-sequences-infinite-binary-seque), requests the stated prefix bound and efficient generation by a construction not based on concatenation of de Bruijn sequences. We refer to the binary de Bruijn graph only as a convenient shift graph to append bits; we never append an ordinary de Bruijn block.

Start with W₁=0010. At each stage n≥2, use the directed graph with vertices the binary words of length n−1 and with edge labeled b∈{0,1} from each vertex u to the last n−1 bits of ub. An edge traversed literally appends its label to the current prefix, whose current suffix is its starting vertex. Its newly completed n-bit word is ub. In particular the edge labeled 0 from 0^(n−1) to itself is the loop corresponding to 0^n.

* **Even n:** Delete the 0^n loop and traverse an Euler circuit of the remaining graph from the current suffix, appending its edge labels. This appends 2^n−1 bits. The omitted n-bit word 0^n already appears in the prefix (00 appears in W₁ for n=2; every subsequent even stage is seeded by the preceding odd stage).
* **Odd n≥3:** Use an extra copy of the 0^n loop. Require that the Euler circuit start with the outgoing edge labeled 0 from the current suffix, and use the two copies of the loop consecutively. This is always feasible directly in the doubled-loop graph: take any Euler circuit in its circular edge order, move one loop copy next to the other (both begin and end at the same vertex), and rotate to the designated first edge. When the designated edge itself is at the all-zero vertex, use the first of the adjacent loop copies to keep them adjacent in the linear order. Alternatively, an implementation can emit two zeros whenever the ordinary loop is traversed. This appends 2^n+1 bits. The consecutive zero loops yield a substring 0^(n+1), reserved for the next even stage.

The graph before loop changes is strongly connected, since from any vertex appending the target's n−1 bits reaches that target, and has equal indegree and outdegree at every vertex. Removing or duplicating a loop affects neither property. Thus all required Euler circuits exist. Fix deterministic tie-breaking to make a definite word. The construction uses only the modified circuits as extensions, and the already written suffix ties each traversal to the previous prefix.

## Exact prefix bounds and non-decomposability

Every n-bit word has appeared by the end of stage n: when n is odd every ordinary edge is traversed; when it is even the single missing edge's word is already present. The stage endpoints have exact lengths
```
|W_n| = 2^(n+1) − 1    for even n,
|W_n| = 2^(n+1)        for odd n.
```
Indeed W₁ has length 4, and each stage adds the stated 2^n∓1 bits. In particular the coverage is always by the requested bound. The appended windows are ordinary linear windows of the growing output, with no cyclic wrap assumed.

Define signed balance to be the number of zeros minus the number of ones. An unmodified stage would append equally many zeros and ones, since each outgoing label is used once from every vertex. An even stage changes the balance by −1 and an odd stage by +1. At odd stage endpoints the balance is therefore 2, the starting value in 0010. At an even stage endpoint it is 1, and one more bit reaches the next power of two; that bit is 0 by the next odd stage's specified start. The length-two prefix is 00. Hence **every prefix of length 2^k, k≥1, has signed balance 2**.

Any cyclic binary de Bruijn word of order k has length 2^k and has equal numbers of zeros and ones, since its 2^k cyclic windows use each k-bit word once, so exactly half of their first bits are 0. No such word is therefore a prefix. A linear binary de Bruijn word of order k, of length 2^k+k−1 with all windows distinct, describes an Euler trail using each edge of the unmodified shift graph exactly once. Its initial and final k−1 bits coincide by equal indegree/outdegree, so its first 2^k bits would already be a cyclic de Bruijn word. Thus no linear de Bruijn word is a prefix either. This obstruction applies to concatenations of arbitrary orders under either definition, not just to the source's order-by-order example.

## Running time

A binary vertex fits in one O(log m)-bit machine word at any stage processed to output m bits. Adjacency needs only a shift, a bit and a mask. Hierholzer's algorithm, rotating the edge list if required and marking the added copy, takes O(2^n) time and memory at stage n. If stage n is needed for output length m, then 2^n−1≤|W_{n−1}|<m (base stage separate), so its time is O(m). Summing the geometrically increasing costs gives O(m) time and O(m) words of working memory, and the result can be cut at exactly m bits. No claim of polylogarithmic random access is needed since the source expressly permits outputting the entire prefix.

## Priority and exact replay

The canonical thread has no written answers or comments. All-project Becher and Heiber, [On extending de Bruijn sequences](https://staff.dc.uba.ar/becher/papers/edb.pdf), Information Processing Letters 111 (2011), DOI 10.1016/j.ipl.2011.06.013, prove exact binary de Bruijn words can be nested in steps of two orders but not steps of one. Their infinite construction is a distinct idea, and its every-second-order guarantee does not supply the intervening 2^(n+1) bound. Flaxman–Harrow–Sorkin, [Strings with maximally many distinct subsequences and substrings](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v11i1r8), analyze words with optimal numbers of substrings and longer-order extensions, not this all-orders universal prefix bound with an obstruction to concatenation. Classical Euler/de Bruijn machinery is credited; there is no claim of unconditional originality.

The following self-contained JavaScript audit verified every coverage level and all power-of-two signed balances through n=15 (65,536 bits). The direct proof is independent of the audit; JavaScript's bitwise operators restrict this particular small replay to safe orders.
```javascript
function extend(W,n) {
  const V=2**(n-1), mod=V-1;
  let root=0;
  for(let i=W.length-n+1;i<W.length;i++)root=2*root+W[i];
  const used=new Uint8Array(V), path=[root], trail=[], backwards=[];
  if(n%2===0)used[0]=1; // omit 0^n loop
  while(path.length) {
    const v=path[path.length-1];
    if(used[v]<2) {
      const e=2*v+used[v]++;
      path.push(e&mod); trail.push(e);
    } else {
      path.pop(); if(trail.length) backwards.push(trail.pop());
    }
  }
  const edges=backwards.reverse();
  if(edges.length!==2**n-+(n%2===0))throw Error('tour size');
  const start=n%2===1?edges.indexOf(2*root):0;
  if(start<0)throw Error('desired first edge absent');
  for(let i=0;i<edges.length;i++){
    const e=edges[(start+i)%edges.length];W.push(e&1);
    if(n%2===1&&e===0)W.push(0);
  }
}
function replay(max=15) {
 let W=[0,0,1,0], out=[];
 for(let n=2;n<=max;n++) {
  extend(W,n);
  const expected=2**(n+1)-(n%2===0?1:0);
  if(W.length!==expected)throw Error('length '+n);
 }
 for(let n=1;n<=max;n++) {
  const count=new Uint8Array(2**n), cut=Math.min(W.length,2**(n+1)), mask=2**n-1;let v=0;
  for(let i=0;i<cut;i++){v=(2*v+W[i])&mask;if(i>=n-1)count[v]=1;}
  if(count.includes(0))throw Error('uncovered '+n);
  const z=W.slice(0,2**n).reduce((s,x)=>s+1-2*x,0);
  if(z!==2)throw Error('not discrepancy 2 '+n);
 }
 return [W.slice(0,64).join(''), W.length];
}
console.log(replay());
```
