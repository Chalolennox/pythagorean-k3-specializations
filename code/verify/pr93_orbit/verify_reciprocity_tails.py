# Observed runtime about 0.17 s with assertions enabled (standard library).
"""PR93. Verify the five simultaneous reciprocity tail witnesses.
AI-assisted with ChatGPT. Python 3.10+, standard library only.
"""
from math import gcd, isqrt
from itertools import count
if not __debug__:
    raise RuntimeError("Assertions required")

Frows=[
    [(1483,50),(2267,59),(467,94)],
    [(1747,229),(2339,567),(1811,77)],
    [(2131,388),(3083,665),(4003,995)],
    [(2851,48),(3907,132),(5227,393)],
    [(4463,18),(3539,340),(5519,85)]
]

def char(a,p):
    s=pow(a,(p-1)//2,p)
    return -1 if s==p-1 else s

def walk(p):
    x,y=1,1
    hits={}
    for j in count(1):
        t=1-x
        if (t**6-30*t**4-24*t*t-1)%p==0: hits[j]='F'
        if (2*x-1)%p==0: hits[j]='U'
        if x==2: hits[j]='V'
        if x==1 and y!=1: return j+1,hits
        m=pow(2,-1,p) if x==1 else (y-1)*pow(x-1,-1,p)%p
        X=(m*m+1-x)%p
        x,y=X,(m*(x-X)-y)%p

def depth(p,r):
    m=p*p
    x,y=1,1
    for i in range(1,r-1):
        s=pow(2,-1,m) if i==1 else (y-1)*pow(x-1,-1,m)%m
        X=(s*s+1-x)%m
        x,y=X,(s*(x-X)-y)%m
    assert x%p==1 and y%p==p-1
    return (x-1)//p

Urows=[(89,3),(769,6),(2791,81),(1151,7),(1951,409)]
Vrows=[(191,25),(4127,507),(4799,585),(14879,1831),(7103,301)]

def point(p,h):
    x,y=1,1
    for j in range(1,h):
        m=pow(2,-1,p) if j==1 else (y-1)*pow(x-1,-1,p)%p
        X=(m*m+1-x)%p
        x,y=X,(m*(x-X)-y)%p
    return x,y

def rank(vectors):
    pivots={}
    for v in vectors:
        while v:
            k=v.bit_length()
            if k not in pivots:
                pivots[k]=v
                break
            v^=pivots[k]
    return len(pivots)

# First nontrivial reversed-boundary prime on the odd branch.
support = []
for p in range(5, 90, 2):
    if any(p % d == 0 for d in range(2, isqrt(p)+1)):
        continue
    r, hits = walk(p)
    for h, label in hits.items():
        if r % 2 == 0 and h % 2 == 0:
            continue
        if label in ('U', 'V') and char(-7 if label == 'U' else -6,p) == -1:
            support.append((p, r, h, label))
assert support == [(89,23,3,'U'), (89,23,20,'U')]
assert depth(89,23) == 64

# At each position the low-to-high bit order is G, L, J69, RU, RV.
# For a shared V hit add the next position's V bit too.
M=240
columns=[]
for i,row in enumerate(Frows):
    for label,(p,h) in [('F',z) for z in row]+[('U',Urows[i]),('V',Vrows[i])]:
        assert all(p%d for d in range(2,isqrt(p)+1))
        r,hits=walk(p)
        step=r&-r
        assert 240%step==0 and (h-2*i-1)%step==0
        assert gcd(M,(r//step)*p)==1 and r%p!=0
        M*=p*(r//step)
        assert 1<=h<r
        assert all(hits.get((h+2*(j-i))%r)==
                   (label if j==i or (label=='V' and j==i+1) else None)
                   for j in range(5))
        dep=depth(p,r)
        assert dep!=0
        x,y=point(p,h)
        assert y!=0
        if label=='F':
            t=1-x
            assert (6*t**5-120*t**3-48*t)%p!=0
            chi=char(2*t*(1-t*t),p)
            assert chi!=0 and char(69,p)!=0
            v=(p%4==3)+2*(chi==-1)+4*(char(69,p)==-1)
        elif label=='U':
            assert char(-7,p)==-1 and (2*x-1)%p==0
            v=8
        else:
            assert char(-6,p)==-1 and x==2
            assert h==r//2-1 and point(p,r//2)==(0,0)
            assert point(p,h+2)==(2,(-y)%p)
            v=16+(512 if i<4 else 0)
        columns.append(v<<(5*i))
        print(2*i,label,p,r,h,dep,v)
assert len(columns)==25 and rank(columns)==25
print("PASS: rank 25, compatible order classes, unit derivatives and depth one.")
