"""A one-position correction change in the 15-bit construction.
Run python3 verify_single_flip.py (Python 3.10+, standard library).
All tests concern designated primes. No assumption on the residual
correction or actual root numbers is used in the finite computations.

Addition of multiples of the printed modulus L lets us choose a
single D and 15 positive shifts with real elliptic phases as near
zero as desired. Choose each shift larger than the sum of previous
shifts plus the block diameter 2*D+8. Use the same lifts everywhere.
Restrict the base start to its congruence class near phase zero.
By continuity the real signs at all 32768 vertices then agree.
"""
from math import gcd, isqrt, lcm
from fractions import Fraction as Q
if not __debug__:
    raise RuntimeError("Assertions required")
from orbit_local import rows, choices, xcoord, combine, period, hit, mask, display, extra, local

def check_flip():
    base=2*3**6
    for row in choices:
        for p,r in (row[:2],row[4:6]):
            period(p,r)
            for k in [1,3,5]:
                assert hit(k,p)==0
            base=lcm(base,r)
    for p,r in ((307,163),(12281,1534)):
        period(p,r)
        base=lcm(base,p*r)
    anchor=mask(12281,12281*1534,0)
    D,L=0,base
    m0,T=0,base
    switches=[]
    for p,r,d,u,v in rows+extra:
        a,b=local(p,r,d,u,v)
        assert a.bit_count()==2 and b.bit_count()==(3 if p==22993 else 2)
        D,L=combine(D,L,d,p*r)
        if p%4==3:
            m0,T=combine(m0,T,u,p*r)
        else:
            switches.append((p,p*r,u,v,a,b))
    assert len(switches)==15 and D>8
    assert all(D%(p*r)==d for p,r,d,u,v in rows+extra)
    states={anchor:(m0,0)}
    for j,(p,z,u,v,a,b) in enumerate(switches):
        new={}
        for w,(m,code) in states.items():
            for bit,t,c in [(0,u,a),(1,v,b)]:
                n,M=combine(m,T,t,z)
                assert n%T==m and n%z==t
                new[w^c]=(n,code | (bit<<j))
        states,T=new,M
        assert len(states)==2**(j+1)
    assert T==L and len(set(states.values()))==32768
    full=(1<<15)-1
    start,zero=states[full]
    # Orient every input bit from the all-negative designated word.
    shifts=[None]*15
    columns=[]
    for j,(_,_,_,_,a,b) in enumerate(switches):
        columns.append(a^b)
        x,u=states[full^a^b]
        assert u==zero^(1<<j)
        shifts[j]=(x-start)%L
    def add(bits,ls):
        return sum(v for j,v in enumerate(ls) if (bits>>j)&1)%L
    def primes(bits):
        return [p for j,(p,*_) in enumerate(switches) if (bits>>j)&1]
    # A single additive configuration simultaneously realizes every word.
    for w,(x,u) in states.items():
        assert x==(start+add(u^zero,shifts))%L
    costs=[(states[full^(1<<j)][1]^zero).bit_count() for j in range(15)]
    print("Single-position costs",costs)
    assert min(costs)==5 and costs.index(5)==4 and costs.count(5)==1
    change=zero^states[full^16][1]
    assert set(primes(change))=={22993,41057,47657,49697,131561}
    H=add(change,shifts)
    affected=set()
    for w,(x,u) in states.items():
        if (u^zero)&change: continue
        t,c=states[w^16]
        assert (t-x)%L==H and (c^u)==change
        affected.add((w,w^16))
    assert len(affected)==1024

    return start,D,H,L,affected

if __name__=='__main__':
    start,spacing,lag,modulus,pairs=check_flip()
    print("32768 vertices. Parallel pairs:",len(pairs))
    print("Start, spacing, lag residues modulo",modulus)
    print(start,spacing,lag,sep="\n")
