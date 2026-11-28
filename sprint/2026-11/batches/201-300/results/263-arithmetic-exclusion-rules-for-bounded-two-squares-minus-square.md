# Arithmetic exclusion rules for bounded two-squares-minus-square representations

**Source:** [Original problem](https://mathoverflow.net/questions/513036/conditions-on-numbers-n-with-only-bad-representations-n-x2-y2-z2).

Primary question: Ingo Althoefer, https://mathoverflow.net/questions/513036/conditions-on-numbers-n-with-only-bad-representations-n-x2-y2-z2 . It requests arithmetic filters, rather than brute-force enumeration, reducing possible bad n to a density-zero set. The original Erdős 1148 question (finiteness of bad n) is already proved in Chojecki arXiv:2603.18087, https://arxiv.org/abs/2603.18087, using Duke–ELMV; its largest bad n and an unconditional effective threshold are not settled by this note. The distinct arithmetic filters below are elementary and output a representation when they reject a candidate, but do not claim first density-one result.

## Two short primality filters

Let m=floor(sqrt n), δ=n−m², so 0≤δ≤2m. “Good” means n=x²+y²−z² with integers 0≤x,y,z≤m. If δ=0 use x=m,y=z=0. If δ is odd, write δ=((δ+1)/2)²−((δ−1)/2)² and set x=m; both roots are ≤m. If δ=4a>0, use δ=(a+1)²−(a−1)², again both roots are ≤m. Hence bad implies δ≡2 mod4.

Assume m≥4 and δ≡2 mod4. Then both numbers
    P = δ+2m−1 = n−(m−1)²,
    Q = 2m+2−δ/2 = ((m+2)²−n)/2
must be prime if n is bad. For P, if composite then P=ab with odd 3≤a≤b; since a+P/a decreases up to √P, a+b≤3+P/3≤3+(4m−1)/3≤2m. Hence x=m−1,y=(a+b)/2,z=(b−a)/2 gives a certificate. For Q, if composite then Q=ab with 3≤a≤b similarly, yielding a+b≤3+(2m+1)/3≤m+2. Then
    x=m+2−a, y=m+2−b, z=m+2−a−b
are in [0,m], and x²+y²−z²=(m+2)²−2ab=n. This second filter has a distinct near-corner geometry. In general any even e≥2 with ((m+e)²−n)/2=ab, a,b≥e and a+b≤m+e gives the same certificate x=m+e−a, y=m+e−b, z=m+e−a−b. The pair of primality filters requires only two (polylogarithmically decidable) primality tests. Per m, P alone allows at most π(4m), already yielding candidate set O(X/log X) up to X, irrespective of the known finiteness theorem. They obey P+2Q=6m+3.

## Closed-form congruence sieve, no primality test on P or Q needed

Fix m≥4. For every odd prime q with q²≤2m, define
    S_(m,q) = { (m−j)²−m² (mod q) : j odd, 1≤j≤q−2 }.
If δ≡2 mod4 lies in S_(m,q), pick corresponding j and t=n−(m−j)². Here j≤m, t is odd positive, q|t, and t≤2m(j+1)≤2m(q−1). Consequently q+t/q≤q+2m(1−1/q)≤2m, so x=m−j,y=(q+t/q)/2,z=|q−t/q|/2 gives a certificate. The (q−1)/2 input values m−j are distinct, and squaring has fibers of size at most two, hence |S_(m,q)|≥(q−1)/4≥q/6.

Thus an explicit arithmetic superset of all bad n, besides m<4, consists of δ≡2 mod4 avoiding S_(m,q) for every such prime. Two quantitative versions (these bound *the stated candidate sets*, not merely the actual bad set):
1. Take only primes q≤y=⌊c log m⌋ (also q²≤2m), with small absolute c. Their product L≤m by the elementary Chebyshev bound θ(y)≪y, so CRT says the number of candidate δ in [0,2m] is ≤(2m+1+L)(5/6)^(π(y)−1). By the Chebyshev lower prime count this gives O(X exp(−c' log X/loglog X)) overall. The tests are bit-polynomial in log n and use only congruences, not factorization of large integers. For density zero alone, an even more elementary fixed number of primes argument suffices: for any k select k odd primes, take m beyond their squares, and count ≤(5/6)^k times a full large interval plus O(their fixed product).
2. Take all such primes up to Q0=⌊sqrt(2m)⌋. For the δ candidate set C in the m-shell, counts c_r mod q occupy at most 5q/6 classes, so by Parseval and Cauchy,
       Σ_{a=1}^{q−1}|Σ_{δ∈C} exp(2π i aδ/q)|²
         = q Σ_r c_r²−|C|² ≥ |C|²/5.
   The fractions a/q for these primes and 1≤a<q are all reduced and separated on the circle by ≥1/Q0². The standard additive large sieve therefore bounds the sum over q,a by (2m+1+Q0²)|C|. Thus |C|≪m/π(Q0)≪sqrt(m)log m, totaling O(X^(3/4)log X). This is close to Chojecki's January reported quantitative scale; it is not claimed as an improvement over his stated O(X^(3/4)) count bound. The bit-polynomial and/or two-test filters are distinct practical conditions.

## Exact finite replay to 10^9

The Erdős 1999 problem booklet explicitly reports coverage through 10^6 with largest bad n=6563. The following independent exact replay identifies the same largest exceptional value through 10^9. This is not an absolute cutoff and not a claim that no one has checked as far before. It uses two primality predicates and tests at most 24 additional near-square anchors before exhaustively checking only the final 73 small cases and the 15 n with m<4.

Use the standard sieve of Eratosthenes for primality array C[0..4 floor(√X)+4]. For odd t≤T=100 floor(√X)=3,162,200 precompute s[t]=min_{a,b odd,ab=t}(a+b) by iterating odd a=1..√T ascending, b=a,a+2,... with ab≤T, writing s[ab]=a+b. The later a gives the smaller sum, because a≤√t. Then:

    X=10^9; R=31622; J=49; T=3162200
    for m=4..R:
      for delta=2,6,10,... <=min(2*m,X-m*m):
        if not prime[delta+2*m-1]: continue
        if not prime[2*m+2-delta/2]: continue
        if any(s[delta+j*(2*m-j)] <= 2*m for odd j=3..min(J,m)):
          continue
        record m*m+delta

Counters in order (δ≡2 mod4 for m≥4, first-prime, second-prime, all bounded shifts fail): [249999996,45696054,13407583,73]. The 73 survivors are [22,27,35,38,42,55,59,66,78,83,87,95,110,118,123,131,143,150,187,210,222,227,255,262,266,278,299,303,323,326,395,402,447,483,502,551,563,590,618,635,678,735,755,838,843,867,902,930,942,1003,1007,1034,1091,1162,1190,1295,1326,1482,1523,1770,1790,2067,2103,2407,2483,2598,2782,3422,3495,4686,5447,5727,6563].


Every remaining n is verified bad by iterating 0≤x≤y≤m and checking whether x²+y²−n is a nonnegative perfect square ≤m². The small m<4 check adds {3,6,11,15}, so exactly 77 bad values through 10^9; all 77 are ≤6563. The array sizes were finite (3.2 million plus 126,493 primality entries). All arithmetic involved integral exact binary64 operations with values below 2^53.

## Priority and exact distinction

* Chojecki's March proof settles eventual existence, not an explicit threshold or the exact maximum. Althoefer explicitly asks arithmetic conditions as a separate practical problem.
* In January Chojecki's public note https://www.ulam.ai/research/erdos1148.pdf, §2.1, already gives the general factor criterion and seeks divisors in a short interval of size ≈sqrt(m) for x close to m. Theorem 1 states O_ε(X^(3/4+ε)) exceptions, and proof claims O(X^(3/4)). As written, its §2.4 mistakes congruence of squares modulo composite d for just ± roots (e.g. 1²≡4² mod15) and its additive large sieve treatment includes repeated fractions; this note does not rely on that argument. Our prime-modulus large sieve on explicitly excluded classes avoids both issues.
* Tao's indexed Feb 4 contribution in https://www.erdosproblems.com/forum/thread/1148?order=oldest explicitly describes another density-one proof by short-interval second moment; the embedded write-up is not reachable through direct public reader in this session (403) and no exact rate quoted from that post. The density-one assertion itself was therefore prior regardless of January proof issues.
* MO visible comments mention an arithmetic test involving zero-free regions/class-number-regulator; they do not give the two single-form primality filters or the closed congruence classes above. Searched exact title, dates, source, 6563 and finite bound 10^9; no matching explicit filters or same finite audit found. Since existence/density is prior and the exact largest remains unresolved, conservatively retain this as a useful new partial/improvement, not a new resolution of Erdős 1148.

### Standalone exact replay (Node.js or standard JS)

const X=1_000_000_000,R=Math.floor(Math.sqrt(X)),J=49,T=2*(J+1)*R;
const sums=new Uint32Array(T+1);
for(let a=1;a*a<=T;a+=2) {
  for(let t=a*a,b=a;t<=T;t+=2*a,b+=2) sums[t]=a+b;
}
const composite=new Uint8Array(4*R+5); composite[0]=composite[1]=1;
for(let p=2;p*p<composite.length;p++) if(!composite[p]) {
  for(let i=p*p;i<composite.length;i+=p) composite[i]=1;
}
const searched=[0,0,0,0], survivors=[];
for(let m=4;m<=R;m++) {
  const U=Math.min(2*m,X-m*m);
  for(let d=2;d<=U;d+=4) {
    searched[0]++;
    if(composite[d+2*m-1]) continue;
    searched[1]++;
    if(composite[2*m+2-d/2]) continue;
    searched[2]++;
    let good=false;
    for(let j=3;j<=Math.min(J,m);j+=2) {
      const t=d+j*(2*m-j);
      if(sums[t] && sums[t]<=2*m){good=true;break;}
    }
    if(!good) {searched[3]++;survivors.push(m*m+d);}
  }
}
function represented(n) {
  const m=Math.floor(Math.sqrt(n));
  for(let x=0;x<=m;x++) for(let y=x;y<=m;y++) {
    const t=x*x+y*y-n;if(t<0||t>m*m) continue;
    const z=Math.floor(Math.sqrt(t));if(z*z===t)return true;
  }
  return false;
}
const bad=[];
for(let n=1;n<16;n++)if(!represented(n))bad.push(n);
for(const n of survivors)if(!represented(n))bad.push(n);
if(String(searched)!=="249999996,45696054,13407583,73" ||
   bad.length!==77 || bad.at(-1)!==6563) throw Error("unexpected replay");
console.log({X,searched,bad});

Largest previously located explicit finite scan bound is 10^6 in the July 1999 problem booklet, p.4 problem 1.25 https://raw.githubusercontent.com/plby/lean-proofs/fbde2f6e550546e6779cb184582463fff7d86e60/favorite/favorite.pdf . The source forum is publicly indexed but direct thread/attachments are 403 in this read tool. No stronger finite audited range was verified from registry, paper, or indexed terms, so this gives independent coverage, not a completeness claim on online priority.
