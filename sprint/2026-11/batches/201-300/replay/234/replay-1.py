from itertools import product

# Flattened 2 x 2 matrices in row-major order, over F_2.
I = (1, 0, 0, 1)
J = (0, 1, 1, 0)
S = tuple(product((-1, 0, 1), repeat=2))
def mul(A, B):
    return tuple((A[2*i]*B[j]) ^ (A[2*i+1]*B[2+j])
                 for i in range(2) for j in range(2))
def tr(A):
    return A[0], A[2], A[1], A[3]
def cmp(a,b):
    return (a>b)-(a<b)
def up(c,b,d):
    return cmp(b,d) if b!=d else c

def fib_support(n):
    if n==0:
        return 1
    q=[1,2]
    while q[-1]<=n:
        q.append(q[-1]+q[-2])
    L=len(q)-2
    d=[0]*(L+4)
    z=n
    for k in range(L,-1,-1):
        if q[k]<=z:
            d[k]=1
            z-=q[k]
    assert z==0
    low=[0]*(L+3)
    for k in range(L+2):
        low[k+1]=low[k]+(q[k] if k<=L else 0)*d[k]

    D = [None]*(L+3)
    for k in range(L,L+3):
        D[k]={key:I for key in S}
    for k in range(L-1,0,-1):
        T={}
        for sx,sy in S:
            x0=up(up(sx,0,d[k]),0,d[k+1])
            x1=up(up(sx,0,d[k]),1,d[k+1])
            y0=up(up(sy,0,d[k]),0,d[k+1])
            y1=up(up(sy,0,d[k]),1,d[k+1])
            px=(L>=k+2 or x1<=0)
            py=(L>=k+2 or y1<=0)
            if px and py:
                X=D[k+2][x0,y1]
                Y=D[k+3][up(x1,0,d[k+2]),up(y1,0,d[k+2])]
                Z=D[k+2][x1,y0]
                C=mul(mul(mul(mul(X,J),tr(Y)),J),Z)
                T[sx,sy]=(C[0],C[1],C[2],C[3]^C[0])
            elif px:
                T[sx,sy]=(0,1,0,0)
            elif py:
                T[sx,sy]=(0,0,1,0)
            else:
                T[sx,sy]=I
        D[k]=T
    if D[1] is None:
        D[1]={key:I for key in S}

    # The backbone's left vertices have row-bit j%2 and right vertices
    # have row-bit 1-j%2. Pairs are (Fibonacci index, row-bit).
    path=[(j,j%2) for j in range(L,-1,-1)] + [(j,1-j%2) for j in range(L+1)]
    out=None
    for (j,firstrow),(h,secondrow) in zip(path,path[1:]):
        assert firstrow!=secondrow
        k=1 if j==h==0 else max(j,h)+1
        x,y=(q[j],q[h]) if firstrow else (q[h],q[j])
        block=D[k][cmp(x,low[k]),cmp(y,low[k])]
        if not firstrow:
            block=tr(block)
        out=block if out is None else mul(mul(out,J),block)
    return out[3]

def direct(n):
    f=[1,2]
    while f[-1]<=2*n:
        f.append(sum(f[-2:]))
    basis={}
    for i in range(1,n+1):
        a=sum(1<<(j-i-1) for j in f if 1<=j-i<=n)
        while a:
            k=a.bit_length()
            if k not in basis:
                basis[k]=a
                break
            a^=basis[k]
        if not a:
            return 0
    return 1

from collections import deque
from itertools import product

S=tuple(product((-1,0,1),repeat=2))
UNIF=(I,)*9
def at(D,x,y):
    return D[(x+1)*3+y+1]
def mv(M,v):
    return (M[0]*v[0]^M[1]*v[1], M[2]*v[0]^M[3]*v[1])
def update(D2,D3,b,b1,b2,deep):
    T=[]
    for sx,sy in S:
        x0=up(up(sx,0,b),0,b1)
        x1=up(up(sx,0,b),1,b1)
        y0=up(up(sy,0,b),0,b1)
        y1=up(up(sy,0,b),1,b1)
        px=(deep or x1<=0)
        py=(deep or y1<=0)
        if px and py:
            X=at(D2,x0,y1)
            Y=at(D3,up(x1,0,b2),up(y1,0,b2))
            Z=at(D2,x1,y0)
            C=mul(mul(mul(mul(X,J),tr(Y)),J),Z)
            V=(C[0],C[1],C[2],C[3]^C[0])
        elif px:V=(0,1,0,0)
        elif py:V=(0,0,1,0)
        else:V=I
        T.append(V)
    return tuple(T)
def trans(S,b):
    if S is None:return None
    r,b1,b2,D1,D2,D3,v0,v1=S
    if b and b1 or not b and not r:return None
    nextD=update(D2,D3,b,b1,b2,r>=2)
    V=[]
    for z in (0,1):
        v=(v0,v1)[b or z]
        if r:
            csmall=-1 if b1 else up(-z,1,b)
            cbig=up(-(b or z),1,b1)
            E=at(D2,csmall,cbig)
            v=mv(E,tuple(reversed(v)))
        V.append(v)
    return min(r+1,2),b,b1,nextD,D1,D2,*V
def accept(S):
    if S is None:return 0
    r,b,b1,D0,D1,D2,v0,v1=S
    if not r:return 0
    C=at(D1,1-b,1-b)
    x,y=reversed(v0)
    assert C[1]==C[2]
    return x*C[0]^y*C[3]

START=(0,0,0,UNIF,UNIF,UNIF,(1,0),(1,0))
def zeck(n):
    q=[1,2]
    while q[-1]<=n:q.append(sum(q[-2:]))
    w=''
    for x in q[-2::-1]:
        if x<=n:n-=x;w+='1'
        else:w+='0'
    return w
def try_word(w):
    s=START
    for b in w:s=trans(s,int(b))
    return accept(s)
def main():
    for n in range(1,10001):
        assert try_word(zeck(n))==fib_support(n),(n,zeck(n),try_word(zeck(n)),fib_support(n))
    print('stream matches numeric to 10000',flush=True)
    L=[START];odes={START:0};T=[];A=[]
    for s in L:
        if len(L)>100000:
            print('too many',len(L));return
        to=[]
        for b in (0,1):
            q=trans(s,b)
            if q not in odes:odes[q]=len(L);L.append(q)
            to.append(odes[q])
        T.append(tuple(to));A.append(accept(s))
    print('reachable',len(L))
    Part=A[:]
    while True:
        pd={}
        NewPart=[]
        for i,(x,y) in enumerate(T):
            k=(Part[i],Part[x],Part[y])
            NewPart.append(pd.setdefault(k,len(pd)))
        if NewPart==Part:break
        Part=NewPart
    print('classes',len(pd))
    W={}
    for i,(x,y) in enumerate(T):W[Part[i]]=Part[x],Part[y],bool(A[i])
    for id,(x,y,a) in sorted(W.items()):print(id,x,y,int(a))

if __name__=='__main__':
    main()
