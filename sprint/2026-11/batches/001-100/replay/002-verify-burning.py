from itertools import combinations

n,m,T=4,24,9
V={(i,h) for i in range(1,n+1) for h in range(m)}
C=[(2,0),(2,16),(4,13),(1,13),(3,12),(3,20),(1,21),(4,21),(4,23)]

def distance(x,y):
    i,h=x
    j,k=y
    return abs(h-k) if i==j else h+abs(i-j)+k

balls=[{v for v in V if distance(c,v)<=T-i}
       for i,c in enumerate(C,1)]
assert set.union(*balls)==V
assert sum(map(len,balls))==len(V)==96
assert all(distance(C[i],C[j])>=j-i
           for i,j in combinations(range(T),2))

def greedy(T,S):
    d=sorted((max(0,m-T+abs(i-S)) for i in range(1,n+1)),reverse=True)
    for r in range(T-2,-1,-1):
        d[0]=max(0,d[0]-(2*r+1))
        d.sort(reverse=True)
    return tuple(d)

assert [greedy(9,S) for S in range(1,5)]==[
    (2,1,0,0),(1,0,0,0),(1,0,0,0),(2,1,0,0)]
assert [greedy(10,S) for S in range(1,5)]==[(0,0,0,0)]*4
assert 8**2+(n-2)*(8-1)<len(V)
print("96 vertices; b=9; all four greedy starts need 10 rounds")
