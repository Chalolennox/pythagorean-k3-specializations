"""Three blocks of five odd indices with repeated eligible primes.
Python 3.10+, standard library, run with assertions enabled.
No factorization of large sextics. Assertions concern fixed local data.
"""
from math import gcd, isqrt, lcm
if not __debug__:
    raise RuntimeError('Enable assertions')
from orbit_local import rows, choices, xcoord, combine, period, hit, mask, display, extra, local

def check():
    # Use p*r to preserve valuations one for all assigned hits by
    # the formal group. At the old primes only the period is needed
    # for nonhits. Include both designated anchor primes to depth two.
    base=2*3**6
    for row in choices:
        for p,r in (row[:2],row[4:6]):
            period(p,r)
            for k in [1,3,5]: assert hit(k,p)==0
            base=lcm(base,r)
    anchor=0
    for p,r in ((307,163),(12281,1534)):
        period(p,r)
        base=lcm(base,p*r)
        anchor^=mask(p,p*r,0)
    assert display(anchor)=='10011 10011 10011'
    b,L=0,base
    switches=[]
    for p,r,d,u,v in rows:
        period(p,r)
        assert gcd(L,p*r)==1
        b,L=combine(b,L,d,p*r)
        A=mask(p,u,d)
        B=mask(p,v,d)
        print(p,display(A),'or',display(B))
        assert A.bit_count()==2
        assert B.bit_count()==(3 if p==22993 else 2)
        switches.append((p*r,u,v,A,B))
    assert b>8 and b%base==0
    assert all(b%(p*r)==d for p,r,d,u,v in rows)
    print('Common block spacing',b)
    print('Common start modulus',L)
    # Compute the affine image and one explicit CRT class per word.
    states={0:0}
    mod=base
    for j,(z,u,v,A,B) in enumerate(switches):
        new={}
        for w,a in states.items():
            for start,local in [(u,A),(v,B)]:
                c,m=combine(a,mod,start,z)
                assert 0<=c<m and c%mod==a and c%z==start
                new[w^local]=c
        mod=m
        states=new
        assert len(states)==2**(j+1)
        if j==13:
            assert set(states)=={w for w in range(1<<15) if w.bit_count()%2==0}
            print('All 16384 even words, no odd words')
    assert mod==L and len(set(states.values()))==32768
    assert set(states)==set(range(32768))
    target=anchor^32767
    assert display(target)=='01100 01100 01100'
    for w,c in states.items():
        assert c%base==0
        assert (w^target).bit_count()%2==(c%(22993*5749)==3934)
    print('All 32768 words. Start for zero required remainder:',states[target])
    print('Start for one required bit in first position:',states[target^1])

def verify_divisor_facts():
    # For the five-step and general affine separation argument.
    # Norm of (1-t)(1+t^2) equals F(1)*g(-1)^2 for F(t)=g(t^2).
    def g(z): return z**3-30*z*z-24*z-1
    assert g(-1)<0 and g(0)<0 and g(1)<0 and (-1-60+96-8)>0
    assert g(1)*g(-1)**2==-3456
    period(83,39)
    assert all(xcoord(d,83)[1] for d in (3,13))
    period(307,163)
    assert xcoord(1,307)[1]!=0
    for i,t in [(12,33),(16,51)]:
        x,v=xcoord(i,83)
        assert (1-x*pow(v,-1,83))%83==t and g(t*t)%83==0
        assert (6*t**5-120*t**3-48*t)%83 and (1-t)*(1+t*t)%83
    print("Order of P modulo 83 is 39 and modulo 307 is 163.")
    print("Sextic points modulo 83 include orders 13 and 39.")
if __name__=='__main__':
    check()
    verify_divisor_facts()
    print("PASS")
