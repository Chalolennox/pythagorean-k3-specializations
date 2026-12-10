"""Integer selector and sparse-order checks; not reduction-prime statistics."""
from sympy import factorint, primerange
from math import prod, isqrt

checks=ret=0
for R,Z0,V,Y in [(4,20,23,200),(5,30,37,900),(7,50,53,1800)]:
    assert R*R<=Z0 and V**3>Y
    for I in range(1,30001):
        f=factorint(I)
        ds=[1]
        for l,k in f.items():
            ds=[d*l**j for d in ds for j in range(k+1)]
        if any(R<=d<=Z0 for d in ds): continue
        if any(Z0<l<=V for l in f): continue
        s=prod(l**k for l,k in f.items() if l<=Z0)
        r=I//s
        assert s<R and all(l>V for l in factorint(r))
        if r<=Y:
            assert sum(factorint(r).values())<=2
            ret+=1
        checks+=1
assert (checks,ret)==(28056,2264)
print('selector checks',checks,'retained',ret,'PASS')
for Z in [20,50,100,300]:
    for l in primerange(2,Z+1):
        r=int(l)
        while r*l<=Z: r*=l
        assert r*r>=Z and r<=Z
print('prime-power crossing checks PASS')
for D in [1000,10000,100000]:
    for K in [2,5,10,20,50]:
        hit={d for k in range(K,isqrt(D)+1) for d in range(k*k,D+1,k*k)}
        assert len(hit)*(K-1)<=D
print('15 large-square-divisor sparsity checks PASS')
