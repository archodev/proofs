def mex(seq):
    used=set(seq)
    return next(i for i in range(len(used)+1) if i not in used)

def ordinary(b,k):
    return 2*((k//b)%2)+(k%2)

def stable(b,k):
    n=b//2
    E="3012"+"10"*(n-2)
    O="12303"+"23"*(n-3)+"2"
    return int((E+O)[k%(2*b)])

def actual_word(b,k):
    if b in (2,4):
        w,p=("0214","3012") if b==2 else ("0210140230130130124","23010123")
        return int(w[k] if k<len(w) else p[(k-len(w))%len(p)])
    q,r=divmod(k,b)
    n=b//2
    W=["02"+"10"*(n-1), "140"+"23"*(n-2)+"2", "3013"+"10"*(n-2),
       "12304"+"23"*(n-3)+"2"]
    return int(W[q][r]) if q<4 else stable(b,k)

for b in (2,4,6,8,10):
    S=(1,b,b+1)
    F=lambda k: ordinary(b,k)
    G=lambda k: actual_word(b,k)
    stop={2:4+4+3,4:19+8+5}.get(b,8*b)
    failminus=[];failplus=[]
    for k in range(stop):
        allowed=[s for s in S if s<=k]
        assert F(k)==mex(F(k-s) for s in allowed)==mex(F(k+s) for s in S)
        prev=[G(k-s) for s in allowed]
        assert G(k)==mex(prev+([F(k)] if k>0 else []))
        if G(k)!=mex(prev):
            failminus.append(k)
        if G(k)!=mex(G(k+s) for s in S):
            failplus.append(k)
    expected={
        2:([1,3,4],[1,3]),
        4:([1,2,5,14,18,19],[5,7,8,11,13,14,18]),
    }.get(b,([1,2,b+1,2*b+4,3*b+4],[b+1,b+3,2*b+3,3*b+4]))
    assert (failminus,failplus)==expected
    if b>=6:
        for k in range(2*b):
            z=stable(b,k)
            for sgn in (-1,1):
                assert {stable(b,k+sgn*s) for s in S}==set(range(4))-{z}
print("All exact representative and finite-window checks passed.")
