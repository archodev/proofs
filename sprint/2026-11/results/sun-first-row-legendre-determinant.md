# Zhi-Wei Sun's first-row-modified Legendre determinant (MO310301)

**Full affirmative resolution, not just a congruence.** For every prime p≡1 mod 4, the negative determinant in [Sun's September 2018 question](https://mathoverflow.net/questions/310301/a-determinant-problem-for-primes-p-equiv-1-pmod4) is a nonzero odd integer square. Its square root up to sign is the determinant of an explicit integer matrix of order (p−5)/4.

## Proof

Let n=(p−1)/2, G be the subgroup of nonzero squares in F_p^*, and χ the Legendre symbol with χ(0)=0. Relabel simultaneous row and column indices i,j=1,...,n by x=i²,y=j². This labels all of G once: the only representatives ±j of a square cannot both be in this range. Relabeling does not change the determinant since any ordering change permutes rows and columns simultaneously.

Let B_{x,y}=χ(x+y), the matrix without the first-row modification. Since x is a nonzero square, this is f(y/x) for f(t)=χ(1+t). The new first row (x=1) of A is η(y)=χ(j) if y=j². This definition does not depend on choosing j versus −j because p≡1 mod 4, and it is the unique order-two character on G: by Euler's criterion χ(j)=j^n=(j²)^(n/2).

For each complex character ψ of G let v_ψ have coordinates ψ(x). These form a basis by character orthogonality. Substitution y=xt gives
    Bv_ψ=λ_ψ v_ψ,   λ_ψ=Σ_(t∈G) f(t)ψ(t).
Since f(t)=f(t^−1) (multiply the argument by the square t), λ_ψ=λ_(ψ^−1). B is also symmetric as is immediate from χ(x+y).

The first-row replacement simply drops the η-eigenvalue from the determinant product, without assuming any eigenvalue is nonzero. To see this rigorously, let z be an indeterminate, B_z=B+zI invertible over C(z), and A_z obtained from B_z by replacing its row x=1 by η^T. Multiplying B_z on the left by the identity with row x=1 replaced by η^T B_z^(−1) gives A_z. The extra determinant factor is the entry of η^T B_z^(−1) at x=1, which equals 1/(λ_η+z) since η^T is a left eigenvector (B symmetric) and η(1)=1. Thus det A_z=∏_(ψ≠η)(λ_ψ+z). Both sides are polynomials; specialize z=0.

The trivial character eigenvalue λ_1 is −1. Indeed
    λ_1=(Σ_(t≠0)χ(1+t)+Σ_(t≠0)χ(t(t+1)))/2.
The first sum is −1 by translation and removal of t=0. The second equals Σ_s χ(s²−1) by completing the square s=2t+1; the previously removed t=0 contributes zero. There are exactly p−1 solutions of u²=s²−1 in F_p because (s−u)(s+u)=1 and either nonzero factor uniquely determines s,u. Hence p+Σ_s χ(s²−1)=p−1, yielding the second sum −1 too.

For an explicit integer square root, choose any one representative of each inverse pair {x,x^−1} in G outside the two fixed elements ±1; call the resulting set S. Multiplicative inversion R acts on functions by (Rg)(x)=g(x^−1); B commutes with it since f(t)=f(t^−1). Thus B preserves the integral anti-invariant lattice W with basis e_x−e_(x^−1), x∈S. In this basis its restriction has matrix
    D_{x,y}=χ(x+y)−χ(x+y^−1)     (x,y∈S).
In the complexification W has one eigenvector v_ψ−v_(ψ^−1) from each pair of distinct inverse characters; only trivial 1 and η are self-inverse because G is cyclic of even order. Therefore
    det A = λ_1 ∏_{pairs {ψ,ψ^−1}} λ_ψ² = −(det D)².
The determinant det D is an integer by construction. It is odd: modulo 2, B=J+P, where J is all ones and P sends x to −x, because χ(x+y) reduces to 1 except at y=−x. J kills W already over Z. Multiplication by −1 takes inverse pairs to inverse pairs and commutes with inversion, so P acts on the chosen W-basis as a signed permutation, a permutation modulo 2. Thus D has determinant 1 modulo 2, proving the exact positive odd-square assertion. For p=5, S is empty and det D=1 by convention, so the smallest prime is included. This proof uses no analytic estimates or class number results.

## Priority screen and reproducibility

Exact source is the first-row-modified p≡1 mod 4 matrix, not Sun's [unmodified p≡3 mod 4 determinant](https://mathoverflow.net/questions/310192/is-det-big-big-fraci2j2p-big-big-1-le-i-j-le-p-1-2-always-a-squ) nor the separate [replacement-row χ(i±j) determinant at p≡3 mod 4](https://mathoverflow.net/questions/310381/a-new-determinant-question-for-primes-p-equiv3-pmod4), which has a MathOverflow solution. [Qunxing QX-P-002027](https://www.qunxingmath.org/p/QX-P-002027/) specifically screened this exact variant on Nov 20, 2026 and considers it open with weak evidence; their source note correctly excludes [Yang–Zhang 2605.19502v3](https://arxiv.org/html/2605.19502v3), which uses different matrices. Original canonical shows no answer; targeted searches by title, ID, exact sample square roots and kernel including arXiv/TruReTuring/MathDB/LeftToSolve found no exact previous proof. The direct plausible LeftToSolve mo-310301 page and API route were inaccessible through the public read tool, not established 404s. As usual this is a bounded priority screen, not a claim no unpublished proof exists.

Exact integer replay independently builds A and D and performs Bareiss for all primes p≡1 mod 4 through 257 (23 cases), matching all nine published example roots after taking absolute values. For an example beyond the posed sample table, at p=197 one gets det D=89991603144068742045536594240591275675921 and det A=−8098488636439563098498476656326116828268520843368526861441142237515015835419198241. A D-only replay at p=1009 uses D of order 251 and gives this 296-digit root exactly:
    40624738935486388336631327553482609850968035858459410739612265302209081998653597505515077319245931752913494531616451832774165641536139088004580271205781436041716238725205785619388990341186941301279411596280797767821839464934643866491708716801342850155174327329039285076611085948635013090527246875
Its square is −det A by the theorem, not a separate novelty or a direct full-size numeric replay.

```js

function bareiss(A){
 const n=A.length;if(!n)return 1n;
 let sign=1n,d=1n;
 for(let i=0;i+1<n;i++){
  let k=i;while(k<n&&!A[k][i])k++;
  if(k===n)return 0n;
  if(k!==i){[A[k],A[i]]=[A[i],A[k]];sign=-sign;}
  const v=A[i][i];
  for(let r=i+1;r<n;r++){
   const a=A[r][i];for(let c=i+1;c<n;c++)
    A[r][c]=(v*A[r][c]-a*A[i][c])/d;
   A[r][i]=0n;
  }
  d=v;
 }
 return sign*A[n-1][n-1];
}
function check(p, direct=true){
 if(p%4!==1)throw p;
 for(let q=2;q*q<=p;q++)if(p%q===0)throw p;
 const chi=new Int8Array(p).fill(-1), iv=new Int32Array(p), n=(p-1)>>1;
 chi[0]=0;iv[1]=1;
 for(let j=1;j<=n;j++)chi[(j*j)%p]=1;
 for(let j=2;j<p;j++)iv[j]=p-Math.floor(p/j)*iv[p%j]%p;
 const S=[];
 for(let j=2;j<p-1;j++)if(chi[j]===1&&j<iv[j])S.push(j);
 if(S.length!==(p-5)/4)throw S;
 const D=S.map(x=>S.map(y=>BigInt(chi[(x+y)%p]-chi[(x+iv[y])%p])));
 const q=bareiss(D);
 if(!(q%2n))throw [p,q];
 const m=-(q*q);
 if(direct){
  const A=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>BigInt(i?chi[((i+1)**2+(j+1)**2)%p]:chi[j+1])));
  const d=bareiss(A);
  if(d!==m)throw [p,d,m];
 }
 return [p,q.toString(),m.toString()];
}
for(const p of [5,13,17,29,37,41,53,61,73,89,97,101,109,113,137,149,157,173,181,193,197,229,257])console.log(check(p));
console.log(check(1009,false));

```
