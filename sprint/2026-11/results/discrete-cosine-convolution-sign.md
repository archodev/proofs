# Pointwise convolution sign for sampled odd cosine powers

2026-11-28 private proof checkpoint. Primary: Tamir Dror, [MathOverflow 419169](https://mathoverflow.net/questions/419169/inequality-of-product-of-discrete-cosines), March 2022. The questioner already had a combinatorial proof of the weaker sum lower bound and asked for an analytic/representation proof. In the edit he poses the strictly stronger, then only numerically checked pointwise convolution sign used below.

## Theorem and exact interpretation

Put c_k(t)=cos(2πt/k) on Z/kZ, and use unnormalized cyclic convolution. For every k≥1 and all positive odd integers a,b,
  c_k(t) (c_k^a * c_k^b)(t) ≥ 0 for every t.
It is strict whenever c_k(t)≠0; at its zeros the convolution itself is also zero. More generally replace the two powers by any continuous odd nondecreasing functions of c_k(t), or, equivalently allowing ties/discontinuities on the finite sample, by sgn(c_k(t)) g(|c_k(t)|) with arbitrary nonnegative nondecreasing g, independently for each factor. Strictness follows if both profiles have positive values at all nonzero sampled absolute cosines.

The source edit writes cos(z) alone but consistently uses cos(2πx/k) everywhere else. The intended z factor must be c_k(z). The literal radians factor without 2π/k is false already at k=3, a=b=1, t=1: convolution equals −3/4 while cos(1)>0.

## Proof

### Layer-cake and exact block overlaps

On the circle of circumference k with its integer sampling grid, let P_r be the sample points within open distance r of 0 and let N_r be the sample points within open distance r of k/2. For 0<r<k/4 write h_r=1_(P_r)−1_(N_r). For p>0 (odd integer powers are the requested case),
  sgn(c_k(t)) |c_k(t)|^p = ∫_0^1 h_{r(u)}(t) du,
  r(u)=(k/(2π)) arccos(u^(1/p)).
The integral ignores the endpoint thresholds. Layer-cake for g on the finite sampled set is the same: every positive superlevel of g(|c_k|) restricted to nonzero samples is a threshold at a radius in (0,k/4), or empty; equal samples stay together. It therefore suffices to prove the sign for h_r*h_s.

For linked centered intervals sampled with unit lattice spacing, define W(A,B,x) = max(0,min(2A,2B,A+B−x)), where A,B denote half the number of sample points of the two blocks (including A=0 for empty), and x≥0 is the distance between the centers. W is the number of common points when the two intervals are on the same lattice. To see this, if nonempty, the first block has endpoints center ±(A−1/2), and the second center' ±(B−1/2). If they partially overlap, subtract the larger left endpoint from the smaller right endpoint and add 1; if one contains the other, use 2min(A,B); if disjoint, use zero. Equivalently W for any real A,B,x is the length of overlap of real intervals of radii A and B, and so is nonincreasing in x, nondecreasing in each radius. This also proves supermodularity in its two radius arguments at fixed x: if A≥A' and B≥B', the mixed difference equals the integral of the product of the nonnegative differences of the two indicators.

Write P,Q for half the sizes of P_r,N_r and U,V for half the sizes of P_s,N_s. Let d=min(t,k−t) for 0≤t<k, and e=k/2−d. The same-sign contributions to convolution have sum-center 0 modulo k, and mixed contributions have sum-center k/2; centered offsets of sampled points have absolute values <r or <s. Since r+s<k/2, only the single representative of the desired centered offset of absolute value d or e can contribute, with no modular wrap from longer possible offsets. If the absolute value is exactly k/2 neither representative contributes, since r+s is strictly smaller. Hence
  (h_r*h_s)(t)
      = W(P,U,d)+W(Q,V,d)−W(P,V,e)−W(Q,U,e).       (1)

For even k, shifting by k/2 shows P=Q and U=V; (1) has the sign of e−d by monotonicity (or is zero). For odd k, P,U are positive half-integers (center 0 has an odd number of sample points) and Q,V are nonnegative integers (center k/2 has an even number). Also |P−Q|=|U−V|=1/2: for an open arc the numbers sampled at integer distances from its center and half-integer distances interlace. Explicitly, for r strictly between j and j+1/2, P=j+1/2, Q=j; for r strictly between j+1/2 and j+1, P=j+1/2, Q=j+1; at an endpoint of either interval take the lower-radius counts because the arcs are open. Here d is integral and e a positive half-integer, so |e−d|≥1/2.

### The comparison despite rounding for odd k

Write the two closer terms (whichever of same or mixed sign is closer) as
  C1=W(A,B,x),  C2=W(A',B',x),
and the two farther terms as
  F1=W(A,B',y), F2=W(A',B,y),
where x=min(d,e), y=max(d,e), y−x≥1/2, and each pair A,A' and B,B' differs by at most 1/2. If the radius orderings agree, supermodularity at x and monotonicity in distance give C1+C2≥F1+F2.

If they disagree, interchange primed and unprimed labels in both pairs if necessary so A=A'+u, B'=B+v with 0≤u,v≤1/2. Then F2≤C1 and F2≤C2. If F1≤either closer term, we are finished, so suppose F1>C1,C2. Because
  A+B'−y ≤ A+B−x and A+B'−y ≤ A'+B'−x,
the slope term cannot be what caps either closer term below F1. And F1≤2A,2B'. Thus necessarily C1=2B and C2=2A'. Put s0=A'+B. We have:
* If F2>0, use the slope bounds for both farther terms: F1+F2≤2s0+u+v−2y≤2s0.
* If F2=0 and A',B>0, its slope is nonpositive. Thus F1≤u+v≤1≤2s0, where the last inequality uses the half-integer grid of possible radii.
* If exactly one of A',B is zero, the farther large term is capped by the enlargement of that radius, so F1≤2u or F1≤2v, again at most 1≤2s0.
* If A'=B=0, both zero radii are the empty negative blocks, since every positive block contains 0. Both larger radii are 1/2. Thus the closer terms must be the mixed pairing, x=e≥1/2; the more distant y=d≥1. But then the farther large term has nonpositive slope, and all four terms are zero.

This proves C1+C2≥F1+F2 in all cases. Substituting in (1), the sign is that of e−d, which is exactly the sign of cos(2πt/k) when nonzero. The even case already shows zero at its zeros. Integrating proves the theorem.

### Strict signs and original sum

It suffices for strictness to look at both radii just below k/4, a nonzero interval of layer-cake thresholds for strictly sign-preserving profiles. The layer is then sgn(c_k) at every sampled point. If k is odd, its +1 values form one cyclic interval of length (k±1)/2, and the −1 values are its complement. For integer d=min(t,k−t)≤(k−1)/2, the interval and its translate by d have symmetric difference of size 2d: their lengths and complementary lengths are both ≥d, so a shift loses d points at one end and gains d at the other. As the layer is even, its convolution with itself is its autocorrelation, namely k−4d, having the asserted strict sign. If k=4q+2 its two block lengths are 2q+1=k/2 and (1) immediately gives 2(e−d). If k=4q, the two lengths are 2q−1 and the difference is 2[(2q−1−d)_+−(2q−1−e)_+]. For d<e, d≤q−1 so the first is positive and strictly larger than the second; for d>e the reverse holds.

For positive odd a,b,c, rewrite the originally asked double sum as the sum over t of (c_k^a*c_k^b)(t)c_k(t)^c. Each summand is nonnegative. At t=0 it is ∑_x c_k(x)^(a+b), giving at least 1 when k is odd; strict unless k=1. For even k the t=k/2 term equals the t=0 term, by antipodal oddness. Each is at least 2, so the sum is at least 4, strict when k>4. Direct evaluation for k=2 or k=4 gives equality at 4; k=1 gives equality at 1. For every fixed k these are sharp lower bounds uniform over positive odd powers: let all three exponents tend to infinity through odd integers, and only sampled cosines of absolute value 1 survive. For odd k only (x,y)=(0,0) survives; for even k the four pairs in {0,k/2}² each contribute +1.

## Exact integer replay

This directly sums every distinct interval sample pair, and separately checks the closed overlap formula, weak sign, exact zero at quarters, and strict top-layer sign. All comparisons use only exact integers (no cosine evaluation). Tested 4,042,275 triples of k/radius-pair/target for k≤100. Odd multiples R/8 (R<2k) hit each open radius chamber since changes occur at half-integer or integer radii and the k/4 upper endpoint gives a final chamber of length at least 1/4. Tied distances at a chamber endpoint give the preceding layer for the strict convention.

```javascript
function circleLayers(k) {
  const out=new Map();
  for (let R=1;R<2*k;R+=2) {
    // Actual open arc radius R/8; endpoints never hit an integer or half-integer vertex.
    const f=Array.from({length:k},(_,x)=>8*Math.min(x,k-x)<R?1:4*Math.abs(2*x-k)<R?-1:0);
    const p=f.filter(x=>x===1).length, m=f.filter(x=>x===-1).length;
    if(!out.has(p+","+m))out.set(p+","+m,{f,p,m});
  }
  return [...out.values()];
}
function twiceOverlap(a,b,twiceDist) {
  return Math.max(0,Math.min(2*a,2*b,a+b-twiceDist));
}
function replay(N) {
  let ks=0, checks=0;
  for(let k=1;k<=N;k++){
    const L=circleLayers(k);
    for(const A of L)for(const B of L)for(let t=0;t<k;t++){
      const d=Math.min(t,k-t), f=k-2*d;
      const exact=A.f.reduce((sum,x,j)=>sum+x*B.f[(t+k-j)%k],0);
      const twice=twiceOverlap(A.p,B.p,2*d)+twiceOverlap(A.m,B.m,2*d)
         -twiceOverlap(A.p,B.m,f)-twiceOverlap(A.m,B.p,f);
      if(twice!==2*exact || exact*(k-4*d)<0 || (k===4*d && exact!==0))
        throw Error(JSON.stringify({k,t,A,B,twice,exact}));
      if(A===L.at(-1)&&B===L.at(-1)&&k!==4*d&&exact*(k-4*d)<=0)
        throw Error("strict top layer failed");
      checks++;
    }
    ks++;
  }
  return {ks,checks};
}
const proof = replay(100);
if(proof.ks !== 100 || proof.checks !== 4042275) throw Error("unexpected replay count");
```

## Priority and scope

The original [canonical MO419169](https://mathoverflow.net/questions/419169/inequality-of-product-of-discrete-cosines) is publicly indexed with no answer. It explicitly credits Dror’s own prior weaker combinatorial double-sum proof, which is not the claimed new result. The pointwise edit says only numerical testing. Exact title/ID, author plus problem terms, odd-power cosine convolution sign, and MathDB/LeftToSolve/arXiv searches did not turn up an exact matching result; general circular convolution, rearrangement and binomial Fourier positivity are related but not an exact priority identification. Both exact ID and title/statistic searches of the private math-research tree were clear. This is a bounded priority screen, not a claim to an exhaustive historical search.
