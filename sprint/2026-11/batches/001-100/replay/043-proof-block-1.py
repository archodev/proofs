import sympy as S
a,c,d,t=S.symbols('a c d t')
def geom(poly,q):
    P=S.Poly(S.expand(poly),d)
    f=1/(1-t)
    z=0
    for i in range(P.degree()+1):
        z+=P.nth(i)*f.subs(t,q)
        f=t*S.diff(f,t)
    return S.factor(z)
def subst(P,x,y):return P.xreplace({a:x,c:y})
h=(a+2)*(2*a*c+6*a+c*c+13*c+24)
j=(a+1)*(2*a*c+4*a+c*c+3*c+8)
F=lambda r:2*(c*c+4*a*c+12*a-15)+r*(c+3)
G=lambda r:2*(c*c+4*a*c+8*a+2)+r*(c+2)
half=S.Rational(1,2);two3=S.Rational(2,3)
for P,sign in ((h,1),(j,-1),(F(32),1),(F(34),1),(G(6),-1),(G(10),-1)):
    lhs=geom(subst(P,a+sign*(1-d),c+sign*d),half)/3+geom(subst(P,a,c-sign*d),two3)/9
    assert S.expand(lhs-P)==0
assert geom(subst(h,-1-d,a+c+2+d),half)==geom(subst(h,a,-1-d),two3)==0
assert geom(subst(j,a+c+d,-1-d),half)==subst(j,-1,c)==0
for r in (32,34):
    assert geom(subst(F(r),a,-1-d),two3)==0
    assert S.expand(geom(subst(F(r),-1-d,a+c+2+d),half)/3
        -S.Rational(2,3)*(2*(a+c)**2+(r-4)*(a+c)+6*r-120))==0
for r in (6,10):
    assert geom(subst(G(r),a+c+d,-1-d),half)==0
    assert S.expand(subst(G(r),-1,c)/3-(2*c*c+(r-8)*c+2*r-12)/3)==0
assert S.expand(geom(subst(j,d,c-d-1),half)/6-(2*c*c+2*c)/3)==0
def integ(P,q):
    return geom(geom(P.subs(a,d),S.Rational(1,3)).subs(c,d),q)
one6=S.Rational(1,6)
assert integ(h,one6)==144 and integ(j,two3)==216
assert geom(h.subs({a:0,c:d}),one6)/144==S.Rational(56,125)
assert [integ(F(k),one6)/144 for k in (32,34)]==[S.Rational(134,125),S.Rational(144,125)]
assert [integ(G(k),two3)/216 for k in (6,10)]==[S.Rational(4,3),S.Rational(5,3)]
print('exact harmonic, residual, and geometric-average identities verified')
