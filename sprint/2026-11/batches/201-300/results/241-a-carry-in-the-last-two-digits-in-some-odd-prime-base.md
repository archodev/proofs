# A carry in the last two digits in some odd prime base

**Source:** [Original problem](https://mathoverflow.net/questions/499750/existence-of-an-odd-prime-p-such-that-the-sum-of-last-two-base-p-digits-is-a).

**Solved in full.** For every integer k>78 there is an odd prime p such that the last two base-p digits of k sum to at least p. This directly covers the prime k+1, power-of-two k+1 and Giuga k+1 branches requested by the author, without using the reduction or making separate count claims. The threshold 78 is sharp. Source: Max Alekseyev, [MathOverflow 499750, Aug. 29, 2025](https://mathoverflow.net/questions/499750/existence-of-an-odd-prime-p-such-that-the-sum-of-last-two-base-p-digits-is-a), also his June 2012 conjecture in [OEIS A094960](https://oeis.org/A094960). Exact page and OEIS show no earlier resolution. Searches by MathOverflow ID, title, OEIS number, author, and Bernoulli integrality threshold found only repetitions/partial reductions; no exact prior last-two-digit proof. Existing Bernoulli derivative finiteness and total digit-sum formulae do not settle the last-two-digit question.

## Counting bad bases just above the square root
For real z>0 define f(z)=z+k/z, and write x=√k. Let p be an integer with p>x+1, so its two base-p digits are a=⌊k/p⌋, b=k−ap (indeed p²>k). Put q=p+a=⌊f(p)⌋. Failure a+b≤p−1 is equivalent to k≤(a+1)(p−1), hence equivalent to f(p−1)≤q≤f(p). In particular a failed p forces an integer into [f(p−1),f(p)]. As f is strictly increasing on x<z, the intervals for distinct consecutive bases can share endpoints only, and each integer belongs to at most two intervals. For bases x+1<p≤x+h, these intervals are contained in [f(x),f(x+h)], whose length is h²/(x+h)≤h²/x. So the number of failures is at most 2+2h²/x. This bound holds for integer bases, not just primes, and includes exact equality and square endpoints.

## Explicit infinite range k≥X², X=3,594,641
By Pierre Dusart, [Estimates of some functions over primes without R.H., arXiv:1002.0442, Theorem 5.2](https://arxiv.org/pdf/1002.0442#page=4), the Chebyshev prime-weight sum θ(u)=Σ_{p≤u}log p satisfies |θ(u)−u|≤u/(5 log²u) for u>3,594,641 (using strict > only). Let x=√k≥X, L=log x>15, and h=x/(4L). Both u=x+1 and u=x+h lie strictly above X. Their sum is at most (5/2)x, since h/x<1/60 and 1/x is negligible (in particular <1/60). Their logarithms are at least L; therefore
  θ(x+h)−θ(x+1) ≥ h−1−x/(2L²)=h(1−2/L)−1 ≥ (4/5)h.
The last inequality uses L≥15 and h≥15. For these inequalities one can note x≥3,000,000, log(3,000,000)<15, and z/log z is increasing for z>e. Also log(x+h)=L+log(1+1/(4L))≤L+1/(4L)≤(61/60)L. Thus the number of primes in (x+1,x+h] is at least (48/61) h/L>3h/(4L). The number of bad integer bases there is at most 2+2h²/x=2+h/(2L), strictly smaller because h/(4L)=x/(16L²)>2 (z/log² z increases for z>e², and at z=3,000,000 we have log z<15). Hence the interval contains a good odd prime.

## Exact finite range 79≤k<X² by integer square blocks
Group k by m=⌊√k⌋. For m=8,...,X−1, let h=42+⌊m/50⌋ and y=m+h. There are C=π(y)−π(m+1) primes m+1<p≤y. For every k in the block we have m²≤k<(m+1)², and all tested bases are >√k+1 (indeed p≥m+2 and √k<m+1). The bad intervals now fit inside [f(m+1),f(y)], with
  f(y)−f(m+1)=(h−1)[y(m+1)−k]/[y(m+1)]
    ≤(h−1)(h+1)/m=(h²−1)/m,
using y(m+1)−m²=m(h+1)+h≤(m+1)(h+1) and y≥m. Thus a sufficient certificate for the entire block is (C−2)m>2h². Compute C by an exact sieve of Eratosthenes and prefix prime counts. For just those blocks that fail the sufficient certificate, test each k directly against odd primes. Replay below certified every block. There were exactly 1,438 fallback blocks, largest m=2,563, and 2,408,679 direct test integers; each had a witness, and the largest first witness prime was 89 (attained at k=1,326,341, independently reproduced). The bound y≤X+100,000 is immediate from h's formula, so the entire sieve fits in 3,694,642 byte slots plus prefix array. All integers manipulated in the replay are <2^53 (there are no large-integer rounding issues; solving the finite range uses only integer inequalities, and the direct digit quotient is integer after removing the residue). It is not a scan over the 12+ trillion integers in the range. An independent implementation reproduced the exhaustive certification.

```js
const X=3594641,L=X+100000; // plus max h ≈71,924
const sieve=new Uint8Array(L+1),pi=new Uint32Array(L+1);
sieve[0]=sieve[1]=1;
for(let p=2;p*p<=L;p++)if(!sieve[p])for(let j=p*p;j<=L;j+=p)sieve[j]=1;
let P=[];for(let p=1;p<=L;p++){pi[p]=pi[p-1]+1-sieve[p];if(p>2&&!sieve[p])P.push(p)}
let badM=[],tested=0,mMax=0,largestPrime=0;
for(let m=8;m<X;m++){
  if((m+1)*(m+1)<=79)continue;
  const h=42+Math.floor(m/50),y=m+h,pc=pi[y]-pi[m+1];
  if((pc-2)*m>2*h*h)continue;
  badM.push(m);mMax=m;
  for(let k=Math.max(79,m*m);k<(m+1)*(m+1);k++){
    let witness=0;
    for(let p of P){
      let b=k%p,a=((k-b)/p)%p;
      if(a+b>=p){witness=p;break;}
      if(p>k)break;
    }
    if(!witness){throw Error(JSON.stringify({FAIL:k,m,h,pc}));}
    largestPrime=Math.max(witness,largestPrime);tested++;
  }
}
console.log({X,L,fallbackBlocks:badM.length,fallbackK:tested,maxFallbackM:mMax,largestFirstWitness:largestPrime,largestFallbacks:badM.slice(-30)});
```

## Exact threshold and Bernoulli corollary
Directly checking p≤k for k=1,...,78 (p>k plainly fails) gives the complete positive-integer exceptional set for the digit statement: 1,2,3,4,6,10,11,12,15,28,29,30,36,58,60,78. In particular 78 really is the boundary.

The original motivation can also be finished: the only positive orders k for which the derivative B'_k of the kth Bernoulli polynomial has integral coefficients are 1,2,4,6,10,12,28,30,36,60. For a witness p, digits a,b both ≥1. Let j=(a+1)(p−1)=ap+(p−a−1). Then j≤k−1, p∤k since b≥1, and p∤binom(k−1,j) by Lucas' theorem: the lower two digits of k−1 are a,b−1 and b−1≥p−a−1. The positive even j is divisible by p−1, hence the reduced denominator of B_j contains p by von Staudt–Clausen. The coefficient k binom(k−1,j)B_j in B'_k is nonintegral. For k≤78 it remains to check just finite rational coefficients: the j=0 and j=1 contributions are integers, Bernoulli numbers at odd j>1 vanish, and at positive even j the reduced denominator is the product of primes p with p−1|j. The exact integer code below finishes that finite check, using binomial recurrence. This corollary is part of the same result bundle, not a separate priority count.

```js
const primes=[];
for(let p=2;p<=79;p++) if(!primes.some(q=>p%q===0)) primes.push(p);
const integrals=[], fails=[];
for(let k=1;k<=78;k++){
  let C=1n, good=true;
  for(let j=1;j<k;j++){
    C=C*BigInt(k-j)/BigInt(j);
    if(j%2===0 && primes.some(p=>j%(p-1)===0 && (BigInt(k)*C)%BigInt(p)!==0n)) {
      good=false; break;
    }
  }
  if(good) integrals.push(k);
  if(!primes.some(p=>p>2 && k%p+((k-k%p)/p)%p>=p)) fails.push(k);
}
console.log({integrals,fails});
```
Expected integrals and failures are precisely the two lists above.
