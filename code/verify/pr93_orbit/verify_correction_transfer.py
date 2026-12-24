"""Exact local checks for fifteen positions in the odd-branch transfer.
Run python3 verify_correction_transfer.py (standard library, assertions on).
Bit one means a minus sign. Assumed project identities at odd indices:
Wtilde = -sign(F), Vtilde = sign(d)*Wtilde, (W,V)=C*(Wtilde,Vtilde).
C is the parity of the symmetric difference of the eligible sextic
primes and the primes 3 mod 4 occurring to odd valuation in the sextic.

The real specialization at the end is used with continuity and irrational
rotation. The verifier does not evaluate the unknown full correction.
"""
from math import gcd, isqrt, lcm
from fractions import Fraction as Q
if not __debug__:
    raise RuntimeError("Assertions required")
from orbit_local import rows, choices, xcoord, combine, period, hit, mask, display, extra, local

def image(selected,typ):
    S={0}
    for p,r,d,u,v in selected:
        if typ=='correction' and p%4==3: continue
        if typ=='uncorrected' and p%4==1: continue
        a,b=local(p,r,d,u,v)
        S={w^c for w in S for c in (a,b)}
    return S

def check():
    base=2*3**6
    for row in choices:
        for p,r in (row[:2],row[4:6]):
            period(p,r)
            for k in (1,3,5): assert hit(k,p)==0
            base=lcm(base,r)
    for p,r in [(307,163),(12281,1534)]:
        period(p,r)
        base=lcm(base,p*r)
    anchor=mask(12281,12281*1534,0)
    assert display(anchor)=='00001 00001 00001'
    assert len(image(rows,'eligible'))==32768
    assert len(image(rows,'uncorrected'))==8192
    assert len(image(rows,'correction'))==4
    print('Original ranks for eligible, inert, correction: 15, 13, 2.')
    print('Original designated correction words including the anchor:')
    for w in sorted(image(rows,'correction')):
        print(display(w^anchor))

    # Keep the old spacing constraints, fix the thirteen inert switches
    # in their first state, and vary only the fifteen primes 1 mod 4.
    D,L=0,base
    start,T=0,base
    movable=[]
    for p,r,d,u,v in rows+extra:
        a,b=local(p,r,d,u,v)
        assert a.bit_count()==2
        assert b.bit_count()==(3 if p==22993 else 2)
        D,L=combine(D,L,d,p*r)
        if p%4==3:
            start,T=combine(start,T,u,p*r)
        else:
            movable.append((p,p*r,u,v,a,b))
    assert len(movable)==15
    assert D>8 and D%base==0
    assert all(D%(p*r)==d for p,r,d,u,v in rows+extra)
    states={anchor:start}
    for p,z,u,v,a,b in sorted(movable,key=lambda s:s[0]==22993):
        answers={}
        for word,x in states.items():
            for residue,delta in [(u,a),(v,b)]:
                y,M=combine(x,T,residue,z)
                assert y%T==x and y%z==residue
                answers[word^delta]=y
        assert len(answers)==2*len(states)
        states,T=answers,M
        if len(states)==16384: assert all(w.bit_count()%2==1 for w in states)
    assert T==L and set(states)==set(range(32768))
    assert len(set(states.values()))==32768
    for w,x in states.items():
        assert x%base==0
        assert w.bit_count()%2==(x%(22993*5749)==3940)
    print('Extended correction rank 15. All 32768 classes verified.')
    print('Spacing residue',D)
    print('Common modulus',L)
    # Adding a positive multiple of L to D allows D*P to be chosen
    # arbitrarily close to the identity on J(R). Keep this choice fixed.
    # Each start class x mod L then visits any neighborhood of O.
    # The signs below are strict, hence fixed for all three rows there.
    controls=[]
    for t in [Q(-40,9),Q(0),Q(0),Q(-40,9),Q(34440,34969)]:
        A=(1-t*t)/(1+t*t)
        B=2*t/(1+t*t)
        X=144-6*B/A
        f=t**6-30*t**4-24*t**2-1
        d=X**3+4*A*X-8*B
        assert f<0 and d!=0
        controls.append('+' if d>0 else '-')
    assert ''.join(controls)=='++++-'
    print('Real reference rows Wtilde +++++, Vtilde ++++-')
    print('PASS')

if __name__=='__main__':
    check()
