# No nontrivial totally real cubic points on x^6 + 4y^3 = 1

**Exact source and scope.** [Sergiu Alexandru Bîsceanu, MathOverflow 518285](https://mathoverflow.net/questions/518285/totally-real-cubic-points-on-x64y3-1): for any totally real cubic K/Q, does x^6+4y^3=1, x,y in K, imply y=0? Yes; necessarily (x,y)=(±1,0). In fact every closed degree-three point on the smooth projective curve is an x-fiber. This is a full proof using known small elliptic Mordell–Weil groups, an exact finite-field table and Riemann–Roch. Exact priority screen at discovery found the new question and Alpöge's per-field effective algorithm, but no exact universal cubic point classification. Source was recently asked, so recheck any answer before asserting priority. Sources for rank are [LMFDB 108.a1](https://www.lmfdb.org/EllipticCurve/Q/108/a/1), [27.a3](https://www.lmfdb.org/EllipticCurve/Q/27/a/3), [27.a2](https://www.lmfdb.org/EllipticCurve/Q/27/a/2); ranks also in Cremona's tables. Nothing posted.

## 1. The curve and four elliptic maps

Take the projective complete intersection C in coordinates [A:B:C:D] defined by B²=AC, C³+4D³=A³. On A≠0 this is the input curve via x=B/A, y=D/A, and on C≠0 it is 1+4w³=u⁶ with u=B/C,w=D/C. These patches cover since the vertex [0:0:0:1] is not on the cubic. Both patches are smooth in characteristic 0 and at 7, by checking the two partial derivatives. By adjunction O_C(1)=K_C, giving canonical genus 4; the embedding is nondegenerate and nonhyperelliptic.

Set q=1−x²; X=12y/q; Y₁=18(1+x²)/q; Y₂=−36x/q. Direct substitution gives E₁: Y₁²=X³−108 and E₂: Y₂²=X³−432. The function field is Q(X,Y₁,Y₂): x=−Y₂/(Y₁+18), y=X(1−x²)/12. The sign involutions on Y₁,Y₂ come from x→−x and (x,y)→(−1/x,−y/x²). Their three index-two quotients are E₁,E₂ and H with Z=Y₁Y₂, Z²=(X³−108)(X³−432). The full quotient is P¹ with coordinate X. In H use r=−X/6, v=Z/216; then v²=(r³+1/2)(r³+2). The commuting involutions σ:(r,v)→(1/r,v/r³) and η:(r,v)→(r,−v) give elliptic quotients by σ and ησ:
* Put U=r+1/r, V_±=v(r±1)/r². Then V_±²=(U±2)(U³−3U+5/2).
* For +, use X_+=12+2r/(r+1)², Y_+=4v/(r+1)³, giving E_+: Y_+²=X_+³−480X_++4048.
* For −, use X_−=12+18r/(r−1)², Y_−=36v/(r−1)³, giving E_−: Y_−²=X_−³−432.
These are birational transformations from their quartics (e.g. set T=1/(U±2) to reduce to a cubic). Rational maps between smooth complete curves extend over poles.

Evaluation used by the exact table: at finite x²≠1 use all displayed formulas; r=−2y/q and v=−3x(1+x²)/q², with r=−1 giving O on E_+ and r=1 O on E_−. At x=±1,y=0, both E₁ and E₂ give O; E_± give (12,±4),(12,±36) with sign matching x. Indeed v/r³=3x(1+x²)/(2(1+x²+x⁴))→x there. At the infinity patch u=0,w=c, 4c³=−1; the values are X=−12c,Y₁=−18,Y₂=0,r=2c,v=0, then E_± as above. No pole cases lost (v² at r=±1 is nonzero at 7).

## 2. Injectivity on rational divisor classes

Let Φ:J_C→E₁×E₂×E_+×E_− be the pushforward product from the four maps, with a rational point on each elliptic curve used as origin. On J_C for a degree-two quotient by involution g, pushforward then pullback is 1+g. For our first Klein-four group, 1+α+β+αβ=0 by trace to genus-0 quotient, so the sum over its three quotient pullback/pushforwards is [2]. For H, the two quotients give (1+σ)+(1+ησ)=[2] since hyperelliptic η acts as −1. Thus Φ's kernel is killed by 4 and Φ is an isogeny (target dimension 4), also in characteristic 7. Local point counts on the four curves at 7 are respectively 3,9,9,9, so #J_C(F₇)=2187 is odd. Prime-to-7 torsion injects into good reduction, and therefore Φ has trivial kernel on J_C(Q).

By the cited exact small Mordell–Weil groups, E₁(Q)={O}; E₂(Q)=E_−(Q)={O,(12,±36)}; E_+(Q)={O,(12,±4)}. Fix P_+=(1,0), P_−=(−1,0). For any Q-rational degree-three divisor D, evaluate Φ([D−3P_+]); because all four images of 3P_+ are O, the tuple is just the image sum of D. In the last three coordinates denote the options by 0,+,−; the first is always O. Rational-compatible tuples remain distinguishable in reduction mod 7 (three distinct points in each factor). Together with injectivity of Φ(Q), matching a mod-7 signature from any known divisor matches the rational divisor class.

## 3. Exact F₇ table and identification

The effective reduction of any rational effective degree-three divisor is a rational effective degree-three divisor. Enumerate Frobenius orbits of lengths 1,2,3 on C over F₇, F₄₉, F₃₄₃ respectively. Each orbit contributes its Frobenius sum on each target E. There are 6,36,86 places of the respective degrees. The 11 signatures compatible with rational points of E₁×E₂×E_+×E_− among effective degree-three divisors are exactly:
```
sig   degree1+1+1  degree2+1  degree3
000        6           0          2
+++        0           1          0
+--        0           1          0
-++        0           1          0
---        0           1          0
0++        1           0          0
0--        1           0          0
0+0        1           0          0
0-0        1           0          0
00+        1           0          0
00-        1           0          0
```
Use repetitions in the first column. All signs refer to E₂,E_+,E_− in that order. Below is exact replay using F₇[x]/(x²+1) and F₇[x]/(x³+2) (selected as the first monic irreducible from a fixed coefficient enumeration), standard finite Weierstrass group law and complete orbit enumeration; it verifies the maps on all enumerated points.

All eleven signatures have known rational effective representatives. Zero is 3P_+ (also 3P_−). The table below is independently evaluated by the same exact formula and reduction:
* 0++: 2P_++P_−; 0--: P_++2P_−.
* Q₀ is the degree-two place x²−x−1=0,y=1−x². Q₀+P_+ gives -++; Q₀+P_− gives ---.
* Q₁ is the place x²+x−1=0,y=1−x². Q₁+P_+ gives +++; Q₁+P_− gives +--.
* R₀ is the place x²+x+1=0,y=0. R₀+P_+ gives 0-0; R₀+P_− gives 00+.
* R₁ is the place x²−x+1=0,y=0. R₁+P_+ gives 00-; R₁+P_− gives 0+0.
All are valid by direct substitution: x⁶+4(1−x²)³−1=−3(x²−1)(x²−x−1)(x²+x−1), and x⁶−1=(x²−1)(x²+x+1)(x²−x+1).

## 4. Nonzero classes are rigid; zero is the vertical pencil

Any degree-three effective divisor D having h⁰(D)≥2 on this canonical curve has h⁰(D)=2 by Clifford. Geometric Riemann–Roch gives that its scheme-theoretic linear span is a line. Since the line meets B²=AC in a length-three subscheme, it lies on the quadric cone. Every line in the cone is a ruling through the vertex (its projection to the smooth conic otherwise would be a line contained in that conic). Thus D is exactly the scheme-length-three intersection of its ruling with C, i.e. a fiber of x:C→P¹. All such fibers are linearly equivalent, and the x=1 fiber is 3P_+ because y³ has order three there in x−1. Hence only the zero signature can have multiple effective representatives. Each other signature has a unique effective divisor even over Q̄, so the table's representative with support of degrees at most two excludes any cubic place.

Any irreducible rational effective divisor of degree three therefore has signature zero, is equivalent to 3P_+, and lies in that complete fiber pencil (which has h⁰=2 by degree three plus x). Its x-coordinate is rational by Galois-invariance. For affine rational x, if y≠0, y³=(1−x⁶)/4 has exactly one real root and two nonreal roots: it cannot give a totally real cubic point. When x,y are both rational, E₁(Q) trivial already forces x²=1 and y=0 without reduction. If an affine point is defined over a cubic field but not Q, its residue degree is three. This proves precisely the asked implication.

## Exact replay (plain JavaScript)
```javascript

function Field(p,n){
 const N=p**n,ra=new Int16Array(N*n);for(let a=0;a<N;a++){let t=a;for(let i=0;i<n;i++){ra[n*a+i]=t%p;t=Math.floor(t/p);}}
 const mod=x=>((x%p)+p)%p, Z=(a)=>mod(a);
 let pol=[0];if(n>=2){for(let v=1;v<N;v++){let a=[];for(let j=0;j<n;j++)a.push(ra[n*v+j]); if(a[0]&&Array.from({length:p},(_,k)=>k).every(k=>mod(a.reduce((t,z,j)=>t+z*k**j,k**n))!==0)){pol=a;break;}}}
 const A=(a,b)=>{if(n===1)return mod(a+b);let out=0,S=1;for(let i=0;i<n;i++,S*=p)out+=mod(ra[n*a+i]+ra[n*b+i])*S;return out;};
 const ng=a=>{if(n===1)return mod(-a);let o=0,S=1;for(let i=0;i<n;i++,S*=p)o+=mod(-ra[n*a+i])*S;return o;}
 const S=(a,b)=>A(a,ng(b)); const M=(a,b)=>{if(n===1)return mod(a*b);if(a<p&&b<p)return mod(a*b);let c=[0,0,0,0,0];for(let i=0;i<n;i++)for(let j=0;j<n;j++)c[i+j]+=ra[n*a+i]*ra[n*b+j];for(let i=2*n-2;i>=n;i--){const x=mod(c[i]);for(let j=0;j<n;j++)c[i-n+j]-=x*pol[j];}return c.slice(0,n).reduce((t,z,i)=>t+mod(z)*p**i,0);};
 const pow=(x,k)=>{let a=1;for(;k;k=Math.floor(k/2),x=M(x,x))if(k%2)a=M(a,x);return a;};
 let I=new Int32Array(N); const D=(a,b)=>{if(!b)throw Error('zero denom');if(I[b]===0)I[b]=pow(b,N-2);return M(a,I[b]);};
 return {p,n,N,ra,Z,A,ng,S,M,pow,D};
}
function Engine(F){
 const {p,n,N,Z,A,ng,S,M,pow,D}=F;
 const ES=[[0,-108],[0,-432],[-480,4048],[0,-432]].map(a=>a.map(Z));
 function eq(P,Q){return P===null?Q===null:Q!==null&&P[0]===Q[0]&&P[1]===Q[1];}
 function sum(e,P,Q){
  if(P===null)return Q;if(Q===null)return P;
  const [a,b]=ES[e], [x,y]=P,[X,Y]=Q;
  if(x===X&&A(y,Y)===0)return null;
  const s=x===X?D(A(M(Z(3),M(x,x)),a),A(y,y)):D(S(Y,y),S(X,x));
  const z=S(S(M(s,s),x),X);
  return [z,S(M(s,S(x,z)),y)];
 }
 function ff(x,y,inf){
  const X2=M(x,x), Q=S(1,X2);
  if(!inf&&Q===0){if(y!==0)throw Error('Invalid ±1');return [null,null,[Z(12),M(Z(4),x)],[Z(12),M(Z(36),x)]];}
  let X,Y,W,r,v;
  if(inf){X=M(Z(-12),y);Y=Z(-18);W=0;r=M(Z(2),y);v=0;}
  else {X=D(M(Z(12),y),Q);Y=D(M(Z(18),A(1,X2)),Q);W=D(M(Z(-36),x),Q);r=D(M(Z(-2),y),Q);v=D(M(M(Z(-3),x),A(1,X2)),M(Q,Q));}
  let r1=A(r,1),r2=S(r,1);
  let T1=r1?[A(Z(12),D(M(Z(2),r),M(r1,r1))),D(M(Z(4),v),pow(r1,3))]:null;
  let T2=r2?[A(Z(12),D(M(Z(18),r),M(r2,r2))),D(M(Z(36),v),pow(r2,3))]:null;
  let ans=[[X,Y],[X,W],T1,T2];
  for(let e=0;e<4;e++)if(ans[e]){let [a,b]=ES[e],[X,Y]=ans[e];if(pow(Y,2)!==A(A(pow(X,3),M(a,X)),b))throw Error('bad map '+JSON.stringify({e,p,n,x,y,inf,ans}));}
  return ans;
 }
 const RR=[null,[Z(12),Z(36)],[Z(12),Z(4)],[Z(12),Z(36)]];
 function key(E){let s='';if(E[0]!==null)return '-';for(let i=1;i<4;i++){let P=E[i],R=RR[i];if(P===null)s+='0';else if(eq(P,R))s+='+';else if(eq(P,[R[0],ng(R[1])]))s+='-';else return '-';}return s;}
 function trace(x,y,inf){
  let P=ff(x,y,inf),R=[null,null,null,null];
  for(let j=0;j<n;j++){for(let i=0;i<4;i++)R[i]=sum(i,R[i],P[i]);P=P.map(g=>g===null?null:g.map(z=>pow(z,p)));}
  if(R.some(g=>g&&g.some(z=>z>=p)))throw Error('Trace not in Fp');
  return R;
 }
 function places(){
  let C=Array.from({length:N},()=>[]);for(let y=0;y<N;y++)C[pow(y,3)].push(y);
  let seen=new Set,answer=[];
  function next(x,y,inf){
   let ss=inf?'I'+y:x+','+y;if(seen.has(ss))return;
   let X=x,Y=y,k=0,rep=[];
   do{seen.add(inf?'I'+Y:X+','+Y);rep.push([X,Y,inf]);X=pow(X,p);Y=pow(Y,p);k++;}while(X!==x||Y!==y);
   if(k!==n)return;
   answer.push({rep,tr:trace(x,y,inf)});
  }
  for(let x=0;x<N;x++)for(let y of C[D(S(1,pow(x,6)),Z(4))])next(x,y,false);for(let y of C[D(Z(-1),Z(4))])next(0,y,true);
  return answer;
 }
 return {sum,key,trace,ff,places,eq};
}
function report(p){
 const E1=Engine(Field(p,1));const D=[1,2,3].map(n=>Engine(Field(p,n)).places()); const out={},ct=[0,0,0];
 const add=(ts)=>ts.reduce((A,B)=>A.map((x,j)=>E1.sum(j,x,B[j])),[null,null,null,null]);
 function see(xs,k){const t=E1.key(add(xs.map(x=>x.tr)));if(t==='-')return;ct[k]++;if(!out[t])out[t]={n:[0,0,0],cases:[]};out[t].n[k]++;if(out[t].cases.length<8)out[t].cases.push(xs.map(x=>x.rep));}
 for(let a of D[2])see([a],2);
 for(let a of D[1])for(let b of D[0])see([a,b],1);
 for(let i=0;i<D[0].length;i++)for(let j=i;j<D[0].length;j++)for(let k=j;k<D[0].length;k++)see([D[0][i],D[0][j],D[0][k]],0);
 return {p,d:D.map(a=>a.length),ct,out};
}

const result=report(7);
if(JSON.stringify(result.d)!==JSON.stringify([6,36,86]))throw Error('bad point counts');
const expected=["000","+++","+--","-++","---","0++","0--","0+0","0-0","00+","00-"].sort();
if(JSON.stringify(Object.keys(result.out).sort())!==JSON.stringify(expected))throw Error('bad class list');
const F=Field(7,2),E=Engine(F),B=Engine(Field(7,1));
const {N,Z,S,A,M}=F;
const add=(V,W)=>V.map((v,i)=>B.sum(i,v,W[i]));
const P=[B.ff(1,0,false),B.ff(6,0,false)];
let checks=[B.key(add(add(P[0],P[0]),P[1])),B.key(add(add(P[1],P[1]),P[0]))];
for(let j=0;j<2;j++){
 let x0=null;
 for(let x=0;x<N;x++)if(S(j===0?S(M(x,x),x):A(M(x,x),x),1)===0){x0=x;break;}
 const T=E.trace(x0,S(1,M(x0,x0)),false);
 for(let k=0;k<2;k++)checks.push(B.key(add(T,P[k])));
}
for(let j=0;j<2;j++){
 const roots=[];
 for(let x=0;x<7;x++)if((x*x+(j===0?1:-1)*x+1)%7===0)roots.push(x);
 const T=add(B.ff(roots[0],0,false),B.ff(roots[1],0,false));
 for(let k=0;k<2;k++)checks.push(B.key(add(T,P[k])));
}
if(JSON.stringify(checks)!==JSON.stringify(["0++","0--","-++","---","+++","+--","0-0","00+","00-","0+0"]))throw Error('known classes');
const counts=[[0,-108],[0,-432],[-480,4048],[0,-432]].map(([a,b])=>{let c=1;for(let x=0;x<7;x++)for(let y=0;y<7;y++)if((y*y-x*x*x-a*x-b)%7===0)c++;return c;});
if(JSON.stringify(counts)!==JSON.stringify([3,9,9,9]))throw Error('bad Jacobian counts');
console.log(JSON.stringify({counts,places:result.d,sigs:Object.fromEntries(Object.entries(result.out).map(([k,v])=>[k,v.n])),checks}));

```

### Corollary: all degree-two places
If D is any quadratic place, D+P_+ is an effective rational divisor of degree three. If its signature is zero, it is a vertical fiber through P_+ and hence 3P_+, impossible because D is irreducible quadratic. Otherwise it must equal its class's unique listed representative. The only representatives that contain P_+ and leave an irreducible degree-two residual are Q₀+P_+, Q₁+P_+, R₀+P_+, R₁+P_+. Thus the four displayed degree-two places are the entire list, and only Q₀,Q₁ are real (over Q(√5)). This strengthened classification is the same proof bundle, not a separate count. The same table reran with different irreducibles t²+t+3 and t³+3 over F₇; all signatures and counts matched. The place counts also agree with the trace recurrence from elliptic traces 5,−1,−1,−1 at 7: #C(F₇)=6, #C(F₄₉)=78, #C(F₃₄₃)=264.
