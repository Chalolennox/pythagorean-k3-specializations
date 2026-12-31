"""Horizontal tests for the twist correction code. Run with cypari2."""
from math import prod
from verify_period9_global import driver, pari, branch, primes

def D(t):
    return t**6-30*t**4-24*t**2-1

for p in (5,17,29,31,43,73,97):
    assert all(D(t)%p for t in range(p))

probes=[(23,4945,97),(83,83*5*31,73)]
for p,r,s in probes:
    assert r%24==s%24==1 and r%11 and s%11
    assert pari(s).kronecker(p)==-1
    E=pari.ellinit([0,-2,0,2,0],p)
    m=int(E.ellorder([1,1]))
    hits=[]
    for branch_no in range(2):
        S=set()
        for n in range(m):
            Q=E.ellmul([1,1],n)
            if branch_no:
                Q=E.elladd(Q,[0,0])
            if len(Q)>1 and D(1-Q[0])==0:
                S.add(n)
        hits.append(S)
    periods=[min(j for j in range(1,m+1) if {(i+j)%m for i in S}==S) for S in hits]
    shifts=[j for j in range(m) if {(i+j)%m for i in hits[0]}==hits[1]]
    print(p,m,hits,periods,shifts)
    assert periods==[m,m]
    assert shifts==([5] if p==23 else [])

data=[]
for n in range(2,10):
    x=driver.ellmul([1,1],n)[0]
    for t in (1-x,1-2/x):
        a,b,_,F,H=branch(t)
        S=primes(int(F))
        assert S and 11 not in S
        data.append((a,b,S))
        pari.addprimes(sorted(S|primes(int(H))))
for i,(_,_,S) in enumerate(data):
    assert S-set().union(*(U for j,(_,_,U) in enumerate(data) if j!=i))

def root(a,b,q):
    t=pari(q)
    return int(pari.ellinit([a*t**2,b*t**3]).ellrootno())

for p,r,s in probes:
    for a,b,S in data:
        assert prod(root(a,b,q) for q in (1,r,s,r*s)) == (-1 if p in S else 1)
print('PASS: 32 probe products by full PARI root numbers')

# Flip vectors relative to the untwisted signs. Under these unit twists
# the CM controls are unchanged and each sextic prime gives (q/p).
span={0}
basis=[]
for q in range(25,10000,24):
    if not pari(q).isprime() or any(q in S for _,_,S in data):
        continue
    bits=[int(prod(pari(q).kronecker(p) for p in S)==-1) for _,_,S in data]
    v=sum(b<<i for i,b in enumerate(bits))
    if v in span:
        continue
    for (a,b,S),bit in zip(data,bits):
        assert root(a,b,1)*root(a,b,q)==(-1)**bit
    span |= {w^v for w in span}
    basis.append(q)
    if len(basis)==len(data):
        break
assert len(span)==65536
print('basis',basis,'size',len(span))
