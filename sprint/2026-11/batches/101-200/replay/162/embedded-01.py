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

pts=[(0,0,0,0),(1,0,0,0),(0,1,0,0),(0,0,1,0),
     (0,0,0,1),(1,0,0,1),(0,1,1,0),(2,-1,3,4)]
samples={7:2,11:1,19:-3,23:-1,31:3,43:1,47:0,59:8}
count=0
for p in range(5,150):
    if any(p%d==0 for d in range(2,isqrt(p)+1)):continue
    n=(p-1)//2
    QR={i*i%p for i in range(1,p)}
    def chi(i):
        return (1 if i%p in QR else -1) if i%p else 0
    L=chi(2)
    def evaluate(x,y,z,w):
        return det([[x+chi(j+k)+chi(j-k)+chi(j)*y+chi(k)*z+chi(j*k)*w
                     for k in range(n)] for j in range(n)])
    if p%4==1:
        for x,y,z,w in pts:
            rhs=L*p**((p-5)//4)*(p*x-w*x+(y+2)*(z+2))
            assert evaluate(x,y,z,w)==rhs,(p,x,y,z,w)
    else:
        h=h_imag(p)
        S=sum(chi(j) for j in range(1,n+1))
        F=sum(chi(j)*(chi(n-j)+chi(n+j)) for j in range(1,n+1))
        assert S==(2-L)*h and (S+F)%2==0
        mp=(S+F)//2
        if p in samples: assert mp==samples[p]
        sign=(-1)**((h+1)//2)
        for x,y,z,w in pts:
            rhs=sign*p**((p-7)//4)*(p*x+2*mp*((y+2)*z-x*w))
            assert evaluate(x,y,z,w)==rhs,(p,x,y,z,w)
        if p==7: assert evaluate(0,0,1,0)==-8
    count+=1
print(count,'primes through 149; both exact formulas and all m_p samples passed')
