"""Exact 9P local recurrence certificate, Python 3 standard library."""
from math import gcd,isqrt,lcm
from fractions import Fraction as Q

def add(P,R):
    if P is None:return R
    if R is None:return P
    x,y=P;z,w=R
    if x==z and y==-w:return None
    m=(3*x*x-4*x+2)/(2*y) if x==z else (w-y)/(z-x)
    X=m*m+2-x-z;return X,m*(x-X)-y
P=(Q(1),Q(1));R=None
for i in range(9):R=add(R,P)
t=1-R[0];u,v=t.numerator,t.denominator;a=v*v-u*u;b=u*u+v*v
F=u**6-30*u**4*v*v-24*u*u*v**4-v**6
assert (4*R[1]/(1+t*t))**2==8+8*Q(a,b)-16*Q(u*v,b)
assert t==Q(360706316862320,1115133122044881)
# Short model x=z-2/3, A=2/3, B=20/27. Jacobian coordinates
# x=X/Z^2, y=Y/Z^3 modulo p^2, with unit projective coordinates.
def calc(p,n):
    m=p*p;A=2*pow(3,-1,m)%m;B=20*pow(27,-1,m)%m
    P=(pow(3,-1,m),1,1);O=(1,1,0)
    def valid(R):
        X,Y,Z=R
        assert any(t%p for t in R)
        assert (Y*Y-X**3-A*X*Z**4-B*Z**6)%m==0
        return R
    def dbl(R):
        X,Y,Z=R
        if Z==0:return O
        S=4*X*Y*Y;M=3*X*X+A*Z**4
        XX=(M*M-2*S)%m;YY=(M*(S-XX)-8*Y**4)%m;ZZ=2*Y*Z%m
        return valid((XX,YY,ZZ))
    def add(R,T):
        X,Y,Z=R;U,V,W=T
        if Z==0:return T
        if W==0:return R
        u1=X*W*W;u2=U*Z*Z;s1=Y*W**3;s2=V*Z**3
        H=(u2-u1)%m;r=(s2-s1)%m
        if H==0 and r==0:
            assert Z%p and W%p
            return dbl(R)
        if H==0:
            assert r%p
            return O
        XX=(r*r-H**3-2*u1*H*H)%m
        YY=(r*(u1*H*H-XX)-s1*H**3)%m;ZZ=H*Z*W%m
        return valid((XX,YY,ZZ))
    R=O
    for bit in bin(n)[2:]:
        R=dbl(R)
        if bit=='1':R=add(R,P)
    return R
p,q=599,27269502419
r,s=306,13634873619
assert r==2*3**2*17 and s==3*4544957873
for ell,d,fac in [(p,r,[2,3,17]),(q,s,[3,4544957873])]:
    for l in [ell]+fac:assert all(l%j for j in range(2,isqrt(l)+1))
    assert F%ell==0 and F%(ell*ell)!=0
    node=6*u*v*pow(a,-1,ell)%ell
    assert pow(2*u*v*a%ell,(ell-1)//2,ell)==ell-1
    assert pow((2-node)%ell,(ell-1)//2,ell)==ell-1
    assert pow((2+2*node)%ell,(ell-1)//2,ell)==1
    T=calc(ell,d);assert T[2]%ell==0 and T[2]%(ell*ell)!=0
    assert all(calc(ell,d//l)[2]%ell for l in fac)
    assert (6*pow(u,5,ell)-120*pow(u,3,ell)*v*v-48*u*pow(v,4,ell))%ell
    assert R[1].numerator%ell and R[1].denominator%ell
    print(ell,'order',d,'projective dP mod p^2',T,'depth 1')
assert gcd(r,s)==3 and gcd(p,s)==gcd(q,r)==1
assert 18%r and 18%s
assert 9%3==(-9)%3
d1=Q(2*(p-1),p*r)
d2=Q(4,lcm(r,s))*Q(p-1,p)*Q(q-1,q)
assert d1==Q(598,91647)
assert d2==Q(32614324891928,11358613678388101332444189)
print('single-prime density',d1,float(d1))
print('paired-prime density',d2,float(d2))
print('PASS')
