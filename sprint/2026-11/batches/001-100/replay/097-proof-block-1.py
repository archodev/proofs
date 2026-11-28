import sympy as s
Q=s.Rational
x,y=s.symbols('x y')
def check(U,c=None,expected=None):
 n=len(U); U=list(map(s.Matrix,U))
 det=lambda u,v:s.det(s.Matrix.hstack(u,v))
 a=[1/det(U[i],U[(i+1)%n]) for i in range(n)]
 b=[a[i-1]*U[i-1].dot(U[i])+a[i]*U[i].dot(U[(i+1)%n]) for i in range(n)]
 if c is None:
  c=[expected[i]*(a[i-1]*expected[i-1]+a[i]*expected[(i+1)%n]-b[i]*expected[i]) for i in range(n)]
 print('c',c)
 h=[x,y]
 for i in range(1,n-1): h.append(s.cancel((b[i]*h[i]-a[i-1]*h[i-1]+c[i]/h[i])/a[i]))
 def cl(i):return s.cancel(h[i]*(a[i-1]*h[i-1]+a[i]*h[(i+1)%n]-b[i]*h[i])-c[i]).as_numer_denom()[0]
 F,G=cl(0),cl(n-1);H=s.gcd(F,G)
 F,G=[s.cancel(p/H) for p in (F,G)]
 R=s.factor(s.resultant(F,G,y)); print('gcd',s.factor(H));print('resultant',R)
 print('positive x isolations',s.Poly(R,x).intervals(inf=0,eps=Q(1,1000)))
 if expected:
  assert F.subs({x:expected[0],y:expected[1]})==G.subs({x:expected[0],y:expected[1]})==0
  out=[s.cancel(k.subs({x:expected[0],y:expected[1]})) for k in h]
  assert out==expected
  print('witness h',out)
 print('x=1 gcd',s.factor(s.gcd(F.subs(x,1),G.subs(x,1))))
U=[(1,0),(Q(3,5),Q(4,5)),(-Q(3,5),Q(4,5)),(-1,0),(-Q(5,13),-Q(12,13))]
check(U,expected=[s.Integer(1)]*5)
check(U,c=[Q(3,5),Q(4,15),Q(4,15),Q(3,5),Q(4,15)])
U6=[(1,0),(Q(1,2),s.sqrt(3)/2),(-Q(1,2),s.sqrt(3)/2),(-1,0),(-Q(1,2),-s.sqrt(3)/2),(Q(1,2),-s.sqrt(3)/2)]
# equivalent regular hex operator normalized directly, no radicals.
def canonical(A):
 h=[x,y]
 for i in range(1,5):h.append(s.cancel(h[i]-h[i-1]+A[i]/h[i]))
 f=s.cancel(x*(y+h[5]-x)-A[0]).as_numer_denom()[0]
 g=s.cancel(h[5]*(h[4]+x-h[5])-A[5]).as_numer_denom()[0]
 H=s.gcd(f,g)
 print('canonical regular hex c=',A, 'factor gcd',s.factor(H))
 print('resultant',s.factor(s.resultant(s.cancel(f/H),s.cancel(g/H),y)))
canonical([1]*6)
