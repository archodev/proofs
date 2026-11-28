from itertools import combinations
from sympy import Matrix, eye
V = Matrix([[6,-12,3,3,3],[-3,6,6,6,6],[10,5,-20,-5,25],
            [10,5,25,10,-35],[10,5,-5,-5,10]])
W = Matrix([[6,-3,6,6,6],[-12,6,3,3,3],[5,10,-20,-5,25],
            [5,10,25,10,-35],[5,10,-5,-5,10]])
assert V*W == 225*eye(5)
assert all(V.extract(s,s).det() == W.extract(s,s).det()
           for k in range(6) for s in combinations(range(5),k))
assert all(x != 0 for x in V)
