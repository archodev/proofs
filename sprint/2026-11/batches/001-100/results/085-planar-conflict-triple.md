# A planar graph realizing the single-conflict triple (3,3,4)

**Primary source:** [original statement](https://arxiv.org/html/2509.13913v1#S4).

**Scope:** Problem 4.4: 34-vertex 70-edge connected simple planar graph realizes (3,3,4); original known multigraph construction is not credited as new.

**Replay:** [085-verify-mixed-wheel.js](../replay/085-verify-mixed-wheel.js). Code blocks below are kept with their original proofs; see the proof for dependencies and arguments.

**Full affirmative constructive answer.** An explicit connected simple planar graph on 34 vertices and 70 edges has \((\operatorname{ch}_{sep},\operatorname{ch}_{ad},\chi_{\leftrightarrow})=(3,3,4)\). The proof takes a five-vertex wheel with mixed list sizes, then turns four of its size-two domains into genuine size-three domains using separate rooted attachments. The distinction is that the wheel can have a local conflict obstruction, but an adapted obstruction would make two of its chosen colors globally equal, leaving an available color at the remaining vertex.

**Prior screen.** [Casselgren–Eriksson, arXiv:2509.13913v1, §4, Problem 4.4](https://arxiv.org/html/2509.13913v1#S4) asks precisely for a simple planar graph with this triple. Their Theorem 4.3 gives a multigraph with that triple, and Theorem 4.7 gives simple planar \((3,4,4)\). The latter has the same underlying three-module graph used here as the root attachment; the new step is not a claim that this attachment is novel, but its rooted use to lift the five-vertex mixed-list separation. [Eriksson's 2025 thesis, Chapter 7](https://liu.diva-portal.org/smash/get/diva2%3A1973265/FULLTEXT01.pdf) likewise identifies the simple case as open. Exact-phrase/title searches and targeted Project Diderot and Papex searches located no prior solution; this is a bounded literature check.

## Definitions and the graph

In a single-conflict instance, each edge can forbid one pair of endpoint colors, independently of the labels at the other edges. In an adapted instance, every vertex has a list of distinct global colors, every edge has one global label, and the edge only forbids the pair consisting of that label at both ends, when it appears in both lists. Missing labels can be treated as no constraint.

The core \(B\) is a wheel with hub \(x\) and rim \(y,p,w,q\) in that cyclic order, with edges
\[
xy,\ xp,\ py,\ xq,\ qy,\ xw,\ pw,\ qw.
\]
For each of \(h=x,y,p,q\), attach a disjoint copy of the following graph \(H\), identifying just its root with \(h\). The other terminal is \(v_h\). There are three pairs of private vertices \(s_{h,i},t_{h,i}\) for \(i=0,1,2\). For each \(i\), join both private vertices to both terminals, and join \(s_{h,i}\) to \(t_{h,i}\). There is no edge \(hv_h\). Finally add one extra vertex \(u\) adjacent only to \(x,v_x\).

The construction is simple and connected. The core wheel is planar. For each attachment, first embed the \(K_{2,6}\) (or \(K_{2,7}\) at \(x\)) of the two terminals and independent private vertices, placing each pair \(s_{h,i},t_{h,i}\) consecutively in the cyclic order of length-two terminal-to-terminal paths. Join the two members of a pair across the quadrilateral face between those paths. The three added edges use distinct faces. Joining these planar graphs to the core one at a time at a single vertex preserves planarity. The vertex count is \(5+4(1+6)+1=34\) and the edge count is \(8+4(3\cdot5)+2=70\).

## Rooted attachment lemma

Give every vertex of \(H\) a three-element domain. Then, for any single-conflict assignment (including any adapted assignment), **at least two root colors extend** to \(H\). To see this, fix proposed colors at the two terminals. Each internal pair \(s_{h,i},t_{h,i}\) may lose at most two colors apiece, one from each terminal. Its internal edge can obstruct coloring it only when both vertices have been reduced to singletons, since a single forbidden pair cannot cover any product of two nonempty domains other than two singleton domains. For both vertices to be reduced to singletons, the fixed root color must activate both incident root-side edges, which specifies at most one root color. Likewise both other-terminal edges must activate, specifying at most one color of \(v_h\). Thus each internal pair kills at most one ordered terminal-color pair. Three modules cannot kill all \(3\) choices at the other terminal for two different root values, as that would require at least six killed pairs. The extra vertex \(u\), when present, can always be colored after the terminals: its two incident edges remove at most two colors.

On the other hand, when all domains are \(\{0,1,2\}\), there is a specific single-conflict assignment forbidding root color 2. For module \(i\), its two root-side edges prohibit the pair (terminal 2, private 0), its other-terminal edges prohibit (terminal \(i\), private 1), and its private internal edge prohibits (2,2). If the root were 2 and the other terminal \(i\), both internal vertices would be forced to 2 and their edge would conflict. This applies to all three choices of the other terminal. Other root values extend. Edges of the extra vertex can be assigned arbitrary conflicts, because they cannot remove this obstruction.

## The mixed wheel lemma

Give \(x,y,p,q\) arbitrary two-element domains and \(w\) an arbitrary three-element domain. The wheel is always adaptably colorable from these domains, but not always single-conflict colorable.

### Single-conflict obstruction
Take the four size-two domains to be \(\{0,1\}\) and the three-element domain to be \(\{0,1,2\}\). In the edge order written above, with each pair ordered as the edge endpoints, forbid
\[
(0,0),\ (1,0),\ (1,0),\ (0,1),\ (0,1),\ (1,0),\ (1,1),\ (1,2).
\]
In the diamond \(B-w\), the direct edge forbids endpoint pair \((x,y)=(0,0)\), the length-two path through \(p\) forbids \((1,0)\), and the path through \(q\) forbids \((0,1)\). Thus \(x=y=1\), forcing \(p=q=1\). The three edges into \(w\) now block its three colors.

### Adapted extension
Fix arbitrary global lists of the stated sizes and an arbitrary edge label on each edge. In the diamond \(B-w\), each of the three connections from \(x\) to \(y\) (the direct edge and the paths through \(p,q\)) forbids at most one pair of endpoint choices. A length-two path cannot fail unless its two edges forbid distinct colors at the intermediate vertex and both endpoint triggers occur, specifying a unique endpoint pair. Since there are four endpoint pairs, some adapted diamond coloring exists.

Suppose no such coloring can extend to \(w\). In any diamond coloring, the three incident edges of \(w\) must then all be active, and block three distinct colors at \(w\). Hence every diamond coloring fixes \(x,p,q\) to the colors specified by their edges into \(w\).

In fact \(y\) is fixed as well. Otherwise with the now fixed \(x\), both choices of \(y\) would have extensions in the diamond, always with the same fixed \(p,q\). For \(p\), the edge \(yp\) cannot prohibit its unused color for both distinct choices of \(y\), as the edge has just one label. With \(x,y\) fixed, the choices of \(p\) and \(q\) are independent; therefore \(xp\) alone would have to prohibit the unused \(p\) color. Likewise \(xq\) would have to prohibit the unused \(q\) color. Changing to the other choice at \(x\) deactivates both \(xp,xq\). One can then choose some \(y\) avoiding the single conflict on \(xy\) and color each of \(p,q\) against only its remaining edge from \(y\). This contradicts \(x\) being fixed.

Write the unique diamond assignment at the endpoints as \((x_1,y_1)\), with unused choices \(x_0,y_0\). Each of the three connections must forbid exactly one distinct one of the remaining pairs. Neither length-two path can forbid \((x_0,y_0)\): if that were its forbidden pair, both incident edges would be inactive at \((x_1,y_1)\), and its internal vertex would not be fixed. Thus \(xy\) forbids \((x_0,y_0)\), so **\(x_0=y_0\) as global colors**. Renaming the two paths if needed, the path through \(p\) forbids \((x_1,y_0)\) and that through \(q\) forbids \((x_0,y_1)\). For the \(p\)-path, the two distinct colors in \(L(p)\) are \(x_1\) and \(y_0\), with \(xp\) labeled \(x_1\), and \(py\) labeled \(y_0\). In the allowed pair, \(xp\) forces \(p=y_0\). Likewise \(q=x_0\). Thus \(p,q\) have the same chosen global color. Their edges into \(w\) can now block at most one common color of \(w\) between them. With the edge from \(x\) there are at most two colors blocked at \(w\), contradiction.

## Putting the bounds together

- **Adapted upper 3:** For any three-list assignment and edge labels on the full graph, use the rooted attachment lemma to reserve any two extendible choices at each of \(x,y,p,q\). The mixed wheel lemma colors the core from those sublists and the given three-element list at \(w\). Extend independently into the four attachments.
- **Single-conflict lower 4:** Give every vertex local colors \(0,1,2\). Activate the root-color-2 obstruction in each attachment and the explicit mixed-wheel conflicts on the core. The attachments force the four core domains to be \(\{0,1\}\), and the core is then uncolorable.
- **Single-conflict upper 4:** With four choices per vertex the core is single-conflict colorable by a degeneracy order: it has a degree-three vertex \(w\), after deleting which the diamond is 2-degenerate. After choosing a core coloring and any color at each other terminal, each attachment's internal vertices retain at least two choices apiece and each pair-edge forbids only one pair. The extra degree-two vertex extends greedily.
- **Separation lower 3:** The graph induced by \(x,v_x,s_{x,0},s_{x,1},s_{x,2},u\) is \(K_{2,4}\). Give its terminals the lists \(\{1,2\},\{3,4\}\), and its four common neighbors the four lists \(\{i,j\}\) with \(i\in\{1,2\},j\in\{3,4\}\). The separated lists admit no proper coloring of this induced subgraph: every pair of terminal choices prevents one common neighbor from being colored. Extend to the remaining vertices by pairwise disjoint fresh two-color lists to preserve separation. The separation upper 3 follows from adapted upper 3: for a three-list assignment with intersections at most one, label each relevant edge by its unique common list color, and any adapted coloring is proper.

These inequalities prove the exact triple, in a finite simple connected planar graph.

## Independent exact check of the core lemma
The following short JavaScript exhausts every local forbidden-pair instance on the mixed wheel, **including inactive edges**, and checks adaptable realizability exactly. Given active pairs, identification of their endpoint color occurrences is required; a global color realization exists if and only if the resulting equivalence classes never identify two occurrences from the same vertex list. Sufficiency is by assigning a distinct global color to each class (and a fresh non-list color to inactive edge labels). The replay sees 48 possible vertex assignments and 1,071,875 edge instances. Exactly 192 edge instances are uncolorable, and zero are realizable as adapted instances; the printed explicit witness is independently checked. This is a crosscheck, not required for the proof.

```javascript
function scMixedWheelReplay(){
 const E=[[0,1],[0,2],[2,1],[0,3],[3,1],[0,4],[2,4],[3,4]],d=[2,2,2,2,3],n=5;
 const N=d.reduce((a,b)=>a*b,1),F=(1n<<BigInt(N))-1n,G=E.map(([u,v])=>Array.from({length:d[u]*d[v]},()=>0n));
 for(let a=0;a<N;a++){let t=a,X=[];for(let h of d){X.push(t%h);t=Math.floor(t/h);}E.forEach(([u,v],i)=>G[i][X[u]*d[v]+X[v]]|=1n<<BigInt(a));}
 let Z=[],total=0,unsat=0,realizable=0,first=null;
 function adapted(){
  let P=Array.from({length:3*n},(_,i)=>i);
  function rep(i){while(P[i]!==i)i=P[i];return i;}
  for(let j=0;j<E.length;j++)if(Z[j]>=0){let [u,v]=E[j],a=Math.floor(Z[j]/d[v]),b=Z[j]%d[v];P[rep(3*u+a)]=rep(3*v+b);}
  return d.every((h,v)=>new Set(Array.from({length:h},(_,a)=>rep(3*v+a))).size===h);
 }
 function go(i,cover){if(i===E.length){total++;if(cover===F){unsat++;if(!first)first=[...Z];if(adapted())realizable++;}return;}Z[i]=-1;go(i+1,cover);for(let j=0;j<G[i].length;j++){Z[i]=j;go(i+1,cover|G[i][j]);}}
 go(0,0n);
 const explicit=[[0,0],[1,0],[1,0],[0,1],[0,1],[1,0],[1,1],[1,2]];let b=0n;
 explicit.forEach(([a,c],i)=>b|=G[i][a*d[E[i][1]]+c]);
 if(b!==F)throw Error("explicit certificate fails");
 return {N,total,unsat,realizable,first,explicit};
}
console.log(scMixedWheelReplay());
```
