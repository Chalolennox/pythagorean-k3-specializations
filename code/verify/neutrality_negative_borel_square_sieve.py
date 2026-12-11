"""Finite invariant-line detector checks; not a prime-distribution test."""
from itertools import product
from fractions import Fraction as F
total=0
for l in (3,5,7,11,13,17,19):
    chi=[0]*l
    for a in range(1,l):
        chi[a]=1 if pow(a,(l-1)//2,l)==1 else -1
    lines=[(1,a) for a in range(l)]+[(0,1)]
    n=0; sums={t:0 for t in (-1,1)}; squares=sums.copy(); hsum=0
    for a,b,c,d in product(range(l),repeat=4):
        det=(a*d-b*c)%l
        if not det: continue
        n+=1
        h=chi[(1-a-d+det)%l]; hsum+=h
        j=0
        for x,y in lines:
            X=(a*x+b*y)%l; Y=(c*x+d*y)%l
            if (x*Y-y*X)%l==0: j+=1
        for t in (-1,1):
            f=j if h==-t else 0
            sums[t]+=f; squares[t]+=f*f
    assert hsum==l
    for t in (-1,1):
        m=F((l-2)**2-t,2*(l-1)**2)
        assert F(sums[t],n)==m
        assert F(squares[t],n)<=2
        if l>=5: assert m>=F(1,4)
    total+=n
    print(l,n,'means',*[str(F(sums[t],n)) for t in (-1,1)],
          'second moments',*[str(F(squares[t],n)) for t in (-1,1)],'PASS')
assert total==243408
print(total,'matrices PASS')
