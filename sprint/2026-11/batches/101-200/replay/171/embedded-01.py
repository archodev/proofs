from sympy import symbols, cancel, binomial, factorial
n,k=symbols('n k', integer=True, nonnegative=True)
X,U,P=n+k+1,2*n+k+2,3*n+2*k+2
r=X**2/U**2
s=(n+1)**3*X**2/(2*(2*n+1)*U**2*(U+1)**2)
q=1+r*(2*k+5*n+5)/(4*n+2)
Q=-X*(2*k+5*n+5)*(2*k**2+9*k*n+7*k+9*n**2+14*n+5)/(2*(2*n+1)*U**2*P*(P+1))
dk=1/P+2/(P+1)+1/(P+2)-2/X
dn=dk+1/(P+2)+1/(P+3)+1/(n+1)
assert cancel(s-1-r*q.subs(k,k+1)+q)==0
assert cancel(s*dn-r*q.subs(k,k+1)*dk-r*Q.subs(k,k+1)+Q)==0
assert cancel((2*n+1)*q.subs(k,0)-(21*n+13)/8)==0
assert cancel(8*(2*n+1)*(Q.subs(k,0)-q.subs(k,0)/(3*n+2))+4*(27*n+16)/(3*(3*n+2)))==0
print("Both WZ rational identities and both boundary coefficients verified")
