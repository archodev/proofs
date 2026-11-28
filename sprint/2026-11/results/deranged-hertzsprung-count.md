# Closed finite sum and subexponential recurrence for deranged Hertzsprung permutations

**Resolved.** [MO488706 (2025)](https://mathoverflow.net/questions/488706/closed-form-expression-for-the-enumeration-of-permutations-with-no-fixed-points) asks for a closed expression or recurrence for the number A_n of derangements π of [n] having no adjacent entries whose values differ by 1. This is [OEIS A288208](https://oeis.org/A288208/internal). The explicit expression below uses pairs of integer compositions and weighted path matchings, no sum over n! permutations. A structural dynamic programming recurrence computes it in **exp(O(√n)) exact arithmetic operations**, improving on the existing subset recurrence and permutation tests.

Priority: canonical MO and its [MSE predecessor](https://math.stackexchange.com/questions/5039488/closed-form-expression-for-a288208) show no answer, although A288208 already displays a valid exponential-in-n subset DP by Alois Heinz and a mask-matrix formula by Max Alekseyev. Do not claim first exact algorithm or first recurrence in the literal sense. The new scope is a block-composition formula with local rook factors and an exp(O(√n)) recurrence. The [unrestricted Hertzsprung version A002464](https://oeis.org/A002464/internal) already has its Riordan recurrence; that does not impose fixed-point restrictions. The exact title, identifier, sequence, LeftToSolve/MathDB/TruReTuring indexed searches, and private campaign note search found no matching structural formula or subexponential method. [The older derangement-asymptotics MSE thread](https://math.stackexchange.com/questions/2309850/) predates this and the e^−3 leading density is not claimed. This problem is distinct from both Helfgott permutation statistics and from classical simple permutations forbidding all proper numerical intervals: the source explicitly forbids only length-two intervals plus fixed points.

## Closed form via weighted paths

A composition of n is an ordered sequence of positive integers summing to n (with the empty composition at n=0). Represent each composition by its consecutive interval tiles on [n]. For a pair of compositions α,β, associate each length ℓ with the ordered lists of size-ℓ tile starts a (from α) and s (from β). Let m_ℓ be the number of starts in each list; the pair is retained only when its counts by length agree. Set u₁=1 and u_ℓ=2 for ℓ≥2. Define
[
 b_\ell(a,s)=\mathbf1_{a=s}+
 \mathbf1_{\ell\ge2, |s-a|\le \ell-1,\ a+\ell-1-s\equiv0\pmod2}.
 \tag{1}
]
For each ℓ, make a weighted bipartite graph on the two lists of starts, with an edge of weight b_ℓ if positive. Its weight enumerator of matchings is R_ℓ(x)=Σ_k r_{\ell,k} x^k (product of weights for each matching). Then the requested finite formula is
[
 A_n=\sum_{\substack{\alpha,\beta\models n\\
                         \text{equal numbers of tiles of every length}}}
 (-1)^{n-|\alpha|}
 \prod_{\ell=1}^n
 \left[
   \sum_{k=0}^{m_\ell}(-1)^k r_{\ell,k}\,u_\ell^{m_\ell-k}(m_\ell-k)!
 \right].\tag{2}
]
Every graph defining R_ℓ is a union of paths. Indeed its edges only connect overlapping intervals of equal length from two families of pairwise disjoint intervals. Any one interval meets at most two from the other family, since their starts differ by at least ℓ and all overlapping starts lie in an integer interval of length 2ℓ−2. A cycle would have an earliest-starting interval (choose any in a tie), whose two neighbors on the cycle must both start within ℓ−1 of it and no earlier, impossible since same-lane starts must differ by at least ℓ. Hence R_ℓ is given by multiplying elementary path polynomials: a path's matching polynomial satisfies P_t=P_{t−1}+w_{t−1}xP_{t−2}, where w_{t−1} is the last edge weight and P₀=P₁=1. This evaluates every summand in (2) directly by univariate polynomial arithmetic.

### Why (2) counts the right class

Use inclusion-exclusion on the n−1 events that fixed consecutive **labels** j,j+1 appear consecutively somewhere in the word, in either order. Marked edges form path components, i.e. α's consecutive numeric blocks, with sign (−1)^{n−|α|}. Every occurrence of all marked edges forces each α block to be a positional block in one of its increasing/decreasing orientations; the position function along that numeric interval has steps ±1 and cannot reverse sign without revisiting a position. Conversely each positional ordering of these oriented blocks realizes exactly the required marked adjacency events (others may also occur and are inclusion-excluded separately). The lengths of the ordered positional slots form β. Once α,β are fixed, there is a length-preserving bijection between tiles plus orientation choices.

For a numeric block [a,a+ℓ−1] placed at positions [s,s+ℓ−1], in the increasing orientation it has a fixed point iff s=a. In the decreasing orientation, the entry at s+j is a+ℓ−1−j; it is fixed iff 2j=a+ℓ−1−s has an integer solution 0≤j≤ℓ−1. This is precisely the second indicator of (1), and length-one tiles have only the increasing orientation. Thus the pairing weight for that slot is u_ℓ−b_ℓ. The sum over bijections of length ℓ is its weighted permanent. Expand each entry into the constant and negative parts; picking k negative factors picks a k-edge matching of the bipartite defect graph. The remaining rows and columns can be freely matched in (m_ℓ−k)! ways weighted by u_ℓ^{m_ℓ−k}, proving (2).

## Exact exp(O(√n)) recurrence

Instead of summing the composition pairs individually, scan two horizontal lanes of tiles on the same positions (their top lane is numeric α, bottom lane positional β) from column x=1 to n. All matched edges in this transfer are **chosen defect edges**, not arbitrary bijections; the latter are counted after the sweep.

At each column store the active tile of each lane, if any, by its start, length and a bit indicating it was consumed by a chosen defect edge. Also store the two multisets of lengths of completed unconsumed tiles. If a lane has no active tile, choose one of lengths 1,…,n−x+1 starting at x. On starting a top tile of length ℓ multiply by (−1)^{ℓ−1} (this accounts for the outer sign in (2)). When at least one of the current tiles has just started, if the two current tiles have equal length, both are unconsumed, and b_ℓ of their starts is positive, branch: choose neither additional mark (weight 1), or consume both via this chosen defect match (weight −b_ℓ). Existing active tiles overlap (column x lies in both). Every possible defect edge is considered exactly once, at the later of its starts, so this is exact with no match multiplicity. Once a tile has ended, record its length in the completed multiset if and only if it remains unconsumed, then discard its active state.

At the end require the two completed multisets to agree. If the common multiplicity of ℓ is c_ℓ, multiply that history's contribution by \(\prod_\ell c_\ell!u_\ell^{c_\ell}\), the free bijections of unconsumed tiles with base orientation choices. The equality condition is enough: the consumed pairs were already length-preserving, so the full compositions automatically have the same multiset. This reproduces the expansion used for (2) without explicit enumeration of composition pairs.

Each completed length multiset is a partition of some integer at most n, so the number of pairs is exp(O(√n)); the active descriptors, number of columns and choices per column add only polynomial factors. One proof of the partition bound is to evaluate the ordinary partition product at e^(−1/√n): its logarithm is Σ_{k≥1}1/(k(e^{k/√n}−1))≤√n Σ_{k≥1}1/k², and the inverse weight for any mass≤n is at most e^√n. All intermediate signed counts fit polynomially many bits (even a bound by all pairs of compositions times all mark choices and n! suffices), so the same subexponential bound holds for bit complexity up to polynomial factors.

## Standalone exact replay

The following implements the recurrence. Its optional feasibility filter only removes histories where the weighted sum of already unmatched surplus lengths on one lane exceeds the total length of *all* not-yet-completed tiles on the other lane, a necessary condition for later equality. Counts use BigInt throughout.

```js
function restricted(n){
 const fact=[1n];for(let i=1;i<=n;i++)fact[i]=fact[i-1]*BigInt(i);
 const append=(arr,l)=>{
   let i=arr.findIndex(t=>t>l);if(i===-1)i=arr.length;
   return [...arr.slice(0,i),l,...arr.slice(i)];
 };
 function possible(a,b,r,s){
   let u=0,v=0,i=0,j=0;
   while(i<a.length&&j<b.length){
      if(a[i]===b[j]){i++;j++;}
      else if(a[i]<b[j]){v+=a[i++];if(v>s)return false;}
      else {u+=b[j++];if(u>r)return false;}
   }
   while(i<a.length){v+=a[i++];if(v>s)return false;}
   while(j<b.length){u+=b[j++];if(u>r)return false;}
   return true;
 }
 let init=[null,null,[],[]];let map=new Map([[JSON.stringify(init),[init,1n]]]),high=1;
 for(let x=1;x<=n;x++){
   const nxt=new Map();
   function add(T,U,A,B,w){
     const key=JSON.stringify([T,U,A,B]), prev=nxt.get(key);
     if(prev)prev[1]+=w;else nxt.set(key,[[T,U,A,B],w]);
   }
   for(let [[T,U,A,B],w]of map.values()){
     if(w===0n)continue;
     const mt=T?[T]:Array.from({length:n-x+1},(_,i)=>[x,i+1,0]);
     const mu=U?[U]:Array.from({length:n-x+1},(_,i)=>[x,i+1,0]);
     for(const [a,l,c]of mt)for(const [b,m,d]of mu){
       let z=(!T&&l%2===0)?-w:w;
       let bad=0;
       if((!T||!U)&&l===m&&!c&&!d){
         bad=+(a===b)+ +(l>=2&&(a+l-1-b)%2===0);
       }
       for(let marked=0;marked<=+(bad>0);marked++){
          let ct=c||marked,cu=d||marked,
           finT=x===a+l-1,finU=x===b+m-1;
          let p=finT&&!ct?append(A,l):A,q=finU&&!cu?append(B,m):B;
          let rt=n-(finT?x:a-1),ru=n-(finU?x:b-1);
          if(!possible(p,q,rt,ru))continue;
          add(finT?null:[a,l,ct],finU?null:[b,m,cu],p,q,marked?-BigInt(bad)*z:z);
       }
     }
   }
   high=Math.max(high,nxt.size);map=nxt;
 }
 let answer=0n;
 for(let [[T,U,A,B],w]of map.values()){
   if(T||U||A.length!==B.length||A.some((x,i)=>x!==B[i]))continue;
   let f=1n;
   for(let i=0;i<A.length;){
     let j=i+1;while(A[j]===A[i])j++;
     f*=fact[j-i]*(A[i]===1?1n:2n**BigInt(j-i));i=j;
   }
   answer+=w*f;
 }
 return {answer,high};
}

const oeis=["1","0","0","0","2","2","27","214","1695","15482","159019",
 "1775664","21542628","282722448","3989526469","60239477384"];
for(let n=0;n<oeis.length;n++){
 const r=restricted(n);
 if(r.answer!==BigInt(oeis[n]))throw Error(n);
 console.log(n,r.answer.toString(),r.high);
}
```

Exact implementation replay verified n=0,…,15, including peak 541775 states for n=15. The theorem and recurrence cover all n; the finite validation is not the proof. No publication or external outreach.

Additional independent validation: a direct depth-first enumeration selecting each next unused label p different from its position and with |p−last|>1 agreed with the two-lane recurrence for every n=0,…,11. This replay did not use the OEIS values in its computation.
