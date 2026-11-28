# Convex polyomino rook polynomial is not determined by its projections

**Resolved negatively** for [Chess, MO491249 (April 2025)](https://mathoverflow.net/questions/491249/is-the-rook-polynomial-of-a-convex-polyomino-determined). The source asks to compute the rook polynomial of a general convex polyomino from its ordered horizontal and vertical projections, assuming those vectors uniquely specify the board. That assumption is false and, more strongly, even the polynomial is underdetermined. There are explicit **nine-cell** counterexamples, and nine is the smallest possible area for a counterexample.

## Hand-checkable pair

Here are the two boards in the same 3×5 box; a hash indicates an occupied cell. In each diagram rows are listed top to bottom, so if the source takes bottom to top the common row vector is of course reversed for both.

```
 P        Q
###..    ..###
####.    ####.
...##    ##...
```

All rows/columns are intervals and the consecutive occupied rows overlap in columns, so both boards are convex polyominoes in the standard row/column-convex, edge-connected sense. They also satisfy the stronger geometric lattice-convexity convention for their cell centers: the only integer heights are the three occupied rows. At the middle height, the horizontal section of the convex hull is the convex hull of the middle row and the coordinatewise averages of the upper and lower intervals. These averages are [2.5,4] for P and [2,3.5] for Q, both contained in the existing middle interval [1,4]. Thus there is no additional lattice point in either hull. The identical top-to-bottom row projections are (3,4,2), and the identical left-to-right column projections are (2,2,2,2,1).

The rook counts of sizes zero and one are 1 and 9. The two-rook count is
[
 \binom92-\left(\binom32+\binom42+\binom22\right)-4\binom22=22
]
for both boards. A three-rook placement uses all three rows. In P, the top row occupies columns 1,2,3 and the bottom row 4,5; choosing bottom column 4 leaves two middle choices for each top choice, while bottom column 5 leaves three. Thus r₃(P)=3(2+3)=15. In Q top columns 3,4,5 can each pair with either bottom column 1 or 2. Top column 3 or 4 leaves two middle choices; column 5 leaves three. Thus r₃(Q)=2(2+2+3)=14. These give distinct exact rook polynomials
[
 1+9t+22t^2+15t^3,\qquad 1+9t+22t^2+14t^3.
]
Consequently no method, even a non-efficient one, can output the polynomial of an unknown general convex board from just the two projections.

## Why the first ambiguity occurs at the third coefficient

For a general board with N cells and margins h_i,v_j, r₀,r₁,r₂ are always margin-determined by the same argument. There is also a useful exact general description of how r₃ can depend on occupancy. Make a graph on the cells, where adjacency means conflicting in row or column, and let it have e edges, degrees d_c and t₃ triangles. Inclusion-exclusion over conflicts within a three-cell subset gives
[
 r_3=\binom N3-(N-2)e+\sum_{c}\binom{d_c}{2}-t_3.
]
Each triangle consists of three cells all in one row or in one column; e and t₃ are therefore margin-determined. For cell c=(i,j), d_c=h_i+v_j−2. Expanding the binomial then shows that the only extra statistic needed for this coefficient is the weighted occupancy
[
 \sum_{(i,j)\text{ occupied}}(h_i-1)(v_j-1).
]
In particular the two boards above differ already in the first potentially ambiguous coefficient.

## Exact area minimality

An edge-connected board of area N spanning h rows and w columns has N≥h+w−1. A spanning tree of its cell-adjacency graph uses at least h−1 vertical edges (cross each row gap) and w−1 horizontal edges (cross each column gap). For possible counterexamples of area at most 8, transpose both boards if needed so h≤w; it suffices to check h≤4 and w≤7. Height one cannot produce ambiguity (only r₀,r₁ exist), and more generally no height-two board in any width can produce ambiguity (only the margin-determined r₀,r₁,r₂ exist).

The exact replay below enumerates every board with h=2,…,4,w=h,…,7 of area≤8. For each row iterate over all nonempty intervals of columns. Insist it intersects the previous row, equivalent to edge-connectivity for interval rows. Mark a column as ended when it disappears; if it appears after that reject, exactly enforcing column-convexity. Require every column in the stated box nonempty. Group by ordered margins and compare each polynomial against the first in its group. Rook counts are computed by DP over the bitmask of used columns, with each row either unused or contributing one rook. Exact output is no counterexample of area≤8. A second replay recovers the exhibited nine-cell witness in the 3×5 box; it also finds nine-cell witnesses in a 4×4 box.

```js
function minCounter(maxH,maxW,maxArea=Infinity){
 const ans=[];
 function rook(rows,w){
  let m=new Map([[0,1]]);
  for(let r of rows){let q=new Map(m);for(let [mask,v]of m){
   for(let j=0;j<w;j++)if((r>>j&1)&&!(mask>>j&1)) {let k=mask|(1<<j);q.set(k,(q.get(k)||0)+v)}
  }m=q}
  let P=Array(Math.min(rows.length,w)+1).fill(0);
  for(let [x,c]of m){let k=0;while(x){x&=x-1;k++}P[k]+=c}
  return P
 }
 for(let h=2;h<=maxH;h++)for(let w=h;w<=maxW;w++){
  const full=(1<<w)-1,m=new Map(), opts=[];
  for(let a=0;a<w;a++)for(let b=a;b<w;b++)opts.push([((2<<(b-a))-1)<<a,b-a+1]);
  let rows=[],sizes=[],cols=Array(w).fill(0),pick=null;
  function dfs(prev,end,area){
    if(area>maxArea || pick&&area>pick.area)return;
    if(rows.length===h){
       if(cols.some(c=>!c))return;
       const key=sizes.join(",")+"/"+cols.join(",");
       if(m.has(key)){
          const it=m.get(key);if(!it.P)it.P=rook(it.rows,w);
          const P=rook(rows,w);
          if(P.some((c,k)=>c!==it.P[k]) && (!pick||area<pick.area))pick={h,w,area,key,P,other:it,rows:rows.slice()};
       }else m.set(key,{rows:rows.slice()});
       return;
    }
    for(let [r,s]of opts)if(!(r&end)&&(!rows.length||(r&prev))){
       for(let c=0;c<w;c++)if(r>>c&1)cols[c]++;
       rows.push(r);sizes.push(s);dfs(r,end|(prev&~r),area+s);
       rows.pop();sizes.pop();for(let c=0;c<w;c++)if(r>>c&1)cols[c]--;
    }
  }
  dfs(0,0,0);if(pick)ans.push(pick);
 }
 return ans
}
const A=minCounter(4,7,8);
const B=minCounter(4,5,9);
if(A.length)throw Error("counterexample below nine cells");
if(!B.some(x=>x.h===3&&x.w===5&&x.area===9&&x.P[3]===14&&x.other.P[3]===15))
 throw Error("missing stated witness");
console.log(A, B);
```

## Priority and scope

The canonical question shows no visible answer. Focused exact title/ID and same-projection rook-polynomial searches (including indexed LeftToSolve) and private campaign duplicate checks returned no exact prior about the rook polynomial. The **shape** ambiguity is classical, fully distinguished here: [Del Lungo, Nivat, Pinzani, The number of convex polyominoes reconstructible from their orthogonal projections (1996)](https://doi.org/10.1016/S0012-365X(96)83007-X) shows even exponential multiplicity of convex shapes with the same projections. More recent [Dulio, Frosini, Rinaldi, Tarsissi and Vuillon, Further steps on reconstruction](https://doi.org/10.1007/s10878-021-00751-z) likewise documents that the given projections generally do not identify the shape. Neither cited work was found to state the rook-polynomial counterexample or minimal-area result. The theorem here is distinctly underdetermination of the rook polynomial, not rediscovery of ambiguity of reconstruction. Not a claim about the separate MO490272 asking about other rook conventions. No external publication or outreach.
