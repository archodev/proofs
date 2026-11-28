from fractions import Fraction as F
from math import isqrt
P = [(-12,3),(-7,-4),(-5,-2),(4,-6),(6,1),(10,-2),(12,-4)]
B = 10**10
def floor_dist(i, j):
    s = sum((x-y)**2 for x,y in zip(P[i],P[j]))
    return F(isqrt(s*B*B),B)
def inv(K):
    n = len(K)
    R = [list(row)+[F(i==j) for j in range(n)] for i,row in enumerate(K)]
    for i in range(n):
        k = next(j for j in range(i,n) if R[j][i])
        R[k],R[i]=R[i],R[k]
        a = R[i][i]
        R[i] = [x/a for x in R[i]]
        for j in range(n):
            if i!=j:
                b=R[j][i]
                R[j] = [x-b*y for x,y in zip(R[j],R[i])]
    return [row[n:] for row in R]
def fmt(x,prec=10**6):
    return int(x*prec//1)/prec
def table(S):
    m = len(S)
    K0 = [[floor_dist(i,j) for j in S]+[F(-1)] for i in S]+[[F(1)]*m+[F(0)]]
    C=inv(K0)
    x0=[row[-1] for row in C]
    Cnorm=max(sum(abs(t) for t in row) for row in C)
    r=Cnorm*F(m-1,B)
    assert r<1
    e=r*max(map(abs,x0))/(1-r)
    print('size / normC / err:',m,fmt(Cnorm),float(e))
    lows=[z-e for z in x0];highs=[z+e for z in x0]
    print('all weights + lambda:',[(fmt(a),-fmt(-b)) for a,b in zip(lows,highs)])
    return lows,highs
I=list(range(7)); S=[i for i in I if i!=2]
lo,hi=table(I)
assert hi[5]<F(-272,10**6)
lo,hi=table(S)
assert min(lo[:-1])>0
assert lo[S.index(5)]>F(1593,10**6)
Pup=sum((floor_dist(2,j)+F(1,B))*hi[k] for k,j in enumerate(S))
print('nonactive potential upper vs active lambda lower',-fmt(-Pup),fmt(lo[-1]))
assert Pup<F(11983,1000)<F(12638,1000)<lo[-1]
