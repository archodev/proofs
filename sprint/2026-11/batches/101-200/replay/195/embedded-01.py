from fractions import Fraction as F
from math import isqrt
class I:
 def __init__(self,l,u=None):
  if isinstance(l,I): self.l,self.u=l.l,l.u
  else: self.l,self.u=F(l),F(l if u is None else u)
 def __add__(a,b):
  b=I(b);return I(a.l+b.l,a.u+b.u)
 __radd__=__add__
 def __neg__(a):return I(-a.u,-a.l)
 def __sub__(a,b):return a+-I(b)
 def __rsub__(a,b):return I(b)+-a
 def __mul__(a,b):
  b=I(b);rs=[a.l*b.l,a.u*b.l,a.l*b.u,a.u*b.u];return I(min(rs),max(rs))
 __rmul__=__mul__
 def __truediv__(a,b):
  b=I(b);assert b.l*b.u>0;return a*I(1/b.u,1/b.l)
 def __rtruediv__(a,b):return I(b)/a
 def __pow__(a,n):
  assert n>=0
  if not n:return I(1)
  if n%2==0:return a.sq()**(n//2)
  return a*(a**(n-1))
 def sq(a):return I(0 if a.l<=0<=a.u else min(a.l*a.l,a.u*a.u),max(a.l*a.l,a.u*a.u))
 def sqrt(a):
  d=10**32
  assert a.l>=0
  def floor(x):return isqrt(x.numerator*d*d//x.denominator)
  return I(F(floor(a.l),d),F(floor(a.u)+1,d))
 def __repr__(a):return f'[{float(a.l):.12g}, {float(a.u):.12g}]'

S=I('0.98'); root2=I(2).sqrt()
X=(root2*S*S+(1-S*S).sqrt())/(1+S*S);Y=root2-X
lo='0.96450413512'; hi='0.96450413515'
def equation(l):return (1-S*S)*l*l*(root2-l)**2-(1-S*S*l*l)*((X-l)**2+Y*Y*(1-S*S*l*l))
assert equation(I(lo)).u<0<equation(I(hi)).l
L=I(lo,hi)
p=[(I(0),I(0)),(S*L,I(0)),(S*X,S*Y),(S*Y,S*X),(I(0),S*L)]
def minus(x,y):return tuple(i-j for i,j in zip(x,y))
def dot(x,y):return sum(i*j for i,j in zip(x,y))
def norm2(x):return sum(i.sq() for i in x)
def cross(x,y):return x[0]*y[1]-x[1]*y[0]
def lor(x,y):return dot(x[1:],y[1:])-x[0]*y[0]
assert all(norm2(q).u<1 for q in p)
P=[tuple(j/(1-norm2(q)).sqrt() for j in (I(1),*q)) for q in p]
for i in range(5):
 e=minus(p[(i+1)%5],p[i])
 assert all(cross(e,minus(p[j],p[i])).l>0 for j in range(5) if j not in (i,(i+1)%5))
sigma=S/(1-S*S).sqrt()
mins=[]
for i in range(5):
 j,k=(i+2)%5,(i+3)%5
 e=minus(p[k],p[j]);n=(-e[1],e[0]);b=dot(n,p[j])
 den=(norm2(n)-b.sq()).sqrt()
 N=tuple(q/den for q in (b,*n))
 competing=[sigma-lor(P[h],N) for h in range(5) if h not in (i,j,k)]
 apex=[-lor(P[h],tuple(N[q]+sigma*P[i][q] for q in range(3))) for h in range(5) if h!=i]
 def derivative(q):
  ss=1-norm2(q)
  return -dot(p[i],e)*ss+(1-dot(p[i],q))*dot(q,e)
 f1,f2=-derivative(p[j]),derivative(p[k])
 assert all(z.l>0 for z in competing+apex+[f1,f2])
 assert min(z.l for z in competing)>F(12,100)
 assert min(z.l for z in apex)>F(68,10)
 assert min(f1.l,f2.l)>F(29,1000)
 mins.append(tuple(min(float(z.l) for z in zs) for zs in (competing,apex,[f1,f2])))
def expdist(x,y):
 c=-lor(x,y)
 return c+(c.sq()-1).sqrt()
expper=I(1)
for i in range(5):expper*=expdist(P[i],P[(i+1)%5])
C=(1+I(5).sqrt())/4; r=2*S/(1+C+((1+C)**2-4*C*S*S).sqrt())
A=r*(1-C*C).sqrt()/(1-r*r).sqrt()
expregular=((1+A*A).sqrt()+A)**10
assert 14954<expper.l<expper.u<14955<15034<expregular.l<expregular.u<15035
assert equation(I(lo)).u<F(-15,10**13) and equation(I(hi)).l>F(29,10**13)
print('F bracket',equation(I(lo)),equation(I(hi)))
print('competition, apex support, foot sign lower bounds',mins)
print('exp P vs exp regular P',expper,expregular)
