# Exact chamber splitter and flag Gram replay

Exploratory repurposing of known author upper matrices for exact algebraic θ₂/θ₃, arXiv:2611.29223v1 §6.2.4. No new jump inferred from these replays. Pinned upstream matrices (source #0, #1, #2 in configuration records):
- 0: https://raw.githubusercontent.com/antalez/flag-algebras-iid/df94412158f74e8667d71acb67601db24487763a/anc/proofs/s3/rational/n4_c59-25_cuts59-50_75-59_34-25_59-34_59-25_certificate.json (Git blob 2b7ec0e66b7b5660585760906d36b964bff68bfc)
- 1: https://raw.githubusercontent.com/antalez/flag-algebras-iid/df94412158f74e8667d71acb67601db24487763a/anc/proofs/s3/rational/n4_c12-5_cuts6-5_7-5_12-7_12-5_certificate.json (Git blob d96a3a437f225b1384cb03007180647c8cd9e62c)
- 2: https://raw.githubusercontent.com/antalez/flag-algebras-iid/df94412158f74e8667d71acb67601db24487763a/anc/proofs/s3/rational/n4_c12-5_cuts6-5_5-4_65-48_805-576_7-5_12-7_12-5_certificate.json (Git blob 7731866f91963a6993cfc6c6c36c02fcf0803567)

Algorithm: use gap coordinates d₁=x₁, d_j=x_j−x_(j−1)>0 and normalize their sum to one. Each hyperplane is homogeneous in d before normalization. Start with the closed tetrahedron; split every full chamber by vertex signs for each hyperplane. When cutting through a polytope, its new vertices are old ones on the cut or cuts of crossing edges. In this three-dimensional polytope distinct old vertices share an edge exactly when two independent active prior boundaries are shared. Here distinct boundary hyperplanes are not proportional (and active boundaries with a common vertex stay independent on normalization). Find intersections via exact signed minors. For atomless independent sampling a nontrivial comparison equals zero with probability zero, by conditioning on all but a variable with nonzero coefficient. The smallest cannot win for 2<c<3. Source sign convention is inverted (source '+' is strict row negativity). The conditional flag-square PSD expectation is in source §§3.1.1 and 4.2.

Exact JS:
```js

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
```
Test parameters, as [upstream certificate index, monic polynomial coefficients low→high, lower isolating numerator over 10^24, c numerator/denominator as field elements, pair cuts]:
```json
[[0,[-1,1],"1000000000000000000000000",[59,25],[[59,50],[75,59],[34,25],[59,34],[59,25]]],[0,[-3,-2,-1,1],"2374423763209064059982116",[[0,1],1],[[[0,1],2],[3,[0,1]],[[-1,1],1],[[0,1],[-1,1]],[[0,1],1]]],[0,[-3,-2,-1,1],"2374423763209064059982116",[[0,1],1],[[59,50],[75,59],[34,25],[59,34],[59,25]]],[1,[-3,-2,-1,1],"2374423763209064059982116",[[0,1],1],[[[0,1],2],[[-1,1],1],[[0,1],[-1,1]],[[0,1],1]]],[2,[-3,-2,-2,-1,1],"2398726487281703473324125",[[0,1],1],[[[0,1],2],[5,4],[65,48],[805,576],[[-1,1],1],[[0,1],[-1,1]],[[0,1],1]]],[2,[-3,-2,-1,1],"2374423763209064059982116",[[0,1],1],[[[0,1],2],[5,4],[65,48],[[-1,1],1],[805,576],[[0,1],[-1,1]],[[0,1],1]]],[2,[-1,1],"1000000000000000000000000",[12,5],[[6,5],[5,4],[65,48],[805,576],[7,5],[12,7],[12,5]]],[1,[-3,-2,-2,-1,1],"2398726487281703473324125",[[0,1],1],[[[0,1],2],[[-1,1],1],[[0,1],[-1,1]],[[0,1],1]]],[2,[-3,-2,-2,-1,1],"2398726487281703473324125",[[0,1],1],[[[0,1],2],[3,[0,1]],[[3,2],[-3,0,1,0]],[805,576],[[-1,1],1],[[0,1],[-1,1]],[[0,1],1]]]]
```
Invoke makeCover(P, lower, 24, cuts, 3, c), pass its .patterns array to scoreCover(certificate, patterns). The cover reproduces published rational objective maxima at 2.36 and 2.4; open-cell counts 932 and 2369 are lower than source retained supersets. Exact result for θ₃ with source #2 continuation is 118452638361143408/240000000000000000, above the uniform post-threshold lower >0.493537310. At θ₂ source #1 gives 119342930106436218/240000000000000000, above the uniform post-threshold lower >0.492838853. Reweighting the original Gram's rank-one factors via scipy HiGHS gave numerical 0.4935443030958296 for θ₃, not enough. Broader SDP via dual negative-eigenvector cutting, exact integer check only when threshold passes, was exploratory; no successful certificate by the checkpoint.

Numerical rank reweight script (feed JSON [certificate, patterns]):
```py
import sys,json,itertools as I,numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack
C,P=json.loads("".join(x.strip() for x in sys.stdin))
blocks=C["blocks"]; m=len(C["cuts"]); N=4; A=tuple(range(N)); edges=list(I.combinations(A,2))
rc=[]; offs=0
for B in blocks:
 t,f=B["t"],B["f"]
 coeff=np.array(B["factor"], dtype=float)/B["denominator"];d=coeff.shape[1]
 spec=[]
 for R in I.combinations(A,t):
  rem=tuple(i for i in A if i not in R)
  for E in I.combinations(rem,f-t):
   for F in I.combinations(tuple(i for i in rem if i not in E),f-t):
    L,RR=tuple(sorted(R+E)),tuple(sorted(R+F))
    spec.append((R,L,RR,list(I.combinations(L,t)).index(R),list(I.combinations(RR,t)).index(R)))
 rc.append((B["type"], {v:i for i,v in enumerate(B["flags"])},spec,len(list(I.combinations(range(f),t))), np.array(coeff),offs,offs+d))
 offs+=d
X=np.zeros((len(P),offs+1)); Y=[]
for i,p in enumerate(P):
 codes={}
 for h in range(4):
  for V in I.combinations(A,h):
   c,j=0,0
   for e in I.combinations(V,2):
    r=edges.index(e)
    for k in range(m):
     c|=(p[r*m+k]=="-")<<j; j+=1
   codes[V]=c
 Y.append(-p[-3:].count("-")/4)
 for t,ind,spec,k,F,a,b in rc:
  g=X[i,a:b]
  for R,L,RR,j,h in spec:
   if codes[R]==t:
    v=ind.get(codes[L]*k+j);w=ind.get(codes[RR]*k+h)
    if v is not None and w is not None:g+=F[v]*F[w]
  g/=len(spec)
 X[i,-1]=-1
c=np.r_[np.zeros(offs),1]
print("start",X.shape,np.max(X[:,:-1].sum(axis=1)-Y),flush=True)
R=linprog(c,A_ub=X,b_ub=Y,bounds=[(0,None)]*offs+[(None,None)],method="highs")
print(R.message,flush=True)
if R.success: print("OPT",R.fun, "W", json.dumps([list(map(int, np.round(R.x[a:b]*1e8))) for _,_,_,_,_,a,b in rc]),flush=True)

```

Exploratory numerical cone-cut script (feed JSON [certificate, patterns, goal]; success must have exact integer scoring and independently reviewed algebraic chamber enumeration):
```py
import sys,json,itertools as I,numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix,csc_matrix
C,P,goal=json.loads("".join(x.strip() for x in sys.stdin))
blocks=C["blocks"]; m=len(C["cuts"]); N=4; A=tuple(range(N)); edges=list(I.combinations(A,2))
rc=[]; V=[]
for B in blocks:
 t,f=B["t"],B["f"]
 coeff=np.array(B["factor"], dtype=float)/B["denominator"]; d=coeff.shape[0]
 spec=[]
 for R in I.combinations(A,t):
  rem=tuple(i for i in A if i not in R)
  for E in I.combinations(rem,f-t):
   for F in I.combinations(tuple(i for i in rem if i not in E),f-t):
    L,RR=tuple(sorted(R+E)),tuple(sorted(R+F))
    spec.append((R,L,RR,list(I.combinations(L,t)).index(R),list(I.combinations(RR,t)).index(R)))
 rc.append((B["type"], {v:i for i,v in enumerate(B["flags"])},spec,len(list(I.combinations(range(f),t))),coeff,[],[]))
Y=[]
for i,p in enumerate(P):
 codes={}
 for h in range(4):
  for U in I.combinations(A,h):
   c,j=0,0
   for e in I.combinations(U,2):
    r=edges.index(e)
    for k in range(m):
     c|=(p[r*m+k]=="-")<<j; j+=1
   codes[U]=c
 Y.append(-p[-3:].count("-")/4)
 for t,ind,spec,k,F,ri,ci in rc:
  d=F.shape[0]
  for R,L,RR,j,h in spec:
   if codes[R]==t:
    a=ind.get(codes[L]*k+j);b=ind.get(codes[RR]*k+h)
    if a is not None and b is not None:ri.append(i);ci.append(a*d+b)
M=[coo_matrix((np.full(len(ri),1/len(spec)),(ri,ci)),shape=(len(P),F.shape[0]**2)).tocsr() for _,_,spec,_,F,ri,ci in rc]
d=[r[4].shape[0] for r in rc]; columns=[]; marks=[]
def add(b,v):
 if np.sum(v*v)==0:return
 v=v/np.linalg.norm(v)
 x=M[b]@np.outer(v,v).ravel(); a=np.max(np.abs(x))
 if a<1e-10:return
 marks.append((b,v,a))
 columns.append(x/a)
for b,r in enumerate(rc):
 coeff=r[4]
 for v in coeff.T:add(b,v)
print("begin",len(P),d,goal,flush=True)
for iteration in range(180):
 X=np.column_stack(columns+[np.full(len(P),-1.)])
 res=linprog(np.r_[np.zeros(len(columns)),1], A_ub=csc_matrix(X),b_ub=Y,bounds=[(0,None)]*len(columns)+[(None,None)],method="highs",options=dict(dual_feasibility_tolerance=2e-9,primal_feasibility_tolerance=2e-9))
 if not res.success: print(res.message,flush=True);break
 if iteration%3==0 or res.fun<goal:print("it",iteration,len(columns),res.fun,flush=True)
 if res.fun<goal:
  Q=[np.zeros((a,a)) for a in d]
  for w,(b,v,a) in zip(res.x[:-1],marks):
   if w:Q[b]+=(w/a)*np.outer(v,v)
  # Rounded integer Cartesian factors, exact moment score checks.
  F=[np.round(np.linalg.cholesky(q+np.eye(len(q))*1e-10)*1e10).astype(object) for q in Q]
  F=[[[int(z) for z in row] for row in f] for f in F]
  Gram=[np.array(f,dtype=object)@np.array(f,dtype=object).T for f in F]
  den=24*10**20
  org=[int(-y*4)*(den//4) for y in Y]
  for G,(_,_,spec,_,f,ri,ci) in zip(Gram,rc):
   G=G.ravel()
   for i,k in zip(ri,ci):org[i]+=int(G[k])*(24//len(spec))
  print("exact",max(org),den,max(org)/den,flush=True)
  if max(org)/den<goal:
   print("FACTOR_READY",flush=True)
   for line in sys.stdin:
    if line.strip()=="quit":break
    t=int(line.strip())
    print(json.dumps(F[t]),flush=True)
   break
 y=-res.ineqlin.marginals; num=0; mine=1
 for b in range(len(M)):
  a=(M[b].T@y).reshape(d[b],d[b]);a=(a+a.T)/2
  ev,W=np.linalg.eigh(a);mine=min(mine,ev[0])
  for j in range(min(len(ev),10)):
   if ev[j]<-1e-10:add(b,W[:,j]);num+=1
 if iteration%3==0:print("eig",mine,num,flush=True)
 if not num:break

```
