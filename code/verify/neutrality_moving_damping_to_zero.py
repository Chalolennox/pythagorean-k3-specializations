"""Replay elementary identities for moving damping (not a prime-distribution test)."""
from math import prod
from fractions import Fraction as F
from sympy import factorint

checks=0
for R in (16,32,64,128):
    for n in range(1,10001):
        fs=factorint(n); big=0; blocks=[]; cur=1
        for p,a in fs.items():
            for _ in range(a):
                if p*p>R:
                    big+=1
                    continue
                if cur*p>R:
                    assert cur*cur>R
                    blocks.append(cur); cur=1
                cur*=p
        blocks.append(cur)
        for d in blocks:
            assert d<=R and n%d==0
        assert n%prod(blocks)==0
        assert R**(big+len(blocks)-1)<=n*n
        tau=lambda d: prod(a+1 for a in factorint(d).values())
        assert tau(n)<=2**big*max(map(tau,blocks))**len(blocks)
        checks+=1
print('greedy divisor blocking',checks,'PASS')
checks=0
for ell in (2,3,5,7):
    for a in range(4):
        for b in range(a,5):
            for h in range(b+1):
                for t in (F(0),F(1,7),F(1,2),F(1)):
                    w=[ell**(j+min(j,a)) if j<=h else 0 for j in range(b+1)]
                    probs=[(1-t)*t**j for j in range(b)]+[t**b]
                    assert sum(probs)==1
                    f=sum((w[j]-(w[j-1] if j else 0))*t**j for j in range(b+1))
                    assert f==sum(w[j]*probs[j] for j in range(b+1))
                    assert 0<=f<=max(w)
                    assert abs(f-w[b])<=max(w)*(1-t**b)
                    checks+=1
print('local capped geometric identities',checks,'PASS')
