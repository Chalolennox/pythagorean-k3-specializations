"""Exact restrictions on the tail left by a FIXED set of 24 primes.
Run python3 verify_tail_patterns.py (standard library, assertions on).
Slot j means the odd index n+2*j on J: y^2=x^3-2*x^2+2*x, P=(1,1).
Write W=B*T where B is the eligible-prime sign for the fixed set.
All conclusions about -B are unconditional. Identifying T with -B
on all sufficiently late blocks requires eventual W=-1.
"""
from math import gcd, lcm, isqrt
from itertools import product
if not __debug__:
    raise RuntimeError("Assertions required")
from orbit_local import choices, xcoord, combine

def label(i,p):
    x,v=xcoord(i,p)
    if not v%p: return None
    t=(1-x*pow(v,-1,p))%p
    z=t*t%p
    if ((z-30)*z*z-24*z-1)%p: return None
    return 'A' if pow(2*t*(1-z),(p-1)//2,p)==1 else 'I'

def slot(i,r):
    # Solve 2*k+1=i mod r.
    if r%2: return (i-1)*pow(2,-1,r)%r
    assert i%2
    return ((i-1)//2)%(r//2)

def hits(p,r):
    assert all(p%d for d in range(2,isqrt(p)+1))
    assert xcoord(r,p)[1]==0
    # Walk the first half of the cyclic orbit. The second half has
    # identical x-coordinates in reverse order, by negation.
    x=y=1
    E=set()
    for i in range(1,r//2+1):
        if i%2 or r%2:
            t=1-x
            z=t*t%p
            if ((z-30)*z*z-24*z-1)%p==0 and pow(2*t*(1-z),(p-1)//2,p)==1:
                assert label(i,p)=='A'
                E.update((slot(i,r),slot(r-i,r)))
        if i<r//2:
            slope=(p+1)//2 if i==1 else (y-1)*pow(x-1,-1,p)%p
            x=(slope*slope+1-x)%p
            y=(slope*(1-x)-1)%p
    return r//gcd(r,2),sorted(E)

def check():
    H={}
    for s,r,x,c,q,d,y,z in choices:
        assert abs(s-q)==2
        for p,m in [(s,r),(q,d)]:
            assert p not in H
            H[p]=hits(p,m)
        assert label(x,s)==c and label(y,q)=='A' and label(z,q)=='I'
    A={p:data for p,data in H.items() if data[1]}
    assert len(H)==24 and len(A)==17
    sep=min(((a-b)%m,p) for p,(m,E) in A.items() for a in E for b in E if a!=b)
    assert sep==(115,159673)
    # At most one hit from each prime in any 115 consecutive slots.
    # Record the exact common factors for CRT placement of the hits.
    special={2391091:{0,2},2725691:{1},2733331:{1}}
    for p,(m,E) in A.items():
        if p in special: assert {a%3 for a in E}==special[p]
        for q,(d,D) in A.items():
            if p!=q:
                assert gcd(m,d)==(3 if p in special and q in special else 1)
        for i in range(3):
            # Ability to turn off an unused prime, even with starting
            # k fixed modulo 3 if its modulus is divisible by 3.
            assert any(all((b+j)%m not in E for j in range(115))
                       for b in range(i,m,3))
    # 14 unrestricted primes, two taking hits in the same mod-3
    # class and one taking a different class. To place 17 hits,
    # choose two desired positions in one class and a third in
    # another. All smaller targets work, including monochromatic
    # ones of size 16. Verify this for every residue-count triple.
    for counts in product(range(18),repeat=3):
        w=sum(counts)
        if w>17: continue
        capacity=max(min(2,counts[i])+min(1,w-counts[i]) for i in range(3))
        possible=w-capacity<=14
        assert possible==(w<17 or max(counts)<17)
    print('17 active primes. Minimum separation:',sep)
    print('All length-17 words occur for -B. At length 18 only all-plus is missing.')
    # For the specific CRT cylinders check the entire extended word.
    # For each selected prime, record all relative hits by its period.
    left,right=-114,6812
    options=[]
    for j,(s,r,x,c,q,d,y,z) in enumerate(choices):
        row={}
        for u,flag in [(y,'A'),(z,'I')]:
            b,m=combine((x-2*j)%r,r,(u-2*j)%d,d)
            pos=set()
            for p,period,h in [(s,r,x),(q,d,u)]:
                R,E=H[p]
                for a in E:
                    first=left+(j+a-slot(h,period)-left)%R
                    pos.symmetric_difference_update(range(first,right+1,R))
            row[c!=flag]=(b,m,pos)
        assert len(row)==2
        options.append(row)
    classes=set()
    for word in product((False,True),repeat=12):
        # word=True means negative B, hence positive -B.
        b,m=17,2*3**6
        pos=set()
        for row,bit in zip(options,word):
            t,d,hits_in_window=row[bit]
            b,m=combine(b,m,t,d)
            pos.symmetric_difference_update(hits_in_window)
        expected={left,right}|{j for j,v in enumerate(word) if v}
        if word[1]: expected.add(1268)
        assert pos==expected,(word,pos)
        classes.add((b,m))
    assert len(classes)==4096
    print('All 4096 classes checked from slot -114 through 6812 inclusive.')
    print('Positive slots of -B: endpoints, central positive slots,')
    print('and slot 1268 exactly when slot 1 is positive.')
    print('With all central slots negative the positive return gap is',right-left)

if __name__=='__main__':
    check()
