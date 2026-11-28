from math import gcd,isqrt

def is_square(x):
    return isqrt(x)**2 == x

def fundamental(M):
    assert not is_square(M)
    r=isqrt(M)
    m,d,a=0,1,r
    p,q,pp,qq=1,0,0,1
    while True:
        p,pp=a*p+pp,p
        q,qq=a*q+qq,q
        if p*p-M*q*q==1: return p,q
        m=d*a-m
        d=(M-m*m)//d
        a=(r+m)//d

def mul(M,x,y):
    return (x[0]*y[0]+M*x[1]*y[1],x[0]*y[1]+x[1]*y[0])

def power(M,u,n):
    x=(1,0)
    while n:
        if n&1: x=mul(M,x,u)
        u=mul(M,u,u)
        n>>=1
    return x

def pell_walk(g,h,x,y):
    r,s=isqrt(x*x+y*y),isqrt((x-g)**2+(y-h)**2)
    assert x*x+y*y==r*r and (x-g)**2+(y-h)**2==s*s
    k,L,V=r-s,r+s,2*(g*y-h*x)
    D=g*g+h*h
    m=2*D
    M=D-k*k
    assert M>0 and not is_square(M)
    assert V*V-M*L*L==-M*D
    a,b=fundamental(M)
    v0,l0=V%m,L%m
    v1,l1=v0,l0
    count=0
    while True:
        v1,l1=(v1*a+l1*b*M)%m,(v1*b+l1*a)%m
        count+=1
        if (v1,l1)==(v0,l0): break
    u=power(M,(a,b),count)
    for _ in range(9):
        V,L=mul(M,(V,L),u)
        nx,ny=D*g+k*L*g-V*h,D*h+k*L*h+V*g
        assert nx%m==0 and ny%m==0 and (L+k)%2==0
        X,Y=nx//m,ny//m
        r,s=(L+k)//2,(L-k)//2
        assert r>0 and s>0
        assert X*X+Y*Y==r*r and (X-g)**2+(Y-h)**2==s*s
        if X not in (0,g) and Y not in (0,h):
            return X,Y,r,s
    raise AssertionError((g,h,x,y))

def odd_prime(n):
    return next((i for i in range(3,n+1,2) if n%i==0),None)

def target(g,h):
    if g==0: return None
    if h==0:
        if g<3: return None
        n=g
        while n%2==0 and n!=4: n//=2
        scale=g//n
        if n==4: X,Y=9,12
        else: X,Y=(2*n-1)*(n+1)//2,n*(n*n-1)
        return pell_walk(g,h,scale*X,scale*Y)
    if not is_square(2*g*h): return pell_walk(g,h,g,0)
    scale=gcd(g,h)
    g,h=g//scale,h//scale
    swap=False
    if h%2==0: g,h=h,g; swap=True
    p,q=isqrt(h),isqrt(g//2)
    assert p*p==h and 2*q*q==g
    if p>1:
       d=odd_prime(p)
    else:
       g,h=h,g
       swap=not swap
       if q==1:
           if scale==1: return None
           g,h=g*scale,h*scale
           scale=1
           d=2
       else:
           ell=odd_prime(q)
           d=2*ell if ell else 4
    start=g+(h*h//d-d)//2
    X,Y,r,s=pell_walk(g,h,start,0)
    if swap:X,Y=Y,X
    return scale*X,scale*Y,scale*r,scale*s

def main(n):
    count=0
    maximum_bits=0
    for g in range(n+1):
        for h in range(g+1):
            w=target(g,h)
            if not w:
                assert (g,h) in [(0,0),(1,0),(2,0),(2,1)]
                continue
            count+=1
            x,y,r,s=w
            assert x not in (0,g) and y not in (0,h)
            assert x*x+y*y==r*r and (x-g)**2+(y-h)**2==s*s
            maximum_bits=max(maximum_bits,r.bit_length(),s.bit_length())
    print('certified two-hop outputs',count,'max length bits',maximum_bits)
    x,y,r,s=-441,-112,455,458
    assert x*x+y*y==r*r and (x-1)**2+(y-8)**2==s*s
    print('explicit example',(x,y),(r,s))
if __name__=='__main__': main(28)
