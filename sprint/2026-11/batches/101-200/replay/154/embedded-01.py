from fractions import Fraction as F
from math import isqrt
m = 64
B = 4*m
Q = 10**9
def enclose(z,v):
    r = z*z+v*v
    s = isqrt(r*Q*Q)
    P = B*v*v*Q
    return F(P,r*(s+1)), F(P,r*s)
max_midpoint = F(0)
for j in range(m):
    y=2*j+1
    tot=F(0)
    for i in range(m):
        x=2*i+1
        pos=[enclose(z,v) for z,v in [
            (x,B-y),(B-x,y),(B-x,B-y),(x-y,B),(x-B+y,B)]]
        neg=[enclose(x,B),enclose(B-x,B)]
        lo=sum(q[0] for q in pos)-2*sum(q[1] for q in neg)
        hi=sum(q[1] for q in pos)-2*sum(q[0] for q in neg)
        tot+=max(abs(lo),abs(hi))/(2*m)
    max_midpoint=max(max_midpoint,tot)
assert max_midpoint < F(57,100)
# Radius in either coordinate is 1/(4m). Integral domain has width 1/2.
norm_R=F(57,100)+F(54+30,8*m)
assert norm_R < F(3,4)
print("upper midpoint ",float(max_midpoint))
print("uniform bound on remainder l1 norm ",float(norm_R))
print("uniform bound on full operator l1 norm ",float(1+norm_R))
