for k in range(1, 7):
    N = (3**k+1)//2
    p = [3**i for i in range(k)]
    c = [-1] + [next(i for i,a in enumerate(p)
                      if N < 3*((a*d)%N) < 2*N)
                 for d in range(1,N)]
    for d in range(1,N):
        assert c[d] == c[N-d]
        a = p[c[d]]
        lab = lambda x: (3*(a*(2*x+1)%(2*N)))//(2*N)
        assert all(lab(x) != lab((x+d)%N) for x in range(N))
    for a in range(1,N):
        for b in range(1,N):
            d = (a+b)%N
            assert not d or len({c[a],c[b],c[d]}) > 1
