import sympy as S
from sympy.polys.rings import ring
from sympy.polys.domains import QQ

R,n,x,e2,e3,e4,k=ring("n,x,e2,e3,e4,k",QQ)
e1=-x
X=2*n-1+x
Y=n-2*x
Z=5*n-2
L=2*k+3*n-S.Rational(3,2)-x
m=n-S.Rational(1,2)
v=2*n-1+k
A=lambda z:z**4+e1*z**3+e2*z**2+e3*z+e4
rise=lambda x,d:S.prod(x+j for j in range(d))
N=(Y+2*k)*A(v)*A(v+1)
D=rise(Z+2*k,5)*A(-m+x-1-k)
J=m*m-m*e1+e2
B=J**3-e2*J**2+(e1*e3-4*e4)*J+4*e2*e4-e3**2-e1**2*e4
C=16*rise(X,2)*A(-n/2)
q=rise(Y+2*k,2)*A(v)
p=rise(Z+2*k+3,2)*A(-m+x-1-k)
rhs=-(L+3)*C*N-L*B*D

# Strip successive leading powers. The k^(j+5) coefficient is 4(j−7).
col=[q*(k+1)**j-p*k**j for j in range(8)]
coeff=lambda P,j:R.from_dict({mon[:-1]+(0,):c for mon,c in P.items() if mon[-1]==j})
assert all(coeff(col[j],j+6)==0 and coeff(col[j],j+5)==4*(j-7) for j in range(8))
def reduce(P,degree):
    V=R.zero
    for j in range(degree,-1,-1):
        a=coeff(P,j+5)/(4*(j-7))
        P-=a*col[j]
        V+=a*k**j
    return V,P
V0,R0=reduce(rhs,5)
VH,RH=reduce(-col[7],6)
VH+=k**7
z,rem=divmod(-coeff(R0,4),coeff(RH,4))
assert not rem and not (R0+z*RH)
V=V0+z*VH
assert sum(coeff(V,j)*col[j] for j in range(8))==rhs
assert z==8*e2*n+8*e2*x-4*e2+8*e3+20*n**3+30*n**2*x-22*n**2+12*n*x**2-22*n*x+8*n-4*x**2+4*x-1

# Express e_i in terms of the full elementary f_i, with f_1=0. Then
# reduce by the characteristic polynomial of the marked value x.
T,n,x,f2,f3,f4,f5=ring("n,x,f2,f3,f4,f5",QQ)
E=[T.one]
for fi in (T.zero,f2,f3,f4):
    E.append(fi-x*E[-1])
sub=(n,x,E[2],E[3],E[4],T.zero)
expr=sum(c*S.prod(t**j for t,j in zip(sub,mon) if j)
         for mon,c in coeff(V,0).items())
den=x**5+f2*x**3-f3*x**2+f4*x-f5
for j in range(max(mon[1] for mon in expr),4,-1):
    aa=T.from_dict({mon[:1]+(0,)+mon[2:]:c for mon,c in expr.items() if mon[1]==j})
    expr-=aa*x**(j-5)*den
assert all(mon[1]==0 for mon in expr)

b=2868*n**4-3824*n**3+1881*n**2-395*n+30
c=483*n**2-245*n+30
u=924*n**3-968*n**2+319*n-29
w=111*n**2-73*n+10
d=5236*n**4-8376*n**3+4757*n**2-1119*n+88
q=5148*n**5-9260*n**4+6485*n**3-2255*n**2+405*n-32
p0=5532*n**4-5600*n**3+2275*n**2-425*n+30
P=(n*(2*n-1)**5*p0+8*f2*n*(2*n-1)**3*b+16*f2**2*n*(2*n-1)**3*c
   +16*f3*n**2*(2*n-1)**2*u+64*f2*f3*n**2*(2*n-1)**2*(69*n-11)
   -192*f3**2*n*(2*n-1)*w-16*f4*n*(2*n-1)*d
   +64*f2*f4*n*(2*n-1)*(59*n**2-37*n+8)+128*f3*f4*n*(37*n**2-19*n+4)
   +512*f4**2*n*(2*n-1)-32*f5*q-128*f2*f5*(113*n**3-131*n**2+53*n-8)
   -256*f3*f5*(42*n**2-21*n+4)-512*f4*f5*(3*n-2)-1024*f5**2)
assert 128*expr==P
assert (9*p0-n*p0.diff(n))/5==5532*n**4-6720*n**3+3185*n**2-680*n+54
print("Exact WZ recurrence, full symmetry via the index translation, and source normalization passed.")
