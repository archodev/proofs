from math import isqrt

def det(A):
    A=[r[:] for r in A]
    n=len(A)
    den=sgn=1
    for k in range(n-1):
        z=next((j for j in range(k,n) if A[j][k]),None)
        if z is None:return 0
        if z!=k:A[k],A[z]=A[z],A[k];sgn=-sgn
        v=A[k][k]
        for i in range(k+1,n):
            q=A[i][k]
            for j in range(k+1,n):
                num=A[i][j]*v-q*A[k][j]
                assert num%den==0
                A[i][j]=num//den
            A[i][k]=0
        den=v
    return sgn*A[-1][-1]

from fractions import Fraction as F

def h_imag(p):
    h=0
    for a in range(1,isqrt(p//3)+1):
        for b in range(-a,a+1):
            if (b*b+p)%(4*a): continue
            c=(b*b+p)//(4*a)
            if c<a or ((abs(b)==a or a==c) and b<0): continue
            h+=1
    return h

checks1=checks3=0
known={5:1,13:11,17:39,29:68,37:230,41:1441,53:256}
for p in range(5,150):
    if any(p%d==0 for d in range(2,isqrt(p)+1)):continue
    n=(p-1)//2
    Q={i*i%p for i in range(1,p)}
    def chi(i):
        return (1 if i%p in Q else -1) if i%p else 0
    u=[chi(i) for i in range(n+1)]
    A=[[chi(j+k+1) for k in range(n+1)]for j in range(n+1)]
    def evaluate(x,y,z,w,truncate=True):
        lo=int(truncate)
        return det([[A[j][k]+x+u[j]*y+u[k]*z+u[j]*u[k]*w
            for k in range(lo,n+1)] for j in range(lo,n+1)])
    pts=[(0,0,0,0),(1,0,0,0),(0,1,0,0),(0,0,1,0),
         (0,0,0,1),(0,1,1,0),(1,0,0,1),(3,-2,4,5)]
    if p%4==1:
        D=evaluate(0,0,0,0,False)
        E=evaluate(1,0,0,0,False)-D
        K=chi(2)*2**n
        a,b=F(-D,K),F(E,p*K)
        assert a>0 and b>0 and a*a-p*b*b==-1
        d=F(p*(p-1),4)*b-F(p-3,2)*a-1
        assert d>0 and d.denominator==1
        if p in known: assert d==known[p]
        for x,y,z,w in pts:
            w=0
            assert evaluate(x,y,z,w)==F(K,2)*((p*b-2*a)*x+
               2*(d+b-a)*y*z+(2*b-a-1)*(y+z+1)+1),(p,x,y,z)
        checks1+=1
    else:
        h=h_imag(p)
        assert h%2==1
        s=(-1)**((h-1)//2)
        for x,y,z,w in pts:
            assert evaluate(x,y,z,w)==2**(n-1)*((1-s)*(y+z+2*(y*z-w*x))+
              (p-3)*(y*z-w*x+F(w,2))-2*x+1),(p,x,y,z,w)
        checks3+=1
print(checks1,checks3,'primes through 149; all exact checks passed')
