from fractions import Fraction
from sympy import Matrix
Q = Matrix([[8,0,0,8],[0,10,6,0],[0,10,0,4],[8,0,3,4]])
P = Q.charpoly().as_poly()
assert P.all_coeffs() == [1,-22,16,1256,960]
assert P.eval(Fraction(-119,20)) == Fraction(-9477719,160000)
assert P.eval(Fraction(133,10)) == Fraction(270981,10000)
assert P.eval(14) == -272 and P.eval(16) == 576
assert Matrix([[0,4],[3,-4]]).charpoly().all_coeffs() == [1,4,-12]
assert (Fraction(133,10)+Fraction(119,20))/32 == Fraction(77,128) > Fraction(3,5)
