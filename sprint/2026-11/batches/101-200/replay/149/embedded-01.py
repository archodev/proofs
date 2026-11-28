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

hits1=hits3=0
pts=[(0,0,0,0),(1,0,0,0),(0,1,0,0),(0,0,1,0),
     (0,0,0,1),(1,0,0,1),(0,1,1,0),(2,-1,3,4)]
for p in range(5,150):
    if any(p%d==0 for d in range(2,isqrt(p)+1)):continue
    n=(p-1)//2
    Q={i*i%p for i in range(1,p)}
    def chi(i):
        return (1 if i%p in Q else -1) if i%p else 0
    L=chi(2)
    def ev(hi,x,y,z,w):
        return det([[x+chi(j-k+1)+chi(j)*y+chi(k)*z+chi(j)*chi(k)*w
                     for k in range(hi+1)] for j in range(hi+1)])
    if p%4==1:
        C=[[chi(j-k) for k in range(n+1)]for j in range(n+1)]
        A=-det(C)
        B=L*det([r[:-1] for r in C[:-1]])
        P=p*B-A
        Qb=B-A
        for x,y,z,w in pts:
            assert ev(n,x,y,z,w)==P*(w*(1-x)+(y+1)*(z+1))+p*(w*x-(y+1)*z+L*Qb*((1+w)*x-y*z)),(p,x,y,z,w)
        hits1+=1
    else:
        h=h_imag(p)
        ss=(-1)**((h-1)//2)
        for x,y,z,w in pts:
            assert ev(n,x,y,z,w)==1-p*L*x+w+y+(p*L*ss-1)*z+(p*L*(1+ss)-1)*(y*z-w*x),(p,x,y,z,w)
            assert ev(n-1,x,y,z,w)==x-L*(w+y-z+1)-ss*z+(1+ss-L)*(w*x-y*z),(p,x,y,z,w)
        hits3+=1
print(hits1,hits3,'primes through 149; all C4.7 and C4.8(ii) coefficient checks passed')
