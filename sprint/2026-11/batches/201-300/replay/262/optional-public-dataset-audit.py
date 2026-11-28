from collections import Counter
from itertools import product
import json, tarfile, sys

def rank_one(A):
    r,c = divmod(next(i for i,x in enumerate(A) if x),3)
    return all(A[3*i+j] == A[3*i+c]*A[3*r+j]*A[3*r+c]
               for i,j in product(range(3),repeat=2))

def cyclic_support(i,j,k):
    return i%3==j//3 and j%3==k//3 and k%3==i//3

rank11, cover, n = Counter(), Counter(), 0
with tarfile.open(sys.argv[1], 'r|gz') as tf:
    for f in tf:
        if not f.name.endswith('_ZT.json'): continue
        d = json.load(tf.extractfile(f))
        S = list(zip(d['u'], d['v'], d['w']))
        n += 1
        for X,Y,Z in S:
            if all(rank_one(A) for A in (X,Y,Z)):
                rank11[sum(X[3*i+j]*Y[3*j+k]*Z[3*k+i]
                           for i,j,k in product(range(3),repeat=3))] += 1
            ix = [tuple(i for i,x in enumerate(A) if x) for A in (X,Y,Z)]
            if all(len(w)==1 for w in ix):
                i,j,k = (w[0] for w in ix)
                if cyclic_support(i,j,k):
                    cover[sum(bool(A[i] and B[j] and C[k]) for A,B,C in S)] += 1
assert n == 21585 and rank11 == {1:185415, 0:28, 2:5} and cover == {1:1573}
