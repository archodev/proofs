# Exact pointwise minima for closed factors in the Fibonacci word

**Primary source:** [original statement](https://arxiv.org/html/2605.19535#S5).

**Scope:** Conj. 5.2: exact minimum over every prescribed Fibonacci factor length, with explicit piecewise formulas, witnesses and precise empty-word/indexing conventions.

**Replay:** [015-verify-motif-envelope.js](../replay/015-verify-motif-envelope.js). Code blocks below are kept with their original proofs; see the proof for dependencies and arguments.

**Status: proved**, subject to ordinary independent review of the stated finite exact certificate. This is pointwise at every factor length, not merely recognition of the limiting closed-rich constant or agreement through a numerical cutoff. Source: [Maity–Puzynina, *Bounds on the closed-rich constant of infinite words*, arXiv:2605.19535v1, Conjecture 5.2](https://arxiv.org/html/2605.19535#S5). The [earlier proof of the closed-richness constant](006-fibonacci-closed-rich.md) develops the rectangle/motif framework and is independent of Conjecture 5.2.

## Statement and indexing

Let \(f\) be the Fibonacci fixed point \(L\mapsto LS,\ S\mapsto L\), with \(F_{-1}=F_0=1,F_1=2,F_2=3\) in the paper's indexing. Let \(M_n^\circ\) be the minimum count of distinct **nonempty** closed factors among its length-\(n\) factors, \(M_0^\circ=0\). Then \(M_n^\circ=n\) for \(0\le n\le5\). For \(n\ge6\) put \(N=n+2\), choose \(j\ge4\) with \(F_j\le N<F_{j+1}\), and put \(p=F_{j-4}\), \(q=F_{j-3}\). Thus \(F_j=2p+3q\) and \(F_{j+1}=3p+5q\). The minimum is:
\[
\begin{array}{c|c}
N\text{ interval}&M_n^\circ\\ \hline
[2p+3q,3p+3q]&pN-2p^2-pq+q^2\\
[3p+3q,2p+4q]&(p+q)(N-2(p+q))\\
[2p+4q,2p+5q]&q(N-2q)\\
[2p+5q,3p+5q]&(p+2q)N-2p^2-7pq-7q^2
\end{array}
\]
Shared endpoints agree. At each interval there is a fixed local gap motif, independent of \(p,q,N\), that realizes the minimum at a base occurrence start.

These values imply the intended four initial ones, followed by exactly the printed blocks of increments, for \(m=0,1,\ldots\):
\[
F_m^{[F_m]},\quad F_{m+2}^{[F_{m-1}]},\quad F_m^{[F_m]},\quad F_{m+2}^{[F_{m-1}]},
\]
where bracketed superscripts are **repetition counts**, not exponentiation. To see this algebraically, block \(m\) starts after length \(2F_{m+2}-2\); put \(u=F_m\), \(v=F_{m+1}\). The two increment pairs have total length \(2v\), and their combined addition to the minimum is \(2(u^2+(v-u)(u+v))=2v^2\). Summing the Fibonacci squares from \(M_4^\circ=4\) gives value \(2uv\) at the start of that block. With \(m=j-4\), block \(m\) starts at shifted length \(N=2p+2q\); its second half forms the first two intervals in the table. The first half of block \(m+1\) forms the last two intervals. The formula therefore matches all the designated slopes and their starting values, including \(m=0\) once the values at \(n\le5\) are supplied.

There is **no counterexample from the small-index product** when read with the stated \(F_{-1}=F_0=1\); its first block is literally \(1,3,1,3\). The paper explicitly counts the empty word (see the explanation following the inequality in its §3 bound), so its \(M_n=M_n^\circ+1\) for every \(n\ge0\), including \(M_0=1\). All first differences are the same. Its computational predicate tracking nonempty closed factors and its table can otherwise look offset by one. For instance, direct counts give \(M_{12}^\circ=23\), so the displayed table's 24 is correct.

## Exact reduction to an envelope of eight rectangle-union areas

We use the classification of closed factors in [Parshina–Zamboni, *Open and closed factors in Arnoux–Rauzy words*, §2, Lemmas 2.3–2.6](https://arxiv.org/pdf/1810.05472). For Fibonacci's Sturmian alphabet, index bispecial factors as \(B_1=\epsilon\), \(B_2=L\), etc. Each successive bispecial is a complete first return to the previous one. Its two first returns are distinguished by the next letter after the initial bispecial. A closed factor other than a letter has a frontier, its longest border, belonging to the shortest bispecial which contains it. The frontiers at level \(k\) are exactly the factors containing the unique core of \(B_k=X S X^R\); their left/right trimming budgets are each \(|X|=p_k-1\), where \(p_k\) is the shorter return length after accounting for the shared bispecial. For each first-return type, the trimming pairs \((\ell,r)\), \(0\le\ell,r<p_k\), are a bijection onto the distinct closed factors of that type. Different return types and levels are disjoint.

For clarity the gap sequence and the occurrence-level use of this classification are justified here. The \(L\)'s are the substitution block starts; their gaps are 1 or 2 with the same Fibonacci-type sequence after naming the short and long gaps. Inductively, if the gap word at \(B_k\) is Fibonacci with long/small \(L,S\), the short return cannot be right special because every S is followed by L. The next letter after the final copy of the bispecial in that short return is determined by the long return which then starts. Therefore the next bispecial is the long return, and its starts are the L positions. Retaining them changes a short/long gap pair \((p_k,q_k)\) to \((q_k,p_k+q_k)\) and induces the same type sequence. This proves \(p_k=F_{k-2},q_k=F_{k-1}\), \(|B_k|=p_k+q_k-2\), initially for \(k=2\).

Every occurrence of a trimmed closed factor extends at its prescribed offsets to the canonical return. Indeed its frontier is uni-occurrent in \(B_k\). Every partial right extension inside \(B_k\) that ends before \(B_k\)'s end is not a suffix of \(B_k\), by uniqueness of the frontier occurrence. The unique right-special factor of its length is \(B_k\)'s suffix, so the next letter is forced. The symmetric argument forces the left extension. Apply to the two border occurrences. No intervening \(B_k\) can appear, since it would yield an internal occurrence of the frontier. Since the word is uniformly recurrent, all windows may be located far enough from its beginning that the indicated contexts exist.

In a window \([x,y-2)\) with \(N=y-x=n+2\), fix a return class whose trimming budget is \(a=p_k\). Write \(b=|R|+2\), so this is \(2p_k+q_k\) or \(p_k+2q_k\). A return beginning at \(t\) permits exactly the integer trim pairs with lower bounds \(\ell\ge x-t\) and \(r\ge t+b-y\). Counting their unit squares gives the union of rectangles
\[
[\max(0,x-t),a]\times[\max(0,t+b-y),a].
\]
If \(U_t=(a-\max(0,x-t))_+\) and \(V_t=(a-\max(0,t+b-y))_+\), increasing starting positions have \(U_t\) nondecreasing and \(V_t\) nonincreasing. The union area is therefore \(\sum (U_t-U_{\mathrm{prev}})V_t\), starting at \(U_{\mathrm{prev}}=0\). The same expression gives a continuous homogeneous area for real variables.

With \(F_j\le N\le F_{j+1}\) we have \(F_j-2\le n\le F_{j+1}-2\). At levels \(k\ge j+2\) the shortest possible trimmed return has length \(q_k\ge F_{j+1}\), so none contributes. At levels \(k\le j-3\), the two full returns are guaranteed in each window: the gap word has neither SS nor LLL, so its short/long-return start gaps are at most \(p_k+2q_k,p_k+q_k\), respectively. Adding maximum start gap minus one to either full length yields at most \(3F_k-3\le F_j-2\). Both letters occur as well. Their total contribution is \(2+2\sum_{k=2}^{j-3}F_{k-2}^2=2p(q-p)\) by the Fibonacci squares identity (this also holds at \(j=4\), when the level sum is empty).

Thus only four levels \(k=j-2,j-1,j,j+1\) remain, initialized with \((p,q)\). Pick the last lowest-level start at or before the window's left position as anchor 0, so \(x\in[0,g)\), \(g\) its next gap. Use a Fibonacci motif of 48 gap letters with 10 before and 38 after this anchor. Its possibilities are exactly the 49 Fibonacci gap factors of that length, since a computed substitution prefix contains 49 and Sturmian factor complexity is \(49\). This context suffices uniformly over \(3p/2\le q\le2p\): \(0\le x\le g\) and \(N\le3p+5q\) imply \(y\le15p\); any contributing start lies between \(-5p\) and \(15p\). The four outward gap recognition bounds sum to \(q+(p+q)+(p+2q)+(2p+3q)=4p+7q\le18p\), below the remaining right margin from \(15p\) to \(38p\). No start selection looks to the left. The actual ratios lie in this interval: the initial one is 2 and the transformation \(r\mapsto1+1/r\) preserves \([3/2,2]\).

## Exact envelope check (finite independent of the Fibonacci scale)

Set \(p=1\) by homogeneity and vary \(r=q/p\) on \([3/2,2]\). Every break line in \(x\) has the form \(t\) or \(t+a\); in \(y\), \(t+b\) or \(t+b-a\). All these, the domain limits, and each of the five \(N\)-thresholds are affine in \(r\). Partition the ratio interval at all crossings in the x/y order or at any solution of \(y_{\rm grid}-x_{\rm grid}=N_{\rm threshold}\). On every open parameter subinterval, the order and each polygon slicing pattern are fixed. Each branch is \(Axy+B(r)x+D(r)y+E(r)\), with \(A\) constant, \(B,D\) affine, \(E\) quadratic. Subtract the claimed minimum; it has the same form.

For a fixed \(r\), on a rectangle clipped by two diagonals of constant \(N=y-x\), a minimum is on the boundary because the difference is linear in \(x\) for fixed \(y\). On horizontal/vertical segments only endpoints matter. On a diagonal it is a quadratic, whose minimizer is an endpoint or, if \(A>0\), the feasible stationary point \(x=-(AN+B+D)/(2A)\). Every coordinate for such a check is affine in \(r\); enforcing stationary-point feasibility only clips the ratio interval by two linear inequalities. Thus all nonnegativity checks are exact quadratic comparisons on rational intervals, done by testing endpoints and a feasible vertex. Endpoints of the ratio subdivision follow by continuity, or by fixing the relative \(x\)-fraction \(x/g\) and the \(N\)-fraction in the interval and taking limits. For the two witness motifs (indexes 0 and 9 in lexicographic order), also verify the whole vertical section \(x=0\) has identically zero deficit over its designated \(N\) intervals. These are actual motif occurrences, so in particular every integral \(N\) has a realizing factor.

The executed independent parameter certificate prints the following result:

```json
{
  "tests": 5594,
  "interior": 0,
  "upper": 5,
  "cells": 534,
  "domains": 1150,
  "paramCases": 49,
  "tight": 2426,
  "witnesses": [
    "LLSLLSLSLLSLLSLSLLSLSLLSLLSLSLLSLLSLSLLSLSLLSLLS",
    "LLSLSLLSLSLLSLLSLSLLSLLSLSLLSLSLLSLLSLSLLSLLSLSL"
  ]
}
```

The ratio subdivision found no interior split in this cone (49 parameter cases for 49 motifs), and no feasible diagonal stationary minima. Nonetheless the code explicitly handles both kinds of split/check. Five positive-length witness sections cover the four slices (one is internally subdivided by a break line). The argument is therefore a **finite universal polynomial certificate**, not sampling up to any finite word length. Separately, direct distinct-factor enumeration up to length 28 gives nonempty minima
\[
0,1,2,3,4,5,8,9,12,14,16,21,23,25,30,33,36,39,47,55,58,61,64,72,80,85,90,95,100.
\]
Small lengths 0–5 suffice separately. To reproduce, save the code block as a JS file, append `console.log(run());`, and run Node, with no dependencies. The symbolic coefficients are safe integers of small size (an explicit assertion precedes every quadratic test), and all comparisons for rational or quadratic signs are BigInt throughout.

```javascript

"use strict";
// Exact rational certificate for the motif envelope. Coefficients of affine
// forms are small integers; signs of all rational/quadratic expressions use BigInt.
const add=(u,v)=>[u[0]+v[0],u[1]+v[1]];
const sc=(k,u)=>[k*u[0],k*u[1]];
const sub=(u,v)=>add(u,sc(-1,v));
const span=(a,b)=>{if(!b)throw new Error("zero denominator");return b>0?[a,b]:[-a,-b];};
const cmp=(u,v)=>{
 const z=BigInt(u[0])*BigInt(v[1])-BigInt(v[0])*BigInt(u[1]);
 return z>0n?1:z<0n?-1:0;
};
const mid=(u,v)=>[u[0]*v[1]+v[0]*u[1],2*u[1]*v[1]];
const at=(u,r)=>{const z=BigInt(u[0])*BigInt(r[1])+BigInt(u[1])*BigInt(r[0]);return z>0n?1:z<0n?-1:0;};
const cmpAt=(u,v,r)=>at(sub(u,v),r);
const mx=(u,v,r)=>cmpAt(u,v,r)>=0?u:v;
const mn=(u,v,r)=>cmpAt(u,v,r)<=0?u:v;
const same=(u,v)=>u[0]===v[0]&&u[1]===v[1];
const times=(u,v)=>[u[0]*v[0],u[0]*v[1]+u[1]*v[0],u[1]*v[1]];
const sum3=(u,v)=>[u[0]+v[0],u[1]+v[1],u[2]+v[2]];
const k3=(k,u)=>[k*u[0],k*u[1],k*u[2]];
function clip(R,V){
 if(!R)return R;
 if(V[1]===0)return V[0]>=0?R:null;
 const k=span(-V[0],V[1]);
 let [l,r]=R;
 if(V[1]>0){if(cmp(l,k)<0)l=k;}else if(cmp(r,k)>0)r=k;
 return cmp(l,r)<=0?[l,r]:null;
}
const Cone=[[3,2],[2,1]],zero=[0,0];
const thresholds=[[2,3],[3,3],[2,4],[2,5],[3,5]];
const slope=[[1,0],[1,1],[0,1],[1,2]];
const constant=[[-2,-1,1],[-2,-4,-2],[0,0,-2],[-2,-7,-7]];
function ensure(x,msg){if(!x)throw new Error(JSON.stringify(msg));}
function words(){
 let w="L";
 while(w.length<384)w=w.replace(/[LS]/g,s=>s==="L"?"LS":"L");
 const W=[...new Set(Array.from({length:w.length-47},(_,i)=>w.slice(i,i+48)))].sort();
 ensure(W.length===49,"wrong motif count");
 return W;
}
function geometric(w){
 let P=[1,0],Q=[0,1],t=[zero];
 for(const c of w)t.push(add(t[t.length-1],c==="S"?P:Q));
 const b=t[10];t=t.map(v=>sub(v,b));const g=t[11],records=[];
 for(let i=0;i<4;i++){
  const S=[],L=[];
  for(let j=0;j<t.length-1;j++){
   const d=sub(t[j+1],t[j]);
   ensure(same(d,P)||same(d,Q),["bad gap",d,w,i,j]);
   (same(d,P)?S:L).push(t[j]);
  }
  records.push([P,add(sc(2,P),Q),S],[P,add(P,sc(2,Q)),L]);
  t=L;[P,Q]=[Q,add(P,Q)];
 }
 return {g,records};
}
function uniq(L){return [...new Map(L.map(v=>[v.toString(),v])).values()];}
let tests=0,interior=0,upper=0,cells=0,domains=0,paramCases=0,tight=0;
function check(Q,R,label){
 ensure(Q.every(Number.isSafeInteger),["coefficient overflow",Q,label]);
 if(!R)return;
 ++tests;
 const [A,B,C]=Q.map(BigInt);
 function ev(p){
  const n=BigInt(p[0]),d=BigInt(p[1]);
  return A*d*d+B*d*n+C*n*n;
 }
 const E=ev(R[0]),F=ev(R[1]);
 ensure(E>=0n&&F>=0n,["lower failure",Q,R,label]);
 if(E===0n||F===0n)++tight;
 if(C>0n){
  const v=span(-Q[1],2*Q[2]);
  if(cmp(v,R[0])>=0&&cmp(v,R[1])<=0)
    ensure(4n*A*C>=B*B,["stationary failure",Q,R,label]);
 }
}
// On an open rectangle of constant branches, Z=A XY+B(r)X+D(r)Y+E(r).
function polynomial(G,Xmid2,Ymid2,r){
 let A=0,B=zero,D=zero,E=[-2,2,0];
 for(const [a,b,T] of G.records){
  let ax=0,px=zero;
  for(const t of T){
   let nx=0,ux=zero,vy=0,cy=zero;
   const lo=add(t,b),h=sub(lo,a),v=add(t,a);
   if(cmpAt(Xmid2,sc(2,t),r)<=0)ux=a;
   else if(cmpAt(Xmid2,sc(2,v),r)<0){nx=-1;ux=v;}
   if(cmpAt(Ymid2,sc(2,lo),r)>=0)cy=a;
   else if(cmpAt(Ymid2,sc(2,h),r)>0){vy=1;cy=sc(-1,h);}
   const du=sub(ux,px),dx=nx-ax;
   A+=dx*vy;B=add(B,sc(dx,cy));D=add(D,sc(vy,du));E=sum3(E,times(du,cy));
   ax=nx;px=ux;
  }
 }
 return [A,B,D,E];
}
function evaluate(poly,X,Y,d=1){
 // Value at (X/d,Y/d), multiplied by positive d^2.
 const [A,B,D,E]=poly;
 return sum3(sum3(k3(A,times(X,Y)),k3(d,times(B,X))),sum3(k3(d,times(D,Y)),k3(d*d,E)));
}
function run(){
 const W=words();
 for(let ind=0;ind<W.length;ind++){
  const G=geometric(W[ind]),g=G.g;
  const xl=[zero,g],yu=add(g,thresholds[4]),yl=[thresholds[0],yu];
  for(const [a,b,T] of G.records)for(const t of T){
   xl.push(t,add(t,a));const H=add(t,b);yl.push(H,sub(H,a));
  }
  const X=uniq(xl).filter(t=>clip(clip(Cone,t),sub(g,t)));
  const Y=uniq(yl).filter(t=>clip(clip(Cone,sub(t,thresholds[0])),sub(yu,t)));
  const P=[...Cone];
  function root(l){
   if(!l[1])return;
   const R=span(-l[0],l[1]);
   if(cmp(R,Cone[0])>0&&cmp(R,Cone[1])<0)P.push(R);
  }
  for(const S of [X,Y])
    for(let i=0;i<S.length;i++)for(let j=i+1;j<S.length;j++)root(sub(S[i],S[j]));
  for(const a of X)for(const b of Y)for(const c of thresholds)root(sub(sub(b,a),c));
  P.sort(cmp);
  const R=P.filter((v,i)=>!i||cmp(v,P[i-1])!==0);
  for(let k=0;k<R.length-1;k++){
   ++paramCases;
   const I=[R[k],R[k+1]],r=mid(...I);
   const xs=X.filter(v=>at(v,r)>=0&&cmpAt(v,g,r)<=0).sort((a,b)=>cmpAt(a,b,r));
   const ys=Y.filter(v=>cmpAt(v,thresholds[0],r)>=0&&cmpAt(v,yu,r)<=0).sort((a,b)=>cmpAt(a,b,r));
   const witnesses=[0,0,0,0];
   for(let i=1;i<xs.length;i++)for(let j=1;j<ys.length;j++){
    const x0=xs[i-1],x1=xs[i],y0=ys[j-1],y1=ys[j];
    const pop=polynomial(G,add(x0,x1),add(y0,y1),r);
    ++cells;
    for(let s=0;s<4;s++){
     const l=thresholds[s],h=thresholds[s+1];
     if(cmpAt(sub(y1,x0),l,r)<0||cmpAt(sub(y0,x1),h,r)>0)continue;
     const [A,B,D,E]=pop;
     const v=[A,add(B,slope[s]),sub(D,slope[s]),sum3(E,k3(-1,constant[s]))],tag=[ind,k,i,j,s];
     ++domains;
     for(const x of [x0,x1])for(const y of [y0,y1]){
      const z=sub(y,x);
      if(cmpAt(l,z,r)<=0&&cmpAt(z,h,r)<=0)check(evaluate(v,x,y),I,tag);
     }
     for(const N of [l,h]){
      const L=mx(x0,sub(y0,N),r),U=mn(x1,sub(y1,N),r);
      if(cmpAt(L,U,r)>0)continue;
      check(evaluate(v,L,add(L,N)),I,tag);
      check(evaluate(v,U,add(U,N)),I,tag);
      if(A>0){
       const d=2*A;
       const j=sc(-1,add(sc(A,N),add(B,D)));
       const S=clip(clip(I,sub(j,sc(d,L))),sub(sc(d,U),j));
       if(S){++interior;check(evaluate(v,j,add(j,sc(d,N)),d),S,tag);}
      }
     }
     // Fixed witness motif for the first two / last two slices. At x=0
     // the deficit is linear in y, so certify its whole vertical section.
     if(same(x0,zero)&&ind===(s<2?0:9)){
      const lower=mx(y0,l,r),hi=mn(y1,h,r);
      if(cmpAt(lower,hi,r)<0){
       ++upper;witnesses[s]++;
       for(const y of [lower,hi])ensure(evaluate(v,zero,y).every(a=>a===0),["upper failure",tag,y,evaluate(v,zero,y)]);
      }
     }
    }
   }
   for(let s=0;s<4;s++)if(ind===(s<2?0:9))ensure(witnesses[s]>0,["empty witness",ind,k,s]);
  }
 }
 return {tests,interior,upper,cells,domains,paramCases,tight,witnesses:[W[0],W[9]]};
}

```
