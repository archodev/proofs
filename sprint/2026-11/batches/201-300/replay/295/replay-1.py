from functools import cache

def count_rooted(n, target):
    @cache
    def f(g):
        b = len(g)-1
        if b < n:
            return int(g == tuple(range(n)))
        h = list(g[:-1])
        if g[b] == b:
            return b*f(tuple(h))
        p = g.index(b)
        h[p] = g[b]
        ans = 0
        for r in range(b):
            if r != p:
                h[p], h[r] = h[r], h[p]
                ans += f(tuple(h))
                h[p], h[r] = h[r], h[p]
        return ans
    return f(tuple(target))

assert count_rooted(3, (1,2,0,4,5,6,7,3)) == 150
