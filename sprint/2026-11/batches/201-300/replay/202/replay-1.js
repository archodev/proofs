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
