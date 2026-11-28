# Exact blocking-lighthouse minima on 4×4 and 5×5 and related grids

**Source:** [Original problem](https://mathoverflow.net/questions/508108/covering-an-n-times-n-lattice-by-mutually-nonparallel-blocking-rays-from-sel).

**Certified result:** on the 5×5 grid the minimum is **10** with opposite directions distinct and **15** with opposite directions identified. The same exact program gives 4×4 minima 8 and 11, respectively. On a 3×3 grid the corresponding values are 6 and 7; on 2×2 they are 4 and infeasible. The original question author's informal oriented 5×5 and 4×4 figures 16 and 10 are not minima under the stated rules. The 6×6 minimum is **12** with oriented directions and **18** with unoriented directions.

[Root4116, MathOverflow 508108](https://mathoverflow.net/questions/508108/covering-an-n-times-n-lattice-by-mutually-nonparallel-blocking-rays-from-sel) specifies one segment beam per lighthouse, no self illumination, the first lighthouse hit stops a beam, all grid points must be illuminated, and direction uniqueness. The author's comments expressly distinguish oriented (opposite directions allowed) and unoriented (opposite directions also forbidden), and state uncertainty over the 5×5 and 6×6 estimates. The newer [answer in the same thread](https://mathoverflow.net/questions/508108/covering-an-n-times-n-lattice-by-mutually-nonparallel-blocking-rays-from-sel) establishes oriented Θ(n²), not these exact finite values. Exact-title and targeted searches located no prior exact answers for the 5×5 cases. This is one small-grid result, not a general function formula or asymptotic novelty.

## Reduction and completeness of exact search

If there are k lighthouses, each of their k beams illuminates at most one lighthouse, namely its first lighthouse different from its own start. Since all k lighthouses need illumination, every beam actually terminates at a lighthouse and the k endpoints are distinct. This uses the same incidence observation as the existing Θ(n²) answer; replacing a nominal target beyond the first block by the actual endpoint changes nothing. Thus the selected arcs form a directed permutation of the lighthouse set, with no loop.

Each board corner is a lighthouse because it cannot lie strictly between two board points. More generally, a nonlighthouse on a board edge can be illuminated only by a segment along that edge: the board edge is supported by a line, and a strict interior point of a segment on that line forces both endpoints to lie on the line. Consequently a maximal consecutive absence run on either horizontal side uses one horizontal orientation and no valid beam covers two runs separated by a lighthouse. Across the pair of horizontal sides there are at most 2 runs when opposite orientations differ and at most 1 when they coincide; the vertical pair is analogous. These are necessary pruning conditions, not sufficient claims.

The exact replay enumerates every absent set of the tested exact cardinality n²−k satisfying the corner and absence-run conditions. Interior sites have no initial restrictions. For fixed lighthouse set L, enumerate every pair a,b∈L with a≠b and no intermediate lighthouse. The standard gcd of the displacement enumerates all and only intermediate lattice points and gives the primitive direction. In the unoriented case canonicalize direction sign by choosing its first nonzero comparison according to positive y, then positive x if y=0. A selected set of arcs is constrained to use each source, destination, and direction at most once, and to cover all missing vertices by arc interiors. The search first picks an uncovered nonlighthouse and branches on every still compatible arc covering it; after all nonlighthouses are covered it branches on any unassigned source or destination, using all still available incident arcs. Both branching stages are logically exhaustive: every feasible completion must contain at least one choice for the selected mandatory constraint. With all used sources and destinations equal to L, every lighthouse has incoming and all nonlighthouses are covered, so the result is feasible. The code prunes only zero-choice branches. Every k below each optimum is checked separately: adding lighthouses need not preserve feasibility, and no monotonicity is used.

## Explicit 5×5 witnesses

Number the board sites 0 through 24 by index i=x+5y, with zero-based x,y. A pair a→b is the actual beam segment. All listed sites not appearing as sources are illuminated as interior sites. A direct gcd check and incoming endpoint check verifies the witnesses irrespective of any search implementation.

**Oriented, 10 lighthouses:**
```
0→3, 22→20, 24→0, 3→15, 20→4, 15→5, 4→22, 9→24, 5→23, 23→9
```
Ordered common sources sorted: 0,3,4,5,9,15,20,22,23,24. The primitive directed bearings are (1,0), (−1,0), (−1,−1), (−1,1), (1,−1), (0,−1), (−1,2), (0,1), (1,1), (1,−3), in the printed order. The union of the valid arc interiors is exactly the complement of the source set.

**Unoriented, 15 lighthouses:**
```
0→15, 4→20, 20→2, 15→19, 14→0, 2→24, 19→21, 21→4, 1→14, 23→6, 9→23, 24→1, 3→9, 22→3, 6→22
```
The normalized directions in the printed order are (0,1), (−1,1), (−1,2), (1,0), (2,1), (1,2), (−3,1), (−3,4), (3,2), (2,3), (−1,3), (3,4), (1,1), (−1,4), (1,3); all distinct. Interior set is {5,7,8,10,11,12,13,16,17,18}, exactly the complement of the source set.

## Search replay and checks

The code below runs standard modern JavaScript (BigInt supported), no libraries. Function solve5 is the original fast 32-bit replay for grids through n=5; solveB is a larger-grid replay with exact BigInt board masks (only intended here through n=6). Direction masks are BigInt in both. Results include counts of all enumerated candidate boards, those passing the individual interior-existence filter, and recursive calls. Stopping early is used only after a constructive witness; all smaller k run to exhaustion.

Observed 5×5 exact exhaustive triples (boards, quick pass, recursive calls):
```
oriented   k=4  (1,0,0)       k=5  (17,0,0)      k=6  (144,0,0)
           k=7  (804,16,110)  k=8  (3308,344,2466) k=9 (10636,2972,22346)
unoriented k=4..9 no admissible boundary-and-cardinality pattern
           k=10 (4,4,22)      k=11 (52,52,310)    k=12 (328,328,2114)
           k=13 (1324,1324,9574)                 k=14 (3800,3800,34650)
```

```javascript

function game(n,orient){
 let N=n*n,dirs=[],di=new Map,arcs=[];
 const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
 for(let a=0;a<N;a++)for(let b=0;b<N;b++)if(a!==b){
  let dx=b%n-a%n,dy=(b/n|0)-(a/n|0),t=gcd(dx,dy);
  let vx=dx/t,vy=dy/t;
  if(!orient&&(vy<0||(!vy&&vx<0))){vx=-vx;vy=-vy;}
  let p=vx+','+vy;if(!di.has(p)){di.set(p,dirs.length);dirs.push([vx,vy]);}
  let d=di.get(p),m=0n, pts=[];for(let j=1;j<t;j++){const x=a+j*(dx/t+n*dy/t);m|=1n<<BigInt(x);pts.push(x);}
  arcs.push({a,b,d,p,mask:m,pts,t});
 }
 return {N,n,dirs,arcs};
}


function solve5(n,orient,K,doAll=false){
 const {N,arcs,dirs}=game(n,orient),ALL=(1<<N)-1;
 const to=Array.from({length:N},()=>[]),from=to.map(()=>[]),cover=to.map(()=>[]);
 const fr=arcs.map(e=>({...e,am:1<<e.a,bm:1<<e.b,dm:1n<<BigInt(e.d),M:Number(e.mask)}));
 for(let e of fr){from[e.a].push(e);to[e.b].push(e);for(let j of e.pts)cover[j].push(e);}
 const count=(x)=>{let k=0;while(x){x&=x-1;k++;}return k;};
 const bpos=[...Array(n-2)].map((_,i)=>i+1);
 const rows=[bpos,bpos.map(x=>x+n*(n-1))],cols=[bpos.map(x=>x*n),bpos.map(x=>x*n+n-1)];
 const inner=[];for(let i=1;i<n-1;i++)for(let j=1;j<n-1;j++)inner.push(i*n+j);
 let corner=1|(1<<(n-1))|(1<<(n*(n-1)))|(1<<(N-1));
 function pair([A,B]){
  const bs=[];
  for(let i=0;i<(1<<(2*n-4));i++){
   let z=0,p=0,k=0;
   for(let j=0;j<2*n-4;j++){
    if(j===n-2)p=0;
    let b=i>>j&1;
    if(b){k++;if(!p)z++;}
    p=b;
   }
   if(z>(orient?2:1))continue;
   let mask=0,j=0;for(let x of [...A,...B]){if(i>>j++&1)mask|=1<<x;}
   bs.push([mask,k]);
  }
  return bs;
 }
 const RR=pair(rows),CC=pair(cols),innerBy=Array.from({length:inner.length+1},()=>[]);
 for(let m=0;m<(1<<inner.length);m++){let x=0;for(let i=0;i<inner.length;i++)if(m>>i&1)x|=1<<inner[i];innerBy[count(m)].push(x);}
 let calls=0, boards=0,quick=0, found=[];
 function trial(off){
  boards++;
  let L=ALL^off, obs=[], U=off,nL=0;
  const admiss=e=>(e.am&L)&&(e.bm&L)&&!(e.M&L);
  for(let z=off;z;z&=z-1){
   let i=31-Math.clz32(z&-z);
   let cs=cover[i].filter(admiss);
   if(!cs.length)return;
   obs.push([i,cs]);
  }
  quick++;
  // Data for closure; initialized only once a large-arc selection covers the board.
  let out=null,inn=null;
  function vfrom(x){
   if(!out){
    out=from.map(es=>es.filter(admiss));inn=to.map(es=>es.filter(admiss));
   }
   return (x>=0)?out[x]:inn[~x];
  }
  const sol=[];
  const M=[];
  for(let x=L;x;x&=x-1)M.push(31-Math.clz32(x&-x));
  function rec(C,S,T,D){
   calls++;
   let choices=null;
   if((off^C)!==0){
    for(let [i,B] of obs)if(!(C&(1<<i))){
     let list=[];
     for(let e of B)if(!(S&e.am)&&!(T&e.bm)&&!(D&e.dm))list.push(e);
     if(!list.length)return false;
     if(!choices||list.length<choices.length){choices=list;if(list.length===1)break;}
    }
   }else{
    if(S===L&&T===L)return true;
    for(let i of M){
     if(!(S&(1<<i))){
      let list=[];for(let e of vfrom(i))if(!(T&e.bm)&&!(D&e.dm))list.push(e);
      if(!list.length)return false;
      if(!choices||list.length<choices.length){choices=list;if(list.length===1)break;}
     }
     if(!(T&(1<<i))){
      let list=[];for(let e of vfrom(~i))if(!(S&e.am)&&!(D&e.dm))list.push(e);
      if(!list.length)return false;
      if(!choices||list.length<choices.length){choices=list;if(list.length===1)break;}
     }
    }
   }
   for(let e of choices){sol.push(e);if(rec(C|e.M,S|e.am,T|e.bm,D|e.dm))return true;sol.pop();}
   return false;
  }
  if(rec(0,0,0,0n)){found=sol.map(e=>[e.a,e.b,e.p,e.pts]);return found;}
 }
 for(let [r,cr] of RR)for(let [c,cc] of CC){
   let need=N-K-cr-cc, Q=innerBy[need];if(!Q)continue;
   for(let in0 of Q){
    let off=r|c|in0;
    let a=trial(off);if(a&&!doAll)return {n,orient,K,found:a,boards,quick,calls};
   }
 }
 return {n,orient,K,found,boards,quick,calls};
}


function solveB(n,orient,K,doAll=false){
 const {N,arcs,dirs}=game(n,orient),ALL=(1n<<BigInt(N))-1n, one=(x)=>1n<<BigInt(x), index=(z)=>{let x=Number(z&-z);return x>=2**32?32+(31-Math.clz32(x/2**32)):31-Math.clz32(x);};
 const to=Array.from({length:N},()=>[]),from=to.map(()=>[]),cover=to.map(()=>[]);
 const fr=arcs.map(e=>({...e,am:one(e.a),bm:one(e.b),dm:1n<<BigInt(e.d),M:e.mask}));
 for(let e of fr){from[e.a].push(e);to[e.b].push(e);for(let j of e.pts)cover[j].push(e);}
 const count=(x)=>{let k=0;while(x){x&=x-1;k++;}return k;};
 const bpos=[...Array(n-2)].map((_,i)=>i+1);
 const rows=[bpos,bpos.map(x=>x+n*(n-1))],cols=[bpos.map(x=>x*n),bpos.map(x=>x*n+n-1)];
 const inner=[];for(let i=1;i<n-1;i++)for(let j=1;j<n-1;j++)inner.push(i*n+j);

 function pair([A,B]){
  const bs=[];
  for(let i=0;i<(1<<(2*n-4));i++){
   let z=0,p=0,k=0;
   for(let j=0;j<2*n-4;j++){
    if(j===n-2)p=0;
    let b=i>>j&1;
    if(b){k++;if(!p)z++;}
    p=b;
   }
   if(z>(orient?2:1))continue;
   let mask=0n,j=0;for(let x of [...A,...B]){if(i>>j++&1)mask|=one(x);}
   bs.push([mask,k]);
  }
  return bs;
 }
 const RR=pair(rows),CC=pair(cols),innerBy=Array.from({length:inner.length+1},()=>[]);
 for(let m=0;m<(1<<inner.length);m++){let x=0n;for(let i=0;i<inner.length;i++)if(m>>i&1)x|=one(inner[i]);innerBy[count(m)].push(x);}
 let calls=0, boards=0,quick=0, found=[];
 function trial(off){
  boards++;
  let L=ALL^off, obs=[], U=off,nL=0;
  const admiss=e=>(e.am&L)&&(e.bm&L)&&!(e.M&L);
  for(let z=off;z;z&=z-1n){
   let i=index(z);
   let cs=cover[i].filter(admiss);
   if(!cs.length)return;
   obs.push([i,cs]);
  }
  quick++;
  // Data for closure; initialized only once a large-arc selection covers the board.
  let out=null,inn=null;
  function vfrom(x){
   if(!out){
    out=from.map(es=>es.filter(admiss));inn=to.map(es=>es.filter(admiss));
   }
   return (x>=0)?out[x]:inn[~x];
  }
  const sol=[];
  const M=[];
  for(let x=L;x;x&=x-1n)M.push(index(x));
  function rec(C,S,T,D){
   calls++;
   let choices=null;
   if((off^C)!==0n){
    for(let [i,B] of obs)if(!(C&one(i))){
     let list=[];
     for(let e of B)if(!(S&e.am)&&!(T&e.bm)&&!(D&e.dm))list.push(e);
     if(!list.length)return false;
     if(!choices||list.length<choices.length){choices=list;if(list.length===1)break;}
    }
   }else{
    if(S===L&&T===L)return true;
    for(let i of M){
     if(!(S&one(i))){
      let list=[];for(let e of vfrom(i))if(!(T&e.bm)&&!(D&e.dm))list.push(e);
      if(!list.length)return false;
      if(!choices||list.length<choices.length){choices=list;if(list.length===1)break;}
     }
     if(!(T&one(i))){
      let list=[];for(let e of vfrom(~i))if(!(S&e.am)&&!(D&e.dm))list.push(e);
      if(!list.length)return false;
      if(!choices||list.length<choices.length){choices=list;if(list.length===1)break;}
     }
    }
   }
   for(let e of choices){sol.push(e);if(rec(C|e.M,S|e.am,T|e.bm,D|e.dm))return true;sol.pop();}
   return false;
  }
  if(rec(0n,0n,0n,0n)){found=sol.map(e=>[e.a,e.b,e.p,e.pts]);return found;}
 }
 for(let [r,cr] of RR)for(let [c,cc] of CC){
   let need=N-K-cr-cc, Q=innerBy[need];if(!Q)continue;
   for(let in0 of Q){
    let off=r|c|in0;
    let a=trial(off);if(a&&!doAll)return {n,orient,K,found:a,boards,quick,calls};
   }
 }
 return {n,orient,K,found,boards,quick,calls};
}

for (const n of [2,3,4,5,6]) for (const orient of [true,false]) {
 for (let k=4;k<=n*n;k++) {
  const r=n<=5?solve5(n,orient,k):solveB(n,orient,k);
  console.log(JSON.stringify(r));
  if(r.found.length)break;
 }
}
// Optional larger replay: solveB(6, true, k) and solveB(6, false, k).
```

## Exact 6×6 results

Number indices i=x+6y, 0 through 35, with zero-based coordinates.

**Oriented optimum 12, witness:**
```
1→4, 29→1, 0→35, 30→0, 11→29, 5→30, 13→5, 31→11, 35→19, 34→31, 4→13, 19→34
```
Exact exhaustive lower-bound triples (boards, geometric quick pass, recursive calls):
```
k=4  (1,0,0)            k=5  (24,0,0)        k=6  (284,0,0)
k=7  (2216,0,0)         k=8  (12854,13,85)   k=9  (59192,460,3158)
k=10 (225484,7200,54026) k=11 (730584,64640,524626)
```
The search stops at its 249845th candidate set for k=12 (40510 quick-pass; 341318 calls).

**Unoriented optimum 18, witness:**
```
0→4, 35→0, 4→12, 11→35, 5→30, 27→5, 6→32, 34→18, 9→34, 33→6, 22→24, 31→22, 13→33, 24→11, 18→27, 12→31, 30→13, 32→9
```
Exact exhaustive lower-bound triples:
```
k<12  no candidate pattern
k=12  (4,0,0)            k=13 (80,12,60)        k=14 (776,236,1238)
k=15  (4880,2204,11798)  k=16 (22424,13124,72720) k=17 (80360,56268,331764)
```
The search stops at its 33690th candidate set for k=18 (28410 quick-pass; 216033 calls). Both witnesses were checked independently by rebuilding displacement gcds, primitive directions, the entire missing-interior sets, and the distinct incoming endpoint sets.
