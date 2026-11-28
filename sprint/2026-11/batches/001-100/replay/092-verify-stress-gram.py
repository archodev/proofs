from itertools import combinations
from sympy import Matrix, zeros, sqrt, simplify, eye, Rational

def replay(A, T, target, square=None):
    n = A.rows
    assert A == A.T
    T = {tuple(sorted(e)) for e in T}
    pairs = list(combinations(range(n), 2))
    assert set((i,j) for i,j in pairs if simplify(A[i,j]) == 0) == T
    columns = []
    for i, j in sorted(T):
        S = zeros(n)
        S[i,j] = S[j,i] = 1
        C = A*S-S*A
        columns.append([C[a,b] for a,b in pairs])
    J = Matrix(columns).T
    assert simplify((J.T*J).det() - target) == 0
    assert target > 0
    if square is not None:
        assert (A*A-square*eye(n)).applyfunc(simplify) == zeros(n)
    print(n, sorted(T), target)

t = sqrt(6)
L = Matrix([[3,2,t],[2,0,-2*t],[t,-2*t,1]])
B = Matrix([[3,2,0],[2,0,0],[0,0,-1]])
A = L.row_join(B).col_join(B.row_join(-L))
replay(A, [(0,5),(1,4),(1,5),(2,3),(2,4)], 135266304, 32)

t = sqrt(2)
p, m = 3*t/2+2, 3*t/2-2
A = Matrix([[-1,1,p,m,2*t,3,0],[1,-1,m,p,-2*t,3,0],
            [p,m,-1,1,2*t,0,3],[m,p,1,-1,-2*t,0,3],
            [2*t,-2*t,2*t,-2*t,-2,0,0],[3,3,0,0,0,0,-3*t],
            [0,0,3,3,0,-3*t,0]])
replay(A, [(0,6),(1,6),(2,5),(3,5),(4,5),(4,6)], 54177693696, 36)

t = sqrt(6)
p, m = (3+t)/2, (3-t)/2
A = Matrix([[0,-3,3,-3,3,0,0,0],[-3,p,-m,-p,m,t,0,t],[3,-m,p,m,-p,t,0,t],
            [-3,-p,m,p,-m,0,t,t],[3,m,-p,-m,p,0,t,t],
            [0,t,t,0,0,-2-t,-2+t,2],[0,0,0,t,t,-2+t,-2-t,2],[0,t,t,t,t,2,2,-2]])
replay(A, [(0,5),(0,6),(0,7),(1,6),(2,6),(3,5),(4,5)],
       2972033482752*sqrt(6)+10030613004288, 36)

E = [eye(6)[:, i] for i in range(6)]
U = Matrix.hstack(E[0],(E[1]+E[2])/sqrt(2),(E[3]+E[4])/sqrt(2),E[5],
                 (E[1]-E[2])/sqrt(2),(E[3]-E[4])/sqrt(2))
p, v = Matrix([1,0,1,0]), sqrt(6)*Matrix([0,1,1,1])/3
P = p*p.T-v*v.T
Q = Matrix([[sqrt(26)/3,Rational(2,3)],[Rational(2,3),-sqrt(26)/3]])
A = (U*Matrix.diag(P,Q)*U.T).applyfunc(simplify)
replay(A, [(0,1),(0,2),(0,5),(1,3),(2,4)], (234016-36920*sqrt(26))/81)
x = A.charpoly().as_expr()
z = A.charpoly().gen
assert simplify(x-z**2*(z*z-Rational(10,3))**2)==0
