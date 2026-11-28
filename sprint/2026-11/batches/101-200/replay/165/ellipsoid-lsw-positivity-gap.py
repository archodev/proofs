"""Exact Crofton/harmonic certificate for the Larcher--Schmid--Wolf ellipsoid."""
from fractions import Fraction as F
from math import comb, factorial as fac
from functools import cache

L, K, M = 12, 14, 16  # trial degree, directional weight degree in q, test y^(2M)
@cache
def df(n):
    return 1 if n<=0 else n*df(n-2)
@cache
def moment(i,j,k):
    # Normalized spherical average of x^(2i)y^(2j)z^(2k).
    return F(df(2*i-1)*df(2*j-1)*df(2*k-1),df(2*(i+j+k)+1))
@cache
def leg(l):
    # Explicit rational coefficients of Legendre P_l.
    return {l-2*j:F((-1)**j*fac(2*l-2*j),2**l*fac(j)*fac(l-j)*fac(l-2*j))
            for j in range(l//2+1)}

# Rational, reflection-even real solid spherical harmonics (on the sphere).
keys=[(l,m) for l in range(0,L+3,2) for m in range(0,l+1,2)]
poly,norm=[],[]
for l,m in keys:
    n=F(fac(l+m),(2*l+1)*fac(l-m)*(2 if m else 1))
    d=1
    while d*d<n:d*=2
    p={}
    for v,c in leg(l).items():
        if v<m:continue
        for j in range(m//2+1):
            p[(m//2-j,(v-m)//2,j)]=c*fac(v)/fac(v-m)*(-1)**j*comb(m,2*j)/d
    poly.append(p)
    norm.append(n/(d*d))

# The integral weight W=(1-x²/3-z²/5)^(-2), truncated polynomial W_K.
ww=[(i,k,(i+k+1)*F(comb(i+k,i),3**i*5**k))
    for i in range(K+1) for k in range(K+1-i)]
@cache
def wmoment(i,j,k):
    return sum(c*moment(i+a,j,k+b) for a,b,c in ww)
def e(l,j):
    if l==j:return F(-8,(2*l-1)*(2*l+1)*(2*l+3))
    if abs(l-j)==2:
        m=min(l,j)
        return F(4,(2*m+1)*(2*m+3)*(2*m+5))
    return F(0)
def lam(l):
    return e(l,l)/2
@cache
def mat0(i,j):
    assert i<=j
    eij=e(keys[i][0],keys[j][0])/2
    if not eij:return eij
    total=F(0)
    for (a,b,c),v in poly[i].items():
        for (d,e_,f),w in poly[j].items():
            total+=v*w*wmoment(a+d,b+e_,c+f)
    return eij*total
def mat(i,j):
    return mat0(min(i,j),max(i,j))

n=sum(l<=L for l,m in keys)
# The trial density is sum_i coeff[i] H_i, with coeff[0]=1.
TRIAL=(
    1000000000000, -1531249073655, 350382134434, 373748208193, -126751625321,
    32827514533, -63386682012, 25298850816, -9001683410, 3249852290,
    9230975463, -2504090832, 1061550350, -515604200, 142591909,
    -1239494787, 490591056, -145574039, 84375810, -31171284,
    6980406, 157001390, -47321090, 21236994, -8686464,
    3835004, -1146097, 432298,
)
coeff=[F(t,10**12) for t in TRIAL]
assert len(coeff)==n and coeff[0]==1
tv2=sum(v*v*a for v,a in zip(coeff,norm))
assert tv2<4

res2=F(0)
for j in range(1,len(keys)):
    x=sum(v*mat(i,j) for i,v in enumerate(coeff))
    res2+=x*x/(-lam(keys[j][0])*norm[j])

# F_{nu}-1/2 L^2<=sqrt(2) because ||nu||_TV<=2.
tail=F(1,3**(K+1))*(F(3,2)*(K+2)+F(3,4))

test_norm2=F(0)
for l in range(2,2*M+1,2):
    z=sum(c/F(2*M+k+1) for k,c in leg(l).items())  # <P_l,y^(2M)>
    test_norm2+=(2*l+1)*z*z/(-lam(l))
negative= -sum(v*sum(c*moment(i,j+M,k) for (i,j,k),c in p.items())
               for v,p in zip(coeff,poly))
# The mass-zero energy norm of every probability minus the trial is > d:
assert test_norm2 < F(121,16)
d = F(169,100000)
assert negative > F(11,4)*d

# Dual residual bound (an upper bound for its square root plus 4 times the weight tail).
c0 = F(1,5000000)
assert res2 < c0*c0
C = c0+4*tail
assert d > C
assert F(15,8) < F(7,5)**2  # (det of ellipsoid linear map)^2
assert d*(d-2*C) > F(7,5)*F(1,500000)
print("PASS: M - M^+ > 1/500000 for the Larcher--Schmid--Wolf ellipsoid")
