# Reduced hyperbolic pentagons can have smaller perimeter than the regular one

**Primary source:** [Original problem](https://arxiv.org/html/2401.07831v2#S5).

**Verified scope:** Disproves Lassak's separate reverse perimeter question at exact width log(99)/2; no general classification of minimal perimeter.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

**Replay and supporting files:**
- [embedded-01.py](../replay/195/embedded-01.py)

---

# Lassak's regular-minimum-perimeter question has a negative answer

**Result.** At the exact width \(w=\operatorname{artanh}(49/50)=\tfrac12\log 99\) there is a nonregular ordinary reduced hyperbolic pentagon with strictly smaller perimeter than the regular pentagon. Its exponentiated perimeter is strictly between 14954 and 14955, while the regular one's is strictly between 15034 and 15035. Together with the certified small-width example in the same algebraic template in [ordinary-reduced-hyperbolic-perimeter.md](../results/189-reduced-hyperbolic-pentagons-can-exceed-the-regular-perimeter.md), this proves that **the regular pentagon is neither a uniform minimizing shape nor a uniform maximizing shape as width varies**. The two results are separately posed inequalities; the joint statement does not assert both directions at the same width, or continuity of the ordinary subfamily through intermediate widths.

**Exact scope and priority.** Marek Lassak, *Reduced polygons in the hyperbolic plane*, §5, explicitly asks whether every ordinary nonregular reduced n-gon has larger perimeter than the regular one: https://link.springer.com/article/10.1007/s00013-024-02009-6 and https://arxiv.org/html/2401.07831v2#S5 . Sagmeister's https://arxiv.org/html/2410.03666v2#S4 , Conjecture 4.3, is the opposite inequality (regular maximum); it is not a theorem or an already available counterexample to Lassak. The related https://arxiv.org/html/2403.11360 result concerns area. Targeted exact-title/claim/counterexample searches returned these and no prior rigorous counterexample to the perimeter-minimum question. The Euclidean pentagon template is credited to Lassak–Martini, 2011, Fig. 9; the large-width realization, actual-width certificate and strict opposite sign are the present result.

## Algebraic pentagon

Use the curvature −1 Klein disk. Put \(s=49/50\), \(X=(\sqrt2\,s^2+\sqrt{1-s^2})/(1+s^2)\), \(Y=\sqrt2-X\), so \(X^2+s^2Y^2=1\). Choose any root \(\lambda\) within \((0.96450413512,0.96450413515)\) of
\[
F(\lambda)=(1-s^2)\lambda^2(\sqrt2-\lambda)^2
 -(1-s^2\lambda^2)((X-\lambda)^2+Y^2(1-s^2\lambda^2)).
\]
The checker below establishes a negative endpoint value below \(-1.5\cdot10^{-12}\) and a positive endpoint value above \(2.9\cdot10^{-12}\), so continuity proves existence without any reliance on a floating root finder. Let the ordered vertices have Klein coordinates \(p_i=s(0,0),s(\lambda,0),s(X,Y),s(Y,X),s(0,\lambda)\). Direct certified signs put all in the open disk, and every point not on a given directed edge is strictly to its left, proving strict convexity.

Write \(V_i=(1,p_i)/\sqrt{1-\|p_i\|^2}\) for hyperboloid lifts, \(\langle(t,x),(u,y)\rangle=x\cdot y-tu\), and \(\sigma=s/\sqrt{1-s^2}=\sinh w\). For the opposite side \(j=i+2,k=i+3\) (mod 5), set \(e=p_k-p_j,n=(-e_y,e_x),b=n\cdot p_j\). Its inward unit spacelike normal is \(N_i=(b,n)/\sqrt{\|n\|^2-b^2}\), and the signed distance-to-line hyperbolic sine from \(V_h\) is \(\langle V_h,N_i\rangle\). For \(i=0\) the opposite line is \(x+y=s\sqrt2\), so its distance from origin is \(\operatorname{artanh}s\). For \(i=2,3\) the opposite sides are axes and their distance is \(w\) because \(1-s^2(X^2+Y^2)=(1-s^2)X^2\). For \(i=1,4\), substituting the scaled-plane line normal \((X-\lambda,-Y)\) and constant \(-Y\lambda\) (and reflection) gives \(F=0\) as exactly the squared equation for altitude \(w\); the signed numerator \(\lambda(\sqrt2-\lambda)>0\) by the bracket. Thus \(\langle V_i,N_i\rangle=\sigma\) holds exactly. For both remaining vertices at each side, the checker enforces \(\sigma-\langle V_h,N_i\rangle>0.12\). Consequently every side support has width exactly \(w\). Here use Lassak's cited Proposition 1 from his width paper (see the introduction of the target paper): the support-line width equals maximum vertex distance, since the Lorentz distance is nonnegative and between any two points the positive coefficients of their normalized geodesic interpolation sum to at most 1.

Every opposite perpendicular foot is in the relative interior. Indeed along the Klein segment \(q=p_j+\tau e\), the sign of the derivative of \(\cosh d(V_i,(1,q)/\sqrt{1-\|q\|^2})\) is the sign of
\[
D_i(q)=-(p_i\cdot e)(1-\|q\|^2)+(1-p_i\cdot q)(q\cdot e).
\]
The checker gives \(D_i(p_j)<-0.029,\ D_i(p_k)>0.029\). Along the whole geodesic through the segment the distance has a unique minimum at its perpendicular foot, so the opposite endpoint derivative signs locate that foot strictly between them.

## Why the common altitude is the actual minimum over all supports

At \(V_i\), the vector \(M_i=(N_i+\sigma V_i)/\cosh w\) has Lorentz norm squared 1, is tangent (\(\langle V_i,M_i\rangle=0\)), and is normal to the geodesic through \(V_i\) perpendicular to the common-altitude segment. The checker gives \(-\langle V_h,N_i+\sigma V_i\rangle>6.8\) for every \(h\ne i\). Thus the line with inward normal \(-M_i\) is a true supporting line through \(V_i\), strictly inside its vertex support cone. Its distance to either opposite-side endpoint \(V_h\), \(h=i+2,i+3\), has hyperbolic sine
\[
\langle V_h,-M_i\rangle=\sinh w\,\frac{\cosh d(V_i,V_h)}{\cosh w}\ge \sinh w.
\]
The inequality uses that every point on the opposite side line is at least \(w\) from \(V_i\).

Now center a Lorentz frame at \(V_i\). In its Euclidean tangent plane, inward unit normals to supporting lines form a closed interval between the two edge-support normals, of length less than π by strict convexity. The special normal \(-M_i\) splits this interval into two. The preceding incident edge has \(V_{i+2}\) at distance \(w\), and the following incident edge has \(V_{i+3}\) at distance \(w\) (opposite index relations modulo 5). For the corresponding opposite endpoint on each half-interval, the signed hyperbolic sine of distance is the dot product of its fixed spatial lift with the inward unit normal. This is a nonnegative sinusoid on that interval, because every line there supports the polygon and the endpoint lies inside. Its second derivative equals its negative, so it is concave. Both endpoints of the half-interval have value at least \(\sigma\); hence every supporting line through \(V_i\) has width at least \(w\). Every polygon support is either an edge support or goes through a vertex, so the minimum really is \(w\). Together with the five interior feet and equal opposite altitudes, Lassak Theorem 1 proves that the pentagon is ordinary reduced. This is a finite exact width verification, not a sample of directions or an assumption based only on the equal heights.

## Perimeter comparison

For consecutive lifts \(V_i,V_{i+1}\), put \(c_i=-\langle V_i,V_{i+1}\rangle=\cosh d(V_i,V_{i+1})\), so
\[
\exp P=\prod_i(c_i+\sqrt{c_i^2-1}).
\]
In the same-width regular pentagon let \(r\) be its Klein circumradius and \(C=\cos(\pi/5)=(1+\sqrt5)/4\). Its width is \(\operatorname{artanh}r+\operatorname{artanh}(Cr)\) (the radial distance to the opposed edge midpoint plus that to the vertex, and Lassak's regular odd-gon result). Solving gives \(r=2s/(1+C+\sqrt{(1+C)^2-4Cs^2})\). Its side length is \(2\operatorname{asinh}(A)\), where \(A=r\sqrt{1-C^2}/\sqrt{1-r^2}\). Therefore \(\exp P_{\rm reg}=(\sqrt{1+A^2}+A)^{10}\). Evaluating these with the following exact rational interval checker gives the stated disjoint integer brackets, so \(P<P_{\rm reg}\). In particular the constructed pentagon is nonregular.

## Exact replay

No floating-point operations occur in any assertion; floats are only used in diagnostic prints. Interval operations are rational endpoint operations with the required outward inclusions. For a nonnegative rational \(a/b\), \(\lfloor B\sqrt{a/b}\rfloor=\operatorname{isqrt}(\lfloor aB^2/b\rfloor)\); lower endpoints use that integer divided by \(B=10^{32}\), upper endpoints one more integer divided by \(B\). The copied independent checker adds exact rational assertions for useful margins and both integer perimeter brackets, and was run successfully.

```python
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
```
