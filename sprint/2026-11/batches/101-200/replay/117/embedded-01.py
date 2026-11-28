from collections import Counter
from functools import lru_cache
from itertools import combinations

def partitions(n, cap=None):
    if not n:
        yield ()
    else:
        for a in range(min(n, n if cap is None else cap),0,-1):
            for tail in partitions(n-a,a):
                yield (a,)+tail

def ferrers(p):
    return {(i,j) for i,row in enumerate(p) for j in range(row)}

def local_dim(p):
    m=Counter(p);sizes=sorted(m,reverse=True)+[0]
    return len(m)+1-min((m[a]==1)+(a-b==1) for a,b in zip(sizes,sizes[1:]))

def triangular(k): return k*(k+1)//2

def frame_dist(p):
    cells=len(ferrers(p))
    return min(sum(p[2:]), sum(max(0,a-2) for a in p), cells-(p[0]+len(p)-1))

def exact_finite_jumps():
    result=[]
    for n in range(2,16):
        ps=list(partitions(n))
        shapes=[ferrers(p) for p in ps]
        neighbors=[0]*len(ps)
        edges=[]
        for i,j in combinations(range(len(ps)),2):
            if len(shapes[i]^shapes[j])==2:
                edges.append((i,j)); neighbors[i]|=1<<j; neighbors[j]|=1<<i

        @lru_cache(None)
        def omega(S):
            if S==0:return 0
            lo=S&-S; v=lo.bit_length()-1; R=S^lo
            return max(omega(R),1+omega(R&neighbors[v]))

        d=[omega(N) for N in neighbors]
        assert d==[local_dim(p) for p in ps]
        actual=max(abs(d[i]-d[j]) for i,j in edges)
        result.append(actual)
    assert result==[0,0,1,1,1,1,1,1,1,2,1,1,2,2]
    print('Raw Ferrers neighborhoods and exact cliques:',result)

def distance_and_boundary_checks():
    instances=0
    for n in range(4,32):
        observed={}
        for p in partitions(n):
            a=local_dim(p);distance=frame_dist(p)
            observed[a]=min(observed.get(a,n),distance)
        for R in range(2,99):
            if n<1+triangular(R):break
            l=(R+n-triangular(R),)+tuple(range(R-1,0,-1))
            m=(l[0]+1,)+l[1:-1]
            assert len(ferrers(l)^ferrers(m))==2
            assert (local_dim(l),local_dim(m))==(R,R-1)
            assert observed[R]==frame_dist(l)==triangular(R-2)
            assert frame_dist(m)==max(0,triangular(R-2)-1)
            instances+=1
    print('Exact layer/distance/witness checks:',instances)

if __name__=='__main__':
    exact_finite_jumps()
    distance_and_boundary_checks()
