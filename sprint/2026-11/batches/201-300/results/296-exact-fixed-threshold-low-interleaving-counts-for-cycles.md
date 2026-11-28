# Exact fixed-threshold low-interleaving counts for cycles

**Source:** [Original problem](https://mathoverflow.net/questions/340100/how-frequent-are-permutations-with-small-interleaving).

**Resolved by exact finite-state transfer.** [H. A. Helfgott, MO340100 (2019)](https://mathoverflow.net/questions/340100/how-frequent-are-permutations-with-small-interleaving) asks for the number of n-cycles of a specified interleaving and the rarity of bounded interleaving. For every integer r there is an explicit finite matrix (depending only on r) giving the exact number with I≤r for every n. Hence the prescribed-value count is the difference of two such matrix coefficients, and the probability at any fixed threshold is computable with precise asymptotics from rational generating functions. In particular, for every nontrivial constant threshold the probability is exp(−n log n+O_r(n)), not just exp(−Θ(n)).

Both endpoint conventions are solved because the author explicitly allows either (comment after the definition). Numeric labels either form the linear order 1,…,n, with n+1 outside, or the cyclic order 1,…,n with n+1 interpreted as 1. Positional blocks are circular in **both** conventions, since the input is a single directed cycle. We count each directed cycle once by rooting its word at label 1 (no quotient by reversal). The visible original discussion gives a concentration heuristic for typical n/4, not the requested rare-event count in the accessible text. Searches by exact title and identifier, sequence, Helfgott/cutwidth, MathDB/TruReTuring did not locate a prior exact solution. The author's neighboring [holeyness problem MO340179](https://mathoverflow.net/questions/340179/how-rare-are-unholey-permutations) is a different maximization over subset differences and its posted upper bound is not for this statistic. Ordinary ascending/alternating runs in the permutation word likewise differ.

## Exact small thresholds

Here N_r(n) is the count for I≤r, and the question's strict I<r corresponds to N_{r−1}(n).

| Numeric labels | N₁(n) for n≥3 | N₂(n) for n≥4 |
|---|---:|---:|
| Linear | 0 | 6(n−3) |
| Cyclic | 2 | (n+4)·2^(n−2)−3n²+5n+2 |

For N₂ the first three values in both conventions are 1,1,2. For N₁ the first two are 1,1. For N₀ only the single vertex with cyclic labels contributes. In particular at I≤2 the asymptotic probability is 6(n−3)/(n−1)! for linear labels, and asymptotic to n·2^(n−2)/(n−1)! for cyclic labels. Exact rational generating functions for both conventions at thresholds 1,2,3 are given and proved by deterministic verification in the code below.

## Cut metric and bounded history

Fix the positional word starting with label 1. Its vertices are positions 1 through n. Join the positions of consecutive numeric labels by edges, forming either the numeric path or numeric cycle; transfer processes this graph left-to-right in the positional order. Let B(t) denote its edge cut of the positional prefix through t, where t=0,…,n. For linear labels also let h(t) be the number of numeric endpoints 1,n in that prefix. Use n≥2 here (singletons handled separately). Let a<b and W be the positions a+1,…,b. Direct membership cancellation gives
[
 \partial W = B(a)\triangle B(b).
]
The proper circular intervals are exactly nonwrapping intervals and their complements. The set W=[n] (a=0,b=n) is additionally tested, harmlessly including its empty complement.

For cyclic numeric labels twice the number of numeric runs is |∂W|, including whole/empty sets if these are assigned zero runs (true by the definition with n+1=1). For n=2 treat the numeric cycle's two opposite directed edges as two underlying parallel edges in the cut, so this formula still holds. For linear labels twice the run count is |∂W| plus the number of numeric path endpoints in W. Indeed each component of the induced path adds two boundary incidences except at the path endpoints, where an endpoint contributes in lieu of a boundary incidence. Consequently our admissibility condition, for every a<b, is exactly
[
 |B(a)|+|B(b)|-2|B(a)\cap B(b)|+
 \begin{cases}
 \max(h(b)-h(a),2-h(b)+h(a))&\text{linear},\\
 0&\text{cyclic}
 \end{cases}
 \le2r. \tag{1}
]

A full edge is active at a consecutive interval of cut times, from first endpoint processed until the second. Thus if an edge occurred at older cut a and at some future cut, it must be active now. This makes unbounded past history unnecessary: at the current cut t, for each pair (S,h_0) where S is a subset of the at most 2r active stubs, remember only
[
 H_t(S,h_0)=\max\{ |B(a)|:0\le a\le t,\ B(a)\cap B(t)=S,\ h(a)=h_0\},
]
with no entry if no such a. In cyclic mode omit h_0 or use 0. When a new positional vertex is processed, remove closed stubs from each S, leave all newly created stubs out of the old lists, rename survivors canonically, and combine entries with same (S,h_0) by taking the maximum. This gives the correct intersection with the new B(t+1) for every older cut a. Check (1) for each resulting entry, where |B(a)| is replaced by its largest possible value for that entry. This loses no information because the inequality is monotone in that value. Finally include cut t+1 itself, merging by maximum even if its entry key already existed. All stored weights are at most 2r, using (1) at a=0 to bound each cut.

## Counting trajectories without labels still to come

Orient the numeric path from label 1 to label n, or the numeric cycle in the increasing-label direction. The graph on **positions** with these orientations uniquely reconstructs the numeric labeling (start at position 1, assigned label 1, and follow the directed path/cycle). Processing positions in fixed increasing positional order therefore counts cycles without a rotation multiplicity.

For each unfinished connected component of the processed graph, store the pair of names of its left (missing predecessor, incoming from future) and right (missing successor, outgoing to future) stubs; use −1 on a side for a legitimately completed endpoint of the full numeric path. These components are directed paths, including an isolated vertex treated as a path of length zero. Canonical stub names are relative order of creation; when two stubs are created together, give the left stub the first name. Canonical renumbering after removing closed stubs retains creation order. Store also how many real numeric endpoints appeared (0,1,2), and the compressed cut history above. A vertex may take its predecessor from any open right stub or create an open left stub; its successor may attach to any open left stub or create an open right stub. When attaching to existing components, it splices/extends them via the remaining extremal stubs. The linear-label first vertex alone is forced to have no predecessor; later a unique vertex may have no successor. In the cyclic-label case both incidences always required. A move using both stubs of the same component closes a cycle, which is only legal as the whole graph in cyclic mode. In linear mode closing a component with no open stubs is only legal as the whole graph. In either case such a terminal move checks (1) before accepting and cannot be extended.

Every complete valid labeling determines exactly one sequence of attachment choices: side choices are whether the actual numeric neighbor is already present, future or the legitimate absent endpoint. Each legal accepting sequence constructs one numeric path/cycle on positional vertices, hence one rooted positional circular word. Distinct histories may share a state, but all future legality and cut capacities depend only on the stored state. In particular, connectivity is fully captured by the two remaining stubs per path component, and the orientation determines which side can attach. Different attachment moves leading to the same state remain distinct and must be counted as multiplicities.

This is a finite transition graph for fixed r: there are at most 2r stubs, finitely many directed path-component pair patterns on them, and at most 3·2^(2r) history keys taking finitely many values. Starting from the empty state, generate every reachable state. With one additional accepting sink t and unit-length transitions of multiplicity M_{uv}, the desired series (for r≥1) is exactly
[
 F_r(z)=z+\big[(I-zM_r)^{-1}\big]_{\mathrm{start},t}.
]
The z term handles the singleton, excluded from the graph's endpoint rules. For the cyclic n=2 case its two directed incidences are represented separately and close normally. Thus a fixed-r linear-time arithmetic DP works for arbitrarily large n, and a fixed-r rational series gives an exact all-n answer. No state-minimality claim.

## General rate, not just typical concentration

At each vertex the total number of attachment choices is at most (2r+2)^2, so N_r(n)≤(2r+2)^(2n) apart from the harmless separately handled singleton. In the nontrivial regimes r≥2 linear or r≥1 cyclic, the increasing-order n-cycle always qualifies: a circular interval is at most two linear numeric intervals, or a single cyclic numeric interval. Thus N_r(n)≥1. The denominator `(n−1)!` gives
[
 \log\Pr(I\le r)=-n\log n+O_r(n).
]
Linear r≤1 and cyclic r=0 are eventually zero (at linear r=1 for n≥3 each consecutive positional pair would have to be numerically consecutive, impossible around the whole circle).

If more precision is desired, the finite matrix gives effective full fixed-r asymptotics without assuming aperiodicity. Let p be the lcm of periods of all cyclic strongly connected components in the reachable and co-reachable graph (period is gcd of their directed closed-walk lengths). Analyze each residue j of n mod p using powers of M_r^p with the start vector shifted by M_r^j. After restricting to productive components for the residue, the diagonal nonzero recurrent blocks of this matrix are primitive. Perron–Frobenius then implies that its largest contributing eigenvalue Λ has no other contributing eigenvalue of the same modulus except Λ itself. Its pole cannot cancel: a fixed path into and out of a productive maximal-radius block, with time spent inside its primitive block, already gives a positive multiple of Λ^k for large k on that subsequence. Partial fractions yield a dominant C_j k^{d_j}Λ_j^k (or the subsequence is eventually zero). Every quantity is effectively found from poles and coefficients of the rational subsequence series. Equivalently, on residue j one can give C'_j n^{d_j} λ_j^n/(n−1)! for the probability, with λ_j=Λ_j^(1/p). This does not claim that the residue constants automatically coincide.

## Standalone exact replay

The following transfer uses arbitrary-length arrays of stub names rather than fixed machine bitmasks, and validates the six displayed/mentioned small-threshold generating functions. The brute solver at the end separately checks each threshold through n=9 by enumerating the rooted circular word and its actual run counts.

Why a finite GF check is exact: with D reachable nonterminal states, its augmented matrix has d=D+1 dimensions. The automaton series has denominator of degree at most d and numerator of degree at most d+1 (including the singleton z). Thus an asserted P/Q can differ only with common numerator degree at most d+max(deg P,deg Q+1); if every coefficient through that bound agrees, the series identity is exact. The replay asserts that all discovered states were expanded by the checking horizon, so the reported D is the full reachable state count.

```js
function enumerate(r,cyclic,nmax) {
  // State: [seenEndpoints, components, rememberedCuts].
  const initial=[0,[],[[0,[],0]]], cache=new Map(), states=new Map([[JSON.stringify(initial),initial]]);
  function next(key){
    if(cache.has(key))return cache.get(key);
    const [h,comps,hist]=states.get(key);
    let p=[],q=[],a=0;
    for(let j=0;j<comps.length;j++){
      let [l,u]=comps[j];
      if(l>=0){q.push([j,l]);a++}if(u>=0){p.push([j,u]);a++}
    }
    function options(arr,startStop){return [...arr,[-1,-1],...(startStop?[[-2,-2]]:[])]}
    let pre=options(p,false),suc=options(q,!cyclic&&h<2);
    if(!cyclic&&h===0){pre=[[-2,-2]];suc=[[-1,-1]]}
    let result=[];
    for(const [i,u]of pre)for(const [j,v]of suc){
      let cycle=i>=0&&i===j;
      if(cycle&&(!cyclic||comps.length!==1))continue;
      let nh=cyclic?0:(h===0?1:h+(j===-2));
      let nc=comps.filter((_,k)=>k!==i&&k!==j);
      let ns=a,terminal=false;
      if(cycle)terminal=true;
      else {
        let l=i>=0?comps[i][0]:i===-1?ns++:-1;
        let z=j>=0?comps[j][1]:j===-1?ns++:-1;
        if(l<0&&z<0){if(nc.length)continue;terminal=true}
        else nc.push([l,z])
      }
      let b=[],ren=new Map();
      for(let s=0;s<ns;s++)if(s!==u&&s!==v){ren.set(s,b.length);b.push(s);}
      if(b.length>2*r)continue;
      let memo=new Map(),good=true;
      function remember(old,nm,w){
        const mk=old+"|"+nm.join(",");
        if((memo.get(mk)?.[2]??-1)<w)memo.set(mk,[old,nm,w]);
      }
      for(const [old,m,w]of hist) {
        let nm=m.filter(t=>ren.has(t)).map(t=>ren.get(t));
        let d=nh-old;
        const endpointCost=cyclic?0:Math.max(d,2-d);
        if(w+b.length-2*nm.length+endpointCost>2*r){good=false;break}
        remember(old,nm,w);
      }
      if(!good)continue;
      if(terminal){result.push(null);continue}
      remember(nh,b.map((_,i)=>i),b.length);
      nc=nc.map(([l,z])=>[l<0?-1:ren.get(l),z<0?-1:ren.get(z)]).sort((x,y)=>x[0]-y[0]||x[1]-y[1]);
      let hm=[...memo.keys()].sort().map(k=>memo.get(k));
      let st=[nh,nc,hm], sk=JSON.stringify(st);
      if(!states.has(sk))states.set(sk,st);
      result.push(sk);
    }
    cache.set(key,result);return result;
  }
  if(r<1)return {seq:Array.from({length:nmax},(_,i)=>r===0&&cyclic&&i===0?1n:0n),states,cache};
  let cur=new Map([[JSON.stringify(initial),1n]]),seq=[];
  for(let n=1;n<=nmax;n++){
    let val=n===1?1n:0n, newer=new Map();
    for(let [key,m] of cur)for(let nx of next(key)){if(nx===null)val+=m;else newer.set(nx,(newer.get(nx)||0n)+m)}
    seq.push(val);cur=newer;
  }
  return {seq,states,cache};
}

function brute(n,r,cyclic){
 let cnt=0,path=[1],used=new Set(path);
 function test(){for(let i=0;i<n;i++){
  let mask=0;
  for(let k=0;k<n;k++){
   mask|=1<<(path[(i+k)%n]-1);
   let c=0;
   for(let j=0;j<n;j++)if((mask>>j&1)&&(!cyclic&&j===n-1||!(mask>>(j+1)%n&1)))c++;
   if(c>r)return false;
  }
 }return true}
 function rec(){if(path.length===n){if(test())cnt++;return}
   for(let x=2;x<=n;x++)if(!used.has(x)){path.push(x);used.add(x);rec();used.delete(x);path.pop();}
 }
 rec();return cnt;
}

const table=[
  {
    "r": 1,
    "cyclic": false,
    "D": 2,
    "P": [
      0,
      1,
      1
    ],
    "Q": [
      1
    ]
  },
  {
    "r": 1,
    "cyclic": true,
    "D": 4,
    "P": [
      0,
      1,
      0,
      1
    ],
    "Q": [
      1,
      -1
    ]
  },
  {
    "r": 2,
    "cyclic": false,
    "D": 18,
    "P": [
      0,
      1,
      -1,
      1,
      3,
      2
    ],
    "Q": [
      1,
      -2,
      1
    ]
  },
  {
    "r": 2,
    "cyclic": true,
    "D": 45,
    "P": [
      0,
      1,
      -6,
      14,
      -14,
      11,
      -8,
      -12,
      8
    ],
    "Q": [
      1,
      -7,
      19,
      -25,
      16,
      -4
    ]
  },
  {
    "r": 3,
    "cyclic": false,
    "D": 582,
    "P": [
      0,
      1,
      -11,
      52,
      -136,
      217,
      -195,
      74,
      -78,
      66,
      260,
      -272,
      -32,
      32
    ],
    "Q": [
      1,
      -12,
      62,
      -180,
      321,
      -360,
      248,
      -96,
      16
    ]
  },
  {
    "r": 3,
    "cyclic": true,
    "D": 1132,
    "P": [
      0,
      1,
      -21,
      199,
      -1125,
      4229,
      -11139,
      21153,
      -29427,
      29662,
      -20530,
      12750,
      -21512,
      36852,
      -30848,
      8752,
      2816,
      -2240,
      384
    ],
    "Q": [
      1,
      -22,
      219,
      -1306,
      5205,
      -14638,
      29881,
      -44822,
      49398,
      -39500,
      22272,
      -8384,
      1888,
      -192
    ]
  }
];
for (const {r,cyclic,D,P,Q} of table){
  const d=D+1, m=d+Math.max(P.length-1,Q.length);
  const ans=enumerate(r,cyclic,Math.max(m,9));
  if(ans.states.size!==D||ans.cache.size!==D)throw Error("state count");
  const a=[0n,...ans.seq];
  for(let n=0;n<=m;n++){
    let v=0n;for(let j=0;j<Q.length&&j<=n;j++)v+=BigInt(Q[j])*a[n-j];
    if(v!==BigInt(P[n]||0))throw Error([r,cyclic,n]);
  }
  for(let n=1;n<=9;n++)
    if(a[n]!==BigInt(brute(n,r,cyclic)))throw Error(["brute",r,cyclic,n]);
}

console.log("All six rational forms and the independent small brute checks passed.");
```

### One common exponential base across all residue classes

Deleting the largest label from any valid positional circular word cannot increase interleaving, in either numeric convention. Each new positional block lifts to an old positional block by taking the same endpoints along the old circle (so the only potentially added label is the one being removed); the whole new circle can use the old whole circle. Removing the largest label from a numeric subset and compressing the numeric order cannot increase its number of runs: on the linear label path this simply shortens or deletes the last run; on the numeric circle reconnecting the predecessor and successor across the removed vertex can only preserve, merge or delete runs. This also follows by counting the two affected local transitions in the indicator word. The map back has at most n preimages for each rooted n-cycle, since the extra largest label can be inserted in at most n positional gaps. Hence N_r(n+1)≤n N_r(n).

For a nontrivial threshold, choose a residue class j attaining the largest exponential base λ_j in the preceding asymptotics, and for n in any other class advance by the fixed k with 0≤k<p to that class. Then N_r(n)≥N_r(n+k)/(n+k)^k; taking nth roots shows all residue-class exponential bases agree. Thus there is one computable λ_r=lim N_r(n)^(1/n), namely the largest spectral radius of a productive component. The polynomial degrees and leading constants can still be described on residue classes as above.
