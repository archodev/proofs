# A fixed-shape counterfamily to strong Schur log-concavity

**Primary source:** [Original problem](https://arxiv.org/html/2509.22648v1#S1).

**Verified scope:** Gutiérrez–Krattenthaler C1: fixed α=(1,1) and β=(3), independent arbitrary large depth/tail, exact Schur coefficient −1.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

**Replay and supporting files:**
- [embedded-01.js](../replay/185/embedded-01.js)

---

# Gutiérrez–Krattenthaler Conjecture 1: full counterexample at arbitrarily large margins

Exact primary source: Álvaro Gutiérrez and Christian Krattenthaler, [Schur log-concavity and the quantum Pascal triangle, arXiv:2509.22648v1, §1 Conjecture 1](https://arxiv.org/html/2509.22648v1#S1). The authors (Gutiérrez, not Guo) ask for strong Schur log-concavity of s_(lambda ∪^t beta + t alpha), under ell(lambda) >> ell(alpha) and lambda_(ell(lambda)) >> beta_1. It fails even weak log-concavity at t=1 for arbitrarily large, independently variable margins. The source's §7 Example 7.1 only gives the relaxed failing input lambda=(3,3), alpha=(1,1), beta=(3); it violates both proposed separations, and expressly does not resolve Conjecture 1. The construction below contains that example at the smallest parameters and extends it under simultaneous arbitrary depth and width. Bounded exact-priority search by title, arXiv identifier and specific problem, exact witness telescoping, and public trackers found no prior result resolving the asserted separated case.

## Exact family

For all integers M>=3 and L>=2, let

    lambda = (M^L),       alpha = (1,1),       beta = (3);
    mu     = ((M+1)^2, M^(L-2), 3);
    delta  = ((M+2)^2, M^(L-2), 3,3);
    theta  = ((2M)^(L-2), (M+3)^2, (M+2)^2).

Parenthetical powers mean repetitions. The first three members of the claimed sequence are s_lambda, s_mu, s_delta: union is sorted and only the first two parts are shifted. In fact every iterate is a partition. Theta is nonincreasing because 2M >= M+3. Its total size is 2|mu|=|lambda|+|delta|=2LM+10.

    [s_theta](s_mu^2 - s_lambda s_delta) = -1.

Thus no finite depths for the two stated separations, at these fixed alpha and beta, can make the assertion universally true. Ratios L/2 and M/3 and additive differences can grow independently with no change to the proof. For example choose L=M=1000 for a single large illustrative witness: lambda=(1000^1000), and theta=(2000^998,1003,1003,1002,1002), with 2,000,010 boxes. This is an exact negative coefficient, not a numerical or finite-range claim.

## Short proof sufficient for complete refutation

Use the [Klyachko eigenvalue theorem](https://arxiv.org/abs/math/0304325) and [Knutson–Tao saturation](https://arxiv.org/abs/math/9807160): for integer nonincreasing spectra a,b,c in one dimension N, the LR coefficient c^c_(a,b)>0 iff there are N×N Hermitian A,B with spectra a,b and A+B spectrum c. Stable Schur coefficients agree with the corresponding GL_N coefficients whenever these shapes have length <=N. Set N=L+2 and pad with zeroes.

1. Positive side c^theta_(lambda,delta)>0. Choose commuting diagonal A,B. Pair L-2 entries M of lambda with the L-2 entries M of delta, giving 2M; pair the two remaining entries M of lambda with the two 3s of delta, giving M+3; and pair the two padded zeros of lambda with the two M+2's of delta, giving M+2. These diagonal sums are exactly theta.
2. Negative side c^theta_(mu,mu)=0. Were there such Hermitian A,B with spectra mu, let U be an A top-L spectral subspace and V a B top-(L+1) spectral subspace. Their intersection has dimension at least L+(L+1)-(L+2)=L-1. Choose a subspace S of that dimension in the intersection. Use the Ky Fan variational trace bound: on any r-dimensional subspace, the trace of the compression is at least the sum of the bottom r eigenvalues of the ambient operator, and at most the sum of the top r. This follows immediately by expressing the projection trace in an eigenbasis with weights in [0,1] that sum to r. Applied to A restricted to U and B restricted to V, it implies
       Tr_S(A) >= sum(mu_i, i=2..L) = (L-1)M+1,
       Tr_S(B) >= sum(mu_i, i=3..L+1) = (L-2)M+3.
   But the same bound for A+B in the full ambient space says
       Tr_S(A+B) <= sum(theta_i, i=1..L-1) = 2M(L-2)+M+3.
   Linearity gives a contradiction by exactly one, because the two lower bounds sum to 2M(L-2)+M+4.

The elementary contradiction is a single special Horn inequality. If desired both sides can instead be proved using a direct positive tableau (below) and the same Horn inequality without saturation on the negative direction. The LR coefficient need only be positive on the right to settle the conjecture, independent of the exact value refinement that follows.

## Exact value of the coefficient

When L=2, c^theta_(lambda,delta)=1 directly. By symmetry take inner shape delta=((M+2)^2,3,3), content lambda=(M,M), outer [(M+3)^2,(M+2)^2]. The skew shape consists of two disjoint width-1 and width-(M-1) rectangles, each with two rows, with the width-1 rectangle above and strictly to the right of the other. Every skew column has height two, so a semistandard tableau with symbols 1 and 2 must have 1 above 2 in every column. The resulting word 1,2,1^(M-1),2^(M-1) is ballot and uses exactly M of each symbol; uniqueness follows.

For L>2 put s=L-2 and N=s+4. The standard equality-in-a-Horn-facet factorization (primary [Factorisation of Littlewood–Richardson coefficients](https://www.sciencedirect.com/science/article/pii/S0097316508000939); see also [The Horn recursion for Schur P- and Q-functions](https://arxiv.org/abs/math/0603180) for background) states that equality in an indexed Horn inequality with Grassmannian LR coefficient 1 factors the LR coefficient into selected and complementary slices. Our selected positions are I=J={1,2,s+3,s+4} and K={s+1,s+2,s+3,s+4}, so the Grassmannian partitions (i_4-4,...,i_1-1), etc., are (s,s),(s,s),(s^4). Their LR coefficient is 1; the skew rectangle (s^4)/(s,s) has two rows and every column forces a 1 over a 2. The original selected equality is
    sum_{i∈I} lambda_i + sum_{j∈J} delta_j = 2M + 2(M+2)+6 = 4M+10 = sum_{k∈K} theta_k.
The selected slices are exactly the L=2 triple above; the complementary slices are (M^s),(M^s),(2M^s), which have LR coefficient 1 by the unique highest weight component (or the unique tableau with constant row labels). Hence the product coefficient is exactly one. Combined with zero on the other side the displayed difference is exactly -1.

## Direct positive tableau valid for every M,L

For L=2 the following uses inner lambda, rather than inner delta as above: the consecutive skew rows of theta/lambda contain 1^3, 2^3, 1^(M-1) 3^3, 2^(M-1) 4^3. For L>=3, rows i=1,...,L-2 contain i^M; rows L-1 and L contain (L-1)^3 and L^3. The final two rows contain 1^2 (L-1)^(M-3) (L+1)^3 and 2^2 L^(M-3) (L+2)^3. Here powers on integers mean repeated entries. In all cases the last pair of rows is strictly increasing down each column, and the overlaps from the preceding last short row lie within the last three entries of the new row, of larger symbols. The previous skew rows have constant row-index labels and nested strips all beginning at column M+1. The content is delta: the first two labels have M+2 occurrences, labels 3 through L have M, and the last two have 3. In the reverse row word, labels from the initial full rows accumulate M each, followed by three occurrences of each of the next two labels. Each last-row larger-symbol tranche of three is supported by the prior label's three occurrences, raising label L-1 or L only up to M is supported by its predecessor, and the extra 1s precede the extra 2s. For L=3 label 2 is both a first-two label and L-1, and accumulates precisely 3+(M-3)+2=M+2; the two extra 1s appear before its last two copies. For L=2 the explicit four row lists are readily ballot. This tableau certificate is mathematically sufficient for positivity without invoking any spectral result on that side.

## Independent reproducible audit

The following elementary routine enumerates Littlewood–Richardson fillings by exact integer backtracking in reverse reading order and independently checks the explicit positive filling plus the trace inequality's unit deficit. Execute with JavaScript (via Node is sufficient). All 2,312 pairs (3<=M<=70, 2<=L<=35) passed the direct certificate audit; all 140 pairs (3<=M<=22, 2<=L<=8) passed exact independent LR counting. These are checks of the proof, not restrictions on the formal family.

```js

function lr(a,b,g,T=1e18){
 let n=g.length,k=b.length;if(a.length>n||b.length>n||a.some((x,i)=>x>g[i])||b.some((x,i)=>x>g[i]))return 0;
 a=a.concat(Array(n-a.length).fill(0));
 let rem=b.slice(),used=Array(k).fill(0),prev=[],curr=[],ans=0;
 function line(i,j,old,c,p){
   if(ans>=T)return;
   if(i===n){if(!rem.some(Boolean))ans++;return}
   if(j===a[i]){line(i+1,g[i+1],c,[],k-1);return}
   let lo=old[j]===undefined?0:old[j]+1;
   for(let x=lo;x<=p;x++)if(rem[x]&&(x===0||used[x]<used[x-1])){
    c[j]=x;rem[x]--;used[x]++;line(i,j-1,old,c,x);used[x]--;rem[x]++;delete c[j];
   }
 }
 line(0,g[0],[],[],k-1);return ans;
}

const area=p=>p.reduce((a,b)=>a+b,0);

function data(M,L){
 const rep=(x,n)=>Array(n).fill(x);
 const lambda=rep(M,L);
 const mu=[M+1,M+1,...rep(M,L-2),3];
 const delta=[M+2,M+2,...rep(M,L-2),3,3];
 const theta=[...rep(2*M,L-2),M+3,M+3,M+2,M+2];
 let tableau;
 if(L===2)tableau=[rep(1,3),rep(2,3),[...rep(1,M-1),...rep(3,3)],[...rep(2,M-1),...rep(4,3)]];
 else tableau=[...Array.from({length:L-2},(_,i)=>rep(i+1,M)),
 rep(L-1,3),rep(L,3),[1,1,...rep(L-1,M-3),...rep(L+1,3)],[2,2,...rep(L,M-3),...rep(L+2,3)]];
 return {lambda,mu,delta,theta,tableau}
}
function verify(M,L,count=false){
 const {lambda,mu,delta,theta,tableau}=data(M,L),w=Array(L+3).fill(0),at=(r,c)=>tableau[r]?.[c-(lambda[r]||0)];
 for(let r=0;r<L+2;r++){
  const row=tableau[r],start=lambda[r]||0;
  if(row.length!==theta[r]-start)throw 'shape';
  for(let j=row.length-1;j>=0;j--){
   const v=row[j],up=at(r-1,start+j);if((j+1<row.length&&v>row[j+1])||(up!==undefined&&v<=up))throw 'SSYT';
   w[v]++;if(v>1&&w[v]>w[v-1])throw 'reverse ballot';
  }
 }
 if(delta.some((d,i)=>d!==w[i+1]))throw 'content';
 const sum=(a,i,j)=>area(a.slice(i-1,j));
 if(sum(mu,2,L)+sum(mu,3,L+1)-sum(theta,1,L-1)!==1)throw 'Horn certificate';
 if(count&&(lr(mu,mu,theta)!==0||lr(lambda,delta,theta)!==1))throw 'independent LR counts';
}

for(let M=3;M<=70;M++)for(let L=2;L<=35;L++)verify(M,L);
for(let M=3;M<=22;M++)for(let L=2;L<=8;L++)verify(M,L,true);
console.log({tableauAndInequality:68*34,independentLRCoefficients:20*7});
```
