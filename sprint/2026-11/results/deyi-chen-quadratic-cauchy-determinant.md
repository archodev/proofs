# Deyi Chen's quadratic Cauchy determinant, exact full proof

Primary problem: Deyi Chen's July 6, 2022 comment labeled **Conjecture 4′**, lines 82–86 of [MO425728](https://mathoverflow.net/questions/425728/some-p-adic-congruences-involving-permutations). This is a separately posed conjecture in a comment, not one of Zhi-Wei Sun's numbered (1)–(7). For every odd prime p, take the (p−1)×(p−1) matrix A over F_p, indexed by nonzero x,y, with zero diagonal and A_xy=(x²+y²)/(x−y) off-diagonal. The assertion, proved here as a polynomial identity, is

    det(λ I + A) = λ^(p−1) + 1/4 in F_p[λ].

## Proof

Write n=p−1. For any integer r let S_r= sum_{t∈F_p*, t≠1} t^r/(1−t); it is periodic in r modulo n. The change t→t^(-1), including its self-paired element −1, gives 2S_0=p−2 and hence S_0=−1. For r≥1,

    S_r−S_(r−1) = −sum_{t∈F_p*, t≠1} t^(r−1).

At r=1 the right side is 2 in F_p. For 2≤r≤p−2, it is 1 by the power-sum identity for F_p*. Thus S_r=r for 1≤r≤p−2.

For 0≤r≤p−2 let v_r have coordinate x^r at each x∈F_p*. These n vectors form a basis, since a polynomial of degree ≤p−2 cannot vanish at all n distinct points unless it is zero. Also v_(r+n)=v_r. In the formula for Av_r at x, substitute y=xt, obtaining exactly

    Av_r = (S_r+S_(r+2)) v_(r+1).

For p≥5 the cyclic weights are 1 at r=0, 2(r+1) for 1≤r≤p−3, and −1 at r=p−2. At r=p−3 the second index r+2=p−1 wraps to zero; then S_(p−3)+S_0=−3−1=−4=2(p−2), consistent with the stated formula. At r=p−2 the second index wraps to 1, so the weight is −2+1=−1. For p=3 the two weights are 1 and −1 directly by periodicity, giving the same formulas with empty middle range.

The determinant in this basis has only the all-diagonal and all-shift permutation terms: choosing a shift in one column forces the next column to shift. The cyclic permutation has sign −1 because n is even. Since Wilson gives (p−2)!=1 and Fermat gives 2^(p−1)=1 in F_p, the weight product is

    −∏_{r=1}^{p−3} 2(r+1) = −2^(p−3)(p−2)! = −1/4.

Thus the determinant is λ^n−(−1/4), as claimed.

The same method independently gives the jk/(j−k) clause of Chen's Conjecture 1′, since the jk numerator yields weights S_(r+1) instead of S_r+S_(r+2). Their product is −(p−2)!=−1, and the shifted determinant is λ^n+1. This closely related clause is not proposed as an additional count here.

## Prior-art screen and source distinction

Yang–Zhang [Sun-type determinant and permanent congruences, arXiv:2605.19502v3, 27 May 2026](https://arxiv.org/html/2605.19502v3), published before this sprint, already answers **all of Sun's (1)–(7)**. Specifically, their (129) is Sun (1); Lemma 14 evaluating det(I+tC_p) gives (2); (131)–(132) are (3)–(4) (the trivial p=2 extension of (3) has a 1×1 matrix); both (130) and (82) are the unsigned and signed sides of (5), respectively (m=1 is direct); Theorem 4 and (135) are (6)–(7). Their (18) also implies Chen's Conjecture 2′ by the factor p^4 when p≡3 mod 4; (82) implies Chen's 3′ polynomial version. Their full-size Cayley kernel has numerator j+k, and their half-size quadratic Cayley kernel has denominator j²−k². Neither is Chen's target numerator j²+k² and denominator j−k on all F_p*. Their weighted cyclic basis machinery is relevant prior method, not an explicit evaluation of the distinct target.

The primary comment remains visible, canonical thread has no posted answer body. Exact searches of the rational kernel, contributor name, original URL and phrase, including site-restricted Left to Solve/MathDB/TruReTuring searches, found only the original comment and unrelated determinants involving Legendre symbols. Left to Solve's linked catalogue API demonstrates mo- IDs, but the direct possible /p/mo-425728 and /api/problems/mo-425728 return inaccessible through the read tool; this is not asserted to be a verified 404. No exact prior evaluation was found in the screened evidence. The method is intentionally elementary, so do not claim a broader priority theorem.

## Independent finite replay

Direct modular Gaussian elimination below verifies both the Chen 4′ target and related Chen 1′ kernel, 420 total matrix evaluations (all λ in F_p for p≤31, and λ=0,1,2,−1 for remaining odd primes p<97). The polynomial proof above covers all p and λ without computation.

```js
function det(A,p){
  let d=1;
  const iv=new Int32Array(p);iv[1]=1;for(let a=2;a<p;a++)iv[a]=p-Math.floor(p/a)*iv[p%a]%p;
  for(let j=0;j<A.length;j++){
   let k=j;while(k<A.length&&!A[k][j])k++;if(k===A.length)return 0;
   if(k!==j){[A[k],A[j]]=[A[j],A[k]];d=p-d;}
   const b=A[j][j];d=d*b%p;
   for(let i=j+1;i<A.length;i++)if(A[i][j]){const m=A[i][j]*iv[b]%p;for(let q=j+1;q<A.length;q++)A[i][q]=(A[i][q]-m*A[j][q]+p*p)%p;}
  }
  return d;
}
function checks(){
 let count=0;
 for(let p=3;p<97;p+=2){if(Array.from({length:Math.floor(Math.sqrt(p))-1},(_,i)=>i+2).some(q=>p%q===0))continue;
  const iv=new Int32Array(p);iv[1]=1;for(let a=2;a<p;a++)iv[a]=p-Math.floor(p/a)*iv[p%a]%p;
  const lams=p<=31?Array.from({length:p},(_,i)=>i):[0,1,2,p-1];
  for(const l of lams)for(const type of ["chen4","chen1"]){
    const A=Array.from({length:p-1},(_,i)=>Array.from({length:p-1},(_,j)=>j===i?l:(type==="chen4"?((i+1)**2+(j+1)**2):(i+1)*(j+1))*iv[(p+i-j)%p]%p));
    const d=det(A,p), want=((l?1:0)+(type==="chen4"?iv[4%p]:1))%p;
    if(d!==want)throw [p,l,type,d,want];count++;
  }
 }
 return count;
}
console.log(checks());
```
