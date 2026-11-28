from fractions import Fraction as F
t = F(23,4)
l, s = 22, 11

def solve_path(n, rhs):
    d, p = [t], [F(rhs(0))]
    for j in range(1,n):
        d.append(t - 1/d[-1])
        p.append(rhs(j) + p[-1]/d[-2])
    z = [F(0)]*n
    z[-1] = p[-1]/d[-1]
    for j in range(n-2,-1,-1):
        z[j] = (p[j] + z[j+1]) / d[j]
    return z

old = t - sum(solve_path(l, lambda j: 1))
assert old == F(55058228485,2279482472097676)
U = solve_path(l+s, lambda j: int(j < l))
V = solve_path(l+s, lambda j: int(j >= l-1))
X = sum(U[:l]) - t
Y = sum(V[:l])
Z = 2*sum(V[l-1:]) - t
D = (X + 2/t)*Z - 2*Y*Y
assert X > F(885577,10**8)
assert Z > F(43437821,10**8)
assert D > F(308297,10**8)
