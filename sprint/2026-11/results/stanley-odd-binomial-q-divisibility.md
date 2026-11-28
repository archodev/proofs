# Stanley's original q-binomial divisors, and an all-sign extension at base q

**Exact posed source.** Richard Stanley, [A q-analogue of a conjecture (now proved) on odd binomial coefficients](https://mathoverflow.net/questions/495838/a-q-analogue-of-a-conjecture-now-proved-on-odd-binomial-coefficients), MO495838, June 6, 2025. In the unsigned case Stanley explicitly conjectures that
\[
F_{\varnothing}(q)=
 \sum_{S\subseteq A}q^{k_S(k_S+1)/2}\begin{bmatrix}n\\k_S\end{bmatrix}_q,
 \qquad k_S=\sum_{a\in S}2^a,\quad n=\sum_{a\in A}2^a,
\]
has at least \(|A|\) factors \(1+q^i\). In a primary comment, Peter Taylor proposes exact factors, stated below. This note proves all his proposed factors for that original polynomial and gives an all-\(T\) sign extension that retains the same Gaussian base \(q\) and exactly specializes to Stanley's polynomial at \(T=\varnothing\).

**Priority.** The integer theorem at \(q=1\) is Petrov and Ushakov's and is not new. Credit Taylor (June 7, 2025) for the specific polynomial divisor conjecture; his later comment discusses constraints on a same-base sign extension but does not prove these factors. The posted answer [Veronica Phan, answer 515507](https://mathoverflow.net/a/515507) gives an all-sign result instead with \(\begin{bmatrix}n\\k_S\end{bmatrix}_{q^2}\), a different exponent and divisor set; that is a prior solution to the broad request for *some* analogue, and it is not claimed here. The precise original unsigned specialization in base \(q\) is not covered by that answer, and the same-base signed correction below is distinct. The exact source/title/ID and Left To Solve searches did not yield another exact proof, and The countable exact target is the single originally specified unsigned statement; the signed result augments it rather than claiming a second tally.
The live official Stack Exchange API independently returns only Phan #515507, and no second answer.

## 1. Statement of the same-base theorem

Let \(t\ge0\) be the number of consecutive low binary 1s in \(n\), equivalently the smallest nonnegative exponent absent from \(A\). Thus \(0,\ldots,t-1\in A\), and all other elements of \(A\) exceed \(t\). For any \(T\subseteq A\), assign to each \(a\in A\) a nonnegative integer \(w_a=w_a(T)\):
\[
w_a=
\begin{cases}
2^a\,\mathbf 1_{\{0\in T\}}\mathbf 1_{\{a=0\text{ or }a\notin T\}},
       &0\le a<t,\\
2^{a-1}\bigl(|T\cap[a,\infty)|\bmod2\bigr), &a>t.
\end{cases}
\]
All weights vanish when \(T=\varnothing\). With
\[
F_T(q)=\sum_{S\subseteq A}(-1)^{|S\cap T|}
 q^{k_S(k_S+1)/2+\sum_{a\in S}w_a}
 \begin{bmatrix}n\\k_S\end{bmatrix}_q ,
\]
we have the exact same divisibility for every \(T\):
\[
\boxed{\quad
 \left(\prod_{e=1}^{t}(1+q^{2^{e-1}})\right)
 \left(\prod_{\substack{a\in A\\a>t}}(1+q^{2^{a-1}})\right)
 \ \mid\ F_T(q)\quad \text{in }\mathbb Z[q].\quad}
\]
For \(T=\varnothing\) this is precisely Taylor's proposed divisor of the original Stanley polynomial. There are \(|A|\) distinct factors. At \(q=1\), the product is \(2^{|A|}\) and \(F_T(1)\) is exactly the signed sum in Petrov–Ushakov.

## 2. Proof by root-of-unity blocks

Each proposed factor is the distinct monic irreducible \(\Phi_{2^e}(q)=1+q^{2^{e-1}}\), so it suffices to prove vanishing at a primitive \(L=2^e\) root \(\zeta\) for each indicated \(e\ge1\). The finite q-binomial theorem
\[
\prod_{r=1}^n(1+yq^r)
 =\sum_{k=0}^n y^k q^{k(k+1)/2}\begin{bmatrix}n\\k\end{bmatrix}_q
\]
follows immediately by multiplying one factor and using Gaussian Pascal, or by enumerating distinct selected indices by their sum. At \(q=\zeta\), write \(n=LN_1+N_0\), \(0\le N_0<L\). A full period contributes \(\prod_{r=1}^{L}(1+y\zeta^r)=1-y^L\), since \(L\) is even. The coefficient of \(y^{Lc+d}\), \(0\le d<L\), therefore factors as
\[
(-1)^c\binom{N_1}{c}\,[y^d]\prod_{r=1}^{N_0}(1+y\zeta^r).
\]
Subsets \(S\subseteq A\) split independently between \(S_{\rm hi}=\{a\in S:a\ge e\}\) and \(S_{\rm lo}=\{a\in S:a<e\}\); these are respectively the choices determining \(c\) and \(d\). Both the signs and additional \(\zeta^{w_a}\) multiply independently across the split. Thus \(F_T(\zeta)\) is the product of a high-subset sum and a low-subset sum.

**High-bit factors, \(e\in A,\ e>t\).** For a position \(a>e\), \(w_a\) is a multiple of \(L\), hence irrelevant at the root. At position \(e\), put \(\epsilon=|T\cap[e,\infty)|\bmod2\); then \(w_e=(L/2)\epsilon\). Also \(c\bmod2=\mathbf 1_{\{e\in S_{\rm hi}\}}\). The sign for the high term is therefore
\[
(-1)^{|S_{\rm hi}\cap T|+(1+\epsilon)\mathbf1_{\{e\in S_{\rm hi}\}}}.
\]
Complementing \(S_{\rm hi}\) among all high positions replaces \(c\) with \(N_1-c\) and changes the sign exponent by \(\epsilon+(1+\epsilon)=1\pmod2\). The binomial factor is unchanged, so all high terms cancel in pairs.

**Low-block factors, \(1\le e\le t\).** Here every low bit is present, \(N_0=L-1\), and
\[
\prod_{r=1}^{N_0}(1+y\zeta^r)=\frac{1-y^L}{1+y}
 =1-y+y^2-\cdots-y^{L-1}.
\]
Hence the low sum factorizes completely as
\[
\prod_{a=0}^{e-1}\left(1+(-1)^{\mathbf1_{\{a=0\}}+\mathbf1_{\{a\in T\}}}\zeta^{w_a}\right),
\]
where the first sign uses \(d\bmod2=\mathbf1_{\{0\in S_{\rm lo}\}}\). If \(0\notin T\), the factor at \(a=0\) is zero because \(w_0=0\). If \(0\in T\), consider the last low position \(a=e-1\); when \(a=0\) or \(a\notin T\), its sign is \(+1\) but \(w_a=L/2\) gives \(\zeta^{w_a}=-1\). Otherwise \(a>0\) and \(a\in T\), so its sign is \(-1\) and \(w_a=0\). In every case a low factor vanishes.

We have proved vanishing at every specified primitive root. The cyclotomic divisors are pairwise distinct and monic, so their product divides \(F_T(q)\) over \(\mathbb Q[q]\) and, by exact monic division, over \(\mathbb Z[q]\). No conjectural prime-density or p-adic input is used.
## Example and independent exact replay

In Stanley's raw failed example \(n=11=8+2+1\), interpret \(T=\{1,2\}\) in the source as the two lowest bit positions \(\{0,1\}\) here. At \(\zeta=-1\), the low factor is 2, because its two signs cancel; the uncorrected high factor is \(\binom50+\binom51+\binom54+\binom55=12\); hence the raw signed polynomial has value 24 and is not divisible by \(1+q\). Our correction has \(w_0=1\), \(w_1=w_3=0\). The corrected polynomial is divisible by the full Taylor product \((1+q)(1+q^2)(1+q^4)\), including the originally missing \(1+q\).

The following direct polynomial replay builds each Gaussian coefficient by q-Pascal, forms the exact signed polynomial for each T, and divides consecutively by the monic factors. It confirmed all 894 pairs \((n,T)\) through \(n=80\) and the raw failure at the stated example.

```python
def subsets(A):
    out=[()]
    for a in A: out += [S+(a,) for S in out]
    return out
def update(old,n,k):              # Gaussian q-Pascal
    u=old[k] if k<len(old) else []
    v=old[k-1] if k else []
    off=n-k
    w=[0]*max(len(u),off+len(v))
    for j,c in enumerate(u): w[j]+=c
    for j,c in enumerate(v): w[j+off]+=c
    return w
def div_monic_plus(p,d):          # exact quotient by 1+q^d, if any
    p=p[:]; out=[0]*max(0,len(p)-d)
    for j in range(len(p)-1,d-1,-1):
        out[j-d]=p[j]; p[j-d]-=p[j]
    assert not any(p[:d])
    return out
def check(A,t,T,G,corrected=True):
    w={}
    for a in A:
        if a<t: w[a]=(1<<a)*int(0 in T and (a==0 or a not in T))
        else: w[a]=(1<<(a-1))*(sum(b>=a for b in T)%2)
    p=[]
    for S in subsets(A):
        k=sum(1<<a for a in S)
        h=k*(k+1)//2+sum(w[a] for a in S)*corrected
        sg=(-1)**sum(a in T for a in S)
        if len(p)<h+len(G[k]):p.extend([0]*(h+len(G[k])-len(p)))
        for j,v in enumerate(G[k]): p[h+j]+=sg*v
    for e in list(range(1,t+1))+[a for a in A if a>t]:
        p=div_monic_plus(p,1<<(e-1))
G=[[1]]
count=0
for n in range(1,81):
    G=[update(G,n,k) for k in range(n+1)]
    A=[a for a in range(n.bit_length()) if (n>>a)&1]
    t=next(a for a in range(n.bit_length()+1) if a not in A)
    for T in subsets(A):
        check(A,t,set(T),G)
        count+=1
    if n==11:
        try: check(A,t,{0,1},G,corrected=False)
        except AssertionError: pass
        else: raise AssertionError("raw signed formula should fail")
print(count,"exact n,T checks through n=80")
```
