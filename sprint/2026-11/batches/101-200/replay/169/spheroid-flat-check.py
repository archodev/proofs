"""Certified strict gap for every oblate 0<c<=53/100, Python integers/rationals."""
from fractions import Fraction as F
from math import isqrt
N=256; Q=1<<42; c=F(53,100)
def sqrthi(x):
    assert x>=0
    return isqrt(x.numerator*Q*Q//x.denominator)+1
m=0
for i in range(N+1):
    t=F(i,N); r=2*t/(1+t*t); z=c*(1-t*t)/(1+t*t); a=1+r*r+z*z
    total=0
    for j in range(N):
        s=F(2*j+1,2*N)
        b=2*r*(1-s*s)/(1+s*s)
        # Round the integral value upwards again, denominator Q.
        v=F(sqrthi(a-b)+sqrthi(a+b),1+s*s)
        total+=-((-v.numerator)//v.denominator)
    m=max(m,total)
# Lipschitz 8 for integrand in s, Lipschitz 2 for physical target in t.
Ubound=F(100,157)*(F(m,Q*N)+F(2,N))+F(1,N)
assert Ubound<F(257,200)
rimlo=F(14,11)  # pi < 22/7
Mpupper=2*Ubound-rimlo
# Signed trial mass 4/3 uniformly on rim, mass -1/6 at each pole.
def Ilower(c):
    return F(16,9)*rimlo-F(8,9)*F(sqrthi(1+c*c),Q)+c/9
assert min(Ilower(F(0)),Ilower(c))>Mpupper
print("PASS: strict gap for all 0<c<=53/100")
