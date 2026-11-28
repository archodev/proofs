# Fixed-threshold exact counts for unholey permutations

**Source:** [Original problem](https://mathoverflow.net/questions/340179/how-rare-are-unholey-permutations).

Primary source: [H. A. Helfgott, MO340179 (2019)](https://mathoverflow.net/questions/340179/how-rare-are-unholey-permutations). It asks for the rough or exact number of all permutations, and of n-cycles, of holeyness D≤k, where D(π)=max_{S⊂[n]}(δ(πS)−δ(S)); the maximum is over all subsets, unlike the preceding MO340100 interval-block statistic. In linear labeling δ counts runs of consecutive integer labels with n+1 outside. In cyclic labeling n+1=1. The author's prior answer gives an upper bound exponential in n via O(k) nonlocal edges; Alexandersson's other answer computes small-n tables. Exact original and follow-up searches found [FindStat St001469](https://www.findstat.org/StatisticsDatabase/St001469/) and cyclic St001470 tracking the same statistics, and reproductions of small tables, but no exact fixed-k enumeration, polynomial bound, or D≤1 eventual formulas found in the focused priority check. No novelty assertion beyond that.

**Results.** All permutations at each fixed k have exact computable eventual polynomial counts (both conventions). n-cycles in each convention have a separate exact polynomial-time formula valid for every n and fixed k; no assumption that subsequences of cycle-only counts are polynomial. In particular for D≤1 the all-permutation counts are:
[
 C_1(n)=\frac{16n^4-147n^3+347n^2+6n}{3}\quad(n\ge8)
]
in cyclic labels, and
[
 L_1(n)=\frac{16n^3-99n^2+101n+222}{3}\quad(n\ge7)
]
in linear labels. The exact finite formula below includes initial values. For D≤1 the n-cycle counts are given by the explicit 104-skeleton integer/composition sum below, with an O(n⁴) arithmetic replay, not merely by checking all n! candidates or all 2^n subsets. No claimed closed asymptotic equivalent for the n-cycle subpopulation.

## Linear to cyclic augmentation

First work with cyclic labels. Let C be the unlabeled-edge cycle graph on the labels as vertices, and Q=π^{-1}C (pull back every edge by π). For every subset S, δ(S)=|∂_C S|/2, so D(π) is the maximum half cut difference |∂_Q S|−|∂_C S|. For linear n≥2 insert an extra vertex 0 linking endpoints 1,n to make C_{n+1}, and extend π to fix 0. For S⊂[n], the cut with 0 omitted exactly counts twice the runs in the numeric path; taking complements does not change a difference of two cuts, so the cyclic D is exactly the linear D. In the special cases n≤2 directly inspect permutations.

For every undirected Hamiltonian cycle Q on N distinct vertices, N≥3, there are exactly 2N permutations pulling back C to Q (the two oriented cyclic traversals and N starting positions/rotations). Exactly two such permutations fix 0, since each orientation has exactly one starting position at 0. Hence L_k(n)=C_k(n+1)/(n+1) for n≥2. This identity applies to all permutations, not the n-cycle restriction (which must be tested separately).

## Bounded signed defect skeleton

Write R=C\Q (red), B=Q\C (blue), and b=|R|=|B|. Their degree sequences agree vertexwise because both original cycles have degree two. The half cut difference therefore equals
[
 D(π)=\max_S\bigl(|R[S]|-|B[S]|\bigr), \tag{1}
]
where R[S], B[S] denote internal edges. Only the defect endpoints matter. Make a conflict graph on the b red edges: two distinct red edges conflict if a blue edge joins some endpoint of one to some endpoint of the other. Joining endpoints of the same red edge is impossible because edge colors are disjoint. If a set of red edges is independent in this conflict graph, the union of its endpoints contains no blue edge and its (1) value is at least that set's size. The conflict graph has maximum degree at most 8: from two red endpoints, follow up to two blue incidences each, then up to two red incidences at each destination. Thus its independence number is at least b/9 and b≤9k whenever D≤k. This argument applies even if π has fixed points.

Deleting b≥2 red gaps splits C and its common edges with Q into b ordered contiguous blocks. A block is a singleton or flexible, i.e. length ≥2. Let t be the number flexible. The blue degree of each flexible endpoint is 1, and each singleton has blue degree 2 (the same as red). The number of conflict edges is at most
[
 \sum_{xy\in B}d_R(x)d_R(y)\le \frac12\sum_v d_R(v)^3=t+4(b-t)=4b-3t.
]
The first inequality counts every witness pair covered by each blue edge, the second uses AM–GM on each edge and degree balance when summing. For D≤1 the conflict graph is complete; hence b(b−1)/2≤4b−3t, and t≤3. More generally Turán's bound for independence ≤k gives b(b−k)/(2k)≤4b−3t, hence t≤floor(27k/8). (The latter sharper resource bound is not needed for finiteness.)

A signed skeleton consists of: (i) which of the b blocks are flexible; (ii) an ordered list of blocks starting with block 0 in the order of an oriented traversal of Q; (iii) a direction for each flexible block (singleton directions are immaterial). The base order is 0,…,b−1. Put new blue edges between each Q block's exit endpoint and the next entrance; reject a skeleton if a new edge coincides with a red gap, since those gaps were declared exactly C\Q. For each remaining skeleton test (1) by subsets of its at most b+t endpoint nodes. Arbitrarily stretching flexible blocks to any length ≥2 leaves those endpoints distinct and changes neither the signed graph nor D. Every Q≠C is represented in this construction: the maximal common paths must each be a contiguous directed traversal in Q. The case b=1 is impossible for distinct Hamiltonian cycles, and b=0 means Q=C.

## All-permutation exact formula for fixed k

Write A_{b,t}(k) for the finite number of accepted oriented skeletons of the preceding rules with those parameters. For total N≥3, the available flexible lengths are counted by
[
 W_{N,b,t}=\begin{cases}
 \binom{N-b-1}{t-1}& t\ge1,\ N\ge b+t,\\
 1&t=0,\ N=b,\\
 0&\text{otherwise}.
 \end{cases}
]
Indeed each of b blocks needs one site, every flexible block needs one more, and the remaining slack is distributed freely among t components. There are N rotations of the base block placement (first vertex of block 0 anywhere), and any given oriented Q is counted b times because any of its b missing gaps can be marked first. Thus multiplying by N additional label assignments gives
[
 C_k(N)=2N+N^2\sum_{b=2}^{9k}\frac1b\sum_t A_{b,t}(k)W_{N,b,t}.
]
For the linear formula divide C_k(n+1) by n+1 as proved. For N≥18k+1 all flexible terms have passed their initial cutoff, and all t=0 terms vanish; hence exact eventual polynomiality. The degree is t_max+1 or t_max respectively, where t_max is effectively obtained from the accepted finite skeletons; no leading cancellation occurs. For k=0, cyclic gives 2N for N≥3 and linear gives 2 for n≥2.

For k≥1 the above argument gives 3k≤t_max≤floor(27k/8). To see the lower bound, put 3k flexible blocks in base cyclic order X_i,A_i,B_i for i=1,…,k, and in Q swap each adjacent A_i,B_i, keeping all internal directions. The affected gaps between X_i and X_{i+1} form exactly one alternating 6-cycle on the six endpoints, and those cycles are endpoint-disjoint because all X_i have length at least two. For a red/blue alternating 6-cycle, one can maximize (1) using a union of complete red pairs: any other selected vertex gives no additional red edge but may incur a blue penalty. Choosing one of three red pairs yields 1, choosing two costs one blue edge, all three yields 0. Thus D=k. Consequently the all-permutation probabilities are a polynomial factor times 1/n! (using n for the corresponding permutation size), with sharp powers 4 cyclic and 3 linear for k=1.

## Exact D≤1 coefficients

The standalone endpoint enumeration below returns 104 accepted oriented skeletons and the nonzero table:
[
\begin{array}{c|rrrr}
 b\backslash t&0&1&2&3\\\hline
2&0&0&2&0\\
3&0&0&6&8\\
4&0&0&8&16\\
5&2&10&30&20\\
7&2&0&0&0
\end{array}
]
No other rows occur. The code first applies the necessary complete-conflict test, then explicitly verifies (1) over the endpoint subsets even for survivors. It covers all b≤9 and all masks satisfying the proved numerical bound. Inserting this table into the preceding composition formula gives the displayed all-permutation polynomials for large n. For example C₁(1),…,C₁(8)=1,2,6,24,120,504,1694,4176; and L₁(1),…,L₁(10)=1,2,6,24,84,242,522,962,1592,2444, in agreement with the posted tables.

## Exact n-cycle counts (separate from all-permutation counts)

For any accepted oriented skeleton and any length vector summing to N, let q be its explicit Q traversal as a list of the N underlying positions starting at the first oriented endpoint of block 0, with base block 0 beginning at numeric vertex 0. Regard q as a permutation of {0,…,N−1}, and put ρ(x)=x+1 mod N. The base rotation by a and label assignment with shift s give π^{-1}=ρ^a∘q∘ρ^s. This is conjugate by ρ^a to q∘ρ^{s+a}. Thus in cyclic labels the exact count for N≥3 is
[
 \varphi(N)+N\sum_{b\ge2}\frac1b
 \sum_{\text{accepted }(b,t)\text{ skeletons}}
 \sum_{\ell}\sum_{s=0}^{N-1}
 \mathbf 1\{q\circ\rho^s\text{ is an }N\text{-cycle}\}.
]
The φ term is the n-cycle part of the dihedral b=0 family (reflections cannot be N-cycles when N≥3). In linear labels use N=n+1 and require π^{-1}(0)=0, which forces a=−q(s) mod N. The exact count is
[
 \mathbf 1_{n=2}+\sum_{b\ge2}\frac1b
 \sum_{\text{accepted }(b,t)\text{ skeletons}}
 \sum_{\ell}\sum_{s=0}^{N-1}
 \mathbf 1\{x\mapsto q(x+s)-q(s)\pmod N
 \text{ is one cycle on }\{1,\ldots,N-1\}\}.
]
Add the direct n=1 and cyclic n=2 cases as one each. Both formulas are exact all n and all fixed k, once the finite accepted skeletons are generated. The runtime in arithmetic operations is O_k(N^{1+t_max}), by O(N^{t−1}) length vectors, N shifts, and O(N) orbit checking. It is O(n⁴) for k=1. For linear n=2,…,10 this gives 1,2,6,16,35,60,80,118,146, reproducing the posted linear n-cycle counts where tabulated. For cyclic n=2,…,10 the counts are 1,2,6,24,84,244,516,960,1664. No approximation or classification by observed polynomial patterns is used for these two formulas.

## Reproducible JavaScript for D≤1

```js
function skeletonsOne(){
 const ans=[];
 for(let b=2;b<=9;b++)for(let T=0;T<1<<b;T++){
   let left=[],right=[],flex=[],x=0;
   for(let i=0;i<b;i++){
     left[i]=x++;if(T>>i&1){right[i]=x++;flex.push(i);}else right[i]=left[i];
   }
   let t=flex.length;
   if(b+t<3||b*(b-1)/2>4*b-3*t)continue;
   let red=left.map((_,i)=>[right[i],left[(i+1)%b]]);
   const key=(x,y)=>Math.min(x,y)*16+Math.max(x,y);
   const redSet=new Set(red.map(([x,y])=>key(x,y))), inc=Array(x).fill(0);
   for(let i=0;i<b;i++)for(let v of red[i])inc[v]|=1<<i;
   let got=0,hits=0,ord=[0],inb=[],outb=[];
   function check(o){
     let blue=[], cf=Array(b).fill(0);
     for(let i=0;i<b;i++){
       let l=outb[ord[i]],r=inb[ord[(i+1)%b]];
       if(redSet.has(key(l,r)))return;
       blue.push([l,r]);
       for(let j=0;j<b;j++)if(inc[l]>>j&1)cf[j]|=inc[r];else if(inc[r]>>j&1)cf[j]|=inc[l];
     }
     if(cf.some((v,i)=>v!==(((1<<b)-1)^(1<<i))))return;
     hits++;
     let re=red.map(([i,j])=>(1<<i)|(1<<j)), bl=blue.map(([i,j])=>(1<<i)|(1<<j));
     for(let S=0;S<1<<x;S++){
       let d=0;for(let m of re)if((S&m)===m)d++;
       if(d<2)continue;
       for(let m of bl)if((S&m)===m)d--;
       if(d>1)return;
     }
     got++;
     ans.push({b,t,T,ord:ord.slice(),o});
   }
   function perm(U){
     if(ord.length===b){
       for(let o=0;o<1<<t;o++){
         for(let i=0;i<b;i++){let j=flex.indexOf(i),sw=j>=0&&(o>>j&1);
           inb[i]=sw?right[i]:left[i];outb[i]=sw?left[i]:right[i];}
         check(o);
       } return;
     }
     for(let i=1;i<b;i++)if(!(U>>i&1)){ord.push(i);perm(U|1<<i);ord.pop()}
   }
   perm(1);
 }
 return ans;
}

function countsOne(N,linear,S){
 let ans=0n,forms={};
 if(N<=2)return {ans:1n,forms:{},baseline:1n};
 const gcd=(x,y)=>{while(y)[x,y]=[y,x%y];return x};
 let baseline=0n;
 if(linear) baseline=N===3?1n:0n;
 else for(let j=0;j<N;j++)if(gcd(j,N)===1)baseline++;
 // Aggregate integer numerators by number b of marked missing base gaps.
 const occ=new Map();
 const mod=(x)=>x<0?x+N:x>=N?x-N:x;
 for(const {b,t,T,ord,o} of S){
   let lengths=[],flex=[];for(let i=0;i<b;i++){if(T>>i&1){lengths.push(2);flex.push(i);}else lengths.push(1);}
   if(N<b+t||!t&&N!==b)continue;
   let got=0n;
   function count(){
     let start=[],x=0;for(let L of lengths){start.push(x);x+=L}
     let q=[];for(let i of ord){const k=flex.indexOf(i),rev=k>=0&&(o>>k&1);for(let j=0;j<lengths[i];j++)q.push(start[i]+(rev?lengths[i]-1-j:j))}
     for(let s=0;s<N;s++){
       let cur=linear?1:0,begin=cur,c=0;
       do{cur=mod(q[mod(cur+s)]-(linear?q[s]:0));c++;}while(cur!==begin&&c<N);
       if(c===N-(linear?1:0))got++;
     }
   }
   function fill(k,left){
     if(k===t){if(!left)count();return}
     const v=flex[k];
     if(k+1===t){lengths[v]=2+left;count();return}
     for(let z=0;z<=left;z++){lengths[v]=2+z;fill(k+1,left-z);}
   }
   fill(0,N-b-t);
   occ.set(b,(occ.get(b)||0n)+got);
   let key=[b,t];forms[key]=(forms[key]||0n)+got;
 }
 for(let [b,z] of occ){let v=BigInt(linear?1:N)*z;if(v%BigInt(b))throw Error([N,b,z]);ans+=v/BigInt(b);}
 return {ans:ans+baseline,forms,baseline};
}

const S=skeletonsOne(), support={};
for(const {b,t} of S)support[[b,t]]=(support[[b,t]]||0)+1;
const expected={"2,2":2,"3,2":6,"3,3":8,"4,2":8,"4,3":16,"5,0":2,
 "5,1":10,"5,2":30,"5,3":20,"7,0":2};
if(S.length!==104||Object.keys(expected).length!==Object.keys(support).length
 ||Object.entries(expected).some(([k,n])=>support[k]!==n))throw Error("skeletons");
const lin=[1,1,2,6,16,35,60,80,118,146];
const cyc=[1,1,2,6,24,84,244,516,960,1664];
for(let n=2;n<=10;n++){
 if(countsOne(n+1,true,S).ans!==BigInt(lin[n-1]))throw Error(["lin",n]);
 if(countsOne(n,false,S).ans!==BigInt(cyc[n-1]))throw Error(["cyc",n]);
}
console.log(support,lin,cyc);

// Independent direct replay, using actual subsets of [n] rather than defect skeletons.
function bruteHole(n,cyc){
 const tot=1<<n, D=new Uint8Array(tot), im=new Uint16Array(tot),
   bit=new Uint8Array(tot);
 for(let s=1;s<tot;s++){
   const a=s&-s;bit[a]=31-Math.clz32(a);
   for(let i=0;i<n;i++)if((s>>i&1)&&((!cyc&&i===n-1)||!(s>>((i+1)%n)&1)))D[s]++;
 }
 let p=[],a=0,b=0;
 function rec(h) {
   if(p.length===n){
     let pass=true;
     for(let s=1;s<tot;s++){
       const m=s&-s;im[s]=im[s-m]|1<<p[bit[m]];
       if(D[im[s]]-D[s]>1){pass=false;break}
     }
     if(!pass)return;a++;
     let c=0,v=0;do{v=p[v];c++}while(v!==0);
     if(c===n)b++;return;
   }
   for(let x=0;x<n;x++)if(!(h>>x&1)){p.push(x);rec(h|1<<x);p.pop()}
 }
 rec(0);return [a,b];
}
const linAll=[1,2,6,24,84,242,522,962,1592];
const cycAll=[1,2,6,24,120,504,1694,4176,8658];
for(let n=1;n<=9;n++)for(let cyclic of [false,true]){
 const [a,b]=bruteHole(n,cyclic);
 if(a!==(cyclic?cycAll:linAll)[n-1]||b!==(cyclic?cyc:lin)[n-1])
   throw Error(["subset replay",n,cyclic]);
}
```

## Sharp fixed-k polynomial degree (improves the Turán estimate)

In fact t≤3k for every admissible skeleton, so the degree is exactly 3k for all linear-label permutations and 3k+1 for all cyclic-label permutations (k≥1). Here is a short proof, independent of the D≤1 enumeration.

If t>0, the red graph R is a proper subgraph of the original cycle and consists of exactly t nonempty red paths on its nonisolated vertices. Indeed there are exactly 2t vertices of red degree one, one at each endpoint of each flexible block; singleton blocks give degree two, and each nonempty red path has exactly two degree-one vertices. Every vertex incident to a blue edge lies in one of these red paths by degree balance. Contract each red path to one vertex and keep only the blue edges between distinct paths, obtaining a quotient multigraph G. Each of its degrees is even: the total blue degree on the vertices of a red path is twice the number of red edges on that path, and the internal blue edges subtract an even quantity.

For a connected component of G with j≥3 vertices, choose a spanning tree and a bipartition of that tree. Let S include every original vertex of the red paths on one of its sides, and no vertices of the other paths of the component. Its red cut is empty and its blue cut has at least j−1 edges, so its half cut difference is at least (j−1)/2≥j/3. If j=2, connectedness and even degree give at least two parallel blue edges, again giving a half cut difference at least 1≥j/3. If j=1, choose the two endpoints of any red edge in that component. They have no blue edge between them, so formula (1) gives at least 1≥j/3. Distinct quotient components share no red or blue edges, so the maximizing choices can be combined, adding their cut differences. Hence D≥t/3, and t≤3k.

The disjoint alternating-6-cycle construction already given attains t=3k. Because the coefficients in the composition sum are nonnegative and those at t=3k are nonzero, the sharp all-permutation asymptotics are Θ_k(n^{3k}) linear and Θ_k(n^{3k+1}) cyclic and the positive leading constants are obtained explicitly by the finite skeleton count. The exact fixed-k n-cycle formula now runs in arithmetic time O_k(n^{3k+1}). This does not assert that imposing the n-cycle restriction leaves the same powers.
