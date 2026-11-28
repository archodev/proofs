from fractions import Fraction as Q
from math import comb

# Check the certificate using only exact rational arithmetic.
r, N, L, H = Q(1, 3), 6, 12, 6
x = [Q(z, 10000) for z in (13742, 5741, 2080, 729, 252, 83)]
c = [Q(0), Q(1, 2)]
for m in range(2, 2*L+H+1):
    c.append(c[-1] * Q(2*m-3, 2*m))

a = [1 + sum(c[j]**2 * r**(2*j) for j in range(1, H+1))]
for m in range(1, 2*L+1):
    a.append(-c[m]*r**m
             + sum(c[j]*c[j+m]*r**(2*j+m) for j in range(1, H+1)))
eps = r**(2*(H+1))/(1-r*r)

def c_matrix(i,j):
    return a[abs(i-j)]/(1-4*(i+j)**2) + a[i+j]/(1-4*(i-j)**2)

def c_error(i,j):
    return eps*(r**abs(i-j)/abs(1-4*(i+j)**2)
                + r**(i+j)/abs(1-4*(i-j)**2))

def residual_up(i):
    err = abs(2*a[i]/(1-4*i*i)
              + sum(c_matrix(i,j)*x[j-1] for j in range(1,N+1)))
    err += 2*eps*r**i/(4*i*i-1)
    err += sum(c_error(i,j)*abs(x[j-1]) for j in range(1,N+1))
    return (16*i*i-1)*err

m = L+1
tail0 = r**m/(1-r)
tail2 = r**m*(m*m/(1-r) + 2*m*r/(1-r)**2 + r*(1+r)/(1-r)**3)
tail = 5*tail0
tail += 2*tail0*sum(abs(x[j-1])*r**(-j) for j in range(1,N+1))
tail += Q(8,3)*tail2*sum(abs(x[j-1])*r**j for j in range(1,N+1))
residual = sum(residual_up(i) for i in range(1,L+1)) + tail
assert residual < Q(1,250)
assert Q(1,2)+Q(5,48)+Q(1,6)==Q(37,48)
error = Q(48,11)*residual

# Polynomial g_N(u) = 1 + sum_j x[j-1] T_j(2u-1), 0<=u<=1.
def add(a,b):
    p=[Q(0)]*max(len(a),len(b))
    for i,z in enumerate(a): p[i] += z
    for i,z in enumerate(b): p[i] += z
    return p

T0,T1=[Q(1)],[Q(-1),Q(2)]
poly=add(T0,[x[0]*z for z in T1])
for j in range(2,N+1):
    new=add(add([-2*z for z in T1],[Q(0)]+[4*z for z in T1]),
            [-z for z in T0])
    T0,T1=T1,new
    poly=add(poly,[x[j-1]*z for z in T1])
bern=[sum(poly[k]*Q(comb(j,k),comb(N,k)) for k in range(j+1))
      for j in range(N+1)]
assert min(bern) == Q(479,10000)
assert min(bern)-error > Q(3,100)
assert Q(479,10000)-Q(48,2750)-Q(3,100)==Q(49,110000)
print("Bernstein coefficients:", *(str(t) for t in bern))
print("Exact checks passed: residual < 1/250 and normalized density > 3/100.")
