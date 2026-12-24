"""Exact affine-line character formula for prime-index obstruction.
Uses direct finite-field line tests, independent augmented matrix rank.
Python standard library only.
"""
from itertools import product
from fractions import Fraction

def rank2(cols,q):
    nonzero=[v for v in cols if v!=(0,0)]
    if not nonzero:return 0
    a,b=nonzero[0]
    return 2 if any((a*d-b*c)%q for c,d in nonzero) else 1

for q in (2,3,5,7):
    # projective covectors (1,m) and (0,1)
    cov=[(1,m) for m in range(q)]+[(0,1)]
    gsize=q*q*q*(q-1)**2*(q+1)
    counts=[0,0,0] # failures by linear rank 0,1,2
    total=0
    for a,b,c,d in product(range(q),repeat=4):
        if (a*d-b*c)%q==0:continue
        linear=[((a-1)%q,c),(b,(d-1)%q)]
        rk=rank2(linear,q)
        vfix=sum((a*x+b*y-x)%q==0 and (c*x+d*y-y)%q==0
                 for x,y in product(range(q),repeat=2) if (x,y)!=(0,0))
        assert vfix==q**(2-rk)-1
        fixed=[]
        for x,y in cov:
            X,Y=(x*a+y*c)%q,(x*b+y*d)%q
            t=X if x else Y
            if (X,Y)==(t*x%q,t*y%q):
                fixed.append((x,y,t))
        for u,v in product(range(q),repeat=2):
            # fixed affine line lambda(z)=k requires (1-t)k=lambda(translation).
            afix=sum(q if t==1 and (x*u+y*v)%q==0
                     else 0 if t==1 else 1 for x,y,t in fixed)
            pfix=len(fixed)
            identity=(a,b,c,d,u,v)==(1,0,0,1,0,0)
            # q(q-1) times exact character formula
            num=(q-1)*(afix-pfix)+vfix-q*q*(q-1)*identity
            expected=int(rank2(linear+[(u,v)],q)<2)
            assert num==q*(q-1)*expected
            counts[rk]+=expected
            total+=1
    assert total==gsize
    assert counts[0]==q*q
    assert counts[1]==q*(q**3-2*q-1)
    assert counts[2]==0
    prob=Fraction(sum(counts),gsize)
    assert prob==Fraction(q**3-q-1,q*q*(q-1)**2*(q+1))
    print('q',q,'group',total,'failures',sum(counts),'by rank',counts,'density',prob)
print('ALL AFFINE-LINE INDEX IDENTITIES PASS')
