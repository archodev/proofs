from fractions import Fraction as Q
class I:
 def __init__(self,a,b=None): self.a=Q(a);self.b=self.a if b is None else Q(b)
 def __neg__(self): return I(-self.b,-self.a)
 def __add__(self,y):
  y=y if isinstance(y,I) else I(y);return I(self.a+y.a,self.b+y.b)
 __radd__=__add__
 def __sub__(self,y): return self+(-y)
 def __rsub__(self,y): return -self+y
 def __mul__(self,y):
  y=y if isinstance(y,I) else I(y); T=[a*b for a in [self.a,self.b] for b in [y.a,y.b]]; return I(min(T),max(T))
 __rmul__=__mul__
 def __truediv__(self,y):
  y=y if isinstance(y,I) else I(y); assert y.a*y.b>0; return self*I(1/y.b,1/y.a)
 def __rtruediv__(self,y): return I(y)/self
 def __pow__(self,n):
  if n==0:return I(1)
  return self*(self**(n-1))
 def report(self):return float(self.a),float(self.b)

a,b=Q('2.74109020956'),Q('2.74109020957')
f=lambda b:3*b**3-24*b+4
assert f(a)<0<f(b) and 9*a*a-24>0
b=I(a,b)
Y=(3*b*b-2*b-4)/(4*(1-b))
X=1-b*b-2*b*Y
j,k,l=(X-2)/2,Y/2+Q(1,25),Y/2-Q(1,25)
d=1+2*j*k*l-j*j-k*k-l*l
assert d.a>Q(8,1000) and (1-j*j).a>0
print('PD determinant',d.report())
G=[[1-l*l,k*l-j,j*l-k],[k*l-j,1-k*k,j*k-l],[j*l-k,j*k-l,1-j*j]]
W=2+b
assert (W-1).a>0 and (6-W).a>0 and (5*b-W+1).a>0
t=(W-1,W-1,(W-1)/b);u=((W+4)/2,(W+4)/2,(W+4)/(b+1))
P=[[length if i==k else I(0) for i in range(3)] for L in [t,u] for k,length in enumerate(L)]
F=[[0,1,2],[3,4,5],[1,2,5,4],[0,2,5,3],[0,1,4,3]]
B=[(406,407),(554,555),(144,145),(156,157),(554,555)]
for f,box in zip(F,B):
 s=[]
 for ii,jj in zip(f,f[1:]+f[:1]):
  v=[x-y for x,y in zip(P[ii],P[jj])]
  s.append(sum(v[i]*G[i][j]*v[j] for i in range(3) for j in range(3))/d)
 q=I(max(x.a for x in s),max(x.b for x in s))
 assert box[0]<q.a<=q.b<box[1]
 print('longest squared',q.report())
print('PASS')

