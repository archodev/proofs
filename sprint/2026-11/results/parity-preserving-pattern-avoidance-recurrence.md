# An exact sub-1.5^n recurrence for parity-preserving 321- and 123-avoiding permutations

2026-11-28; private research checkpoint. No publication, no external edits. Primary: Per Alexandersson, [MO424040](https://mathoverflow.net/questions/424040/321-avoiding-and-parity-alternating-permutations), June 2022. He asks for a more efficient way, such as a GF or recurrence, to compute the number of 321-avoiders in S_n satisfying π(i) ≡ i (mod 2); 123 is also mentioned. The exact recurrence and exponential-time improvement below answer that question, for both patterns. The stronger Oberwolfach problem about asymptotic equivalents and GF algebraicity/D-finiteness/D-algebraicity is not settled here.

## Exact result

Let a_n^d count 321-avoiders with π(i) ≡ i+d (mod 2), where d∈{0,1}. There is a deterministic exact algorithm for all coefficients through n in at most O(poly(n) c^n) bit operations, where
  c = ((17+√33)/(4√2))^(2/7) < 3/2.
The coefficients for parity-preserving 123-avoiders are a_n^((n+1) mod 2), by replacing each value π(i) by n+1−π(i). The algorithm below also works with an arbitrary fixed congruence modulus and shift, with a changed complexity bound; the claimed c is for parity.

### 1. Two increasing subwords and two FIFO queues

Let E be the excedance positions (π(i)>i); let B denote the other type. In a 321-avoider both classes are increasing as subwords. For two decreasing entries of E at i<j, there must be a smaller value than π(j) after j, because π(j)>j and not all π(j)−1 smaller values fit in its j−1 predecessors. For a decreasing pair of B at i<j, there must be a larger earlier value than π(i): one of its ≤i−1 smaller values already lies at j, so the i−1 earlier slots cannot all be smaller. Both would give a 321. Conversely any permutation whose two classes are increasing avoids 321.

Scan the clock i=1,…,n, giving a type to both position i and value i. In each type the permutation is the unique increasing matching of the two type lists, matching the kth position to the kth value. The first queue A contains the residue bits of unmatched E positions; the second queue B contains the residue bits of unmatched nonexcedance values. Both lengths equal the clock’s difference of E positions and E values assigned so far. At t=i mod 2 put e=t xor d. Given current queues (A,B) with common length h, the precise transitions, with multiplicity for distinct type choices, are:
* (E, non-E): append t to both.
* (non-E, E): if both heads are e, delete both heads.
* (E,E): if A has head e, delete it and append t to A; B unchanged. Requiring a prior head enforces the strict excedance.
* (non-E, non-E): if B has head e, delete it and append t to B; A unchanged. At empty state this is instead an immediate position–value match, a legal stay if and only if d=0.

A head test fails if that queue is empty. Initial and terminal state is (empty,empty), and all states of intermediate height are allowed. Valid type choices match prior E positions to later values, and non-E values to later or equal positions, and satisfy the residue constraint in both queues. Thus valid closed walks and permutations are bijective; distinct choices with common destination must be added separately. This is a concrete recurrence using only bits, with at most four candidates per state, not an enumeration of the individual permutations.

For a modulus m, use residue letters 0,…,m−1 and replace the head test on A by t−d and on B by t+d modulo m; the criterion and proofs of the transfer remain exact, with no binary symmetry needed if reversing the transitions directly.

### 2. Two halves and reversible transitions

Let F_s^d(A,B) count s-step walks from empty with parities 1,0,1,…, by the above simple forward recurrence. Let R reverse each word, and J flip every bit. Reversing a transition at parity t and conjugating both states by R yields exactly the forward table at parity t xor d: insertion on tails and removal of equal-tested heads are interchanged; a one-queue rotation inverts from consume e/append t to consume t/append e. The empty stay is unchanged. This gives, with s=floor(n/2), m=ceil(n/2), k=(n mod 2) xor d xor 1,
  a_n^d = sum over Q of F_s^d(Q) * F_m^d(J^k R Q).
Indeed the reversed suffix starts at n mod 2, which becomes (n mod 2) xor d after conjugating by R; J aligns its starting parity with 1. Forward tables through ceil(n/2) suffice. To compute the whole prefix of coefficients, alternate advancing two consecutive forward layers and take the displayed inner products. Neither hash tables nor randomized arithmetic are necessary for the worst-case bound: generate four candidate records per state, sort the O(n)-bit state keys, merge and add exact integers. Counts themselves have O(n) bits because there are at most 4^n candidate walks.

### 3. Complexity proof (including empty and parity-shift edge cases)

For z>0 weight each step by z^(new height−old height), and let L_s be the comparison series for one alternating binary queue with arbitrary ready head and s exact time steps remaining. If a head matches the current clock demand, call it ready. In the comparison queue a consumption costs z^−1, and its next head is always ready; a skip costs 1 and toggles readiness. From a nonready head only a skip is allowed. Hence
  L_{−1}=L_0=1,   L_s=z^−1 L_{s−1}+L_{s−2}, s≥1.
The nonready value is L_{s−1}; L_s is nondecreasing (each allowed consumption schedule remains allowed when one additional trailing skip is permitted), and L_{s−1}≤(1+1/z)L_{s−2} for s≥2 by its recurrence. A real nonempty state of head-readiness bits r_A,r_B has total s-step outgoing weight at most z^s L_{s−1+r_A} L_{s−1+r_B}. The empty-state bound is z^s L_s².

These assertions are a joint induction. A real nonempty state has the Cartesian product of allowed decisions “consume” and “skip” in the two queues, and height change 1−number of consumptions, yielding the prefactor z at each step. (Not consuming a head leaves it unchanged, even when a tail is appended.) A skipped head toggles readiness next time; a consumed head has next bound at most the comparison ready value, by monotonicity. The only case reaching empty is when both queues consume at height 1; then the induction bound for empty is exactly the same as two comparison-ready heads. For d=1 the sole move from empty pushes, making both heads ready on the next turn, and z^s L_{s−1}² ≤ z^s L_s². For d=0 the empty stay and push make the total at most z^s[z^−1 L_{s−1}²+L_{s−2}²]. This is ≤z^s L_s²: when z≤1 it follows by expansion, and when z≥1 it follows from (1−1/z)L_{s−1}≤2L_{s−2}; the ratio bound given above proves it, and for s=1 use L_{−1}=L_0=1 directly.

The characteristic positive root for L is (z^−1+√(z^−2+4))/2. Therefore the number of reachable height-h states on layer s, each witnessed by a history of weight z^h, is at most
  min(4^h, O_z(B(z)^s z^−h)),   B(z)=(2z²+1+√(1+4z²))/(2z).
Set z=2√2=4^(3/4). Taking exponents 3/7 on the first bound and 4/7 on the second cancels h, giving O(B(z)^(4s/7)) states at that height. There are O(n) height layers and s≤ceil(n/2); the advertised complexity follows. To check c<3/2, square B(z): B(z)²=(322+34√33)/32<526/32<2187/128=(3/2)^7. A much shorter, still strong bound drops head tests completely, using weighted branching z+2+z^−1; z=4 and a geometric mean with 4^h yield O(poly(n)(√(5/2))^n) without any readiness proof.

### 4. Rigorous partial asymptotic information

Direct sum proves supermultiplicativity (in the d=1 mode use only even orders; odd orders have no possibility due to unequal counts of each parity). The d=0 limit λ=lim (a_n^0)^(1/n) exists by Fekete. Also λ is the supremum of λ_H over finite queue-height cutoffs H, where λ_H is the finite nonnegative matrix spectral/convergence radius growth from and back to the empty state. Include the alternating time parity in the state; for d=0 one may instead flip all bits after each step, so the normalized empty state is unique and admits a duration-one stay. For each n all valid n-step walks use heights ≤n/2, and concatenation gives the lower bound λ_H≥(a_n^0)^(1/n) for H≥floor(n/2); full growth trivially upper-bounds each finite cutoff.

In the weighted branching inequality set z=√3/2. Since ending at empty makes the net step weight 1, B(z)=3√3/2 bounds both parity modes’ limsup. For d=0 a replay of the finite height-8 recursion gives the below exact count at n=200:
  354573910264775525042174269794596388867419822793224186654608067721163.
It satisfies this integer times 5^200 > 11^200 (direct arithmetic / replay below), and hence
  11/5 < λ ≤ 3√3/2.
The lower bound distinguishes the new recurrence robustly from listing all valid permutations, even if optimizations give cheap output per permutation. The upper bound does not certify the empirical ~2.31 base. It is not claimed to be sharp, and the first-excursion identity A(x)=1/(1−I(x)) alone does not give an asymptotic equivalent. Determining the growth constant precisely and classifying the unrestricted GF remain open here.

## Reproducible JS / exact outputs

```javascript
function step(L,t,d) {
  const e=String(t^d), z=String(t),M=new Map();
  function put(A,B,k){const s=A+"|"+B;M.set(s,(M.get(s)??0n)+k);}
  for(const [s,k] of L) {
    const [A,B]=s.split("|");
    put(A+z,B+z,k);
    if(!A){if(!d)put(A,B,k);continue;}
    if(A[0]===e)put(A.slice(1)+z,B,k);
    if(B[0]===e)put(A,B.slice(1)+z,k);
    if(A[0]===e&&B[0]===e)put(A.slice(1),B.slice(1),k);
  } return M;
}
function series(N,d) {
  const start=new Map([["|",1n]]);
  let lo=start, hi=start, values=[];
  for(let j=0;j<=N;j++) {
    const n=Math.floor(j/2),m=j-n;
    if(j>0) {if(j%2===0)lo=step(lo,n%2,d); else hi=step(hi,m%2,d);}
    const flip=(j%2)^d^1;
    let sum=0n;
    for(const [q,k] of lo) {
      const r=q.split("|").map(x=>x.split("").reverse().map(b=>String(Number(b)^flip)).join("")).join("|");
      sum+=k*(hi.get(r)??0n);
    }
    values.push(sum);
  } return values;
}

function brute(n) {
  let a=Array(n), used=Array(n+1).fill(false),ans=[0,0],all=0;
  function rec(i) {
    if(i===n){
      all++;
      let valid=[true,true];
      for(let j=0;j<n;j++)for(let k=j+1;k<n;k++)for(let l=k+1;l<n;l++){
        if(a[j]>a[k]&&a[k]>a[l])valid[0]=false;
        if(a[j]<a[k]&&a[k]<a[l])valid[1]=false;
      }
      for(let j=0;j<2;j++)if(valid[j])ans[j]++;
      return;
    }
    for(let j=i%2+1;j<=n;j+=2)if(!used[j]){used[j]=true;a[i]=j;rec(i+1);used[j]=false;}
  }
  rec(0);return {ans,all};
}

const a=series(40,0), b=series(40,1);
let tested=0;
for(let n=0;n<=11;n++){
  const v=brute(n); tested+=v.all;
  if(BigInt(v.ans[0])!==a[n] || BigInt(v.ans[1])!==(n%2?a[n]:b[n]))
    throw Error("direct permutation mismatch at n="+n);
}
if(tested!==104457) throw Error("wrong replay length");
if(a[40]!==1478841803526n || b[40]!==1458703033402n)
  throw Error("midpoint mismatch");
let L=new Map([["|",1n]]);
for(let i=1;i<=200;i++){
  L=step(L,i%2,0);
  for(const q of L.keys()) if(q.indexOf("|")>8) L.delete(q);
}
const A=L.get("|");
if(A!==354573910264775525042174269794596388867419822793224186654608067721163n ||
   !(A*5n**200n > 11n**200n)) throw Error("cutoff growth certificate failed");
```

a_n^0, n=0,…,40:
1, 1, 1, 1, 2, 3, 6, 11, 22, 44, 89, 185, 382, 808, 1702, 3635, 7779, 16736, 36229, 78466, 171238, 373203, 819186, 1795611, 3958662, 8721086, 19294525, 42691298, 94733886, 210379132, 468084856, 1042703207, 2325575076, 5193931583, 11609749877, 25986720374, 58203955771, 130530748833, 292894085151, 657961216022, 1478841803526

a_n^1 at even n=0,2,…,40:
1, 1, 3, 10, 37, 146, 603, 2576, 11294, 50545, 230012, 1061236, 4953447, 23350320, 111013825, 531720722, 2563435970, 12429989104, 60583991842, 296657300667, 1458703033402

Direct-pattern check is independent of the excedance encoding (loops through all parity-preserving permutations, testing all triples). Independently the unidirectional queue recurrence gives the same coefficients through n=40. Known initial A354208 and A355089 coefficients are reproduced.

## Exact priority and scopes

* [Original MO424040](https://mathoverflow.net/questions/424040/321-avoiding-and-parity-alternating-permutations): publicly indexed canonical source shows no answers and original Catalan-filter method; visible comments by Michael Albert and Peter Taylor describe DFS and faster bitmask DFS, with many terms. Seventeen-plus extra comments are collapsed in some snapshots; the read-only query endpoints attempted here did not expose those, so no exhaustive claim about each hidden comment. No public text located specifically states both FIFO transfers, the reversed-suffix formula, or the rigorous c<1.5 bound.
* [A354208](https://oeis.org/A354208) and [A355089](https://oeis.org/A355089) give the known numerical coefficients and the odd 123↔321 equivalence. A354208 links Taylor’s table up to n=50, not a displayed recurrence. These data and the odd case bijection are not claimed new.
* [Pattern-Avoidance and Fuss–Catalan Numbers](https://cs.uwaterloo.ca/journals/JIS/VOL26/Getachew/get3.pdf), Alexandersson, Fufa, Getachew, Qiu, JIS 26 (2023), §7 explicitly says they do not have a recursion for these two patterns; four other patterns and the hole conjecture-like structural observation are different.
* [Oberwolfach enumerative combinatorics problem session 2022](https://personal.utdallas.edu/~nxw170830/docs/Papers/Misc/Oberwolfach_EC_2022_problem_session.pdf), Pantone Problem 3.3, restates 321 and asks for GF class / asymptotic with heuristic 2.31 from 65 terms. This is stronger than asking for a more efficient recurrence. A numerical extension beyond the old tabulation is not the point, and a classification of that GF is not asserted.
* [Ran Pan’s Project P #10](https://mathweb.ucsd.edu/~projectp/problems/p10.html) earlier asks classical 123 counting among alternating parities, under wording permitting either starting parity (example 234165). For even n, add the two modes: 123-avoidance in the opposite-start case equals a_n^0 by complement, and same-start equals a_n^1. For odd n opposite-start is impossible. This also computes his classical 123 sequence; his separate consecutive-pattern questions are not asserted.
* Exact MO ID/title, OEIS identifier, unusual statistic and author searches in arXiv, MathDB, LeftToSolve, OpenAI math repository and entire private campaign surfaced no exact recurrence or exponent prior in the checked results. General 321 two-increasing-subwords machinery is classical; proof given above. This is a finite priority screen, not a historical guarantee.
