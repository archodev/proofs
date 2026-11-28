# Three exact polynomial continued fractions for π and logarithms

**Source:** [Original problem](https://mathoverflow.net/questions/518279/are-these-continued-fractions-for-1-%CF%80%E2%88%923-2-log27-16-and-3-log1024-729-know).

Maher EL HMISSI asked for proofs and priority of three numerically identified fractions in https://mathoverflow.net/questions/518279/are-these-continued-fractions-for-1-%CF%80%E2%88%923-2-log27-16-and-3-log1024-729-know . All three identities proved below: the two log fractions are Euler-transform partial sums in disguise, whereas the pi fraction arises from an elementary algebraic differential equation with an arctangent integral. One full source bundle, not three independent conjectures.

## Conventions

For a generalized continued fraction a_0+b_1/(a_1+b_2/(a_2+…)), its n-th convergent is P_n/Q_n with P_(-1)=1,P_0=a_0,Q_(-1)=0,Q_0=1, and both sequences satisfy X_n=a_n X_(n−1)+b_n X_(n−2) for n≥1. The determinant identity gives consecutive reciprocal-convergent difference of absolute value |b_1 ... b_n|/(P_n P_(n−1)) whenever both numerator continuants are positive.

## Proof of logarithmic fractions, in a whole real k-family

For real k>1 put c_n=k²(n+1)(2n+1), d_n=n(2n−1). Let a_n=c_n+d_n and b_n=−c_(n−1)d_n; k=2,3 are exactly the source coefficients. The numerator continuant obeys P_n=c_n P_(n−1) and hence P_n=Π_(j=0)^n c_j: it starts P_0=c_0, and direct substitution into the recurrence proves the induction. The reciprocal continuants R_n=Q_n/P_n therefore obey
  R_n−R_(n−1)=(d_n/c_n)(R_(n−1)−R_(n−2)),
with R_(-1)=0,R_0=k^(−2). Telescoping the product in j gives
  R_n = (1/k²)Σ_(j=0)^n k^(−2j)/[(j+1)(2j+1)].
Thus R_n>0, and its absolutely convergent limit follows by splitting 1/[(j+1)(2j+1)]=2/(2j+1)−1/(j+1):
  R_∞=(2/k)atanh(1/k)+log(1−k^(−2))
    =(1/k)log((k+1)/(k−1))+log((k²−1)/k²).
For k=2 the right side is (1/2)log(27/16); for k=3 it is (1/3)log(1024/729). This is an exact finite-convergent identity, not merely an equivalence of infinite values. It also proves each stated original continued fraction converges and every convergent denominator is nonzero.

## Proof of the pi fraction

Set a_n=7n²+17n+7 and b_n=2n²(2n−1)². Both are positive for n≥1 and both continuants P_n,Q_n are positive for n≥0. Put H_n=(n+1)!(2n+1)!! for n≥−1, using (−1)!!=1. For either continuant Y=P or Q normalize u_j=Y_(j−1)/H_(j−1) for j≥0 and define its formal generating function U(z)=Σ_(j≥0)u_j z^j. The normalized recurrence is
  j(2j−1)u_j=(7j²+3j−3)u_(j−1)+2(j−1)(2j−3)u_(j−2)  (j≥2).
Consequently the Euler derivative θ=z d/dz gives
  [θ(2θ−1)−z(7θ²+17θ+7)−2z²(θ+1)(2θ+1)]U = (u_1−7u_0)z.
Here (u_0,u_1)=(1,7) for P and (0,1) for Q. Put D=z(z+2)(1−4z). Division by z in this last identity gives
  D U'' +(1−24z−10z²)U'−(7+2z)U=u_1−7u_0.
With gauge U=(1−4z)^(−3/2)V, use H'/H=6/(1−4z), H''/H=60/(1−4z)² for this gauge factor H to obtain
  D V'' +(1+2z²)V'−(1+2z)V=(u_1−7u_0)(1−4z)^(3/2).       (†)

### Two elementary homogeneous solutions and their Wronskian

On 0<z<1/4 use t=sqrt(1−4z). A convenient homogeneous pair for (†) is
  u(z)=(3−t) sqrt((1+t)(3−t))/4,
  v(z)=(3+t) sqrt((1−t)(3+t))/4.
Here u(0)=1 and v(z)~2 sqrt(2z). To verify the pair, rewrite the homogeneous differential equation in t as
  (1−t²)(9−t²)V_tt − [2(3−t²)²/t] V_t − 2(3−t²)V=0.
Put D_1=(1+t)(3−t), D_2=(1−t)(3+t). For u, logarithmic differentiation gives u_t/u=−2t/D_1 and u_tt/u=−2(3−t²)/D_1². Substitution reduces the equation to D_1+D_2=2(3−t²). The other solution is u(−t), and the differential equation is invariant under t↦−t. From both logarithmic derivative identities and dt/dz=−2/t,
  W:=u v'−u'v=16t uv/(D_1D_2)=t sqrt((z+2)/z),
since D_1D_2=16z(z+2) and uv=sqrt(z(z+2)^3).

The generating function from P has V_P=u: it is analytic near zero and has constant term 1, yielding u_1=7 in the homogeneous generating equation, which determines all coefficients recursively. For Q, standard variation of parameters (forcing t³/D, divided by W equals 1/(uv)) yields
  V_Q(z)= −u(z)∫_0^z ds/u(s) + v(z)∫_0^z ds/v(s).
At zero this is z+O(z²): v(z)~2sqrt(2z), and v(z)∫ ds/v(s)~2z. It is analytic there: u analytic, v=sqrt(z) times an analytic nonzero factor, and termwise integration shows the second product is z times a power series. The differential identity and these two leading coefficients identify the original Q generating function exactly. Both V formulas extend along the real interval. The principal t branch gives analytic u throughout |z|<1/4 (Re t>0, |t|<sqrt2), so this U_P is its ordinary convergent power series there. The Q_n/P_n boundedness proved below likewise gives at least the same power-series radius for U_Q.

### Endpoint computation

At z=1/4 (t=0) one has u=v=3sqrt3/4. To find lim U_Q/U_P, the common gauge cancels, so this limit is I_v−I_u with I_u=∫_0^(1/4) dz/u(z), I_v=∫_0^(1/4) dz/v(z).
For I_u, change to t, then q=sqrt((1+t)/(3−t)): dz=−t dt/2 and
  I_u=∫_(1/sqrt3)^1 (3−4/(1+q²))dq
     =3−sqrt3−π/3.
For I_v, use q=sqrt((1−t)/(3+t)), giving
  I_v=∫_0^(1/sqrt3) (−3+4/(1+q²))dq
     =−sqrt3+2π/3.
The difference is π−3.

### Identification with the continued fraction (not just a formal singular endpoint)

The absolute successive differences of Q_n/P_n tend to zero geometrically: by the determinant formula the n-th difference divided by the (n−1)-st in absolute value is b_n P_(n−2)/P_n ≤ b_n/(a_n a_(n−1)) for n≥2, and the last ratio tends to 8/49<1. Therefore Q_n/P_n converges, to some finite c. With z real tending up to 1/4, U_Q(z)/U_P(z) is the weighted average of those ratios (and the initial j=0 value 0), with nonnegative weights (P_(j−1)/H_(j−1))z^j. The total weight U_P(z) tends to +∞ by its displayed algebraic formula and u(1/4)>0, so the fixed finite initial weights become negligible. Hence this weighted average tends to c by the elementary Abel argument (bound the tail ratios within any ε of c), and the endpoint computation gives c=π−3. Taking reciprocals proves the stated continued fraction.

## Priority and scope

The exact-titled MathOverflow source and its newest active listing indicated zero answers during the initial screen. The author lists numerical discovery and extensive exact convergence tests but does not claim a proof. The HTTP-encoded direct URL may report a cache miss, but the indexed exact-title snapshot supplied the complete statement. The cited author's GitHub and Zenodo pages were not recovered by this public web connector. Independent targeted searches for exact coefficients and constants identified no exact proof. Cohen arXiv:2304.11727 §8 gives similar leading recurrence/asymptotics for π², but with different lower coefficients, shift profiles and constant. Standard arctanh Taylor series and the continuant/Euler-transform technique are classical. The explicit log family and algebraic differential equation are used here as proof routes, not claims of unique or globally first discovery.
