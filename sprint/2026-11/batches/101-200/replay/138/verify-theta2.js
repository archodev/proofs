
function makeCover(poly,root10,amount,cuts,k=3,c=[[0,1],1]){
// P monic integer; root10 bracket consecutive integers over 10^amount.
const P=poly.map(BigInt),D=P.length-1,den=10n**BigInt(amount),l=BigInt(root10),h=l+1n;
const lower=Array.from({length:D},(_,i)=>l**BigInt(i)*den**BigInt(D-1-i));
const upper=Array.from({length:D},(_,i)=>h**BigInt(i)*den**BigInt(D-1-i));
const z=()=>Array(D).fill(0n);
const elt=a=>{let v=z();if(typeof a==='number'||typeof a==='bigint')v[0]=BigInt(a);else a.forEach((x,i)=>v[i]=BigInt(x));return v;};
const A=(a,b)=>a.map((v,i)=>v+b[i]), N=a=>a.map(v=>-v);
const M=(a,b)=>{
 let v=Array(2*D-1).fill(0n);
 for(let i=0;i<D;i++)if(a[i])for(let j=0;j<D;j++)if(b[j])v[i+j]+=a[i]*b[j];
 for(let i=2*D-2;i>=D;i--)if(v[i])for(let j=0;j<D;j++)if(P[j])v[i-D+j]-=v[i]*P[j];
 return v.slice(0,D);
};
const sgn=a=>{
 let x=0n,y=0n;
 for(let i=0;i<D;i++){let t=a[i];if(t>0n){x+=t*lower[i];y+=t*upper[i];}else if(t<0n){x+=t*upper[i];y+=t*lower[i];}}
 if(x>0n)return 1;if(y<0n)return -1;if(a.every(v=>v===0n))return 0;throw "refine "+a;
};
const det=(a,b,c)=>A(A(M(a[0],A(M(b[1],c[2]),N(M(b[2],c[1])))),M(a[1],A(M(b[2],c[0]),N(M(b[0],c[2]))))),M(a[2],A(M(b[0],c[1]),N(M(b[1],c[0])))));
const n=4;
const e=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>elt(i===j?1:0)));
const g=(entries)=>Array.from({length:n},(_,i)=>entries.slice(i).reduce(A,z()));
const rows=e.slice(),pairs=[];
for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
 pairs.push([i,j]);
 for(let [a,b] of cuts){let w=Array.from({length:n},z);w[i]=N(elt(a));w[j]=elt(b);rows.push(g(w));}
}
for(let target=1;target<n;target++){let w=Array.from({length:n},()=>elt(c[1]));w[target]=N(elt(c[0]));rows.push(g(w));}
const bit=i=>1n<<BigInt(i); const vertexCache=new Map(), zeroCache=new Map(),I=[];
function vertex(a,b,c){
 let key=[a,b,c].sort((x,y)=>x-y).join();if(vertexCache.has(key))return vertexCache.get(key);
 let x=Array.from({length:4},(_,j)=>{const keep=[0,1,2,3].filter(i=>i!==j);
  const y=det(...[a,b,c].map(i=>keep.map(r=>rows[i][r])));return j%2?N(y):y;});
 const orient=sgn(x.reduce(A,z()));if(orient===0)throw 'projective ray point at infinity';
 let signs=rows.map(r=>orient*sgn(x.reduce((y,t,i)=>A(y,M(t,r[i])),z())));
 let mask=signs.reduce((m,s,i)=>s===0?m|bit(i):m,0n);
 if(zeroCache.has(mask))signs=zeroCache.get(mask).signs;
 const v=zeroCache.get(mask)||{signs,mask};zeroCache.set(mask,v);vertexCache.set(key,v);return v;
}
for(let i=0;i<4;i++)I.push(vertex(...[0,1,2,3].filter(j=>j!==i)));
let cells=[{v:I,pattern:""}];
for(let i=4;i<rows.length;i++){
 const mask=bit(i)-1n;
 let out=[];
 for(const C of cells){
  const hi=C.v.filter(v=>v.signs[i]>0),lo=C.v.filter(v=>v.signs[i]<0),ze=C.v.filter(v=>v.signs[i]===0);
  if(hi.length===0&&lo.length===0)throw 'nonfull cell';
  if(!hi.length){out.push({v:C.v,pattern:C.pattern+"-"});continue;}
  if(!lo.length){out.push({v:C.v,pattern:C.pattern+"+"});continue;}
  const mid=new Set(ze);
  for(const p of hi)for(const m of lo){
   const v=p.mask&m.mask&mask, w=v&-v,u=v^w;if(!u)continue;
   mid.add(vertex(w.toString(2).length-1,(u&-u).toString(2).length-1,i));
  }
  out.push({v:[...hi,...mid],pattern:C.pattern+"+"});
  out.push({v:[...lo,...mid],pattern:C.pattern+"-"});
 }
 cells=out;
}
return {patterns:cells.map(C=>C.pattern), vertices:zeroCache.size};
}
function scoreCover(cert,cover,exact=false) {
const cuts=cert.cuts,n=4;
const comb=(X,k)=>k===0?[[]]:X.flatMap((u,i)=>comb(X.slice(i+1),k-1).map(v=>[u,...v]));
const all=[0,1,2,3], edges=comb(all,2), bl=cert.blocks.map(B=>{
 const a=B.factor.map(x=>x.map(BigInt)), gram=a.map(r=>a.map(s=>r.reduce((n,u,i)=>n+u*s[i],0n)));
 const den=BigInt(B.denominator)**2n, idx=new Map(B.flags.map((v,i)=>[v,i]));
 return {...B,den,gram,idx};
});
const lcm=(x,y)=>{const gcd=(a,b)=>b===0n?a:gcd(b,a%b);return x/gcd(x,y)*y};
let denominator=4n;
for(let B of bl)denominator=lcm(denominator,B.den*BigInt(comb(all,B.t).length*comb(all.slice(B.t),B.f-B.t).length*comb(all.slice(B.f),B.f-B.t).length));
let best=null, bestpat, numBad=0, vals=[];
for(let P of cover){
 const cache=new Map();
 const code=V=>{
   let k=V.join();if(cache.has(k))return cache.get(k);
   let c=0,b=0;
   for(let E of comb(V,2)){
     let j=edges.findIndex(X=>X[0]===E[0] && X[1]===E[1]);
     for(let l=0;l<cuts.length;l++){if(P[j*cuts.length+l]==='-')c+=2**b;b++;}
   }
   cache.set(k,c);return c;
 };
 let nwin=P.slice(-3).split('').filter(v=>v==="-").length;
 let score=denominator*BigInt(nwin)/4n;
 for(const B of bl){
  const root=comb(all,B.t),marks=comb(all.slice(0,B.f),B.t);
  let count=0,num=0n;
  for(const R of root){
   const residual=all.filter(i=>!R.includes(i));
   for(const E of comb(residual,B.f-B.t))for(const F of comb(residual.filter(i=>!E.includes(i)),B.f-B.t)){
    count++;
    if(code(R)!==B.type)continue;
    const U=[...R,...E].sort(),V=[...R,...F].sort();
    const f=U=>code(U)*marks.length+marks.findIndex(M=>M.every((j,i)=>U[j]===R[i]));
    const x=B.idx.get(f(U)),y=B.idx.get(f(V));if(x!==undefined&&y!==undefined)num+=B.gram[x][y];
   }
  }
  score+=num*(denominator/(BigInt(count)*B.den));
 }
 if(best===null||score>best){best=score;bestpat=P;}
 vals.push([score,P]);
}
vals.sort((a,b)=>a[0]>b[0]?-1:a[0]<b[0]?1:0);
return {best:best.toString()+"/"+denominator.toString(),bestD:Number(best)/Number(denominator),bestpat,top:vals.slice(0,5).map(([s,p])=>[Number(s)/Number(denominator),p])};
}
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const read = name => JSON.parse(fs.readFileSync(path.join(__dirname,name),'utf8'));
const configuration = read('embedded-03.json')[1];
const [source,poly,lo,c,cuts] = configuration;
const scale = 10n ** 24n, L = BigInt(lo), U = L + 1n;
const f = z => z**3n - z**2n*scale - 2n*z*scale**2n - 3n*scale**3n;
assert(f(L)<0n && f(U)>0n && L>2n*scale && U<3n*scale);
const cover = makeCover(poly,lo,24,cuts,3,c);
const ans = scoreCover(read('chamber-certificate.json'),cover.patterns,true);
assert.equal(cover.patterns.length,929);
assert.equal(ans.best,'1182776089559220722978/2400000000000000000000');
console.log(cover.patterns.length+' chambers; exact maximum '+ans.best);
