import sympy as S
T,h,d,z,t=S.symbols("T h d z t")
p=-T*T
u,v=(-1+T)/2,(-1-T)/2
u2,v2=(-1+h*T)/2,(-1-h*T)/2
Q=[-1,v,-(v*v-v2)/2]
P=[-1,u,-(u*u-u2)/2]
A=[-Q[0],Q[0]-Q[1],Q[1]-Q[2]]
poly=lambda coeff:sum(c*z**j for j,c in enumerate(coeff))
R=S.series(poly(P)/poly(A),z,0,3).removeO().expand()
b=[1+T,1,-R.coeff(z,0),-R.coeff(z,1),-R.coeff(z,2)]
assert b==[1+T,1,1,1-T,T*T/2-T*h/2-T+1]
f=[sum(A[i-j]*z**j for j in range(i+1)) for i in range(3)]
pG=S.Matrix(3,3,lambda i,j:S.expand(
    sum(S.expand(f[i]*f[j]).coeff(z,k)*b[k]/2 for k in range(5))
    -(1/d-S.Rational(1,2))*Q[i]*Q[j]))
E=S.Matrix([[0,0,1],[0,1,0],[1,0,0]])
value=S.cancel(d*(S.eye(3)-E*pG).det()).subs(d,1+T*t)
assert S.expand(value-(1-p*(2-h)/8-p*(p-4-2*h)*t/8))==0
