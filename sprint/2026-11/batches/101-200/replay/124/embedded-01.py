import sympy as S
from sympy.polys.rings import ring
from sympy.polys.domains import QQ

base, x, y, z, w = ring("x,y,z,w", QQ)
K = base.to_field()
x, y, z, w = map(K, (x,y,z,w))
R, h = ring("h", K)
U = (x,y,z,w)
m = (1,2,2,3)
D = S.prod(h+u+j for u,mi in zip(U,m) for j in range(mi))
p = S.prod(h+u+mi-1 for u,mi in zip(U,m))
q = S.prod(h+1-u for u in U)
N = (h+1-x)*(h+2-x)*(h+1-y)*(h+1-z)
B = (sum(U)-3)*(sum(U)-2)
C = (1-w-x)*(y+z-1)*(w+y-1)*(w+y)*(w+z-1)*(w+z)
rem = 4*C*(2*h+3)*N-8*B*h*D
V = R.zero
for j in range(6,-1,-1):
    col = q*(h+1)**j - p*h**j
    f = rem[(j+3,)] / col[(j+3,)]
    assert f.denom == base.one
    rem -= col*f
    V += f*h**j
assert not rem

T,h,x,y,z,w = ring("h,x,y,z,w",QQ)
vg = T.from_expr(V.as_expr())
inputs = (h,x,y,z,w)
reflection = ((h+w+x+y)/2-1,(h-w+x-y)/2+1,(h-w-x+y)/2+1,
              (-h+w+x+y)/2+z-1,(h+w-x-y)/2+1)
assert vg.compose(list(zip(inputs,reflection))) == vg

# n=1, s=0, a=r−2E, b=r, c=0, d=r−E, e=E.
r,E = x,y
a,b,c,d,e = r-2*E,r,T.zero,r-E,E
h0 = (a+2*e+S.Rational(3,2))/2
cl = (e+S.Rational(3,2),a-b+e+S.Rational(3,2),a-c+e+2,a-d+e+2)
P = vg.compose(list(zip(inputs,(h0,*(o-h0 for o in cl)))))
den = 4*(1-E/2-S.Rational(1,4))*(1-r+E)*(1+r+E)*(1+E-S.Rational(1,2))*(1-2*E)*(2+r-E)*(1+r-E)*(2-r-E)*(1-r-E)
test = P-den*(40-29*E+(471*E**2+131*r**2)/2)
assert den[(0,0,0,0,0)] != 0
assert all(sum(mon) >= 3 for mon in test)

a,b,c,d,n = S.symbols("a b c d n")
P3 = (4*a**3-2*a**2*(1+3*b+2*c-6*d)
      +2*d*(b+2*b**2+c+3*b*c-d-3*b*d-2*c*d+2*d**2)
      +a*(b+2*b**2+2*c+4*b*c-4*d-14*b*d-8*c*d+12*d**2)
      +(18*a**2-a*(5+18*b+12*c-38*d)
        +2*(b+2*b**2+c+3*b*c-3*d-10*b*d-7*c*d+9*d**2))*n
      +2*(-2+14*a-7*b-5*c+14*d)*n**2+14*n**3)
assert S.expand(P3.subs({a:2*c-a,b:b+2*c-2*a,d:a+d-c},simultaneous=True)-P3)==0
print("exact Gosper recurrence, S1 and S3 reflections, and S1 low-degree certificate passed")
