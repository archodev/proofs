# Exact line-arrangement polygon maxima at seven and eleven lines

**Source:** [Original problem](https://mathoverflow.net/questions/513798/what-is-the-maximum-k-for-a-k-gon-inducible-with-an-n-line-arrangement).

**Resolved:** the exact maximum is **18 on seven lines** and **55 on eleven lines**. The first disproves the conjecture of equality for every n; the second attains the Euler bound at the source's explicitly singled-out n=11. The same proof rules out equality for every n≡1,7 mod 8, n≥7. No claim of a general exact formula.

Primary source [Johnathan Will, MO513798](https://mathoverflow.net/questions/513798/what-is-the-maximum-k-for-a-k-gon-inducible-with-an-n-line-arrangement), lines 32–51: the task is a simple one-boundary polygon with genuine noncollinear turns, supported on n lines, where one line may support several sides. The question distinguishes examples with holes; its n=7 construction is not established to have genus zero, asks whether a genus-zero 21-gon is possible, and DSM reports an 18-gon in a comment without an optimality proof. Thus the n=7 new result is the impossibility of 21 (and hence exact maximum 18), not priority for the first 18-gon. The n=8 genus-zero construction is prior and not claimed; n=11 is expressly unresolved in the post. Searches by exact title, identifier, and mathematical phrasing found no exact subsequent settlement; the related [Ackerman–Pinchasi–Scharf–Scherfenberg theorem](https://doi.org/10.1016/j.comgeo.2011.06.003) uses exactly one side per line and is distinct. No absolute novelty claim.

## The extremal-pair obstruction

Given a simple polygon, build its line-transition graph on the n supporting lines, with an edge for each genuine turn joining the two underlying lines. This is simple (two distinct lines meet at only one point, which cannot be repeated on a simple polygon), and every degree is even (it is the edge set of a closed walk with no repeated edges). Consequently k≤n floor((n−1)/2), as in the source. When n=2m+1 and k=choose(n,2), every pair of lines must give a polygon vertex. All lines must therefore be nonparallel and their pair intersections distinct: if three concurrent lines existed, multiple utilized pairs would force the same polygon vertex.

At a given arrangement vertex exactly one selected polygon segment on each of its two lines must meet it. A selected segment cannot pass through any different arrangement vertex, because all those vertices are on the polygon and this would violate simplicity. The only possible segment pairing on each line is therefore to sort its n−1 points and pair neighbors (1,2),(3,4),…: the first point can pair only with the second, and iterate. This selection always gives an embedded degree-two graph whose components are simple cycles with genuine turns. Indeed each selected segment has no interior arrangement intersections, and same-line paired intervals are disjoint. Thus attaining the Euler bound is equivalent to this canonical graph being one cycle.

**Parity invariant.** In any simple arrangement of n=2m+1 lines, the number of these canonical cycles is congruent to m(m+1)/2 modulo 2. To prove it, choose generic x direction so there are no vertical lines, and all intersection x coordinates are distinct (avoid finitely many directions). Label lines by increasing slope 0,…,n−1 and color line i with sign s_i=(−1)^i. In the far left order of increasing height its zero-based rank is n−1−i, of parity i. At any regular x the parity of the rank has flipped once per previous intersection on that line. The segment of line i at that x is selected exactly if this number of previous crossings is odd (from the unique neighbor pairing). Equivalently it is selected exactly if s_i differs from (−1)^(rank).

Orient selected segments rightwards for sign + and leftwards for sign −. At a crossing of i<j, before crossing j is below i and after crossing i is below j. Write r for the number of lines below the crossing and σ=(−1)^r. The chosen ray of i is on the left iff s_i=σ and on the right iff s_i=−σ. The chosen ray of j is on the left iff s_j=−σ and on the right iff s_j=σ. So if σ=+ the incoming segment lies on i and the outgoing on j, whereas if σ=− they are on j and i respectively. This proves the orientations consistently direct each cycle.

Let θ_i=arctan(slope_i) in (−π/2,π/2) and δ=θ_j−θ_i in (0,π). The principal signed turn at the vertex is
[
 \sigma\bigl(\delta-\pi\,\mathbf 1_{s_i\ne s_j}\bigr).
]
Indeed the signed difference of supporting angles in traversal order is σδ. Equal colors reverse both or neither of the angles and leave the difference; unequal colors add π modulo 2π, so the signed principal angle is σ(δ−π). The σδ contributions telescope along cycles, being differences of the supporting angle assigned to outgoing and incoming lines. Hence the sum of winding numbers (each ±1) is −(1/2)Σ_{s_i≠s_j}σ. If q counts opposite-color crossings with odd lower rank, the signed crossing sum is m(m+1)−2q.

Finally consider, during the x-sweep, the integer sum of floor(r/2) over the positions r currently occupied by + wires. A swap changes its parity exactly if it swaps opposite colors at odd lower rank: floor((r+1)/2)−floor(r/2) is 1 for odd r and 0 for even r. The initial and final sign sequences agree (alternating, odd length), so q is even. Taking the winding sum modulo 2 proves the invariant. For n=7 and n=9 it forces an even number of cycles, so not one. In general it is even at n≡1,7 mod 8. If the odd-n bound is not attained, at least three line-transition edges are missing: the complement within K_n of the even-degree line-transition graph is also even-degree, and any nonempty even-degree simple graph contains a cycle of length at least three. In particular the n=7 bound drops from 21 to 18.

## Exact witnesses

Use lines y=i x+b_i for i=0,…,n−1. Label arrangement intersections 0,…,choose(n,2)−1 by the lexicographic order of line pairs (i,j), i<j. The x coordinate is (b_j−b_i)/(i−j), so per-line ranks are verified by integer cross multiplication with positive denominators.

* Seven lines: b=(-74,-53,73,-107,-35,-84,119); omit intersections (0,1),(0,4),(1,4), i.e. labels 0,3,8. Sort the remaining points on each line and pair consecutive entries. No selected segment passes through any omitted intersection in this witness. The cycle is
[
 1,5,14,13,18,12,11,7,9,4,2,16,20,19,15,17,10,6.
]
* Eleven lines: b=(73571,76892,89713,82242,70570,53203,98578,7479,25968,24395,54938); omit none. The same neighbor pairing is the unique cycle
[
 0,2,29,14,10,1,5,22,26,48,47,32,19,25,38,20,24,37,27,31,46,45,41,34,36,30,28,21,23,15,16,42,43,17,13,4,8,52,7,6,50,54,51,49,53,44,40,35,3,9,18,12,39,33,11.
]

In either case every vertex has degree two, with the two different supporting lines; there are no triple intersections (checked by absence of ties on each line). There are no nonincident intersections of selected segments: at a retained intersection both incident segments end there, and no other selected edge passes through; at an omitted intersection selected segments may cross only if both lines span it, which the verifier explicitly rules out. The cycle uses every arrangement line, with exactly two edges per underlying line through one of the seven-line omitted triangle's apex labels and three per other line in that witness; in the eleven-line witness each supports five edges. These are genuine simple polygons. The standalone verifier follows; all numerical operations are exact safe integers at these explicit intercepts.

```js
function selected(lines,omit=[]) {
const n=lines.length, names=[],I=new Map();
for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){I.set(i*n+j,names.length);names.push([i,j])}
const id=(i,j)=>I.get(Math.min(i,j)*n+Math.max(i,j));
let M=Array.from({length:names.length},()=>[]),un=new Set(omit);
let order=[], hit=new Map();
for(let i=0;i<n;i++){
 let arr=[];
 for(let j=0;j<n;j++)if(i!==j){
   let q=lines[i][0]-lines[j][0],p=lines[j][1]-lines[i][1];if(q<0){p=-p;q=-q}if(q===0)return null;
   arr.push([p,q,id(i,j),j]);
 }
 arr.sort((a,b)=>a[0]*b[1]-b[0]*a[1]);if(arr.some((a,k)=>k&&a[0]*arr[k-1][1]===a[1]*arr[k-1][0]))return null;
 let a=-1;
 for(let [, ,j] of arr){
   if(un.has(j)) {if(a>=0){if(hit.has(j))return null;hit.set(j,i)}continue}
   if(a>=0){M[a].push(j);M[j].push(a);a=-1}else a=j;
 }
 if(a>=0)return null;
 order.push(arr.map(a=>a[3]));
}
let S=new Set(names.keys());for(let i of un)S.delete(i);
let cycles=[];while(S.size){
   let u=S.values().next().value,prev=-1,cyc=[];
   do {if(M[u].length!==2)return null;S.delete(u);cyc.push(u);let a=M[u].find(z=>z!==prev);prev=u;u=a} while(S.has(u));
   cycles.push(cyc);
}
return {cycles,order,hit:[...hit],names};
}
const a=selected([-74,-53,73,-107,-35,-84,119].map((b,i)=>[i,b]),[0,3,8]);
const b=selected([73571,76892,89713,82242,70570,53203,98578,7479,25968,24395,54938].map((b,i)=>[i,b]));
if(a?.cycles.length!==1||a.cycles[0].length!==18||a.hit.length!==0)throw Error("seven");
if(b?.cycles.length!==1||b.cycles[0].length!==55)throw Error("eleven");
console.log(a.cycles,b.cycles);
```

No public posting or outreach.

## Same-proof companion instances

The exact maximum on nine lines is 33, by the same parity obstruction and a 33-cycle witness below. The Euler bound remains exact for ten, twelve, and fourteen lines. These instances are supplementary within the same original bundle. Run this after the verifier above:

```js
const companion=[
  {
    "n": 9,
    "b": [
      -4700,
      -2994,
      -2332,
      -3387,
      2550,
      -4139,
      1800,
      2761,
      2782
    ],
    "omits": [
      10,
      12,
      27
    ],
    "hits": [
      [
        27,
        4
      ],
      [
        12,
        6
      ]
    ],
    "cycle": 33,
    "pairs": [
      [
        1,
        4
      ],
      [
        1,
        6
      ],
      [
        4,
        6
      ]
    ]
  },
  {
    "n": 10,
    "b": [
      -262,
      -3548,
      4232,
      -2767,
      231,
      -3511,
      246,
      -2851,
      -565,
      -958
    ],
    "omits": [
      0,
      20,
      25,
      33,
      43
    ],
    "hits": [
      [
        25,
        5
      ],
      [
        20,
        6
      ],
      [
        43,
        7
      ],
      [
        33,
        8
      ]
    ],
    "cycle": 40,
    "pairs": [
      [
        0,
        1
      ],
      [
        2,
        6
      ],
      [
        3,
        5
      ],
      [
        4,
        8
      ],
      [
        7,
        9
      ]
    ]
  },
  {
    "n": 12,
    "b": [
      148,
      703,
      1835,
      -1246,
      1991,
      -3513,
      -2425,
      188,
      3915,
      4559,
      -881,
      -1165
    ],
    "omits": [
      4,
      11,
      30,
      52,
      59,
      63
    ],
    "hits": [
      [
        52,
        8
      ],
      [
        59,
        11
      ]
    ],
    "cycle": 60,
    "pairs": [
      [
        0,
        5
      ],
      [
        1,
        2
      ],
      [
        3,
        4
      ],
      [
        6,
        8
      ],
      [
        7,
        11
      ],
      [
        9,
        10
      ]
    ]
  },
  {
    "n": 14,
    "b": [
      906,
      -2534,
      2674,
      1730,
      -719,
      2908,
      -3457,
      -2853,
      2960,
      -2980,
      -1557,
      -4995,
      -653,
      -1882
    ],
    "omits": [
      2,
      13,
      47,
      62,
      70,
      81,
      88
    ],
    "hits": [
      [
        62,
        5
      ],
      [
        47,
        6
      ]
    ],
    "cycle": 84,
    "pairs": [
      [
        0,
        3
      ],
      [
        1,
        2
      ],
      [
        4,
        6
      ],
      [
        5,
        13
      ],
      [
        7,
        8
      ],
      [
        9,
        10
      ],
      [
        11,
        12
      ]
    ]
  }
];
for(const {n,b,omits,cycle} of companion) {
  const z=selected(b.map((v,i)=>[i,v]),omits);
  if(z?.cycles.length!==1||z.cycles[0].length!==cycle)throw Error(n);
}
```

For n=9 the omitted labels form a triangle, with maximum 36−3=33 by parity. In each of the even-size examples the omitted labels form a perfect matching on the supporting lines, as necessary for the Euler bound; the resulting cycle lengths are n(n−2)/2. All four replays pass with exact safe-integer sorting.
