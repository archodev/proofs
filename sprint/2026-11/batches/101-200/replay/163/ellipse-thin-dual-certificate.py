"""Exact polynomial-sqrt certificate for a finite parabolic dual witness."""
from math import isqrt
from fractions import Fraction as F
D,Q=16384,1<<40
C=(-1336,-1333,-4266,50567,-42498)
TS=(D//2,D,2*D,4*D,16*D)
B=4*D*D*Q
assert sum(map(abs,C))==100000
def pnum(x):
    # Lower endpoint of p(x/D), with denominator 2*D*Q.
    return isqrt((4*D*D+x*x)*Q*Q)-x*Q

bands=((0,3),(3,4),(4,8),(8,16))
mn=[None]*len(bands)
for s in range(16*D+1):
    r0=2*s*pnum(s)
    f=0
    for t,c in zip(TS,C):
        a,b=t+s,abs(t-s)
        r=b*pnum(a)+a*pnum(b)
        z=r-r0-4*Q*min(t,s)**2
        lo,hi=z-2*s,z+a+b
        f+=c*(lo if c>=0 else hi)
    for j,(L,U) in enumerate(bands):
        if L*D<=s<=U*D:
            mn[j]=f if mn[j] is None else min(mn[j],f)
# Check the positive tail directly for the actual ellipse, not just the model.
tt=(F(1,2),F(1),F(2),F(4),F(16))
tail=sum((c*(-t*t-2) if c>0 else c*(-t*t+50))/F(100000) for t,c in zip(tt,C))
assert tail>70
kap=F(1,250)
assert 2-kap*kap*(16*16+16*16)/2>F(19,10)
assert (F(10,7)+16*kap)**2/(2*(1-(16*kap)**2/2))<2
for j,(L,U) in enumerate(bands):
    lip=10+2*U  # |q'_t| <= 1 + max(t,U)/2 + 1 + 2U.
    margin=F(mn[j],100000*B)-F(lip,2*D)
    geom=F(0)
    for t,c in zip(tt,C):
        # Same-tip perturbation of target and reference, divided by kappa².
        if j==0 and t==16:
            same=(t**3+U**3)/(2*(t-U))+F(U**3,4)
        else:
            same=(t**3+2*U**3)/4
        # Opposite-tip vertical gains; horizontal difference exactly -t²/2.
        opp=((t+U)**2+U**2)/F(19,5)
        geom+=F(abs(c),100000)*(same+opp)*kap**2
    assert margin>geom, (j,margin,geom)
print("PASS: strict M+ < M for all 0 < aspect <= 1/250")
