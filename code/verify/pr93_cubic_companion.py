"""Symbolic and finite-field certificates for the 2-congruent companion.
No independent local-root-number engine is used.
"""
import sympy as s
u,v,x,y=s.symbols('u v x y');a=v*v-u*u;b=u*u+v*v
F=u**6-30*u**4*v*v-24*u*u*v**4-v**6
f=x**3+4*a*b*x-16*u*v*b*b
G=y**3+12*a*F*y-16*F*F
R=3*a*x*x/(2*b)+9*u*v*x+4*a*a
assert s.cancel(s.rem(G.subs(y,R),f,x))==0
assert s.cancel(s.resultant(f,y-R,x)-G)==0
assert s.expand(a**3+F+27*u*u*v*v*b)==0
assert s.expand(s.discriminant(f,x)-256*b**3*F)==0
assert s.expand(s.discriminant(G,y)-256*3**6*u*u*v*v*b*F**3)==0
assert s.cancel(s.discriminant(G,y)/s.discriminant(f,x)-(27*u*v*F/b)**2)==0
assert s.cancel(1728*4*(12*a*F)**3/(4*(12*a*F)**3+27*(-16*F*F)**2)+64*a**3/(u*u*v*v*b))==0
for e in range(1,25):
    k=e//4
    assert e-4*k in range(4) and 2*e-6*k>=0
    assert 0<=3*e-12*k<12
print('symbolic identities and all-depth reduction cycle: PASS')

def add(P,Q,p):
    if P is None:return Q
    if Q is None:return P
    z,y=P;w,h=Q
    if z==w and (y+h)%p==0:return None
    m=((3*z*z-4*z+2)*pow(2*y,-1,p) if z==w else (h-y)*pow(w-z,-1,p))%p
    X=(m*m+2-z-w)%p
    return X,(m*(z-X)-y)%p
count=0
for p in list(s.primerange(5,300)):
    P=(1,1);Q0=P;orb=[None]
    while Q0 is not None:
        orb.append(Q0);Q0=add(Q0,P,p)
    r=len(orb)
    for n,Q0 in enumerate(orb):
        if Q0 is None:
            U,V=1,0
        else:
            z,Y=Q0;U,V=(1-z)%p,1
        coord=(U*V*(U*U+V*V))%p==0
        torsion=(r%2==0 and n==r//2 and Q0!=(0,0))
        assert coord==(n in {0,1,r-1} or torsion)
        count+=1
print('coordinate support orbit cases:',count,'PASS')
