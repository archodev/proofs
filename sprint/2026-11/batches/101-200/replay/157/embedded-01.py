from math import isqrt
p=1823
N=3*p
assert p>3 and all(p%d for d in range(2,isqrt(p)+1))
assert N%60==9 and N>69
m=p-1
half=m//2
squares={j*j%p for j in range(1,p)}
def chi(j):
    j%=p
    return 0 if not j else 1 if j in squares else -1
assert chi(5)==-1

# A dense polynomial modulo 3 is stored by increasing power.
def trim(a):
    while a and not a[-1]: a.pop()
    return a
def div(a,b):
    a=a[:]
    if len(a)<len(b): return [],a
    q=[0]*(len(a)-len(b)+1)
    for i in range(len(q)-1,-1,-1):
        t=a[i+len(b)-1]*b[-1]%3
        if t:
            q[i]=t
            for j,v in enumerate(b): a[i+j]=(a[i+j]-t*v)%3
    return trim(q),trim(a)
def minus_product(a,b,c):
    r=a+[0]*max(0,len(b)+len(c)-1-len(a))
    for i,u in enumerate(b):
        if u:
            for j,v in enumerate(c): r[i+j]=(r[i+j]-u*v)%3
    return trim(r)
def inverse_mod(a,b):
    r,s,t,u=b,a,[],[1]
    while s:
        q,rem=div(r,s)
        r,s,t,u=s,rem,u,minus_product(t,q,u)
    assert len(r)==1
    return [(x*r[0])%3 for x in t]+[0]*(len(b)-1-len(t))
def resultant(a,b):
    value=1
    while len(b)>1:
        _,r=div(a,b)
        if not r: return 0
        da,db,dr=len(a)-1,len(b)-1,len(r)-1
        value=value*pow(2,da*db,3)*pow(b[-1],da-dr,3)%3
        a,b=b,r
    return value*pow(b[0],len(a)-1,3)%3

# Full B_p modulo 3: the zero-coordinate and constant component
# have block [[0, -m],[1,0]]. The mean-zero multiplicative
# circulant is inverted using f+J/m, whose constant eigenvalue is 1.
g=5
powers=[pow(g,j,p) for j in range(m)]
assert len(set(powers))==m
assert sum(chi(1+5*j+5*j*j) for j in powers)==0
assert m%3==1
F=trim([(chi(1+5*j+5*j*j)+1)%3 for j in powers])
M=[2]+[0]*(m-1)+[1]
G=inverse_mod(F,M)
# Check the full inverse certificate by independent cyclic convolution.
check=[0]*m
for j,u in enumerate(F):
    if u:
        for k,v in enumerate(G): check[(j+k)%m]=(check[(j+k)%m]+u*v)%3
assert check==[1]+[0]*(m-1)
diag3=(G[0]-1)%3
off3=(G[half]-1)%3
sum3=(diag3+off3)%3
det_B3=resultant(M,F)  # the scalar 2x2 block has det m=1 mod 3
assert sum3==1 and det_B3

# Full B_p modulo p: monomial coefficient antidiagonal.
a=[chi(5)%p]
for j in range(m):
    am=a[j-1] if j else 0
    a.append((5*(half-j)*a[j]+(2*half-j+1)*am)*pow(5*(j+1),-1,p)%p)
assert all(a) and a[-1]==1
# Independently replay the coefficients by m/2 direct quadratic products.
cs=[1]
for _ in range(half):
    new=[0]*(len(cs)+2)
    for j,x in enumerate(cs):
        new[j]=(new[j]+5*x)%p
        new[j+1]=(new[j+1]+5*x)%p
        new[j+2]=(new[j+2]+x)%p
    cs=new
assert cs==a
sum_recip=sum(pow(a[j],-1,p) for j in range(2,m,2))%p
assert sum_recip==1662
sump=(2*sum_recip)%p
vand,fac=1,1
for j in range(1,p):
    fac=fac*j%p
    vand=vand*fac%p
det_Bp=((-1)**half)*vand*vand%p
for x in a: det_Bp=det_Bp*x%p
assert det_Bp

# 4 A_3^{-1}=[[0,2,2],[-2,-1,1],[-2,1,-1]].
# The deleted CRT triple adjugate of A_3 otimes B_p has
# det = (diag+offdiag)/8 in both fields.
vals=[]
for ell,detB,ds in [(3,det_B3,sum3),(p,det_Bp,sump)]:
    full=pow(-4,p,ell)*pow(detB,3,ell)%ell
    cmp=ds*pow(8,-1,ell)%ell
    val=full*cmp%ell
    assert val
    vals.append(val)
    print(ell,'local determinant',detB,'inverse complement',cmp,'truncated determinant',val)
symbol=1
for ell,x in zip((3,p),vals):
    symbol *= 1 if pow(x,(ell-1)//2,ell)==1 else -1
print('Jacobi symbol',symbol,'values',vals,'mod 3 and',p)
