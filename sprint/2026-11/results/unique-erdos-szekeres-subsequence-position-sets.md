# Exact enumeration of position sets for the unique extremal Erdős–Szekeres subsequence

2026-11-28; private research note. Primary [WangYao, MathOverflow 91959, 2012](https://mathoverflow.net/questions/91959/counting-selections-of-entries-such-having-an-extremal-permutation-of-length-n). For a permutation of N=n²+1, call it extremal here if it has exactly one monotone subsequence of length n+1, of either orientation. The post asks how many (n+1)-sets of positions can carry that unique subsequence; it gives examples and partial end conditions, but no count. Below is a constructive if-and-only-if and an O(n⁴) arithmetic algorithm for the entire original count.

## Result

Write E=(e_1<⋯<e_{n+1}), a subset of [N], and its mirrored positions e'_i=N+1−e_{n+2−i}. Then E is feasible if and only if there is an integer d in [n] with
    e_i ≥ i d   and   e'_i ≥ i (n+1−d)   for 1≤i≤n.       (1)
Every such d has an explicit witness, and every witness has a canonical such d (after complementing values for a decreasing chain). Equivalently, let L=min(n,min_i floor(e_i/i)), R=min(n,min_i floor(e'_i/i)), with i≤n. Feasible iff L+R≥n+1, and all possible d are n+1−R,…,L.

### 1. Critical rank grids and deletion invariance

Complementing values exchanges the two monotone orientations without changing E, so work with a unique increasing chain C_1<⋯<C_{n+1}, where the subscripts record its position order. The original permutation has no decreasing chain of length n+1 and no increasing chain of length n+2, since the latter would contain several of length n+1. Deleting any one C_h leaves n² points whose longest increasing and decreasing subsequences are both at most n.

For a point x of a permutation, let L(x),D(x) be the longest increasing and decreasing lengths *ending* there and D^+(x) the longest decreasing length *starting* there. In a length-n² permutation with both upper bounds n, the rank pair (L,D) runs bijectively over [n]². Indeed distinct points cannot have equal rank pairs: when read in position order, either the increasing or the decreasing rank strictly increases between them. Points of any fixed L in this full grid, in ascending D, occur in precisely that position order and in strictly descending value order. Otherwise an equal-L increasing pair or a decreasing pair with nonincreasing D would be forced. Thus each equal-L row is a complete decreasing chain of length n, and each point satisfies D+D^+=n+1; the reverse inequality uses the bound n on a chain through the point.

For each fixed point x of the original length N permutation, choose a deletion C_h different from it. Its D and D^+ cannot increase on deletion and have sum n+1 afterward; they originally have sum at most n+1, so both are unchanged. This holds for every permissible deletion. Since each deletion gives exactly n points at each D-level, comparing the multiset before deletion shows that all C_h have one common D=d. Therefore all points off the chain have D≠d: each deletion leaves n of the chain in the d-level, already filling it.

For each D-level different from d, the same n points have rank set {1,…,n} in every deleted grid. In the original, the only point of rank L=n+1 is C_{n+1}, since any other endpoint would give another longest chain. Deleting C_{n+1} cannot change any L ending before it; more generally it cannot decrease an L≤n at any other point, because a subsequence ending there and passing through C_{n+1} would have length at least n+2. Thus at D≠d original ranks also run through 1,…,n. As each rank can only decrease on another deletion and the sum of ranks in its D-level is invariant, all off-chain L are unchanged in every deletion.

On-chain, L(C_r)=r. If C_h is removed with h>r, the initial segment certifies unchanged L=r. If h<r, the reduced chain gives length r−1; any length r ending there would concatenate with C_{r+1},…,C_{n+1} to give a second full-length chain. Thus its L in the deleted grid is precisely r−1.

### 2. Positional order forces (1)

In a critical rank grid, position order is a linear extension of the product order on (L,D): if both ranks of x are at most those of y and x≠y, y cannot come earlier, because the subsequent comparison must strictly increase at least one of x’s ranks above y’s. Identify every off-chain point by its ranks (i,j), j≠d. For j<d, the point (i,j) precedes C_i: delete any C_h with h>i and the ranks of the retained C_i are (i,d). For j>d, it follows C_{i+1}: delete any C_h with h<i+1, leaving ranks (i,d) for C_{i+1} below the point’s (i,j).

Before C_i there are e_i−i unmarked slots and all i(d−1) lower points of L≤i must be there. This is the first inequality. After C_{i+1} there are N−e_{i+1}−(n−i) unmarked slots, and all (n−i+1)(n−d) upper points with L≥i must be there. This is equivalent to e'_{n−i+1}≥(n−i+1)(n+1−d), the second inequality.

### 3. Independent position and value extensions construct a witness

Assume (1). Use points C_r labeled (r,d), 1≤r≤n+1, and off-chain points (i,j) for 1≤i,j≤n, j≠d. Put the C_r at E in order. Put the lower rectangle j<d in the earliest n(d−1) unmarked slots and the upper rectangle j>d in the remaining last n(n−d) slots. Within each rectangle put the points in lexicographically increasing (i,j) order. Then by the slot inequalities all lower (i,j) precede C_i and all upper (i,j) follow C_{i+1}. Give the points values 1,…,N in order of decreasing j and, within j, increasing first coordinate (use r for C_r). The C-chain is necessarily increasing.

To check that the resulting permutation really is extremal, delete any C_h and relabel the L-coordinate of C_r as r if r<h and r−1 if r>h. This is now a full n×n grid. The position order is a linear extension of product order: within each rectangle lexicographic order works, cross-rectangle comparisons can only require a lower point before an upper, and between C_r and lower (i,j) any order obligation needs i≤the new rank of C_r≤r, so it holds via C_i. Between C_r and upper (i,j) any obligation needs new rank of C_r≤i, hence r≤i+1, and holds via C_{i+1}. The C's are in order. The value order is a linear extension of the product order on (L,−D) because it first sorts by decreasing D, then increasing L.

For completeness any such pair of extensions has both monotone lengths ≤n. For a pair x earlier and smaller than y, if L(x)≥L(y) then D(x)≥D(y) contradicts their position order, while D(x)≤D(y) contradicts their value order. Thus L strictly increases on increasing subsequences. Likewise for earlier x of larger value, if D(x)≥D(y), compare L(x)≥L(y) for a position contradiction or L(x)≤L(y) for a value contradiction. Thus D strictly increases on decreasing subsequences. Tied single coordinates cause no issue, because distinct points have distinct pairs. Any length-(n+1) monotone chain in the full witness must consequently contain *every* C_h, since deleting any of them leaves no such chain. There is exactly one, the increasing C-chain.

### 4. Count all sets, including overlaps between possible d

For positive integers p,q let B_n(p,q) count increasing (n+1)-tuples in [N] with e_i≥i p and e'_i≥i q for 1≤i≤n. To compute one B, define f_0(0)=1, zero at other positions. For i=1,…,n+1 let
    f_i(t)=1_{lo_i≤t≤hi_i} Σ_{u<t} f_{i−1}(u), 1≤t≤N,
where lo_i=i p for i≤n and 1 otherwise, hi_i=N+1−(n+2−i)q for i≥2 and N otherwise. Then B_n(p,q)=Σ_t f_{n+1}(t); prefix sums compute each level in O(N) additions. For fixed E the feasible d values form an interval, so when sweeping d only adjacent intersections need be subtracted. The exact answer is
    Σ_{d=1}^n B_n(d,n+1−d)  −  Σ_{d=2}^n B_n(d,n+2−d).       (2)
Indeed an E in a feasible interval of length m contributes m−(m−1)=1. Complexity O(n²N)=O(n⁴) integer operations, with O(n log n) bit integers and O(N) working integers (polynomial in the natural parameter n).

If E contains 1, then d=1, and (1) reduces to e_2=2 and e_j≤(j−2)n+2 for every 3≤j≤n+1, exactly answering the explicit easier case posed by the author. It has a closed Fuss–Catalan formula: put y_i=e_{i+2}−2−i, 1≤i≤n−1. These are weakly increasing nonnegative integers with y_i≤(n−1)i. They determine the numbers of down steps just before the (i+1)-th up step in an excursion with n steps of height n−1 and n(n−1) steps of height −1. The first up is forced at time zero, and remaining downs go at the end. The usual n-ary tree/cycle-lemma enumeration of these walks gives binom(n²,n)/(n(n−1)+1) (also 1 at n=1).

## Replay

The counts for n=1,…,20 are:
1, 4, 49, 1511, 68776, 3511745, 197112656, 12269099849, 847369479348, 64509354088196, 5372971909868617, 486245570154634106, 47524889219714498896, 4990185420913428203100, 560310245355155351158604, 67000560624168499546707805, 8501320476319349982875640810, 1140881795575976665123713175108, 161462953910612478450745227520766, 24034658251301723401146557890848496.

All 236,639 position sets through n=5 were checked by the exact criterion and band DP; for each of the 70,341 feasible sets, constructed a permutation and independently checked the unique longest monotone chain and its positions by direct rank/count recurrences. Independently enumerating all n²+1 permutations through n=3 (3,628,922 total including n=1,2) yields, for the increasing orientation, 1, 8, 4369 witnesses and 1, 4, 49 distinct position sets. Complementation does not change these position sets.

```javascript
function countBands(n,d,e) {
 const N=n*n+1;
 let prev=Array(N+1).fill(0n);prev[0]=1n;
 for(let i=1;i<=n+1;i++){
   const lo=i<=n?i*d:1, hi=i>=2?N+1-(n+2-i)*e:N;
   let now=Array(N+1).fill(0n),s=0n;
   for(let t=1;t<=N;t++){s+=prev[t-1];if(t>=lo&&t<=hi)now[t]=s;}
   prev=now;
 }
 return prev.reduce((a,b)=>a+b,0n);
}
function countAll(n){
 let s=0n;
 for(let d=1;d<=n;d++){
   s+=countBands(n,d,n+1-d);
   if(d>=2)s-=countBands(n,d,n+2-d);
 }
 return s;
}
function feasible(n,E,d){
 const N=n*n+1;
 for(let i=1;i<=n;i++)if(E[i-1]<i*d || N+1-E[n+1-i]<i*(n+1-d))return false;
 return true;
}
function witness(n,E,d){
 if(!feasible(n,E,d))throw Error("outside band");
 const N=n*n+1,M=Array(N),C=E.map((_,i)=>[i+1,d]),Free=[];
 for(let i=0;i<E.length;i++)M[E[i]-1]=C[i];
 for(let low of [true,false])for(let i=1;i<=n;i++)for(let j=1;j<=n;j++)
   if(low?j<d:j>d)Free.push([i,j]);
 let k=0;
 for(let i=0;i<N;i++)if(!M[i])M[i]=Free[k++];
 const byValue=M.slice().sort((a,b)=>b[1]-a[1]||a[0]-b[0]);
 const index=new Map(byValue.map((p,i)=>[p,i+1]));
 return M.map(p=>index.get(p));
}
function uniqueChain(p,n){
 const N=p.length,L=Array(N).fill(1),D=Array(N).fill(1),K=Array(N).fill(1),P=Array(N).fill(-1);
 for(let j=0;j<N;j++)for(let i=0;i<j;i++){
   if(p[i]>p[j])D[j]=Math.max(D[j],1+D[i]);
   else if(L[i]+1>L[j]){L[j]=L[i]+1;K[j]=K[i];P[j]=i;}
   else if(L[i]+1===L[j])K[j]=Math.min(2,K[j]+K[i]);
 }
 if(Math.max(...D)>n||Math.max(...L)!==n+1)return null;
 const T=L.findIndex(x=>x===n+1);
 if(L.indexOf(n+1,T+1)!==-1||K[T]!==1)return null;
 const C=[];for(let j=T;j!==-1;j=P[j])C.unshift(j+1);
 return C.join(",");
}
function choose(N,k,act,pre=[],start=1){
 if(pre.length===k){act(pre);return;}
 for(let i=start;i<=N-(k-pre.length)+1;i++){pre.push(i);choose(N,k,act,pre,i+1);pre.pop();}
}
function exactSmall(Nmax=4){
 let setTests=0,witnesses=0;
 for(let n=1;n<=Nmax;n++){
  let one=0;
  choose(n*n+1,n+1,E=>{
   setTests++;
   const d=Array.from({length:n},(_,j)=>j+1).find(j=>feasible(n,E,j));
   if(d){one++;witnesses++;if(uniqueChain(witness(n,E,d),n)!==E.join(","))throw Error("bad constructed witness");}
  });
  if(BigInt(one)!==countAll(n))throw Error("bad DP union at n="+n);
 }
 return {setTests,witnesses};
}

const info=exactSmall(5);
if(info.setTests!==236639||info.witnesses!==70341) throw Error("replay totals");
if(countAll(3)!==49n||countAll(5)!==68776n) throw Error("count mismatch");
```

## Exact scope and priority

* The [original 2012 question](https://mathoverflow.net/questions/91959/counting-selections-of-entries-such-having-an-extremal-permutation-of-length-n) remains canonically without an answer in checked snapshots. The post explicitly gives conditions when the first two positions are selected and asserts an unpublished decision procedure; this note credits that special-case observation. The count, all-position criterion, and proof above are distinct from merely observing those conditions.
* Dan Romik’s [Permutations with short monotone subsequences](https://danromik.com/resources/papers/extremal.pdf) studies the n²-point sharpness case and its rank-grid / square tableau framework, classical machinery used here. That work does not ask or count the feasibility of position sets of a unique chain once the (n²+1)-st point is added. The distinctive step here is simultaneous deletion of all choices of chain point and the common decreasing rank it forces.
* [Minimum Number of Monotone Subsequences](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v9i2r4) studies the different extremal count of monotone subsequences in a full permutation; it is not the position-set question. Exact ID/title searches and exact uniqueness/position-set combinations, MathDB/LeftToSolve and the private campaign did not find a matching result. This is a bounded priority check, not a definitive historical guarantee.
