"""Build rigorous dyadic polynomial data; integer operations only."""
from fractions import Fraction as F
from math import factorial as fac
from pathlib import Path
J,N,P,V=32,300,1400,1024
Q=1<<P
D=1<<42
# Effective support large enough for all powers of the multiplication operator.
M=J+N+2
def fac1(l):return F(l+1,2*l+1)
def fac0(l):return F(l,2*l+1) if l>=0 else F(0)
a=[2*fac1(2*j)*fac1(2*j+1) for j in range(M+1)]
b=[2*(fac1(2*j)*fac0(2*j+1)+fac0(2*j)*(fac1(2*j-1) if j else 0))-1 for j in range(M+1)]
c=[2*fac0(2*j)*fac0(2*j-1) for j in range(M+1)]
R=F(13,20)
ai=[int(f*R*Q//1) for f in a]
bi=[int(f*R*Q//1) for f in b]
ci=[int(f*R*Q//1) for f in c]
assert all(abs(ai[i-1] if i else 0)+abs(bi[i])+abs(ci[i+1] if i<M else 0)<4*Q for i in range(M+1))
# Each Q block is I minus the row-normalized exact Gram, in unnormalized Legendre coefficients.
lo=[[0]*(N+1) for _ in range(J+1)]
dg=[[0]*(N+1) for _ in range(J+1)]
hi=[[0]*(N+1) for _ in range(J+1)]
for j in range(J+1):
    v=[0]*(M+1)
    v[j]=Q
    for k in range(1,N+1):
        y=[0]*(M+1)
        for i in range(max(0,j-k),min(M,j+k)+1):
            y[i]=( (0 if i==0 else ai[i-1]*v[i-1]) + bi[i]*v[i]+(0 if i==M else ci[i+1]*v[i+1]))>>P
        v=y
        if j:dg[j][k]=-(k+1)*v[j]
        if j<J:
            l=2*(j+1)
            lo[j+1][k]=((k+1)*(2*l+3)*v[j+1])//(2*(2*l-3))
        if j>=2:
            l=2*(j-1)
            hi[j-1][k]=((k+1)*(2*l-1)*v[j-1])//(2*(2*l+5))
X=[[0]*(N+1) for _ in range(J+2)]
for n in range(1,N+1):
    for i in range(1,min(n,J)+1):
        total=Q*lo[1][n] if i==1 else 0
        for k in range(1,n):
            total+=dg[i][k]*X[i][n-k]+hi[i][k]*X[i+1][n-k]
            if i>1:total+=lo[i][k]*X[i-1][n-k]
        X[i][n]=total>>P
assert max(abs(x) for row in X for x in row)<10**8*Q
# Each exact Q coefficient differs from its recorded approximation by at most eq.
eq=F(20*(N+1)**2*5**(N+1),Q)
# A truncated residual polynomial, degree N, using exact Gram entries, has the
# displayed bound per coordinate on |s|<=1.  See note for precision derivation.
eres=(N+1)*(F(1,Q)+(3*N*10**8+1)*eq)
assert 20*J*eres*((4*J+3)**2//2+1)<F(1,D)
# Output dyadics flooring once more; C++ adds two ulps on both sides.
def poly(j):
    return [(-1)**(j-i)*fac(2*(j+i))//(fac(j-i)*fac(j+i)*fac(2*i)) for i in range(j+1)]
polys=[poly(j) for j in range(1,J+1)]
with Path('spheroid-table.txt').open('w') as f:
    for row in X[1:J+1]:
        line=[x*D//Q for x in row]
        assert max(map(abs,line))<2**62
        print(*line,file=f)
    for k in range(V+1):
        row=[]
        for j,p in enumerate(polys,1):
            num=0; powv=1
            for i in range(j,0,-1):
                num=num*k+i*p[i]*powv
                powv*=V
            row.append(num*D//(4**j*V**(j-1)))
        print(*row,file=f)
print("PASS: exact integer Taylor and angular grid data")
