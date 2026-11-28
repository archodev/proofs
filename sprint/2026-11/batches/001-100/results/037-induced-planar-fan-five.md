# Induced-gem-free planar graphs can exceed the conjectured density

**Primary source:** [original statement](https://arxiv.org/html/2604.25829#S5).

**Scope:** Section 5's first upper-bound conjecture: checkerboard family strictly exceeds 48(n−2)/17 with arbitrarily large n, including exact 308 vertices and 867 edges versus 864.

**Replay:** [037-verify-planar-blocks.js](../replay/037-verify-planar-blocks.js). Code blocks below are kept with their original proofs; see the proof for dependencies and arguments.

**Status: full, unbounded disproof of the proposed upper bound in [Győri–Karim, *Induced planar Turán numbers*, arXiv:2604.25829, §5 first paragraph](https://arxiv.org/html/2604.25829#S5).** Their proposed bound is (48/17)(n−2) on the number of edges in a planar graph with no induced triangulated pentagon C_{5,2}. The constructions below have density 17/6 > 48/17, so the obstruction is not confined to small orders. Searches by source and proposed constant did not identify a prior disproof; no exhaustive priority claim.

## Forbidden induced graph and the gadget

Two noncrossing diagonals of a pentagon must share a vertex; all triangulated pentagons are isomorphic to the gem K1+P4. A graph is therefore gem-free exactly when the subgraph induced by each open neighborhood is P4-free.

Write B for K2 joined to two disjoint P3's. It has eight vertices and 17 edges and is itself P4-free: either apex is adjacent to all other vertices, so cannot appear on an induced four-vertex path, and the remaining components have only three vertices each.

B has an embedding in a disk with boundary quadrilateral in cyclic order u,a,v,d, where u,v are the two adjacent apices. Add the diagonal uv. In triangle (u,a,v) insert a vertex b with three edges to its corners, then insert c inside the new triangle (u,b,v) with three edges to its corners. The non-apex path on this side is a−b−c. Do the same on the other side, yielding d−e−f. This gives precisely B with the required boundary disk. Equivalently its ten inner triangular faces are (u,a,b),(a,v,b),(v,u,c),(u,b,c),(b,v,c),(v,d,e),(d,u,e),(u,v,f),(v,e,f),(e,u,f).

The copy of B placed in a square replacement adds precisely four interior vertices and 13 edges to the existing grid.

## Simple planar grid construction and all boundary cases

Take an even L×L grid of unit square cells. Two-color the cells by the parity of their integer lower-left coordinates' sum. In each black cell substitute the displayed B disk, using the four corners as its boundary and choosing either one of the two diagonals as uv. White cells remain unfilled. Retain all grid edges.

Its induced neighborhoods are disjoint unions of neighborhoods coming from individual B blocks, together with isolated vertices from unused exterior grid edges. An edge among two members of the same B neighborhood is exactly what it was in that block: in particular the only possibly missing boundary adjacency is a diagonal, and its two endpoints cannot be the opposite corners of any other square. A gadget-interior vertex has no neighbor outside its gadget. For an interior lattice vertex v, its two black squares are diagonally opposite. Relative to v, the three possible lattice neighbors from one lie in {(1,0),(0,1),(1,1)}, and those from the other lie in {(-1,0),(0,-1),(-1,-1)} up to a rotation/reflection. Across the two sets no grid edges are possible; the only pairs of lattice vertices close enough to lie together in another cell are east–south and north–west. These are opposite corners of WHITE squares, where no diagonal is added. Thus there are no cross edges in the neighborhood. For a noncorner boundary lattice vertex, exactly one black square is incident. Its remaining grid neighbor is along the boundary in the other direction. It has no grid edge to other neighbors of v (the original grid is bipartite), and the only possible within-cell diagonal from it to such a neighbor is the one to the inward neighbor, across a white cell. It is therefore isolated inside the neighborhood. At a corner with an incident black square, both its grid neighbors are in that block. At a corner with an incident white square, its two grid neighbors have no edge between them even after replacement because the potentially joining diagonal is in the white square. These cases exhaust the grid. The disjoint unions are P4-free since every block is P4-free.

There are L²/2 black cells. Thus

    n=(L+1)²+4(L²/2)=3L²+2L+1,
    e=2L(L+1)+13(L²/2)=(17/2)L²+2L,
    17e−48(n−2)=L²/2−62L+48.

For every even L≥124 the last expression is positive, since at L=124 it equals 48 and increases thereafter. At L=124, the exact instance is n=46,377, e=130,944. It exceeds the stated bound by 48/17 and its limiting slope is 17/6.

## Compact closed-sphere version: edge ratio exactly 17/6

Take two copies of a W×H rectangular grid disk, W,H≥2. Identify the same boundary cycles vertex-for-vertex and edge-for-edge, keeping all interior vertices distinct by half. This is a sphere quadrangulation: glue two topological disks along their common boundary. There are no duplicated interior edges between two boundary points, because both widths are at least 2; all grid edges with both endpoints on the boundary are boundary edges. In the two halves use complementary checkerboard colors. Consequently along the seam as well, every edge is incident to exactly one black square. Replace each black square with a B disk. **In black corner squares choose the apex diagonal between the rectangle corner and its diagonally opposite, strictly interior grid vertex.** Elsewhere either diagonal works.

The induced-neighborhood disjointness still holds, as follows. A grid-grid edge is either a unit grid side or the diagonal of a black square. The boundary vertices are the only vertices shared between halves. Within a block's grid corners the unchosen diagonal cannot be added elsewhere: only the square with those coordinates has the two corners diagonally opposite, and its other-half copy is white.

* At a grid vertex v strictly inside a half, its two black blocks are diagonally opposite, and the same coordinate analysis as for the disk leaves only possible cross pairs east–south or north–west across a white square of v's half. The other half could affect these pairs only if both endpoints are boundary vertices. That requires v adjacent to two perpendicular sides in those directions, so that white square is a rectangle corner square. Its other-half black copy uses the corner-to-interior diagonal, not the diagonal between those two boundary endpoints.
* At a noncorner seam vertex v, place coordinates with bottom boundary v=(i,0). Its two black squares can be taken to be right in the first half and left in the second (interchanging halves if necessary). Their possible lattice neighbors are, respectively, east boundary (i+1,0), inward (i,1) of the first half, and the opposite diagonal (i+1,1) of the first half if the latter is joined to v; and the corresponding western/inward/diagonal vertices in the second half. A possible opposite diagonal neighbor might physically lie on the boundary ONLY if that cell is a rectangle corner square, but then the prescribed diagonal does not join these two adjacent-to-corner boundary vertices. Thus both actual diagonal neighbors are interior in their own halves. Pairs of interior vertices across halves have no edges, and the two boundary neighbors are two units apart. For a boundary neighbor from one block and an inward or diagonal interior neighbor of the other block, the only close-enough pair is boundary-east with inward of the second half, or boundary-west with inward of the first. Each is the uninserted diagonal of a white square in the half concerned.
* At a corner, there is just one black incident square and all neighbors are from it; any potential extra edge between its boundary neighbors is again the missing diagonal of its other-half white copy, not a grid side.

Interiors of gadgets have the same argument as before. Thus the closed construction is gem-free. Its sphere has exactly WH black cells and WH white cells, hence 4WH original grid edges (count each from its black incident face) and 2WH+2 original vertices by Euler. Therefore

    n=6WH+2,  e=17WH,  17e−48(n−2)=WH>0.

In particular W=2,H=3 gives the compact counterexample n=38,e=102 (the proposed bound is 1728/17≈101.647), and W=2,H=2 gives n=26,e=68. W=2 with increasing H already gives an unbounded family with exact slope 17/6. This version is stronger than the already sufficient disk family.

## Other checks and reproducibility

For comparison, the conjecture literally also fails at n=5 (planar K5 minus one edge, nine edges and no seven-edge induced graph on its whole vertex set), n=6 (octahedral graph with twelve edges and each five-subset having eight), and n=8 (the gadget B itself). Those observations alone do not bear on the intended asymptotics, unlike the families above.

The exact JavaScript below constructs either grid variant and independently tests all four-subsets of every neighborhood. A simple four-vertex graph is P4 iff its degree multiset is {1,1,2,2}: there are three edges and no disconnected simple graph on four vertices with those degrees. The checks returned: sphere (W,H,n,e,sets,margin)=(2,2,26,68,2210,4),(2,3,38,102,3054,6),(2,4,50,136,4494,8),(3,3,56,153,5512,9),(4,4,98,272,11446,16),(5,5,152,425,19416,25); disk (124,124,46377,130944,7718799,48). No induced gem found.

```javascript
function build(W,H,closed){
  if(W<2||H<2)throw Error("use rectangle sides at least 2");
  const ids=new Map(), A=[];
  function vertex(key){if(!ids.has(key)){ids.set(key,A.length);A.push(new Set());}return ids.get(key);}
  function edge(u,v){if(u===v)throw Error("loop");A[u].add(v);A[v].add(u);}
  const sides=closed?[0,1]:[0], id=(s,x,y)=>vertex("V"+(x===0||x===W||y===0||y===H?"B":s)+":"+x+":"+y);
  for(const s of sides){
    for(let x=0;x<=W;x++)for(let y=0;y<=H;y++){
      const u=id(s,x,y);
      if(x<W)edge(u,id(s,x+1,y));
      if(y<H)edge(u,id(s,x,y+1));
    }
    for(let x=0;x<W;x++)for(let y=0;y<H;y++)if((x+y+s)%2===0){
      const bdy=[id(s,x,y),id(s,x+1,y),id(s,x+1,y+1),id(s,x,y+1)];
      let i=0;
      if(closed && (x===0||x===W-1) && (y===0||y===H-1))
        i=(x===W-1?1:0)+(y===H-1?(x===W-1?1:3):0);
      const [u,a,v,d]=Array.from({length:4},(_,j)=>bdy[(i+j)%4]);
      edge(u,v);
      for(const [k,t] of [[0,a],[1,d]]){
        const b=vertex("b"+s+":"+x+":"+y+":"+k), c=vertex("c"+s+":"+x+":"+y+":"+k);
        for(const z of [b,c]){edge(u,z);edge(v,z);}
        edge(t,b);edge(b,c);
      }
    }
  }
  return A;
}
function verify(W,H,closed){
 const A=build(W,H,closed), n=A.length, e=A.reduce((t,x)=>t+x.size,0)/2;
 let tested=0;
 for(let u=0;u<n;u++){
   const B=[...A[u]];
   for(let i=0;i<B.length;i++)for(let j=i+1;j<B.length;j++)
     for(let k=j+1;k<B.length;k++)for(let l=k+1;l<B.length;l++){
       const V=[B[i],B[j],B[k],B[l]], d=[0,0,0,0];
       tested++;
       for(let a=0;a<4;a++)for(let b=a+1;b<4;b++)if(A[V[a]].has(V[b])){d[a]++;d[b]++;}
       d.sort((a,b)=>a-b);
       if(d.join()==="1,1,2,2")return {W,H,closed,n,e,gem:[u,...V]};
     }
 }
 return {W,H,closed,n,e,tested,margin:17*e-48*(n-2)};
}
console.log(verify(2,3,true), verify(124,124,false));
```

The same family beats the proposed bound even in the article's specific claimed equality congruence class n≡36 (mod 68). Take W=3,H=17, so n=308=36+4·68 and e=867, three more than the proposed 864. The exact verifier checked 39,924 neighborhood quadruples, margin numerator 51. More generally any W,H≥2 with WH≡17 (mod 34) gives that equality-class violation.
