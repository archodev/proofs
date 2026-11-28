import sympy as s
n,t=s.symbols("n t")
q=s.Rational(1,4)
r=-(n+2*q)*s.prod(n+c+j*3*t for c in (q,3*q) for j in (-1,1))
r/=48*(n+1)*(n+1+2*t)*(n+1-2*t)*(n+q)*(n+3*q)
h=s.prod(s.rf(n+c-3*t-3,3) for c in (q,3*q))*(n+1+2*t)
Q=(n-2*t)*(n-2*t-1)*s.prod(s.rf(n+c+3*t,3) for c in (q,3*q))
Q/=h*(n+2+2*t)
P=(2*t+1)*(9*(4*t+1)*(4*t+3)*(144*t*t+144*t+41)-48*n
             -24*(144*t*t+144*t+23)*n*n+192*n**3-384*n**4)
W=n*(n-2*t)*(n-q)*P/h
R=28*n+3-48*t*t/(4*n+1)
assert s.cancel(Q*R.subs(t,t+1)-R-r*W.subs(n,n+1)+W)==0
