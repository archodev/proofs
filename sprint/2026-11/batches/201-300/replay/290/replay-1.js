// The modular branch uses exact small integers; the symbolic branches use BigInt.
const assert=(p,m)=>{if(!p)throw Error(m??"assertion")};
const F=p=>{
 const N=a=>((a%p)+p)%p, A=(a,b)=>N(a+b), M=(a,b)=>N(a*b),
   I=a=>N(-a);
 function pow(a,n){let t=1;while(n){if(n%2)t=M(t,a);a=M(a,a);n=Math.floor(n/2)}return t}
 const inv=a=>{assert(a!==0,"zero denominator");return pow(a,p-2)};
 return {A,M,I,Z:0,U:1,pow,inv};
}
function pointForm(R,s,t,si,ti,w) {
 const {A,M,I,Z,U}=R, S=(a,b)=>A(a,I(b)), P=(a,n)=>{let b=U;while(n--)b=M(b,a);return b};
 const b=P(t,3),c=P(M(s,t),3),L=S(b,c), k=M(w,M(si,ti));
 const base=[b,U,c], alpha=[s,t,k];
 function dir(i,u){return M(base[i],M(P(alpha[i],1+Math.floor(u/3)),P(w,u%3)))}
 function offs(i,d){return i===0?M(S(b,d),S(U,c)):i===1?Z:M(L,S(U,d))}
 let coords=[];
 for (let i=0;i<3;i++)for(let j=i+1;j<3;j++)
   for(let u=0;u<6;u++)for(let v=0;v<6;v++){
     const a=dir(i,u),d=dir(j,v);
     coords.push([S(M(d,offs(i,a)),M(a,offs(j,d))),S(d,a)]);
   }
 coords.push([M(b,S(U,c)),U],[Z,U],[L,U]);
 return {coords,L,rho:I(M(w,w))};
}
function scan(p,s,t,w) {
 const R=F(p),{M,A,I,inv}=R;
 const {coords,L,rho}=pointForm(R,s,t,inv(s),inv(t),w);
 assert(L!==0);let vals=coords.map(([n,d])=>M(n,inv(d)));
 let key=new Map(vals.map((v,i)=>[v,i]));assert(key.size===vals.length,"coincident intersection");
 let triples=[];
 for(let i=0;i<vals.length;i++) for(let j=i+1;j<vals.length;j++)
   for(let r of [rho,inv(rho)]){
    let k=key.get(A(vals[i],M(r,A(vals[j],I(vals[i])))));
    if(k>j)triples.push([i,j,k,r===rho?1:-1]);
   }
 return triples;
}
function relation(R,obj,[i,j,k,eps]){
 const {A,M,I,U}=R, d=obj.coords;
 const q=eps===1?obj.rho:A(U,I(obj.rho)); // rho^-1=1-rho.
 const [a,b]=d[i],[c,e]=d[j],[f,g]=d[k];
 return A(A(M(f,M(b,e)),I(M(q,M(c,M(b,g))))),M(A(q,I(U)),M(a,M(e,g))));
}
function Laurent() {
 const mon=(s,t,w=0)=>new Map([[s+","+t+","+w,1n]]);
 const Z=new Map(),U=mon(0,0);
 function J(q,x,y,z,v){
   z=((z%3)+3)%3;
   const upd=(e,k)=>{let idx=x+","+y+","+e,a=(q.get(idx)||0n)+k;if(a)q.set(idx,a);else q.delete(idx)};
   if(z===2){upd(0,-v);upd(1,-v)}else upd(z,v);
 }
 const A=(p,q)=>{const a=new Map(p);for(let [k,v] of q)J(a,...k.split(",").map(Number),v);return a};
 const I=p=>new Map([...p].map(([k,v])=>[k,-v]));
 const M=(p,q)=>{
   let r=new Map();for(let [k,v]of p)for(let [l,w]of q){
      let a=k.split(",").map(Number),b=l.split(",").map(Number);
      J(r,a[0]+b[0],a[1]+b[1],a[2]+b[2],v*w)
   }return r;
 };
 return {Z,U,A,I,M,mon};
}
function cyclic30() {
 // Phi_30(x)=x^8+x^7-x^5-x^4-x^3+x+1.
 const Z=Array(8).fill(0n),unit=(j=0)=>Z.map((v,k)=>BigInt(k===j)),U=unit();
 const coef=[1n,1n,0n,-1n,-1n,-1n,0n,1n],A=(p,q)=>p.map((v,k)=>v+q[k]),
   I=p=>p.map(v=>-v);
 const M=(p,q)=>{
   let arr=Array(15).fill(0n);
   for(let i=0;i<8;i++)for(let j=0;j<8;j++)arr[i+j]+=p[i]*q[j];
   for(let i=14;i>=8;i--)for(let j=0;j<8;j++)arr[i-8+j]-=arr[i]*coef[j];
   return arr.slice(0,8);
 };
 function powEta(n){n=(n%30+30)%30;let a=U;while(n--)a=M(a,unit(1));return a;}
 return {Z,U,A,I,M,powEta};
}
const p=1000081;for(let d=2;d*d<=p;d++)assert(p%d!==0,"not prime");
const fr=F(p);
const eta=455647;
assert(fr.pow(eta,30)===1 && [6,10,15].every(e=>fr.pow(eta,e)!==1));
const w=fr.pow(eta,10);
const distinctGeneric=scan(p,10,40,w);
const L=Laurent(),G=pointForm(L,L.mon(1,0),L.mon(0,1),L.mon(-1,0),L.mon(0,-1),L.mon(0,0,1));
assert(distinctGeneric.length===54);
assert(distinctGeneric.every(t=>t[2]<108 && relation(L,G,t).size===0));
const particular=scan(p,eta,fr.pow(eta,2),w);
const C=cyclic30(),E=pointForm(C,C.powEta(1),C.powEta(2),C.powEta(-1),C.powEta(-2),C.powEta(10));
assert(particular.length===89);
assert(particular.every(t=>relation(C,E,t).every(x=>x===0n)));
const key=t=>t.slice(0,3).join(",");
const genericSet=new Set(distinctGeneric.map(key));
assert([...genericSet].every(g=>particular.some(t=>key(t)===g)));
const extra=particular.filter(t=>t[2]<108&&!genericSet.has(key(t)));
assert(extra.length===7);

 // Reconstruct the abstract generic classification without listing 54 triples.
