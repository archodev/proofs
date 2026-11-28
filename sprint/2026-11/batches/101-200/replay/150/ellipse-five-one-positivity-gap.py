"""Exact certificate for negative signed equilibrium density on E_{5,1}.
Only stdlib; every check uses Fraction arithmetic."""
from fractions import Fraction as F

r = F(2, 3)
N, J, L = 80, 20, 34
X = (1900541655, 1633660160, 1288997563, 956414047, 682752691,
     476570866, 328450521, 224717636, 153068951, 103966807,
     70474514, 47699620, 32246066, 21777426, 14694942, 9908521,
     6676786, 4496501, 3026611, 2036269, 1369395, 920565, 618623,
     415581, 279097, 187385, 125777, 84404, 56628, 37984, 25474,
     17081, 11451, 7675, 5144, 3447, 2309, 1547, 1036, 694)
x = [F(0)] + [F(v,10**9) for v in X]
K = len(X)
c = [F(1),F(1,2)]
for k in range(2, L+2*N+1):
    c.append(c[-1]*F(2*k-3,2*k))
rp = [r**k for k in range(2*L+2*N+3)]
a0l = 1 + sum(c[k]**2*rp[2*k] for k in range(1,L+1))
a0u = a0l + rp[2*(L+1)]/(1-r*r)
hl, hu = [None],[None]
for m in range(1,2*N+1):
    t = c[m]*rp[m]-sum(c[k]*c[k+m]*rp[2*k+m] for k in range(1,L+1))
    hl.append(max(F(0),t-rp[2*(L+1)+m]/(1-r*r)))
    hu.append(t)

def diag(i):
    return a0l/(16*i*i-1)+hl[2*i], a0u/(16*i*i-1)+hu[2*i]
def off(i,j):
    u,v=4*(i+j)**2-1, 4*(i-j)**2-1
    return hl[abs(i-j)]/u+hl[i+j]/v, hu[abs(i-j)]/u+hu[i+j]/v

S = r**(N+1)/(1-r)
T = r**(N+1) * (F((N+1)**2)/(1-r) + 2*(N+1)*r/(1-r)**2 + r*(1+r)/(1-r)**3)
def coltail(j):
    return 2*S/r**j + F(2,3)*r**j*T

# j>=J: both j-dependent terms decrease.
assert F(6,7)+F(6,5*J)+20*r**J < F(19,20)
low_max=max(sum(off(i,j)[1]/diag(i)[0]
                for i in range(1,N+1) if i!=j) + coltail(j)
            for j in range(1,J))
assert low_max < F(83,100) < F(19,20)

resid = 5*S + sum(x[j]*coltail(j) for j in range(1,K+1))
for i in range(1,N+1):
    d0,d1=diag(i)
    xi=x[i] if i<=K else F(0)
    lower=2*hl[i]/(4*i*i-1)-d1*xi
    upper=2*hu[i]/(4*i*i-1)-d0*xi
    for j in range(1,K+1):
        if i!=j:
            p0,p1=off(i,j)
            lower+=p0*x[j]
            upper+=p1*x[j]
    resid+=max(abs(lower),abs(upper))/d0

# cos(2*j*pi/3)=1 for j divisible by 3 and -1/2 otherwise.
trial=1 + sum(x[j]*(1 if j%3==0 else -F(1,2)) for j in range(1,K+1))
assert resid < F(1,100000)
assert trial < -F(19,10000)
assert trial + 20*resid < -F(17,10000)
print("PASS: signed density factor 2*pi*rho(pi/3) < -17/10000")
