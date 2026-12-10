"""Exact finite-field rank and singleton-moment checks; not prime statistics."""
from itertools import product
from fractions import Fraction
from collections import Counter

def rank(A,p):
    a=[list(row) for row in A]; r=0
    if not a:return 0
    for j in range(len(a[0])):
        i=next((i for i in range(r,len(a)) if a[i][j]%p),None)
        if i is None:continue
        a[r],a[i]=a[i],a[r]
        z=pow(a[r][j]%p,-1,p);a[r]=[x*z%p for x in a[r]]
        for i in range(r+1,len(a)):
            z=a[i][j]%p
            if z:a[i]=[(x-z*y)%p for x,y in zip(a[i],a[r])]
        r+=1
        if r==len(a):break
    return r

for p,s in [(3,3),(5,4),(7,4),(3,6)]:
    cube=[(1,)+a for a in product((-1,1),repeat=s)]
    n=singleton=onepoint=0; mult=Counter()
    for v in product(range(p),repeat=s+1):
        hits=[c for c in cube if sum(x*y for x,y in zip(c,v))%p==0]
        d=rank(hits,p)
        if hits:assert len(hits)<=2**(d-1)
        n+=1;singleton+=len(hits)==1
        onepoint+=sum(x*y for x,y in zip(cube[0],v))%p==0 and len(hits)==1
        mult[len(hits)]+=1
    assert sum(m*f for m,f in mult.items())==len(cube)*p**s
    assert sum(m*(m-1)*f for m,f in mult.items())==len(cube)*(len(cube)-1)*p**(s-1)
    assert onepoint>=p**s-(len(cube)-1)*p**(s-1)
    print(p,s,n,'singleton',singleton,'marked singleton',onepoint,'PASS')
for s in [6,10,20,40]:
    print('s',s,'growth bound beta=0',float(Fraction(128,2**s)))
assert Fraction(17,72)>Fraction(2,9)
assert Fraction(17,72)<Fraction(1,4)
assert 2*Fraction(17,72)-Fraction(1,2)==-Fraction(1,36)