const genericPattern=[];
for(let G=0;G<3;G++)for(let j=0;j<2;j++)for(let l=0;l<2;l++)for(let h=0;h<3;h++)
 genericPattern.push([0,1,2].map(k=>36*G+6*(3*j+k)+3*l+(k+h)%3).join(","));
const m3=k=>(k+6)%3;
for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let c=0;c<3;c++)if(m3(a-b+c)!==2)
 genericPattern.push([6*a+3+b,36+6*(3+m3(-a))+c,72+6*m3(-b)+3+m3(-c)].join(","));
assert(genericPattern.length===54 && new Set(genericPattern).size===54
 && genericPattern.every(t=>genericSet.has(t)));
const outputs={p,eta,w,generic:distinctGeneric.length,exceptional:particular.length,crossApex:particular.filter(t=>t[2]<108).length,extra,
   genericTypes:distinctGeneric.reduce((a,t)=>{let k=new Set(t.slice(0,3).map(i=>Math.floor(i/36))).size;a[k]=(a[k]||0)+1;return a;},{}),
   exceptionalTypes:particular.filter(t=>t[2]<108).reduce((a,t)=>{let k=new Set(t.slice(0,3).map(i=>Math.floor(i/36))).size;a[k]=(a[k]||0)+1;return a;},{})};

console.log(JSON.stringify(outputs));
