# A maximal letter at a fixed position of a lexicographically least necklace

2026-11-28; private mathematical checkpoint. Primary [Marc, MathOverflow 326691, 2019](https://mathoverflow.net/questions/326691/count-necklaces-with-fixed-substring). Alphabet {0,…,k−1}, length n, necklace represented by lexicographically least rotation. For given j∈[n], the exact question asks for the number A(n,k,j) of these representatives with a_j=k−1 and whether there is a closed form. The page’s title is broader than its precise query. Two explicit finite formulas below give the count for all n,k,j; one is a positive binomial sum, the other only uses j×j matrices and divisor sums. They also give a sharp asymptotic for fixed k,j.

## 1. Positive binomial formula with cycle data

For every divisor d of n, let σ run over all permutations of [d] that are a single cycle (including the identity for d=1). Put
   r=σ^(j−1)(1),  h=|Des(σ)|,  m=max(Des(σ)∪{0}),
where descents are ordinary descents σ(i)>σ(i+1) at i<d. The formula is
   A(n,k,j) = Σ_{d|n} Σ_{σ d-cycle : r>m, h<k} binom(k+r−h−2,r−1).       (1)
There is no test on words or necklaces in the summands. Cycle lengths d and successor statistics are independent of alphabet size. The formula is a finite binomial expression; it is not an assertion of a polynomial-time algorithm when k,j,n all vary.

**Proof.** A length-n necklace is a power of the unique least representative of its primitive root of some length d|n; the indexed letter is inherited at position 1+((j−1) mod d). It therefore suffices to count primitive representatives of a fixed period. Sort the d different rotations of a primitive word lexicographically and label them by their ranks 1,…,d. Let c_i be the first letter of rotation i, and let σ send each rank to the rank obtained by a one-letter left shift. Then σ is a d-cycle, c_i are weakly increasing, and c_i<c_{i+1} at every descent of σ: among equal first letters the relative order agrees after removing the first letter and putting it at the end. The least rotation starts at rank 1 and the letter at position j is c_r.

Conversely, start with any d-cycle σ and any weakly increasing c_1,…,c_d on the alphabet with a strict rise at each descent. Construct the d words by reading c along the orbit starting at each rank i. For i<i', either the first letters differ in the correct direction, or σ(i)<σ(i') because σ increases on every equal-letter interval. Iterate this argument while the letters agree. They cannot agree throughout all d steps: that would imply σ^t(i)<σ^t(i') for all t, while both complete lists are permutations of [d] having equal sum. Thus the constructed words are strictly sorted by rank, so the rank-1 word is primitive and lexicographically least. This is the one-cycle part of the classical Gessel–Reutenauer transform, with the position traced by r=σ^(j−1)(1).

Fixing c_r=k−1 forces its whole suffix to be k−1 and hence there can be no descent ≥r. After subtracting from c_i the number of preceding descents, the resulting b_i are weakly increasing; b_r=k−1−h, hence h<k; and all subsequent b_i equal this value. Conversely any weakly increasing choice of b_1,…,b_{r−1} in 0,…,k−1−h reconstructs a valid label vector. Stars and bars gives the summand in (1).

The same method handles **any prescribed letter a**, not only the maximum. For fixed r and σ put h_L=|Des(σ)∩[1,r−1]|, h_R=|Des(σ)∩[r,d−1]|. The contribution is
   binom(a−h_L+r−1,r−1) binom(k−1−a−h_R+d−r,d−r),
regarding factors with invalid ranges as zero. The two factors count the weakly increasing free portions after removing mandatory increases below and above position r. In particular for n≥2, 2≤j≤n, fixed n,j and growing alphabet, (1) is a polynomial in k for all k≥n, of degree n−1 and leading coefficient 1/(n−1). Only d=n,r=n terms have degree n−1, and exactly (n−2)! d-cycles have rank n at a specified noninitial orbit position. At j=1 only the constant max word qualifies.

## 2. A matrix-and-divisor formula small when j is fixed

For any threshold v of length j, let M_v^≥ be the matrix of a partial deterministic automaton forbidding a cyclic j-window lexicographically below v. M_v^> also forbids equality. Define these matrices explicitly as follows. States s=0,…,j−1 track the length of the longest suffix of the read string which matches a proper prefix of v. In state s, let
   B(s)={b∈[0,s] : v_1…v_b is a suffix of v_1…v_s}.
For each next letter a, reject if a<v_{b+1} for some b∈B(s). In the strict automaton also reject if b=j−1 lies in B(s) and a=v_j. Otherwise let the new state be the maximum of 0 and b+1 over b∈B(s) with a=v_{b+1} and b+1<j. Matrix entry M[s,t] counts accepted letters taking s to t. Every “too small” j-window has a first mismatch, so equivalently the forbidden factors are v_1…v_b a with a<v_{b+1}; no look-ahead of unbounded size is used.

For an indexed periodic d-letter word, whenever its periodic extension has the required lower bound on every j-window, the d successive suffix states give a cyclic closed labeled walk. This correspondence is one-to-one, even if d<j or the primitive period further divides d. Indeed after j−1 letters the state is determined solely by those last letters, independently of any starting state; this follows directly from the suffix rule. For a closed walk repeat the whole d-letter word long enough in both directions; that uniquely forces every state to its actual periodic suffix and ensures no forbidden factor. Counting walks by trace therefore counts indexed periodic words with period dividing d, not just primitive ones.

Burnside’s rotation count now gives the explicit alternative expression
   A(n,k,j) = (1/n) Σ_{v∈[0,k−1]^j : v_j=k−1}
     Σ_{d|n} φ(n/d) [tr((M_v^≥)^d) − tr((M_v^>)^d)].        (2)
The difference at fixed v isolates exactly necklaces whose smallest j-window equals v, or equivalently whose chosen representative has prefix v. Here φ is Euler’s totient. There are only k^(j−1) threshold prefixes; each automaton has j states; matrix powering is logarithmic in n in arithmetic operations per divisor and the numbers themselves have O(n log k) bits. This is effective for fixed k,j. An equivalent fixed-prefix counting approach was already possible by aggregating known necklace-ranking results; the trace expression and position statistic are the relevant refinements.

## 3. Fixed-position asymptotic

For fixed k≥2,j≥2 and n→∞,
   A(n,k,j) ~ ρ^n/n,
where ρ>1 is the unique positive solution of
   ρ^j=(k−1)(ρ^(j−1)+⋯+ρ)+1.                              (3)
Indeed any qualifying necklace must avoid all cyclic factors 0^(j−1)a with a<k−1: such a factor would make its smallest j-window lexicographically below 0^(j−1)(k−1), incompatible with a last letter of k−1. Conversely every necklace with this avoidance property and *at least one occurrence of* 0^(j−1) qualifies, since its minimum j-window is then precisely 0^(j−1)(k−1).

The corresponding trailing-zero transfer matrix has states 0,…,j−1. From s<j−1 it has k−1 transitions to 0 by nonzeros and one step to s+1 by zero; from j−1 only the maximal letter can be read, giving a single reset to 0. It is primitive: all states reach 0, 0 reaches all states, and 0 has a loop. First returns to state 0 have k−1 choices of each length 1,…,j−1 and one choice of length j. Equivalently solve the row eigenvector recursions to get the Perron eigenvalue ρ satisfying 1=(k−1)Σ_{i=1}^{j−1}ρ^−i+ρ^−j, proving (3) and ρ>1. The trace asymptotic is ρ^n+O(θ^n) with θ<ρ; the same bounded-memory argument counts periodic words. Burnside’s proper-divisor terms contribute at most O(nρ^(n/2)) before division, negligible relative to ρ^n. Removing the highest state counts words with no 0^(j−1); this proper principal submatrix has spectral radius strictly smaller than ρ by irreducibility and Perron–Frobenius. Thus the two avoidance-sandwich bounds have the same equivalent ρ^n/n. The k=1 or j=1 case is identically 1 and does not use this asymptotic.

## Exact replay and examples

The saved BigInt replay compares both formulas independently to direct lex-min rotation over all 97,738 words for k=1,…,4 and n=1,…,8, 144 triple (n,k,j) checks.

```javascript
function choose(N,r) {
 if(N<r||r<0)return 0n;
 let b=1n;for(let i=1;i<=r;i++)b=b*BigInt(N-i+1)/BigInt(i);
 return b;
}
const histCache=new Map();
function cycleHist(d,j) {
 const key=d+":"+j;
 if(histCache.has(key)) return histCache.get(key);
 let cycle=Array(d).fill(1),used=Array(d+1).fill(false),out=new Map();
 used[1]=true;
 function rec(i) {
  if(i===d) {
    const sig=Array(d+1);
    for(let z=0;z<d;z++)sig[cycle[z]]=cycle[(z+1)%d];
    const r=cycle[(j-1)%d];let h=0,m=0;
    for(let z=1;z<d;z++)if(sig[z]>sig[z+1]){h++;m=z;}
    if(m<r){const key=r+":"+h;out.set(key,(out.get(key)??0n)+1n);}
    return;
  }
  for(let a=2;a<=d;a++)if(!used[a]){used[a]=true;cycle[i]=a;rec(i+1);used[a]=false;}
 }
 rec(1);histCache.set(key,out);return out;
}
function countFromCycles(n,k,j) {
 let count=0n;
 for(let d=1;d<=n;d++)if(n%d===0) {
   for(const [rh,f] of cycleHist(d,(j-1)%d+1)){
     const [r,h]=rh.split(":").map(Number);
     if(h<k)count+=f*choose(k+r-h-2,r-1);
   }
 }
 return count;
}
function charMatrix(v,k,strict) {
 const j=v.length;
 const M=Array.from({length:j},()=>Array(j).fill(0n));
 for(let s=0;s<j;s++){
  const borders=[];
  for(let b=0;b<=s;b++)if(v.slice(0,b).every((a,i)=>a===v[s-b+i]))borders.push(b);
  for(let a=0;a<k;a++){
    if(borders.some(b=>a<v[b]||(strict&&b===j-1&&a===v[b])))continue;
    let t=0;
    for(let b of borders)if(b<j-1&&a===v[b])t=Math.max(t,b+1);
    M[s][t]++;
  }
 }
 return M;
}
function mul(A,B) {
 const n=A.length,C=Array.from({length:n},()=>Array(n).fill(0n));
 for(let i=0;i<n;i++)for(let k=0;k<n;k++)if(A[i][k])for(let j=0;j<n;j++)
   C[i][j]+=A[i][k]*B[k][j];
 return C;
}
function tracePow(M,n) {
 let A=M,B=Array.from({length:M.length},(_,i)=>Array.from({length:M.length},(_,j)=>i===j?1n:0n));
 for(let e=n;e>0;e=Math.floor(e/2)){if(e%2===1)B=mul(B,A);if(e>1)A=mul(A,A);}
 return B.reduce((a,R,i)=>a+R[i],0n);
}
function phi(n){function g(a,b){return b?g(b,a%b):a;}let z=0;for(let i=1;i<=n;i++)if(g(n,i)===1)z++;return z;}
function words(n,k,fn,A=[]) {
 if(A.length===n){fn(A);return;}
 for(let a=0;a<k;a++){A.push(a);words(n,k,fn,A);A.pop();}
}
function countFromTrace(n,k,j) {
 let z=0n;
 const div=Array.from({length:n},(_,i)=>i+1).filter(d=>n%d===0).map(d=>[d,BigInt(phi(n/d))]);
 words(j-1,k,p=>{
   const v=[...p,k-1],A=charMatrix(v,k,false),B=charMatrix(v,k,true);
   for(const [d,m] of div) z+=m*(tracePow(A,d)-tracePow(B,d));
 });
 if(z%BigInt(n)!==0n)throw Error("Burnside integrality");
 return z/BigInt(n);
}
function direct(n,k) {
 let totals=Array(n).fill(0n);
 words(n,k,A=>{
  for(let s=1;s<n;s++){
   for(let i=0;i<n;i++){const z=A[(i+s)%n];if(z<A[i])return;if(z>A[i])break;}
  }
  for(let i=0;i<n;i++)if(A[i]===k-1)totals[i]++;
 });
 return totals;
}
function replay(){
 let checks=0, raw=0;
 for(let k=1;k<=4;k++)for(let n=1;n<=8;n++){
  const H=direct(n,k);raw+=k**n;
  for(let j=1;j<=n;j++){
    const a=countFromCycles(n,k,j),b=countFromTrace(n,k,j);
    if(a!==H[j-1]||b!==H[j-1])throw Error(JSON.stringify({n,k,j,a:String(a),b:String(b),v:String(H[j-1])}));
    checks++;
  }
 }
 return {checks,raw};
}
const result=replay();
if(result.checks!==144||result.raw!==97738) throw Error("replay totals");
```

For k=2, the vectors of counts at all j for each n=1,…,9 are:
1: 1
2: 1, 2
3: 1, 2, 3
4: 1, 3, 3, 5
5: 1, 3, 4, 5, 7
6: 1, 5, 7, 8, 8, 13
7: 1, 5, 9, 11, 12, 13, 19
8: 1, 8, 15, 21, 19, 23, 22, 35
9: 1, 10, 24, 31, 33, 38, 36, 38, 59.

## Exact scope and priority

* [Original MO326691](https://mathoverflow.net/questions/326691/count-necklaces-with-fixed-substring) is canonically unanswered in checked snapshots. Its author gives j=1 and the classical prenecklace interpretation for j=n; Max Alekseyev’s comment reduces to unknown indexed-letter counts for Lyndon words summed over d|n. This note does not claim those reductions or endpoint cases as new.
* Gessel–Reutenauer, [Counting permutations with given cycle structure and descent set](https://doi.org/10.1016/0097-3165(93)90095-p) (1993), gives the classical descent encoding via necklaces; [Gessel–Restivo–Reutenauer](https://people.brandeis.edu/~gessel/homepage/papers/necklace.pdf) provide context and details. They count content/descent/cycle type. The specific orbit rank of a fixed position and the binomial evaluation with the suffix pinned to the maximum are the additional ingredients of (1).
* [Sawada–Williams, Practical Algorithms to Rank Necklaces, Lyndon Words, and de Bruijn Sequences](https://www.socs.uoguelph.ca/~sawada/papers/ranking.pdf), §6, already gives a polynomial algorithm to count necklaces with a **given prefix**, so summing over all prefixes ending in the maximal digit is a standard exact algorithm in principle. Do not label that existence or the prefix decomposition novel. Formula (2) provides a compact direct fixed-size transfer, and (1) and the asymptotic answer the positional question explicitly.
* Exact canonical ID/title, targeted indexed-letter/maximal-letter terms, MathDB/LeftToSolve and full private sprint/campaign checks disclosed no matching position-specific formula or sharp equivalent. The priority screen is bounded, not a claim of exhaustive novelty.
