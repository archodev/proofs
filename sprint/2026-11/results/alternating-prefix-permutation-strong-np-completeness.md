# Unary alternating-prefix permutation problem is strongly NP-complete

## Exact question and priority

Lasse Rempe, [MathOverflow 508213, Complexity of finding a permutation involving alternating sums](https://mathoverflow.net/questions/508213/complexity-of-finding-a-permutation-involving-alternating-sums), asks: given a multiset \(A\) of positive integers written in unary, can its elements be ordered \(a_1,\dots,a_n\) so that \(\sum_{j=1}^n(-1)^j a_j=0\) and \(\sum_{j=1}^k(-1)^{k-j}a_j>0\) for every \(1\le k<n\)? This is the same as \(b_0=b_n=0\) and \(b_k=a_k-b_{k-1}>0\) for every \(1\le k<n\). The canonical page showed no answer or comment; exact title, ID, indexed catalogs, reduction wording, and adjacent weighted-path formulation searches found no exact settlement. No exact prior in private title/topic searches; raw numeric ID hits were digit substrings in unrelated Erdős 677 computations. Rempe's linked predecessor [MO508186](https://mathoverflow.net/questions/508186/np-completeness-of-finding-a-permutation-of-positives-with-an-alternating-sum-th) fixes a single start-dependent sign in all prefixes, not the moving rightmost positive term here. The earlier question is in P for unary input by Emil Jeřábek's posted answer. The graph-equivalent formulation of the current question is to realize the multiset as vertex sums of positive integer edge weights on a path. Gaspers–Liedloff–Stein–Suchan's [splits reconstruction](https://doi.org/10.1016/j.dam.2014.08.005) instead prescribes cut-side weight sums and is distinct.

## Exact theorem and proof

The problem **is NP-complete even with unary input**, in fact on a family of instances having exactly two entries equal to \(1\), all other entries positive, and an even number of entries. The proof is a many-one reduction from the classical strongly NP-complete 3-PARTITION in [Garey–Johnson, §4.2](https://perso.limos.fr/~palafour/PAPERS/PDF/Garey-Johnson79.pdf). The source data are \(3m\) indexed integers \(t_i\) satisfying \(B/4<t_i<B/2\) and \(\sum_i t_i=mB\). The task is to partition them into groups of sum \(B\); those groups then necessarily each contain three items.

Membership in NP follows by checking the permutation and the recurrence for \(b_k\) in polynomial time. For hardness, let
\[
s=4m,\qquad L=2s+1,\qquad W=2L,\qquad C=WB+L.
\]
Construct the multiset
\[
\{1,1\}\ \cup\ \{C+Wt_i+1:1\le i\le3m\}\ \cup\
\{L+1\}^{m}\ \cup\ \{C\}^{s-1}\ \cup\ \{C+s\}.
\]
Exponents here denote multiplicities. Call the \(3m\) entries depending on \(t_i\) jobs, the \(m\) entries \(L+1\) resets, and the \(s\) entries \(C\) or \(C+s\) fillers; \(C+s\) is the one special filler. There are \(2s+2\) entries of size \(O(mB)\), so writing the output takes \(O(m^2B)\) unary symbols.

In any valid word, \(a_i=b_{i-1}+b_i\) implies that a \(1\) cannot be interior: both its summands would be positive integers. Consequently the two ones are exactly the two endpoints, at opposite parities. Consider the vanishing alternating sum modulo \(L\). The jobs and resets all have residue \(1\), the ordinary fillers residue \(0\), and the special filler residue \(s\). After the endpoints cancel, this says the signed sum of the \(s\) unit residues plus \(\pm s\) is a multiple of \(L\). Its absolute value is at most \(2s<L\), so it is exactly zero. This forces all \(s\) jobs and resets to have one parity and the special filler to have the other. There are exactly \(s\) internal places of each parity, so **all** fillers are of this opposite parity. Reversing a valid word is valid, by reversing the sequence of \(b_i\)'s in \(a_i=b_{i-1}+b_i\); since the length is even, we can orient the word with each job/reset at an odd index. It consists of the initial \(1\), then \(s\) consecutive filler–job/reset pairs, then the terminal \(1\).

Let \(h_j\) be the sum of the \(t_i\)'s whose jobs have occurred among the first \(j\) pairs, minus \(B\) times the number of resets among these pairs (\(h_0=0\)); let \(I_j\) indicate whether the special filler has occurred by that point. The low-side alternating prefix immediately after \(j\) pairs is
\[
P_j=b_{2j+1}=1+W h_j+j-sI_j .
\]
Indeed \(P_0=1\) and each pair contributes its second entry minus its first: \(Wt_i+1\) for jobs, \(-WB+1\) for resets, and in either case an additional \(-s\) if the first entry is the special filler. For every \(j\), \(P_j>0\) implies \(h_j\ge0\), since \(1+j-sI_j\le1+s<W\). For \(j<s\), positivity immediately after the next filler implies \(P_j<C+s\) (the largest filler); but \(h_j\ge B+1\) would give
\[
P_j\ge W(B+1)+1-s > WB+L+s=C+s
\]
because \(W-L+1-2s=2\). Thus \(h_j\le B\) for \(j<s\), and \(h_s=0\) by the input sum and reset count. At every reset \(j\), \(h_j=h_{j-1}-B\), so \(h_{j-1}=B\) and \(h_j=0\). Therefore the jobs between successive resets, and before the first reset, partition the source items into groups of sum \(B\). Nothing remains after the last reset as all weights are positive and the groups already total \(mB\). Each group has exactly three items.

Conversely, from a 3-partition place its groups in any order, pairing each of the three jobs of a group with a preceding filler, and then placing one more filler followed by a reset. Put the special filler in the last pair (preceding the final reset), and all other fillers are \(C\). Begin and end with \(1\). Now \(0\le h_j\le B\), \(I_j=0\) for \(j<s\), and \(P_j=1+Wh_j+j\) for \(j<s\), while \(P_s=1\). Thus \(P_j\) is positive and for \(j<s\) at most \(WB+s<C\); each intermediate step after a filler is positive as that filler is at least \(C\). Finally the terminal \(1\) takes \(P_s=1\) to zero. This proves both implications.

## Additional exact solution count on the reduction family

In the canonical orientation, the special filler may be placed in any of the four pair slots of the **last** bin. It cannot occur earlier: at the next reset \(j<s\) the preceding formulas would give \(P_j=1+j-s\le0\). Conversely, moving it anywhere in the last bin keeps every affected intermediate \(P_j\) positive: before the end of the last bin with \(I_j=1\) one has \(h_j>0\), \(W>s\), and \(P_s=1\). Positive upper bounds before fillers only become easier since the special filler decreases later \(P_j\)'s, all of which were bounded by \(WB+s<C\) before the last step. Thus for a source instance with \(N\) unordered 3-partitions of **indexed** copies, and multiplicity \(\mu_t\) for each item value \(t\), the number of distinct target **value words** is
\[
\frac{8\,m!\,6^m N}{\prod_t\mu_t!}.
\]
The factor \(8\) is four special filler placements times the two parity orientations, which are disjoint. The indexed orders give \(m!6^m\) per unordered partition, and each distinct value word can be indexed in exactly \(\prod_t\mu_t!\) ways.

For example, \(m=1,B=6,(t_i)=(2,2,2)\) gives the valid word
\[
(1,117,154,117,154,117,154,121,10,1),
\]
with the successive \(b_i\)'s \((1,116,38,79,75,42,112,9,1,0)\). For \(m=2,B=13\), \((4,4,4,4,4,6)\) is a no-instance, whereas \((4,4,4,4,5,5)\) has 72 target value words.

## Exact finite replay

This check does not use parity pinning, bins or fillers when counting target feasible words. It recursively tries all available values and enforces only the original \(b_i\) recurrence and strict positivity. On every sorted 3-PARTITION datum with \(m\le3\), \(5\le B\le20\), it exactly verifies both existence and the stronger counting formula, including 31 no-instances and 129 yes-instances.


```javascript
function target(t,B){
 const m=t.length/3,s=4*m,L=2*s+1,W=2*L,C=W*B+L;
 return [1,1,...t.map(x=>C+W*x+1),...Array(m).fill(L+1),...Array(s-1).fill(C),C+s];
}
function countOriginal(A){
 const W=[...new Set(A)].sort((a,b)=>a-b), M=W.map(x=>A.filter(z=>z===x).length);
 const memo=new Map();
 function F(n,prev){
   if(!n)return prev===0?1n:0n;
   const key=[prev,...M].join(","); if(memo.has(key))return memo.get(key);
   let ans=0n;
   for(let i=0;i<W.length;i++)if(M[i]){
     const b=W[i]-prev;
     if(n===1?b!==0:b<=0)continue;
     --M[i];ans+=F(n-1,b);++M[i];
   }
   memo.set(key,ans);return ans;
 }
 return F(A.length,0);
}
function countIndexPartitions(A,B){
 function F(mask){
   if(!mask)return 1n;
   const n=A.length;let i=0;while(!((mask>>i)&1))i++;
   let out=0n;
   for(let j=i+1;j<n;j++)if((mask>>j)&1)
     for(let k=j+1;k<n;k++)if(((mask>>k)&1)&&A[i]+A[j]+A[k]===B)
       out+=F(mask^(1<<i)^(1<<j)^(1<<k));
   return out;
 }
 return F((1<<A.length)-1);
}
function fact(n){let r=1n;for(let j=2;j<=n;j++)r*=BigInt(j);return r;}
function run(){
 const result=[];
 for(let m=1;m<=3;m++){
   let yes=0,no=0,max=0n;
   for(let B=5;B<=20;B++){
     const lo=Math.floor(B/4)+1,hi=Math.ceil(B/2)-1,N=3*m;
     function visit(A,left){
       const d=N-A.length,x=A.length?A.at(-1):lo;
       if(left<d*x||left>d*hi)return;
       if(!d){
         const P=countIndexPartitions(A,B);
         let multiplicities=1n;
         for(const t of new Set(A))multiplicities*=fact(A.filter(x=>x===t).length);
         const expected=8n*fact(m)*6n**BigInt(m)*P/multiplicities;
         const observed=countOriginal(target(A,B));
         if(expected!==observed)throw Error([m,B,A,observed,expected].join(";"));
         if(observed){yes++;if(observed>max)max=observed;}else no++;
         return;
       }
       for(let t=x;t<=hi;t++)visit([...A,t],left-t);
     }
     if(lo<=hi)visit([],m*B);
   }
   result.push({m,yes,no,max:String(max)});
 }
 const examples=[[2,2,2],[4,4,4,4,4,6],[4,4,4,4,5,5]];
 return {result,examples:examples.map(A=>[A,String(countOriginal(target(A,Math.round(A.reduce((a,x)=>a+x,0)/(A.length/3)))))])};
}
console.log(run());
```

Output:

```
{
  "result": [
    {
      "m": 1,
      "yes": 25,
      "no": 0,
      "max": "48"
    },
    {
      "m": 2,
      "yes": 41,
      "no": 9,
      "max": "288"
    },
    {
      "m": 3,
      "yes": 63,
      "no": 22,
      "max": "2592"
    }
  ],
  "examples": [
    [
      [
        2,
        2,
        2
      ],
      "8"
    ],
    [
      [
        4,
        4,
        4,
        4,
        4,
        6
      ],
      "0"
    ],
    [
      [
        4,
        4,
        4,
        4,
        5,
        5
      ],
      "72"
    ]
  ]
}
```
