# Minimum first value of any longest increasing subsequence of a random permutation

## Question, conclusion, and exact priority

[MathOverflow 510614](https://mathoverflow.net/questions/510614/smallest-possible-first-value-of-a-longest-increasing-subsequence-of-a-random-pe) asks for the scale, mean constant and any limiting law of the minimum \(M_n\) of the first values of all longest increasing subsequences (LIS) of a uniformly random permutation of \([n]\). The canonical source has no answer. Private full-project ID/title/semantic search was empty. Public searches for the exact statistic, constant, and aliases ("leftmost start," "latest endpoint," "rightmost Hammersley particle last jump") found no exact prior statement. The input theorems and their scopes are explicitly credited below.

For every \(t\ge0\),
\[
\boxed{\quad\lim_{n\to\infty}\Pr(M_n/\sqrt n>t)=\frac{e^{-t}}{1+t}.\quad}
\]
All positive moments converge. In particular,
\[
\mathbb E M_n\sim c\sqrt n,\qquad
c=\int_0^\infty\frac{e^{-t}}{1+t}\,dt
=e\int_1^\infty\frac{e^{-u}}u\,du
=0.5963473623\ldots.
\]
The limiting law is not exponential. Ordinary first-row **creation** times give the *maximum* first value, not the requested minimum; here both creation and replacement of the rightmost pile must be counted.

## 1. Exact transformation to an edge-history statistic

Write \(\tau(i)=n+1-\pi^{-1}(n+1-i)\). It is uniform in \(S_n\). An increasing subsequence in \(\pi\) with values \(v_1<\dots<v_\ell\) and positions \(i_1<\dots<i_\ell\) corresponds to the increasing subsequence in \(\tau\) with positions \(n+1-v_\ell<\dots<n+1-v_1\) and values \(n+1-i_\ell<\dots<n+1-i_1\). Thus \(M_n=n+1-J_n\), where \(J_n\) is the largest ending position of any LIS of \(\tau\).

Represent \(\tau\) by the ranks of independent uniforms \(U_1,\ldots,U_n\) on \([0,1]\). In patience sorting keep an ordered set of pile tops, initially empty. A new input \(u\) replaces the leftmost pile top greater than \(u\), or creates a new rightmost pile if there is none. The \(j\)-th top is the minimum ending value of an increasing subsequence of length \(j\) among inputs so far. In particular the pile index reached by a new input is the greatest length of an increasing subsequence ending at that input. These facts follow inductively: if \(u\) goes to position \(j\), it exceeds the previous top at position \(j-1\) (if \(j>1\)), and cannot extend any subsequence of length \(j\) because its old minimum ending value is greater than \(u\), or there were no length-\(j\) subsequences.

Every last event modifying the rightmost top (including a creation) must have placed its input in the final rightmost pile, since subsequent increases of the pile count would themselves modify the rightmost. Conversely every input ending an LIS lies in that pile, hence was a rightmost change at its insertion. Therefore \(J_n\) is the last time the rightmost top changes during the input, and for any integer \(k\in[0,n]\),
\[
\Pr(M_n>k)=\Pr(\text{no change of the rightmost pile top in the final \(k\) updates}).
\]
Values and positions are distinct almost surely. Distinguish this from the event that the **number** of piles stays constant, which would allow replacements.

## 2. Local dynamic comparison at the right boundary

**Input theorem (spatial, single-time).** The longest row of the Schensted insertion tableau is the set of pile tops. The boundary case \(w=1,k=0\) of [Marciniak–Maślanka–Śniady, Corollary 1.4](https://arxiv.org/html/2005.13824v3), extending Aldous–Diaconis, asserts that the point set of tops after \(h\) inputs, rescaled \(u\mapsto\sqrt h(u-1)\), converges to a rate-one Poisson point process (PPP) on \((-\infty,0]\). On every compact interval \([-A,0]\) the argument gives convergence in total variation, as explicitly proved in §3.3 with the final modification for \(w=1\). In using \(\sqrt n\) instead of \(\sqrt h\) when \(h/n\to1\), first take a slightly larger compact interval for the \(\sqrt h\)-query; scaling the approximating PPP yields intensity \(\sqrt{h/n}\to1\) on \([-A,0]\), which still converges there in total variation.

**Reference process (finite stationary dynamics).** On \([-A,0]\), start with a PPP of intensity one. Independently take rate-one space–time PPP interior inputs and rate-one Poisson sinks at \(-A\). An input at \(x\) moves the first particle to its right to \(x\), or creates a particle there if none to the right. A sink removes the leftmost particle if one exists. The process is stationary with rate-one Poisson configurations at each time, and on reversal is the spatially reflected dynamics (right-moving updates and sinks at \(0\), still with independent drivers and independent rate-one initial PPP). These are precisely the finite-rectangle stationary process and generator/time-reversal calculation in [Cator–Groeneboom, Hammersley's process with sources and sinks, Theorem 3.1 proof, especially (3.4)](https://arxiv.org/pdf/math/0506590). In the forward process, the instantaneous rate of events with origin \(x<c\) that remove a particle from \([c,0]\) is, in expectation, bounded by
\[
\int_{-A}^{c}e^{-(c-x)}\,dx+e^{-(c+A)}=1.
\]
For an interior input this uses absence of particles between its input position and \(c\); for a sink it uses absence in \([-A,c)\). These are necessary, not sufficient, conditions, hence the inequality. Future input independence and the Poisson marginal justify integrating this expected rate over time.

The spatial theorem above does not by itself imply local convergence of histories: inputs left of a window can remove its leftmost particles. The following buffer estimate supplies the necessary localization.

Fix \(t>0\) and \(k_n=\lfloor t\sqrt n\rfloor\). Split the last \(k_n\) original updates into \(d\) consecutive slabs with counts differing by at most one, where \(d\) is fixed and \(\Delta=t/d<1/16\). Use \(d\) slabs of duration \(\Delta\) in the stationary finite process. Fix a width \(R>0\), take \(A=dR\), and define successive cutoffs \(c_i=-A+iR\), \(0\le i\le d\). Rescale all original spatial coordinates by \(u\mapsto\sqrt n(u-1)\).

Couple the original configuration at time \(n-k_n\) restricted to \([-A,0]\) to the stationary initial configuration, so they are equal with probability \(1-o_n(1)\), by the spatial theorem. Independently couple future input **ordered position lists on \([-A,0]\)** per slab: their counts in the original are \(\mathrm{Binomial}(\ell_i,A/\sqrt n)\), where \(\ell_i/\sqrt n\to\Delta\), and in the stationary process are \(\mathrm{Poisson}(A\Delta)\). They can be equal with probability \(1-o_n(1)\) by total variation convergence of binomial to Poisson. Conditional on each count, the ordered spatial positions in both laws are iid uniform on \([-A,0]\); use the same positions, in their input order. There is no need to couple exact update times; within any slab the order of the shared interior inputs is the same. The stationary sinks and the original omitted inputs can be sampled with their proper conditional laws. This coupling preserves the marginal stationarity and independence statements used for all probability bounds.

At the start of slab \(i\), assume agreement on \([c_{i-1},0]\). The buffer \([c_{i-1},c_i)\) contains \(N_i\) common initial particles, where \(N_i\) is measured in the stationary process and so is Poisson with mean \(R\), unconditionally. Let \(J_i\) count inputs in this buffer during the slab in the stationary process; \(J_i\sim\mathrm{Poisson}(R\Delta)\). On the input-coupling event these are also the original inputs in this buffer. Each such input can remove at most one initial buffer particle in each process. Inputs to its right cannot pull a particle left of their location. Denote by \(K_i^{\rm orig}\) and \(K_i^{\rm stat}\) the numbers of removals of particles from \([c_{i-1},0]\) caused by an update strictly left of \(c_{i-1}\) or by a sink there (stationary boundary sinks count as outside even for \(i=1\)). If
\[
N_i>2J_i+K_i^{\rm orig}+K_i^{\rm stat},
\]
an original shared buffer coordinate persists in both processes throughout the slab. Such a coordinate is a barrier: a left-origin update cannot affect particles to its right while the barrier particle remains; all right-origin inputs are coupled in the same order. Hence the processes agree to the right of the barrier at all matching input stages, have exactly the same rightmost changes in the slab (unshared updates cannot change the rightmost), and end in agreement on \([c_i,0]\). The barrier itself guarantees a nonempty state in both processes during that slab, even if the rightmost is the barrier.

To bound \(\mathbb E K_i^{\rm orig}\), the number of piles with tops at or below cutoff \(c\) is exactly the LIS length of the word restricted to input values at or below the corresponding unscaled cutoff \(1+c/\sqrt n\). This follows either from minimal-ending-value characterization or by running patience sorting on the restricted inputs. That count is nondecreasing over time, and an input below the cutoff pulling a particle from above increases it by one. Thus \(K_i^{\rm orig}\) is at most the LIS growth in that restricted word during the slab. Conditional on the counts \(N\) of filtered earlier inputs and \(H\) of filtered inputs in the slab, the ordered values passing the filter are iid uniforms on the cutoff interval. Let \(f^\lambda\) denote the number of standard Young tableaux of shape \(\lambda\). For a uniform word's Plancherel growth from size \(j-1\) to \(j\), the unconditional probability of a first-row increment is
\[
\sum_{\lambda\vdash j-1}\frac{f^\lambda f^{\lambda+e_1}}{j!}
\le \frac{\sqrt{(j-1)!\,j!}}{j!}=\frac1{\sqrt j}.
\]
This is Cauchy–Schwarz using \(\sum_{|\lambda|=j}(f^\lambda)^2=j!\) by RSK and the injectivity of \(\lambda\mapsto\lambda+e_1\). The numerator formula uses Plancherel mass \((f^\lambda)^2/(j-1)!\) and the transition \(f^{\lambda+e_1}/(j f^\lambda)\), or directly counts recording tableaux with last box in the longest row. Thus the conditional expected filtered growth is at most \(H/\sqrt{N+1}\). Since the slab begins at \(n-O(\sqrt n)\), the cutoff is \(1-O(R/\sqrt n)\) for fixed \(d,R\), and \(N\) is binomial, \(\Pr(N<n/2)\) is exponentially small for all sufficiently large \(n\). With \(H\le\ell_i\), it follows that \(\limsup_{n\to\infty}\mathbb E K_i^{\rm orig}\le 2\Delta\), independent of \(R\). The stationary estimate above gives \(\mathbb E K_i^{\rm stat}\le\Delta\).

Apply a union bound to the initial/input coupling failures and to, for any slab, \(N_i<R/2\), \(J_i>R/8\), or \(K_i^{\rm orig}+K_i^{\rm stat}>R/8\). On the complement, strict buffer inequality holds and induction compares all slabs. The two Poisson deviations tend to zero as \(R\to\infty\) (the second uses \(\Delta<1/16\)); for the last condition Markov bounds the \(\limsup_n\) by \(24\Delta/R\). There is no conditioning on prior slab success in these estimates. Hence
\[
\lim_{R\to\infty}\limsup_{n\to\infty}
\left|\Pr(M_n>k_n)-
\Pr_{\rm stationary,\ [-dR,0]}(\text{no rightmost change during }[0,t])\right|=0.
\]

## 3. Stationary finite interval calculation

Reversal preserves the event that the rightmost coordinate never changes. To cover possible empty states, regard emptiness as a distinct sentinel for the rightmost coordinate; the reverse initial empty probability is \(e^{-A}\) and contributes at most that amount. In the reversed stationary process, condition on a nonempty initial configuration and let \(D\in(0,A)\) be the distance of its rightmost coordinate from \(0\). Before its first rightmost change, the rightmost particle stays in place. It changes exactly when either a rate-one right-boundary sink occurs (deleting it) or an interior input occurs between it and \(0\) (moving it to that input location). All other inputs are to its left and cannot move it. The two drivers are independent of each other and of the initial PPP. Thus the conditional probability of no change for time \(t\) is \(e^{-t(1+D)}\). Before conditioning on nonemptiness, the density of \(D\) on \(0<d<A\) is \(e^{-d}\). Consequently the finite stationary probability is
\[
e^{-t}\int_0^A e^{-(t+1)d}\,dd+O(e^{-A})
\ \xrightarrow[A\to\infty]{}\ \frac{e^{-t}}{1+t}.
\]
Together with the buffer comparison and the deterministic age identity this proves the asserted tail for every \(t>0\); \(t=0\) is immediate.

## 4. Uniform integrability and exact mean constant

The event of no rightmost change in \(k\) steps implies no first-row growth in \(k\) steps. The latter has a convenient global bound. Given a Plancherel shape \(\lambda\) with longest row length \(b\), the probability of adding a box to that row is
\[
\frac{f^{\lambda+e_1}}{(|\lambda|+1)f^\lambda}
=\prod_{j=1}^b \frac{H(1,j)}{H(1,j)+1}\ge\prod_{j=1}^{b}\frac{b-j+1}{b-j+2}
=\frac1{b+1},
\]
where \(H(1,j)\) is the hook length of the \(j\)-th cell in that row, and the empty shape uses the empty product. Only the longest-row existing hook lengths change when adding there. On no growth, \(b\) stays constant, so conditional on a shape with \(b\le4\sqrt n\) at time \(n-k\) the event's probability is at most \(e^{-k/(5\sqrt n)}\). The exceptional initial event has probability at most \(\binom{n}{a}/a!\le(e^2n/a^2)^a\le e^{-c_0\sqrt n}\), where \(a=\lfloor4\sqrt n\rfloor+1\) and the probability is zero if \(a>n\). This is the union bound over possible length-\(a\) increasing subsequences. Consequently \(\Pr(M_n/\sqrt n>t)\le C e^{-c_1t}\) for absolute constants uniformly in \(n\): for \(t\le\sqrt n\) apply the preceding bound with \(k=\lfloor t\sqrt n\rfloor\), and for \(t>\sqrt n\) use \(M_n\le n\). Tail integration and dominated convergence now give
\[
\lim_{n\to\infty}\mathbb E(M_n/\sqrt n)^p
=p\int_0^\infty t^{p-1}\frac{e^{-t}}{1+t}\,dt\qquad(p>0),
\]
and the stated constant at \(p=1\).

## 5. Further consequence: joint limiting law of minimum and maximum

Let \(B_n\) be the maximum possible first value of an LIS of the same permutation. Under the same transformation, it is \(n+1\) minus the earliest ending time of an LIS of the transformed word, i.e. the last creation of a fresh rightmost pile. The buffer comparison preserves both the maximum's changes and its creations; a shared input above the persistent common barrier sees the same candidate particles, and no input below it can create a fresh top. For a joint event in windows of lengths \(s\sqrt n,t\sqrt n\), take overall comparison duration \(\max(s,t)\), and include both relevant deterministic cutoffs in the finite slab partition (all slab lengths can be chosen less than \(1/16\)). The same buffer argument applies, using the appropriate slab lengths in the bounds.

On reversal of the nonempty stationary process, forward creations correspond to rate-one right sinks. If no such sink occurs, the reverse interior updates cannot empty a nonempty configuration. Conditioned on the initial rightmost gap \(D\), no top change for time \(s\) and no reverse sink through time \(t\) require exactly no sink through \(\max(s,t)\) and no target above the initial rightmost particle through \(s\). Up to the vanishing empty-initial term,
\[
\lim_{n\to\infty}\Pr(M_n/\sqrt n>s,\ B_n/\sqrt n>t)
=\frac{e^{-\max(s,t)}}{1+s}.
\]
Equivalently the limiting pair is \((\min(U,V),U)\), with independent rate-one exponential \(U,D\) and \(V\mid D\) rate-\(D\) exponential, conditionally independent of \(U\). In particular \(B_n/\sqrt n\Rightarrow\operatorname{Exp}(1)\), the distinct statistic based on first-row creation.

## 6. Exact replay of deterministic identities

The direct recurrence computes the length of the longest increasing subsequence *beginning* at each position in the original permutation, then takes the minimum and maximum first value over the global longest starts. An independent computation builds the reversed-complement inverse and tracks the last rightmost pile update and last fresh-pile creation. Both values agree on every permutation for \(1\le n\le9\), 409,113 permutations total. This checks the correspondence, not the probabilistic asymptotic.


```javascript
// Independent exact check of the reverse-complement/pile-history identities.
function direct(P){
 const n=P.length,L=new Int8Array(n);
 let k=0,min=n+1,max=0;
 for(let i=n-1;i>=0;i--){
   L[i]=1;
   for(let j=i+1;j<n;j++)if(P[i]<P[j]&&L[j]+1>L[i])L[i]=L[j]+1;
   if(L[i]>k){min=P[i];max=P[i];k=L[i];}
   else if(L[i]===k){min=Math.min(min,P[i]);max=Math.max(max,P[i]);}
 }
 return [min,max];
}
function pileAge(P){
 const n=P.length,inv=Array(n+1),tops=[];
 P.forEach((x,i)=>inv[x]=i+1);
 let last=0,lastBirth=0;
 for(let i=1;i<=n;i++){
   const x=n+1-inv[n+1-i];
   let j=0;while(j<tops.length&&tops[j]<x)j++;
   if(j===tops.length){lastBirth=i;last=i;tops.push(x);}
   else {if(j===tops.length-1)last=i;tops[j]=x;}
 }
 return [n+1-last,n+1-lastBirth];
}
function run(){
 let all=0;
 const out=[];
 for(let n=1;n<=9;n++){
   let num=0,sumMin=0,sumMax=0,ties=0;
   const histogram=Array(n).fill(0);
   const P=Array.from({length:n},(_,i)=>i+1);
   function perm(i){
     if(i===n){
       const [a,b]=direct(P),[c,d]=pileAge(P);
       if(a!==c||b!==d)throw Error(P+" -> "+[a,b,c,d]);
       num++;sumMin+=a;sumMax+=b;ties+=a===b;histogram[a-1]++;
     }else for(let j=i;j<n;j++){
       [P[i],P[j]]=[P[j],P[i]];
       perm(i+1);
       [P[i],P[j]]=[P[j],P[i]];
     }
   }
   perm(0);all+=num;out.push({n,num,sumMin,sumMax,ties,histogram});
 }
 return {all,out};
}
console.log(run());
```

```
{
  "all": 409113,
  "out": [
    {
      "n": 1,
      "num": 1,
      "sumMin": 1,
      "sumMax": 1,
      "ties": 1,
      "histogram": [
        1
      ]
    },
    {
      "n": 2,
      "num": 2,
      "sumMin": 2,
      "sumMax": 3,
      "ties": 1,
      "histogram": [
        2,
        0
      ]
    },
    {
      "n": 3,
      "num": 6,
      "sumMin": 7,
      "sumMax": 10,
      "ties": 4,
      "histogram": [
        5,
        1,
        0
      ]
    },
    {
      "n": 4,
      "num": 24,
      "sumMin": 31,
      "sumMax": 45,
      "ties": 15,
      "histogram": [
        18,
        5,
        1,
        0
      ]
    },
    {
      "n": 5,
      "num": 120,
      "sumMin": 167,
      "sumMax": 251,
      "ties": 73,
      "histogram": [
        83,
        28,
        8,
        1,
        0
      ]
    },
    {
      "n": 6,
      "num": 720,
      "sumMin": 1077,
      "sumMax": 1638,
      "ties": 442,
      "histogram": [
        463,
        176,
        63,
        17,
        1,
        0
      ]
    },
    {
      "n": 7,
      "num": 5040,
      "sumMin": 8052,
      "sumMax": 12300,
      "ties": 3096,
      "histogram": [
        3042,
        1259,
        511,
        182,
        45,
        1,
        0
      ]
    },
    {
      "n": 8,
      "num": 40320,
      "sumMin": 68192,
      "sumMax": 104877,
      "ties": 24627,
      "histogram": [
        23040,
        10184,
        4497,
        1839,
        624,
        135,
        1,
        0
      ]
    },
    {
      "n": 9,
      "num": 362880,
      "sumMin": 645593,
      "sumMax": 1000135,
      "ties": 220886,
      "histogram": [
        197519,
        92005,
        43293,
        19433,
        7761,
        2436,
        432,
        1,
        0
      ]
    }
  ]
}
```
