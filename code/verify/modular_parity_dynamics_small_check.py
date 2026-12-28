#!/usr/bin/env python3
"""Independent exhaustive walk for small primes; Python 3 + SymPy via simulator."""
from modular_parity_dynamics import eligible_points, hit_classes
from sympy import primerange

def brute(p):
    P=(1,1); Q=None; hits=set(); n=0
    while True:
        if Q is None: Q=P
        else:
            x,y=Q
            if x==1 and (y+1)%p==0: Q=None
            else:
                slope=(x*x*3-4*x+2)*pow(2*y,-1,p)%p if x==1 else (y-1)*pow(x-1,-1,p)%p
                w=(slope*slope+1-x)%p
                Q=w,(slope*(x-w)-y)%p
        n+=1
        if Q is None:return n,hits
        t=(1-Q[0])%p
        if (t**6-30*t**4-24*t*t-1)%p==0 and pow(2*t*(1-t*t)%p,(p-1)//2,p)==1:hits.add(n)

count=0
for p in primerange(5,1001):
    p=int(p); d,h=brute(p); d2,h2=hit_classes(p,eligible_points(p))
    assert (d,h)==(d2,h2),(p,d,h,d2,h2)
    count+=1
print('PASS: independent exhaustive orbit walks',count,'primes through 1000; exact orders and eligible classes agree.')
