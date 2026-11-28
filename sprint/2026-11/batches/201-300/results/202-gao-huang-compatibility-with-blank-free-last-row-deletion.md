# Gao–Huang compatibility with blank-free last-row deletion

**Source:** [Original problem](https://arxiv.org/html/2606.23876v1#S1).

**Proved in full for the genuine last-row restriction followed by its canonical weight-preserving completion.** The literal single use of Weigandt's same-size transition map is a different operation and is disproved below. The definition intended in the introduction of v1 is inconsistent if the two are identified without iteration. Count this as one question bundle, not two.

## Sources and exact scope

- Matthew J. Samuel, *A Littlewood–Richardson rule for forest polynomials via the Schubert bialgebra*, [arXiv:2606.23876v1](https://arxiv.org/html/2606.23876v1#S1), Conj. 1.3; Definition 4.1.1 and §4.3 define bounded RC graphs and Z; Definition 5.1.3 and Props. 5.1.4, 5.1.6 give the equivalent adjacent-inversion Little algorithm. A bounded k-row RC graph means both that all crosses are within those rows and that the permutation's last descent is ≤ k. It does not mean that the permutation acts on at most k wires.
- Daoji Huang, [arXiv:2010.15048](https://arxiv.org/html/2010.15048#S2), Algorithm 2, Prop. 2 and inverse part of Thm. 2, give the inverse Monk bijection.
- Yibo Gao and Daoji Huang, [arXiv:2108.11438](https://arxiv.org/html/2108.11438#S4.SS3), Thm. 4.5, identify the two Monk bijections via their weight-preserving phi.
- Gregory and Hamaker, [Lenart's Bijection via Bumpless Pipe Dreams](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v30i1p24/pdf/), Thm. 11 and Definitions 26 and 28, state this exact compatibility for the ordinary fixed-row unit-increment Little bump and forward Huang bump.
- Anna Weigandt, [arXiv:2003.07342](https://arxiv.org/html/2003.07342#S4.SS3), Lemma 4.6(3) gives the Rothe mutable region; Lemma 4.7 gives canonical weight-preserving completion of a rectangular truncation. Her actual single t is from square to the same square, see §5.1.
- Tianyi Yu, [arXiv:2407.05904](https://arxiv.org/html/2407.05904), Definition 3.2 and Lemma 3.18 refer to the rectangular tiling/top-row extraction. Compare the rectangle itself; Yu's permutation of an unfinished right boundary uses an intentionally different decreasing-tail convention, whereas restoring a usual reduced square bounded BPD uses the increasing tail as described below.
- Priority screen: the October 20 v2 of Samuel's preprint omits this conjecture and BPD discussion entirely; no public proof/disproof surfaced in exact title/statement, paper-ID, or Gao–Huang row-removal searches. The preceding Monk-compatibility results are prior inputs, not the zero-row claim.

## Precise positive theorem

Let B be a reduced square bumpless pipe dream for w in S_N, with last descent at most k, and suppose row k is blank-free. Keep the k−1 top rows exactly. Complete them to a usual reduced square bumpless pipe dream C by extending vertical boundary segments straight to the bottom and assigning the remaining bottom labels in increasing order to exits k,...,N by L-shaped pipes. Equivalently, C is the unique reduced BPD with these top k−1 rows and last descent ≤k−1. Then phi(C) = Z(phi(B)), where the RC height on the left is recorded as k−1. This is exactly the assertion for row restriction as a rectangular tiling, then stable completion; it applies for arbitrary N and k. A given rectangular bounded BPD can be recognized and used via its square completion, and adding trailing fixed pipes changes neither operation.

### Lemma: lower-row support of inverse Monk

Number rows from the top and follow BPD pipes from the bottom border (the pipe label) to the right border. Let w=v t_{d,l} cover v with l>d. For an arbitrary reduced BPD of w, apply Huang's inverse Monk with index d, viewing w as this right-side branch. Every changed tile lies on a row at least d.

Indeed, put p=v(d)=w(l), q=v(l)=w(d). The initial crossing of p and q is in a row at least d since q exits at row d and is north/east monotone. The initial uncross in the proof of Huang Thm. 2 swaps the exits and makes p the pipe at the j-corner, now exiting at row d in the almost BPD of v. In Algorithm 2 the active pipe remains this same bottom-labelled p. Before its terminal operation all its intermediate diagrams are BPDs or almost BPDs of v: min-undroops and cross-bump swaps preserve the permutation, as in Huang's cited Lemmas 2 and 4 and Prop. 2. Thus p remains wholly on rows ≥d. When the marked j-corner is (i,j), the upper edge of its min-undroop rectangle is row i−a, selected by scanning up the vertical p-segment in column j through crossings; its northeastern corner lies on p before the edit. Consequently i−a≥d, and the whole edited rectangle is in rows ≥d. Changing the marked corner to a j-corner of p is harmless; any cross-bump swap edits the current tile and another crossing on p, also of rows ≥d. A terminal swap to a genuine crossing may change the permutation but is itself in the already established supported rectangle. This proves the assertion about every tile, not just its weight.

### Lemma: on empty row d, this is exactly a downward Little bump

If row d of the input BPD is blank-free, the weight-adding forward Monk branch from a BPD of v is impossible: it would give an extra blank in row d. Therefore the inverse processes the weight-preserving branch, with preimage B' for v t_{i,d} for some i<d, which covers v. It preserves all row blank counts (Huang Prop. 2 and proof of Thm. 2). In the forward direction, Gregory–Hamaker Thm. 11 and Definitions 26, 28 identify phi(B')→phi(B) with the standard upward Little bump at the crossing for t_{i,d}: at each step increment the current generator by 1 in its existing compatible row, and if still nonreduced process the unique other removable position.

For explicit inverse verification, a deletion at the current position in every word along this bump leaves a reduced expression for the same permutation v; the other removable position inside a nonreduced intermediate yields another reduced expression for v, not necessarily the identical word. Label the positions successively updated j_1,...,j_s; when the forward process stops, deleting j_s from the resulting reduced word gives v. It is the unique such position by strong exchange, equivalently the root for w→v. Reverse unit pushes starting there exactly retrace the forward states by decreasing the same generator at each step. The intermediate word obtained after the first reversal either is the original reduced word or has the same two removable positions j_s and j_{s−1}; continue at the other. Induction reaches the original reduced word with the same rows. Thus no global shift at generator 1 is needed and the RC inverse is precisely the usual downward Little bump at the root t_{d,l} in the output word. In particular this applies to l=d+1, the elementary Samuel step.

### Finish

If w has last descent <k, the input is already the canonical square completion of its upper rectangle: Weigandt Lemma 4.6(3) fixes all rows beyond the last descent to their Rothe tiles, and Samuel's Z only drops the empty ambient row index. Otherwise set d to the current last descent (initially k) and put v=w s_d, so w=v t_{d,d+1} covers v. Apply the inverse Monk step just proved. At any stage with d≥k the weight preservation ensures row d is blank-free: row k was blank-free at the start, and rows below it (d>k) were Rothe and blank-free at the start. At every step the top k−1 rows stay unchanged. The compatible-sequence generator sum strictly decreases in each nontrivial bump, so the procedure terminates even if the last descent briefly increases, and it can terminate only with last descent <k. Samuel v1 Definition 5.1.3 and Props. 5.1.4 and 5.1.6 identify the RC side of this exact procedure (using the current last descent d as ambient row count for a nonterminal step and retaining the same cross coordinates) with Z. This is legitimate because every first-row coordinate of every cross remains <k≤d.

At the end, Weigandt Lemma 4.6(3) says the rows ≥k are the Rothe tiles of the final permutation: its Rothe diagram has no boxes there, so neither does its northwest-closed mutable region. In particular all pipes crossing the lower boundary of the preserved rectangle have extended vertically to their same columns on the bottom border. The rectangle therefore determines the output permutation at positions 1,...,k−1 by following the pipes downward to that boundary. Remaining bottom labels are ordered increasingly because the last descent is <k. Thus the permutation is uniquely determined by the rectangle, and all tiles below it are uniquely determined by the prescribed Rothe rows. This is the canonical completion C. Intertwining gives phi(C)=Z(phi(B)). The empty permutation and k=1 give the same proof with an empty top rectangle.

## The literal single Weigandt step is not that restriction

Read columns left to right and rows top to bottom. Use . for blank, H and V for straight tiles, X for crossing, L for east-to-south turn, J for north-to-west turn (following paths in reverse, from the right).

A reduced BPD B for w=31524 (last descent k=3) is:
    ...LH
    .LHXH
    LJLJL
    VLXHX
    VVVLX
Its row 3 has no blanks. It is also obtained by two simple droops from Rothe: (2,1) into (3,2) and (1,3) into (3,4). The maximal corner of w is (3,4), an upward elbow here, and w^{-1}(4)=5 and w(3)=5. Weigandt's single (5.2) edits the southeast rectangle [3,5] × [4,5], transforming its three rightmost pairs JL / HX / LX into XH / XH / VL, giving
    ...LH
    .LHXH
    LJLXH
    VLXXH
    VVVVL
for 41325, still of last descent 3. Both displayed tilings can be exact-checked by tracing right→bottom; their permutation lists above are the respective bottom labels reached by exits in rows 1 to 5, and each pipe pair crosses at most once. For independent matching to the source step, Weigandt Prop. 5.2 and Lemma 5.3 say the length-preserving possibilities are 41325 and 34125 (the two singleton pivots after w_empty =31425); only 41325 can retain all tiles outside [3,5] × [4,5], as can also be verified by exhaustively gluing its six local tiles. Its maximal corner did move left, so Weigandt's decrease in the lexicographic maximal corner is not contradicted.

True deletion and increasing-tail completion instead gives C:
    ...LH
    .LHXH
    LXHXH
    VVLXH
    VVVVL
with permutation 42135, last descent 2. Direct Gao–Huang verification: the reading pairs (row,generator) for phi(B) are (1,4),(1,2),(1,1),(2,3); successive downward adjacent bumps give permutations 32154 then 42135 and latter pairs (1,3),(1,2),(1,1),(2,2), exactly phi(C). In contrast, phi(t(B)) has pairs (1,3),(1,2),(1,1),(2,3) and cannot represent a 2-row bounded RC graph since its permutation still has descent 3. This resolves the literal reading without conflating different t conventions.


### Iterated Weigandt transition also equals the genuine deletion

For completeness, the natural repaired reading of the specific notation in v1 holds even if one insists on literally using Weigandt's map as a subroutine. Starting at B, repeatedly apply her same-square transition t **only while the current last descent is at least k**. At a nonterminal state, her maximal corner is in that last-descent row d≥k, so it is an upward elbow since all these rows have no blanks and her §5.1 says the corner is either blank or upward elbow. The edits in (5.2) are confined to its southeast rectangle, hence in rows ≥d. By Weigandt Lemma 5.3 the weight relation in the upward-elbow branch is multiplication by 1+beta(x_d ⊕ y_b). Set y=0 and take the lowest beta exponent and its coefficient: these are number of blank tiles and the monomial product of one x_r for each blank on row r. This factor has constant beta coefficient one, so both blank count and every row weight are invariant. The image branch is w_I with nonempty I by the same lemma. Lemma 5.1 gives length(w_I)=length(w)+|I|−1, which is at least length(w). Since the input is reduced, its length equals its blank count, the common count in the output is at least the output length (Weigandt Lemma 3.6), and hence equality holds and the output is reduced. In particular the weight hypotheses propagate. Its maximal corner strictly decreases in lexicographic order by the transition order used in Weigandt §5.2. The finite iteration therefore terminates with last descent <k, and the upper k−1 rows have not changed. The proved uniqueness makes its output exactly C, and hence also proves the intertwining for this precise iterated-t interpretation.

## Independent exhaustive replay

Exact runs checked every reduced BPD in each symmetric group through S7 against the direct Gao–Huang path manipulation. For each n the first count is all reduced BPDs (and every RC is hit exactly once), and the second is cases with positive last descent d and row d blank-free; each such case passes exact equality of cross coordinates after canonical completion vs the adjacent downward Little iterate. The maximal-inversion inverse Little iteration was also checked as a third identical output.

```
n        1    2    3    4     5     6       7
all      1    2    7   41   393  6080  150371
checked  0    0    1   11   136  2394   64020
```

This replay is supplemental, not used in the proof. Save the following block unchanged as a .js file and run with Node. The enumeration uses right-to-left tracing, reducedness by relative order of horizontally and vertically incoming labels, and Coxeter reduced subwords of the staircase separately. The direct phi uses paths and the actual width-two strip procedure rather than Monk moves.

```js
const buildEnum = function(){
function* bpd(n){
 const g=[],tops=[];
 function* next(r,U){
  if(r===n+1){let p=Array(n);U.forEach((x,j)=>p[x-1]=j+1);yield{p,g:g.map(a=>a.join("")),tops:tops.map(x=>x.slice())};return;}
  const v=Array(n).fill(0),row=Array(n).fill("");
  function* scan(j,H){
   if(j<0){if(H)return;g.push(row.slice());tops.push(v.slice());yield*next(r+1,v);g.pop();tops.pop();return;}
   const t=U[j];
   if(!t&&!H){row[j]=".";v[j]=0;yield*scan(j-1,0);}
   else if(H&&t){if(H<t)return;row[j]="X";v[j]=t;yield*scan(j-1,H);}
   else if(H){row[j]="H";v[j]=0;yield*scan(j-1,H);row[j]="L";v[j]=H;yield*scan(j-1,0);}
   else {row[j]="V";v[j]=t;yield*scan(j-1,0);row[j]="J";v[j]=0;yield*scan(j-1,t);}
  }
  yield*scan(n-1,r);
 }
 yield*next(1,Array(n).fill(0));
}
function rc(n){const W=[];for(let i=1;i<n;i++)for(let j=n-i;j>=1;j--)W.push([i,j,i+j-1]);
const I=Array.from({length:n},(_,i)=>i+1);let out=[];
function dfs(t,c,p){
 if(t===W.length){out.push({p,c});return;}
 dfs(t+1,c,p);
 const [i,j,a]=W[t];if(p[a-1]<p[a]){
  const q=p.slice();[q[a-1],q[a]]=[q[a],q[a-1]];dfs(t+1,[...c,[i,j,a]],q);
 }
}dfs(0,[],I);
return out;}
return{bpd,rc};};
const buildZ = function(){
const {bpd,rc}=buildEnum();
const desc=w=>w.reduce((s,x,i)=>x>w[i+1]?i+1:s,0);
function word(w,n){const p=Array.from({length:n},(_,i)=>i+1);let len=0;
 for(const a of w){if(a<1||a>=n)throw Error("bad letter "+a);len+=p[a-1]<p[a]?1:-1;
 [p[a-1],p[a]]=[p[a],p[a-1]]}
 return {p,l:len};}
function Z(x,k,n){
 const a=x.c.map(t=>t[2]), rows=x.c.map(t=>t[0]),trace=[];
 let w=x.p;
 if(desc(w)>k||rows.includes(k))throw Error("domain");
 while(desc(w)>=k){
 const d=desc(w);
 const m=[...w];[m[d-1],m[d]]=[m[d],m[d-1]];
 let p=a.findIndex((_,j)=>word(a.filter((_,i)=>i!==j),n).p.join(",")===m.join(","));
 if(p<0)throw Error("no index");
 const orig=p;
 let fp=0;
 while(true){
   if(a[p]>1)a[p]--;else for(let j=0;j<a.length;j++)if(j!==p)a[j]++;
   const {p:out,l}=word(a,n);
   if(l===a.length){trace.push({input:w,orig,a:a.slice(),out}); w=out;break;}
   const cand=a.flatMap((_,j)=>j!==p&&word(a.filter((_,i)=>i!==j),n).l===a.length-1?[j]:[]);
   if(cand.length!==1)throw Error(JSON.stringify({msg:"not unique",a,p,cand,R:x,trace}));
   p=cand[0];
   if(++fp>100)throw Error("inner loop");
 }
 if(trace.length>n*n)throw Error("outer loop");
 }
 const c=a.map((x,i)=>[rows[i],x-rows[i]+1,x]);
 if(c.some((x,i)=>x[1]<1||i>0&&c[i-1][0]===x[0]&&c[i-1][1]<=x[1]))throw Error(JSON.stringify({msg:"not an RC",x,trace,c}));
 return {p:w,c,trace};
}
function t(B,k){
 const w=Array.from({length:B.p.length},(_,i)=>0);
 B.tops[k-2]?.forEach((a,j)=>{if(a)w[a-1]=j+1;});
 const unused=Array.from({length:w.length},(_,i)=>i+1).filter(j=>!w.includes(j));
 for(let j=0;j<unused.length;j++)w[k-1+j]=unused[j];
 return w;
}
const weight=(d,n)=>Array.from({length:n},(_,i)=>d.c.filter(x=>x[0]===i+1).length).join(',');
const bweight=B=>B.g.map(x=>[...x].filter(x=>x===".").length).join(",");
return{bpd,rc,Z,t,desc,word,weight,bweight};
};
const buildZMax = function(){
const {bpd,rc}=buildEnum();
const desc=w=>w.reduce((s,x,i)=>x>w[i+1]?i+1:s,0);
function word(w,n){const p=Array.from({length:n},(_,i)=>i+1);let len=0;
 for(const a of w){if(a<1||a>=n)throw Error("bad letter "+a);len+=p[a-1]<p[a]?1:-1;
 [p[a-1],p[a]]=[p[a],p[a-1]]}
 return {p,l:len};}
function Z(x,k,n){
 const a=x.c.map(t=>t[2]), rows=x.c.map(t=>t[0]),trace=[];
 let w=x.p;
 if(desc(w)>k||rows.includes(k))throw Error("domain");
 while(desc(w)>=k){
 const d=desc(w), last=w.findLastIndex((x,i)=>i>=d&&x<w[d-1]);
 const m=[...w];[m[d-1],m[last]]=[m[last],m[d-1]];
 let p=a.findIndex((_,j)=>word(a.filter((_,i)=>i!==j),n).p.join(",")===m.join(","));
 if(p<0)throw Error("no index");
 const orig=p;
 let fp=0;
 while(true){
   if(a[p]>1)a[p]--;else for(let j=0;j<a.length;j++)if(j!==p)a[j]++;
   const {p:out,l}=word(a,n);
   if(l===a.length){trace.push({input:w,orig,a:a.slice(),out}); w=out;break;}
   const cand=a.flatMap((_,j)=>j!==p&&word(a.filter((_,i)=>i!==j),n).l===a.length-1?[j]:[]);
   if(cand.length!==1)throw Error(JSON.stringify({msg:"not unique",a,p,cand,R:x,trace}));
   p=cand[0];
   if(++fp>100)throw Error("inner loop");
 }
 if(trace.length>n*n)throw Error("outer loop");
 }
 const c=a.map((x,i)=>[rows[i],x-rows[i]+1,x]);
 if(c.some((x,i)=>x[1]<1||i>0&&c[i-1][0]===x[0]&&c[i-1][1]<=x[1]))throw Error(JSON.stringify({msg:"not an RC",x,trace,c}));
 return {p:w,c,trace};
}
function t(B,k){
 const w=Array.from({length:B.p.length},(_,i)=>0);
 B.tops[k-2]?.forEach((a,j)=>{if(a)w[a-1]=j+1;});
 const unused=Array.from({length:w.length},(_,i)=>i+1).filter(j=>!w.includes(j));
 for(let j=0;j<unused.length;j++)w[k-1+j]=unused[j];
 return w;
}
const weight=(d,n)=>Array.from({length:n},(_,i)=>d.c.filter(x=>x[0]===i+1).length).join(',');
const bweight=B=>B.g.map(x=>[...x].filter(x=>x===".").length).join(",");
return{bpd,rc,Z,t,desc,word,weight,bweight};
};
const buildPhi = function(){
const z=buildZ();
function phi(B, wantTrace=false){
 const n=B.g.length,S=n+2, id=(r,c)=>r*S+c;
 const P=[];
 for(let i=1;i<=n;i++){let r=i,c=n,pre=id(r,n+1),p=[pre];
  while(r<=n){
    const t=B.g[r-1][c-1],v=id(r,c),hor=pre-v===1;
    p.push(v);pre=v;
    if(hor){if(t==="L")r++;else if(t==="X"||t==="H")c--;else throw Error("trace horizontal "+t);}
    else {if(t==="J")c--;else if(t==="X"||t==="V")r++;else throw Error("trace vertical "+t);}
  }
  p.push(id(r,c));P.push(p);
 }
 const row=x=>Math.floor(x/S),col=x=>x%S;
 const type=(p,i)=>{const v=p[i],before=p[i-1]-v,after=p[i+1]-v;
  if(before===1&&after===-1)return "H";
  if(before===1&&after===S)return "L";
  if(before===-S&&after===-1)return "J";
  if(before===-S&&after===S)return "V";
  throw Error(JSON.stringify({type:"illegal",p,i,before,after}));
 };
 function D(){
  const M=new Map();
  for(let k=0;k<n;k++){const p=P[k];for(let i=1;i<p.length-1;i++){
   const x=p[i],s=type(p,i);if(!M.has(x))M.set(x,{t:s,k:[k]});
   else{const y=M.get(x);if(!((s==="H"&&y.t==="V")||(s==="V"&&y.t==="H")))throw Error(JSON.stringify({bad:"overlap",B,x,y,s,k}));
    y.t="X";y.k.push(k);}
  }}return M;
 }
 const loc=(p,x)=>p.indexOf(x);
 const rect=(k,r,c,bottom,droop)=>{
  const p=P[k],ne=id(r,c+1),sw=id(bottom,c);
  const ia=loc(p,ne),ib=loc(p,sw);
  if(ia<0||ib<0||ib<=ia)throw Error(JSON.stringify({bad:"rect",p,k,r,c,bottom,droop,ia,ib,B}));
  const between=[];
  if(droop){for(let rr=r+1;rr<=bottom;rr++)between.push(id(rr,c+1));}
  else{for(let rr=r;rr<bottom;rr++)between.push(id(rr,c));}
  P[k]=[...p.slice(0,ia+1),...between,...p.slice(ib)];
 };
 const crossC=[];
 const trace=[];
 let iterations=0;
 while(true){
  let M=D(),rr=-1,cc=-1;
  for(let r=1;r<=n;r++){for(let c=n;c>=1;c--)if(!M.has(id(r,c))){rr=r;cc=c;break;}if(rr>=0)break;}
  if(rr<0)break;
  const poprow=rr;
  while(true){
   if(++iterations>n*n*n)throw Error("loops");
   while(!M.has(id(rr,cc+1))&&cc<n)cc++;
   const ne=id(rr,cc+1), k=M.get(ne)?.k[0];
   if(k===undefined||M.get(ne).k.length!==1)throw Error(JSON.stringify({bad:"ne",B,rr,cc,ne,k,t:M.get(ne)}));
   const p=P[k], end=col(p.at(-1)), isfinal=end===cc+1;
   let rq, other=-1;
   if(isfinal){
    other=P.findIndex(y=>col(y.at(-1))===cc);
    const cx=p.find(x=>col(x)===cc+1&&row(x)>rr&&loc(P[other],x)>=0);
    if(cx===undefined)throw Error(JSON.stringify({bad:"no final cross",B,rr,cc,k,other,p,ph:P[other]}));
    rq=row(cx);
   }else{
    const cx=p.find((x,i)=>row(x)>rr&&col(x)===cc+1&&i<p.length-1&&type(p,i)==="J");
    if(cx===undefined)throw Error(JSON.stringify({bad:"no J",B,p,k,rr,cc,end}));
    rq=row(cx);
   }
   const shifts=[];
   for(let z=rr+1;z<rq;z++){
    const E=M.get(id(z,cc+1)),W=M.get(id(z,cc));
    if(E?.t!=="X"||!E.k.includes(k)||W?.t!=="L")continue;
    const q=E.k.find(i=>i!==k);if(W.k[0]!==q)continue;
    const a=P[q],cx=a.find((x,i)=>row(x)>z&&row(x)<rq&&col(x)===cc&&i<a.length-1&&type(a,i)==="J");
    if(cx===undefined)throw Error(JSON.stringify({bad:"no shifting J",B,p,rr,cc,k,q,z,rq,a}));
    shifts.push([q,z,row(cx)]);
   }
   if(isfinal){
    const x=id(rq,cc+1), ia=loc(P[k],x), ib=loc(P[other],x), aa=P[k],bb=P[other];
    P[k]=[...aa.slice(0,ia+1),...bb.slice(ib+1)];
    P[other]=[...bb.slice(0,ib+1),...aa.slice(ia+1)];
   }
   for(const [q,z,zp] of shifts) rect(q,z,cc,zp,true);
   rect(k,rr,cc,rq,false);
   M=D();if(wantTrace)trace.push({rr,cc,rq,k,other,shifts,isfinal,g:Array.from({length:n},(_,r)=>Array.from({length:n},(_,c)=>M.get(id(r+1,c+1))?.t??".").join(""))});
   if(isfinal){crossC.push([poprow,cc-poprow+1,cc]);break;}
   rr=rq;cc++;
  }
 }
 return {p:z.word(crossC.map(a=>a[2]),n).p,c:crossC,trace};
}
function trunc(B,k){
 const w=z.t(B,k), n=B.g.length,g=B.g.slice(0,k-1), used=new Set(w.slice(0,k-1));
 for(let j=k-1;j<n;j++){const a=w[j];g.push(Array.from({length:n},(_,i)=>i+1===a?"L":i+1<a?"V":used.has(i+1)?"X":"H").join(""));used.add(a);}
 return {g,p:w};
}
return{...z,phi,trunc};
};
const {bpd, rc, Z, desc, phi, trunc}=buildPhi();
const {Z:Zmax}=buildZMax();
for(let n=1;n<=7;n++){
  const pd=new Set(rc(n).map(R=>JSON.stringify(R.c)));
  let ck=0,all=0;
  for(const B of bpd(n)){
    const R=phi(B), key=JSON.stringify(R.c);
    if(!pd.delete(key)||String(R.p)!==String(B.p))throw Error("Gao-Huang mismatch: "+n+" "+key);
    all++;
    const k=desc(B.p);
    if(k<1||B.g[k-1].includes('.'))continue;
    ck++;
    const A=Z(R,k,n),V=Zmax(R,k,n),T=phi(trunc(B,k));
    if(JSON.stringify(A.c)!==JSON.stringify(T.c)||JSON.stringify(V.c)!==JSON.stringify(A.c))
      throw Error("Conjecture mismatch: "+n+" "+key+" "+JSON.stringify({A,V,T}));
  }
  if(pd.size)throw Error("Missing ordinary pipe dreams");
  console.log({n,all,ck});
}
```
