from math import comb
A = [[1]]
for d in range(1,5):
    a = [0]*(d+1)
    for i in range(1,d+1):
        for j,val in enumerate(A[d-i]):
            for k in range(i+1):
                a[j+k] += (-1)**(i+1)*comb(d,i)*val
    A.append(a)
assert A[2:]==[[1,3,1],[1,7,7,1],[1,15,33,15,1]]
def cp(a,b,k):
    return sum(x*b[k-i] for i,x in enumerate(a) if 0<=k-i<len(b))
def s33(a,b):
    return cp(a,b,3)-cp(a,b,2)
assert (s33(A[3],A[3]),s33(A[2],A[4])) == (37,50)
assert 37*comb(78,3)**2-50*comb(78,2)*comb(78,4)==-38076038
