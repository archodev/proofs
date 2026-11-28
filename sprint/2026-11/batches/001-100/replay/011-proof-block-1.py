from fractions import Fraction as F
def L(q):
    return F(1,q**2)-F(1,q**4)+F(7,3*q**6)-F(31,3*q**8)
def U(q):
    return L(q)+F(381,5*q**10)
def C(a,b,w):
    return (b*F(w)+1)/((a*b+1)*F(w)+a)
for q in range(5,20,2):
    k=6*q//19
    assert C(q,2*q,k+1)**2 < L(q) < U(q) < C(q,2*q,k)**2
for a,b,k,h in [(3,6,1,F(1,16)),(1,3,2,F(9,16))]:
    assert C(a,b,k+1)**2 < h+L(5) < h+U(5) < C(a,b,k)**2
print("All 10 exact cylinders verified")
