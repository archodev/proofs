# More than 54 Morley-style equilateral triangles in an exceptional host

**Source:** [Original problem](https://mathoverflow.net/questions/428725/how-many-equilaterals-have-vertices-intersections-of-angle-trisectors-of-a-trian).

**Both requested scopes resolved.** [Spiridon Kuruklis, MO428725 (August 17, 2022)](https://mathoverflow.net/questions/428725/how-many-equilaterals-have-vertices-intersections-of-angle-trisectors-of-a-trian) asks whether the 54 known equilateral triangles exhaust all triangles with vertices obtained from intersections of the six angle-trisector lines at each host vertex. Exactly the known 54 occur generically, but **not** for every host. The triangle with angles 18°,36°,126° has 108 distinct, finite cross-apex intersections and exactly **61** equilateral triples among them. Four of the seven additions actually use trisectors from all three apexes (but only two distinct apex-pair types in each). Including the three host vertices as intersections of same-apex lines, if desired, changes its count to **89**, and leaves the generic count 54 unchanged. No claim of an optimal universal maximum.

## Conventions and priority

[Kuruklis, A Holistic Approach to Morley’s General Theorem, International Journal of Geometry 11(2) (2022), 91–100](https://ijgeometry.com/wp-content/uploads/2022/03/9.-91-100.pdf), §§2–5, counts the 6×6 line intersections for each of the three distinct-apex pairs, not same-apex intersections. It treats the full trisector lines for interior, exterior and explementary angles, and excludes angles that are multiples of 30° to avoid degeneracies; the witness satisfies that exclusion. The 54 constructions are prior: 18 standard extended Morley, 9 original Guy Faux, and 27 additional two-apex constructions. Do not claim the 54 constructions themselves. The open MO question also speculates that no other equilaterals use all three apexes, which is false if “use all three” means the union of apex labels is all three rather than one point of each pair type. In the stricter one-of-each-pair-type interpretation the 18 remain exhaustive on this witness and generically, not asserted here for every host.

The canonical MO question had no visible published answer. Searches by exact title, identifier, Morley trisector exhaustive/exceptional/54/61 and 18°–36°–126° found no exact prior. Related sources [Bremner–Goggins–M. Guy–R. Guy (2000)](https://matwbn.icm.edu.pl/ksiazki/aa/aa93/aa9327.pdf), [Gasteratos et al. (2017)](https://www.scielo.cl/pdf/cubo/v19n2/0719-0646-cubo-19-02-00073.pdf), and [Wessel’s Algebra and Morley’s Theorem (2026)](https://www.mdpi.com/3042-402x/3/2/9) address only proximal/same-family constellations or established constructions; [Svrtan–Veljan](https://www.academia.edu/125182361/Side_Lengths_of_Morley_Triangles_and_Tetrahedra) excludes other cases inside the usual prescribed 27 proximal triples rather than examining all 108 points. No absolute priority claim.

## A short, exact exceptional triangle

Take angles (A,B,C)=(18°,36°,126°) and normalize A=0, B=1, C above AB in the complex plane. At A, three full trisector lines of the second family are directed at 12°,72°,132°. At B take the first family relative to BC (argument 144°); three directions are 156°,216°,276°. The three points
[
 P=e^{i12^\circ},\qquad Q=e^{i252^\circ},\qquad R=e^{i132^\circ}
]
lie on those A lines respectively, and on the B lines of directions 276°,216°,156° respectively. Indeed for a unit point z=e^{iθ}≠1, arg(z−1)≡90°+θ/2 modulo 180°, giving 96°≡276°,216°,156°. They are an equilateral in their displayed order, and their circumcircle is the unit circle centered at A. It does not contain A, whereas the 12 known equilaterals per distinct apex pair have circumscribed circles through both corresponding apexes, by Theorems 1 and 4 of the 2022 paper. No alternative pairing arises, since the exact calculation below proves the full 108 intersections distinct. This is the extra labeled (20,25,30) in the certificate.

## Uniform parameterization and exact classification

Use a separate normalization B=0, C=1, A above BC; write the positive interior angle measures as α,β,γ. Set
[
 s=e^{2iα/3},\quad t=e^{2iβ/3},\quad ω=e^{2π i/3},\quad k=ω/(st).
]
The complex square of a unit direction along a full line is independent of the choice of orientation, and we denote it by λ. Use the baseline directions A→B, B→C and C→A (follow cyclically by the other side at each apex), so their squared unit directions are b=t³, 1, c=(st)³, respectively. The last equality follows because C→A has argument π−γ and α+β+γ=π. At apex X numbered A=0,B=1,C=2, let baseline λ₀=(b,1,c)_X and angle atom f=(s,t,k)_X. The six trisector lines, indexed u=0,…,5, have λ=λ₀ f^j ω^h, where j=1+floor(u/3) is 1 or 2 and h=u mod 3. This represents the two interior trisectors and their 60° and 120° shifts as full lines. These shifts are equivalent to taking the two threefold families of exterior and explementary angle trisectors.

For complex apex z, line λ is q−λ conjugate(q)=z−λ conjugate(z). Put L=b−c. From A on the baseline lines at B and C, z_A=b(1−c)/L and conjugate(z_A)=(1−c)/L. Thus multiplying the line-offset equation by L makes its right side
[
 c'_A(λ)=(b-λ)(1-c),\quad c'_B(λ)=0,\quad c'_C(λ)=L(1-λ).
]
The intersection for two distinct slopes λ,μ at distinct apexes is, after multiplying its coordinate by the common factor L,
[
 Q=N/D,\qquad N=μ c'_{\mathrm{first}}(λ)-λ c'_{\mathrm{second}}(μ),\quad D=μ-λ.
]
Order the 108 labels as i=36G+6u+v, with G=0,1,2 for AB,AC,BC and u and v the line indices at the smaller and larger numbered apex. If multiple same-apex intersections are admitted they add labels 108,109,110, with scaled coordinates b(1−c),0,L. Since multiplication by common nonzero L preserves similarity, the scaled coordinates suffice.

Let ρ=e^{iπ/3}=−ω², with ρ⁻¹=1−ρ. For three distinct labels i<j<k, their triangle is equilateral if and only if either choice q=ρ or q=ρ⁻¹ makes
[
 N_kD_iD_j-qN_jD_iD_k+(q-1)N_iD_jD_k=0. \tag{1}
]
In the symbolic Laurent ring Z[ω][s^±1,t^±1] the exact identity list has these patterns (h variables below are all mod 3):
* For any one apex pair, choose family j=1 or 2 independently at its two apexes and an offset h. Intersect the three matches with shifts ℓ and ℓ+h for ℓ=0,1,2. There are 12 triples per pair.
* For one of each pair type, select a,b,c∈{0,1,2} with a−b+c not congruent to 2. Use the line indices AB:(a,3+b), AC:(3−a mod the second family,c), BC:(−b mod the first family,3−c mod the second family). In plain integer formulas AC=(3+[−a]_3,c) and BC=([−b]_3,3+[−c]_3). There are 18 triples.
* There are no other generic triples, and no identities involving the host vertices.

For the exceptional host s=η,t=η², where η=e^{2π i/30} and ω=η¹⁰, the seven additional sorted labels among the 108 are
[
 (1,43,53), (7,36,51), (20,25,30), (36,85,98),
 (39,47,52), (43,72,92), (72,80,85).
]
The middle pair-type patterns include AB/AC/AC and AC/BC/BC. Both counts are exact, not based on numerical near-equalities.

## How the finite certificate proves exhaustiveness

The code below evaluates the line formulas over the prime field F_1000081. It checks primality by trial division, uses η=455647 of order 30, and takes ω=η¹⁰=416193. The field is large enough that these particular specializations have no spurious equalities. This latter assertion is not assumed: all hits are independently replayed in characteristic zero.

1. For the generic computation, specialize s=10,t=40. Every D and L is nonzero mod p, and all 111 resulting coordinates are distinct. Build a dictionary keyed by those coordinates; for each i<j form Q_i+ρ^±(Q_j−Q_i), and require any matching key k to exceed j. This detects every possible ordered relation (1). There are 54 field hits. Every true Laurent identity must be among them (specializing a Laurent identity cannot make it false). Conversely the code verifies each of the 54 via exact sparse Laurent arithmetic, reducing ω²=−1−ω. The listed 54 are therefore all identities. Each nonzero Laurent polynomial cannot vanish on an open subset of real angle pairs: on a small angle rectangle use the identity theorem for ordinary Laurent polynomials, first in s with t fixed, then on the coefficients in t. The real left sides are analytic, so a finite union of their proper zero sets has empty interior (and measure zero). The same applies to all forbidden parallelisms and coincidences, which the modular calculation also shows are nonidentities. Their complement is open dense, and that is the claimed generic scope.
2. In the special host, first compute the same search with s=η,t=η² in F_p. The order check means η satisfies Φ₃₀, so reduction defines a homomorphism from the integral cyclotomic ring (and the displayed localized coordinates). Nonzero D,L residues and pairwise distinct residues prove respectively that all the real intersections are finite and their locations are distinct. Any true exact equilateral relation must hit in F_p. There are 89 hits, 61 not using a host vertex. Each is verified using exact BigInt coefficient arithmetic mod Φ₃₀(X)=X⁸+X⁷−X⁵−X⁴−X³+X+1 in Z[X], and all 54 generic triples remain among them. This proves the exact counts.

## Exact reproducible replay (plain JS)

The modular branch multiplies numbers less than p, so integer products stay below p²<2^53. The symbolic proof uses only BigInt coefficients. Run the following with a standard JavaScript engine; it throws if any assertion fails.

```js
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
```

Output:
```json
{"p":1000081,"eta":455647,"w":416193,"generic":54,"exceptional":89,"crossApex":61,"extra":[[1,43,53,1],[7,36,51,-1],[20,25,30,-1],[36,85,98,1],[39,47,52,-1],[43,72,92,-1],[72,80,85,-1]],"genericTypes":{"1":36,"3":18},"exceptionalTypes":{"1":39,"2":4,"3":18}}
```

No public posting or external contact.
