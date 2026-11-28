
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
