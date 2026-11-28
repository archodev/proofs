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

pts=[(0,0,0,0),(1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1),
     (1,0,0,1),(0,1,1,0),(2,-1,3,4)]
count=0
for p in range(5,150):
    if any(p%d==0 for d in range(2,isqrt(p)+1)):continue
    n=(p-1)//2
    QR={i*i%p for i in range(1,p)}
    def chi(i):
        return (1 if i%p in QR else -1) if i%p else 0
    L=chi(2)
    def evaluate(x,y,z,w):
        return det([[x+chi(j-k)+chi(j)*y+chi(k)*z+chi(j*k)*w
                     for k in range(n-1)] for j in range(n-1)])
    if p%4==1:
        C=[[chi(j-k) for k in range(n+1)]for j in range(n+1)]
        A=-det(C)
        B=L*det([r[:-1] for r in C[:-1]])
        assert A*A-p*B*B==-1
        for x,y,z,w in pts:
            assert evaluate(x,y,z,w)==L*(2*A-p*B)*x+(A-2*B)*((1+y)*(1+z)-w*x),(p,x,y,z,w)
    else:
        for x,y,z,w in pts:
            assert evaluate(x,y,z,w)==w*x+(1+y)*(1-z),(p,x,y,z,w)
    count+=1
print(count,'primes through 149; all C3.3 exact checks passed')
