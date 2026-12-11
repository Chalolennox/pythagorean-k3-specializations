"""Exact mixed-level exposure covariance checks on finite abelian quotients."""
from math import gcd
from itertools import product

cases=0
for a in range(1,9):
    for b in range(a,25,a):
        I=a*b
        Q=list(product(range(a),range(b)))
        def wm(q,n):
            u,v=q
            g,h=gcd(a,n),gcd(b,n)
            return g*h if u%g==0 and v%h==0 else 0
        for m in range(1,13):
            M=gcd(a,m)*gcd(b,m)
            err=[I*(q==(0,0))-wm(q,m) for q in Q]
            assert sum(err)==0 and sum(x*x for x in err)==I*(I-M)
            for n in range(1,13):
                N=gcd(a,n)*gcd(b,n)
                G=gcd(a,gcd(m,n))*gcd(b,gcd(m,n))
                assert sum((wm(q,m)-1)*(wm(q,n)-1) for q in Q)==I*(G-1)
                assert sum(x*(I*(q==(0,0))-wm(q,n)) for q,x in zip(Q,err))==I*(I-M-N+G)
                cases+=1
print('exact finite-quotient mixed covariance cases',cases,'PASS')
