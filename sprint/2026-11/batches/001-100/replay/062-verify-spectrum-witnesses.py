from itertools import combinations, permutations

# Numbers code edges {i,j}, i<j, by the bit at j(j-1)//2+i.
# Every named row: (pattern order, its edges, host order, positive mask, negative mask).
data = {
    "3K1":   (3, "",                   7, 237567, 131070),
    "K2+K1": (3, "01",                 5,     30,     75),
    "P3+K1": (4, "01 12",              5,     30,     75),
    "K3+K1": (4, "01 02 12",           6,   1214,   1259),
    "2K2":   (4, "01 23",              6,   1456,   1109),
    "P4":    (4, "01 12 23",           6,     86,   1100),
    "P5":    (5, "01 12 23 34",        6,     86,   1100),
    "T6":    (6, "01 12 23 34 25",     7,  35128,   3440),
    "paw":   (4, "01 02 12 03",        6,    235,   1460),
    "bull":  (5, "01 02 12 03 14",     7,   1467,  33887),
    "net":   (6, "01 02 12 03 14 25",  7,  35129,   3441),
}
def adj(n, mask):
    A = [[0]*n for _ in range(n)]
    for j in range(1,n):
        for i in range(j):
            A[i][j] = A[j][i] = (mask >> (j*(j-1)//2+i)) & 1
    return A

def traces(A):
    n = len(A)
    P = [[int(i==j) for j in range(n)] for i in range(n)]
    out = []
    for _ in range(n):
        P = [[sum(P[i][k]*A[k][j] for k in range(n))
              for j in range(n)] for i in range(n)]
        out.append(sum(P[i][i] for i in range(n)))
    return tuple(out)

def find_induced(A, k, E):
    for q in permutations(range(len(A)),k):
        if all(bool(A[q[i]][q[j]]) == ((i,j) in E)
               for i,j in combinations(range(k),2)):
            return q
    return None

for name,(k,edges,n,a,b) in data.items():
    E = {tuple(map(int,e)) for e in edges.split()}
    A,B = adj(n,a),adj(n,b)
    tr = traces(A)
    q = find_induced(A,k,E)
    assert tr == traces(B) and q is not None and find_induced(B,k,E) is None
    if name in {"2K2","P4","P5","T6","paw","bull","net"}:
        N = [{j for j in range(k) if tuple(sorted((i,j))) in E}
             for i in range(k)]
        assert len(set(map(frozenset,N))) == k
    print(name, tr, q)
