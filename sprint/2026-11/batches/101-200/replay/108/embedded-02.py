def mex(seq):
    used=set(seq)
    return next(i for i in range(len(used)+1) if i not in used)

def run(S,U):
    F=[]; G=[]
    for x in range(U):
        allowed=[s for s in S if s<=x]
        F.append(mex(F[x-s] for s in allowed))
        G.append(mex([G[x-s] for s in allowed]+([F[x]] if x>0 else [])))
    return F,G

for a in range(1,8):
    for n in range(1,20):
        for t in range(3):
            s=(1,2*n,2*n+1) if t==0 else (1,2*n+1,2*n+(3 if t==1 else 5))
            M=s[-1]; norm=12*M; F,G=run(s,norm)
            S=tuple(a*v for v in s); U=norm*a; A,B=run(S,U)
            for x in range(len(B)):
                assert A[x]==F[x//a]
                assert B[x]==(G[x//a] if x%a==0 else F[x//a]^1)
            if t==0:
                pn=4*n
                T=4 if n==1 else 19 if n==2 else 6*n+5
                rev=4 if n==1 else 19 if n==2 else 6*n+5
                back=5 if n==1 else 20 if n==2 else 6*n+5
                if a==2 and n>=3:
                    L=12*n+9
                    word='3223'*(n-2)+'1001'+'1201'+'1001'*(n-2)+'3223'+'3023'
                    assert B[L:L+8*n]==list(map(int,word)),(a,n,t,''.join(map(str,B[L:L+8*n])),word)
            else:
                pn=2; T=M+1; rev=M+1
                back=M+2 if 2*s[1]==M+1 else s[1]+2
            pp=a*pn; start=a*(T-1)+1
            assert all(B[x]==B[x+pp] for x in range(start,U-pp))
            assert B[start-1] != B[start-1+pp],(a,n,t,start,pp)
            assert all(any(B[x]!=B[x+d] for x in range(start,start+pp)) for d in range(1,pp))
            assert max(x for x in range(U-max(S)) if B[x]!=mex(B[x+v] for v in S)) == a*(rev-1),(a,n,t,rev)
            assert max(x for x in range(U-max(S)) if B[x]!=mex(B[x-v] for v in S if v<=x)) == a*(back-1),(a,n,t,back)
print('All 399 finite source-scaling exact cross-checks passed.')
