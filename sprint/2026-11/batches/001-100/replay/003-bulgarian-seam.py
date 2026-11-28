from collections import Counter
from functools import lru_cache
import itertools,sys

def period_polynomials(word):
    p=len(word)
    b=tuple(map(int,word))
    u=lambda j:b[j%p]-j
    for j in range(p):
        if u(j-1)>u(j)>u(j+1) and u(j-1)-u(j+1)>=3:
            break
    else:raise ValueError("no seam")
    e=u(j)
    def add_shift(P,Q):
        for k,v in enumerate(Q):
            P[k+1]+=v
    @lru_cache(None)
    def fin(M,last):
        result=[1]+[0]*len(M)
        for i,v in enumerate(M):
            if (i and v==M[i-1]) or (last is not None and v<last-2):continue
            add_shift(result,fin(M[:i]+M[i+1:],v))
        return tuple(result)
    def piece(M,last,low):
        @lru_cache(None)
        def rec(M,last):
            A=[1]+[0]*len(M)
            B=[0]*(len(M)+2)
            if low>=last-2:add_shift(B,fin(M,None))
            for i,v in enumerate(M):
                if (i and v==M[i-1]) or v<last-2:continue
                a,b=rec(M[:i]+M[i+1:],v);add_shift(A,a);add_shift(B,b)
            return tuple(A),tuple(B)
        return rec(M,last)
    A,B=piece(tuple(u(z)for z in range(j+1,j+p)),e,e-p)
    phases=[]
    for t in range(p):
        z=next(z for z in range(t,t+p)if (z-j)%p==0)
        phases.append(piece(tuple(u(i)for i in range(t,z)),u(t-1),u(z)))
    return A,B,phases

def predict(word,N):
    A,B,phases=period_polynomials(word)
    G=[]
    for j in range(N):
        G.append((A[j]if j<len(A)else 0)+sum(B[i]*G[j-i]for i in range(1,min(len(B),j+1))))
    steps=[]
    for j in range(N):
        steps.append(sum((a[j]if j<len(a)else 0)+sum(b[i]*G[j-i]for i in range(1,min(len(b),j+1)))for a,b in phases))
    return [steps[j]-(steps[j-1]if j else 0)for j in range(N)]

def reverse_finite(word,N):
    p=len(word);L=p*(2*N//p+2)
    b=tuple(map(int,word))
    roots={tuple(v for i in range(L)if(v:=L-1-i+b[(t+i)%p])>0)for t in range(p)}
    assert len(roots)==p
    cur=roots
    out=[len(cur)]
    for _ in range(1,N):
        q=set()
        for lam in cur:
            m=len(lam)
            for i,v in enumerate(lam):
                if v<m-1:break
                if i and v==lam[i-1]:continue
                nex=tuple(w+1 for w in lam[:i]+lam[i+1:])+(1,)*(v-m+1)
                if nex not in roots:q.add(nex)
        cur=q
        out.append(len(cur))
    return out

def dual(word):
    return ''.join(str(1-int(a))for a in word[::-1])

def words(p):
    for letters in itertools.product('01',repeat=p):
        w=''.join(letters)
        rot={w[i:]+w[:i]for i in range(p)}
        if w==min(rot)and len(rot)==p:yield w
if __name__=='__main__':
    for w in ['100','1110','0001001011','0010110111','1010101','000111010']:
        A,B,_=period_polynomials(w);co=predict(w,11)
        assert co==reverse_finite(w,11),w
        print(w,B,co)
    for p in range(3,int(sys.argv[1])+1):
        checked=0
        for w in words(p):
            B=period_polynomials(w)[1]
            assert B==period_polynomials(dual(w))[1],w
            if p<=9:assert predict(w,9)==reverse_finite(w,9),w
            checked+=1
        print("size",p,"primitive rotational classes verified",checked,flush=True)
