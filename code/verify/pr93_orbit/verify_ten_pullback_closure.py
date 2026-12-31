"""Check irreducibility of the orbit-specific pullbacks for 10P.

Python 3.10+, SymPy, assertions enabled.  This does not factor the
94-digit integer Q or evaluate the original sign.
"""
import sympy as S
from fractions import Fraction
from math import gcd, isqrt

z=S.symbols("z")
P=lambda x:S.Poly(x,z,domain=S.QQ)
f=P(z**6-6*z**5-15*z**4+100*z**3-189*z*z+162*z-54)
g=P(z**3-2*z*z+2*z)
psi3=P(3*z**4-8*z**3+12*z*z-4)
h=P(2*z**6-8*z**5+20*z**4-40*z*z+32*z-16)
psi5=16*g*g*h-psi3**3
A5=P(z)*psi5**2-4*g*psi3*h*(psi5-h*h)
B5=psi5**2
A2=P((z*z-2)**2)
B2=4*g
def compose(F,A,B):
    return sum((c*A**k[0]*B**(F.degree()-k[0]) for k,c in F.terms()),P(0))
def irr(F,degree):
    assert F.degree()==degree
    fac=F.factor_list()[1]
    assert len(fac)==1 and fac[0][0].degree()==degree and fac[0][1]==1
    print("irreducible degree",degree)
irr(f,6)
irr(compose(f,A2,B2),24)
irr(compose(f,A5,B5),150)
irr(compose(f,P(z*z+4*z-4),P(4*z)),12)
F=P(z**6-30*z**4-24*z*z-1)
irr(compose(F,P(2*z),P(1-z*z)),12)

# Evaluate [5] at 2P (x=1/4), [2] at 5P (x from the exact
# division polynomial), rather than trusting a list of orbit coordinates.
u,v=-5801645105015653917,178248417060236644
assert A5.eval(S.Rational(1,4))/B5.eval(S.Rational(1,4))==S.Rational(v-u,v)
x5=A5.eval(1)/B5.eval(1)
assert A2.eval(x5)/B2.eval(x5)==S.Rational(v-u,v)
Q=2149588324331168952381234383582830746151739813353825687411724950397481307158392891625584263399
N=u**6-30*u**4*v*v-24*u*u*v**4-v**6
assert N==547*2557*12323894684537*Q
assert isqrt(v)**2==v and isqrt(v-u)**2==v-u
assert isqrt(u*u+v*v)**2==u*u+v*v

# Nodal algebra of the actual three marked points.
t=Fraction(u,v)
A=(1-t*t)/(1+t*t)
B=2*t/(1+t*t)
r=3*B/A
def residue(z):
    assert gcd(z.denominator,Q)==1
    return z.numerator*pow(z.denominator,-1,Q)%Q
assert residue(4*A+3*r*r)==residue(-8*B-2*r**3)==0
traces=[]
for x,R in ((Fraction(2),r),(144-2*r,r),(144+2*r,-r)):
    tr=residue(2*(x+5*R)/(x-R))
    assert gcd(tr*tr-4,Q)==1
    traces.append(tr)
assert traces==[
779789843958549579468809607109379115666581277200376535655397784775686118570805674939963561495,
859296348948836744222310151908469863677491345354227442336304235902903872021968331844735676361,
708943814787553608455796421647890321841915872900251229696261062627690524194340966435706463711]
print("PASS: exact pullbacks, N and three nodal trace residues")
print("Degree-600 irreducibility follows by the coprime degree argument in the note.")
print("Actual Q and round-trip matrix remain unresolved.")
