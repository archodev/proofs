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

pts=[(0,1,0,0),(0,0,1,0),(0,0,0,1),(1,0,0,1),(0,1,1,0),(3,-2,4,5)]
count=0
for p in range(5,150):
    if any(p%d==0 for d in range(2,isqrt(p)+1)):continue
    n=(p-1)//2
    rho=(-1)**n
    Q={i*i%p for i in range(1,p)}
    def chi(i):
        i%=p
        return (1 if i in Q else -1) if i else 0
    u=[chi(i) for i in range(n+1)]
    A=[[chi(j+k+1) for k in range(n+1)]for j in range(n+1)]
    def evaluate(x,y,z,w):
        return det([[a+x+u[j]*y+u[k]*z+u[j]*u[k]*w
            for k,a in enumerate(row)] for j,row in enumerate(A)])
    D=evaluate(0,0,0,0)
    E=evaluate(1,0,0,0)-D
    c2=rho*(2-p)
    for x,y,z,w in pts:
        assert 2*evaluate(x,y,z,w)==2*D*(1+y+z)+2*E*x+c2*D*w+(c2*E-2*D)*(x*w-y*z),(p,x,y,z,w)
    count+=1
print(count,'primes through 149; all exact coefficient checks passed')
