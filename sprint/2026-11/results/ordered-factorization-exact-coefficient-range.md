# Exact signed ordered-factorization coefficients and the first |f(n)|>1 (MO506929)

**Result:** The pointwise range [−1,1] fails on the precise domain, nonsquarefree numbers with at least two primes. The least counterexample is n=18,255,015,811,632,600 with f(n)=58/51. A simple admissible family is pointwise unbounded in both signs. There is a general corrected Bernoulli formula and an exact factorial quotient for every two-prime number. The later Dirichlet-series and global-growth work is explicitly credited below.

## Source and corrected general formula

Glacier, [Simplifying a combinatorial expression involving Stirling numbers and Bernoulli numbers](https://mathoverflow.net/questions/506929/simplifying-a-combinatorial-expression-involving-stirling-numbers-and-bernoulli), defines
```
f(n)=Σ_{k=1}^{Ω(n)} (−1)^(k+1) H(n,k)/(k+1),
```
where H(n,k) counts ordered factorizations into k integers greater than 1. The discussion asks for a simpler expression and whether the observed range [−1,1] holds. Its stated target domain excludes prime powers and squarefree n.

Let n=∏ p_i^{α_i} with all α_i>0. For t a nonnegative integer, allow t ordered factors of 1 or more. Independently distributing each prime exponent among t slots gives the polynomial
```
P_n(t) = ∏_i binom(t+α_i−1, α_i)
       = Σ_{k=0}^{Ω(n)} H(n,k) binom(t,k).
```
The second equality chooses the k nonunit slots; for n>1 the k=0 term is 0. Define a linear functional B on polynomials by B[t^m]=B_m, with B_1=−1/2. Applying it formally to (1+z)^t gives
```
Σ_{k≥0} B[binom(t,k)] z^k = log(1+z)/z,
```
so **f(n)=−B[P_n(t)]**.

Equivalently, expand the product of rising factorials t(t+1)…(t+α_i−1), apply B, and divide by −∏α_i!. The source's displayed strict k_i<α_i omits needed terms (it forces zero whenever α_i=1), and with falling instead of rising factorials its sign also needs correction. For at least two prime factors the rising-product formula and falling-product formula differ by factor (−1)^Ω after applying B, because the degree is Ω, all odd terms above degree 1 vanish under B, and the product starts in degree at least 2. Thus a signed-Stirling falling-product expansion must include endpoints and overall prefactor (−1)^(Ω+1). The original signed H definition is authoritative here.

## Elementary counterexamples and the least one

If the exponents are (2,1,…,1) with T≥2 factors in all, then P_n(t)=(t^(T+1)+t^T)/2 and f(n)=−(B_(T+1)+B_T)/2. Choose T=15 to obtain 3617/1020>1. Choosing T=2j−1≥3 gives f(n)=−B_(2j)/2, which diverges in magnitude and alternates sign by Euler's Bernoulli formula B_(2j)=(−1)^(j+1)·2(2j)!ζ(2j)/(2π)^(2j). This family never uses a squarefree number or a prime power.

The **first** violation is
```
N = 18,255,015,811,632,600
  = 2^3 3^2 5^2 · 7·11·13·17·19·23·29·31·37·41.
```
Here the exponent multiset is (3,2,2,1^10), giving
```
P_N(t) = t^13 (t+1)^3 (t+2)/24
       = [t^17 + 5t^16 + 9t^15 + 7t^14 + 2t^13]/24,
f(N)   = −(5B_16+7B_14)/24 = 58/51.
```
The exact Bernoulli values B_14=7/6 and B_16=−3617/510 may also be recovered from their defining series u/(e^u−1).

**Finite, reproducible minimality proof.** The value depends only on the multiset of exponents, and the least integer with a given multiset is obtained by assigning the exponents in decreasing order to consecutive smallest primes. Indeed replacing a selected prime by an unused smaller one decreases the product, and interchanging a larger exponent on a larger prime with a smaller exponent on a smaller prime decreases it as well. Consequently the minimal representatives under the candidate bound are exactly the products in the recursion below; all exponents are positive after selecting a prime, all are nonincreasing, and a branch exceeding N cannot return. Its first-exponent cap 100 is harmless since 2^55>N; its prime list extends well beyond the last index used, since the product of the first 15 primes already exceeds N. For each product we compute H(n,k)=Δ^kP_n(0) by the Newton expansion and comparison is done with a common integer denominator, no floating-point tests or integer factorization assumptions. The fixed-cap verifier visits 19,109 nodes, including empty and inadmissible types, and reports only the exhibited violation.

## Exact factorial quotient for two primes

For distinct primes p,q and any positive a,b the value is
```
f(p^a q^b) = −a! b!/(a+b+1)! .
```
In particular these inputs are strictly within the observed interval; the least violation needs more prime factors. Prime powers similarly have f(p^a)=1/[a(a+1)].

For a proof, use finite multivariate ordinary generating functions with variables x_i marking prime powers. Set R=∏(1−x_i), U=1/R−1, so U is the series of one nonunit factor. The sum over ordered factorizations therefore gives
```
F(x_1,…,x_T) = Σ_{α≠0} f(p_1^α₁…p_T^α_T) x^α
             = Σ_{k≥1}(−1)^(k+1) U^k/(k+1)
             = 1 + R log(R)/(1−R).
```
It is a formal power series: the apparent ratio has its usual expansion in 1−R. For two variables x,y, put A=1−x, so R=A(1−y). For extracting x^a y^b with both exponents positive, 1 and the monovariate terms from −log R do not matter; we may hence use
```
(log(1−x)+log(1−y))/(x+A y).
```
Expand in y over the Laurent series field in x. In the log(1−y) part, every contribution to y^b is a constant multiple of A^j/x^(j+1), containing only negative x powers, so contributes zero to x^a. Thus
```
f(p^a q^b) = (−1)^b [x^(a+b+1)](1−x)^b log(1−x).
```
With d=a+b+1>b, the coefficient is the derivative of (−1)^d binom(u,d) at u=b. The unique vanishing factor u−b differentiates to 1, leaving b! times (−1)^(d−b−1)(d−b−1)! divided by d!, which yields the quotient. The one-prime formula follows immediately by integrating t(1−t)^(a−1), the binomial expansion of the original sum for compositions of a.

## Priority and limitations

The canonical MO506929 has no written answer; KenRumments's comment discusses converting falling factorials using Bernoulli numbers but gives neither the exact violation nor the two-prime quotient. The author later identifies the same coefficients as those of 1−log ζ(s)/(ζ(s)−1) in [MO508814](https://mathoverflow.net/questions/508814/asymptotics-for-partial-sums-of-coefficients-of-1-frac-log-zetas-zetas); Conrad there proves an off-axis pole (hence global unboundedness if no scope restrictions) and discusses large squarefree primorial coefficients, outside the original domain. Chaunier uses Fink's [Number of ordered factorizations and recursive divisors](https://arxiv.org/abs/2307.16691) for an exact binomial formula for H, and screens small summatory values. Glacier's [MO509156](https://mathoverflow.net/questions/509156/a-weighted-sum-over-squarefree-numbers-involving-bernoulli-numbers) also concerns squarefree coefficients with a reciprocal weight, not this nonsquarefree range. No source among exact ID/title/topic searches (private all-project and public including LeftToSolve/MathDB, exact numeric witness and factorial quotient) gave the least counterexample or the exact two-prime simplification. Do not count the known Dirichlet series, Fink's factorization formula, Bernoulli growth, or the later unrestricted unboundedness independently.

## Standalone exact verifier

```javascript

const primes=[2n,3n,5n,7n,11n,13n,17n,19n,23n,29n,31n,37n,41n,43n,47n,53n,59n,61n,67n,71n,73n,79n,83n,89n,97n,101n];
function gcd(a,b) {if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a;}
function lcm(a,b){return a/gcd(a,b)*b;}
function choose(n,k){let w=1n;for(let i=1;i<=k;i++)w=w*BigInt(n-i+1)/BigInt(i);return w;}
function exact(e) {
 const om=e.reduce((a,b)=>a+b,0);
 const denom=Array.from({length:om},(_,i)=>BigInt(i+2)).reduce(lcm,1n);
 let f=Array.from({length:om+1},(_,t)=>e.reduce((a,b)=>a*choose(t+b-1,b),1n)), num=0n;
 for(let k=1;k<=om;k++){
   for(let j=0;j<=om-k;j++)f[j]=f[j+1]-f[j];
   num+=(k%2?1n:-1n)*f[0]*(denom/BigInt(k+1));
 }
 let g=gcd(num,denom); return [num/g,denom/g];
}
function verify(N) {
 let nodes=0,out=[];
 function rec(e,n,ex){
  nodes++;
  if(e.length>=2&&e[0]>=2){
     const f=exact(e);
     if(f[0]>f[1]||-f[0]>f[1])out.push([String(n),e,f.map(String)]);
  }
  for(let k=1;k<=ex;k++){
    const nn=n*primes[e.length]**BigInt(k);
    if(nn>N)break;
    rec([...e,k],nn,k);
  }
 }
 rec([],1n,100);
 return {nodes,out};
}
const N=18255015811632600n;
const result=verify(N);
if(JSON.stringify(result)!==JSON.stringify({
 nodes:19109,
 out:[["18255015811632600",[3,2,2,1,1,1,1,1,1,1,1,1,1],["58","51"]]]
}))throw Error(JSON.stringify(result));
console.log(result);
```

The exact finite-difference implementation also independently matched the factorial quotient for all 400 pairs 1≤a,b≤20.
