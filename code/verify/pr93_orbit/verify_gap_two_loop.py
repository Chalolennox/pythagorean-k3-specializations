"""Gap-two error equations on the original odd orbit. AI-assisted with ChatGPT (GPT-6).
Python 3.10+, SymPy. Run with assertions enabled.
"""
from fractions import Fraction as Q
from math import isqrt, gcd, lcm
import csv
from pathlib import Path

from orbit_sample import F, original, points
from verify_tail_recurrence import ROWS, LIMIT, active
from verify_dyadic_levels import walk, value
from sympy import primerange

if not __debug__:
    raise RuntimeError('Assertions required')


def angular_bounds():
    # Same substitution and outward rounding as scripts/verify_odd_negative_returns.py.
    N, scale = 100000, 10**10
    root = 0
    a = b = c = d = lo = hi = 0
    for i in range(N-1,-1,-1):
        if not root and F(Q(i,N-i)**2-1) < 0:
            root = i
            assert F(Q(i+1,N-i-1)**2-1) > 0
            c = lo
        p,q = sorted((abs(2*i-N),abs(2*i+2-N)))
        low = p*p*N*N+(N-i-1)**4
        high = q*q*N*N+(N-i)**4
        num = (2*N*scale)**2
        lo += isqrt(num//high)
        hi += isqrt(num//low)+1
        if i == root:
            d = hi
        if i == N//2:
            a,b = lo,hi
    assert root > N//2
    # step of the odd subsequence = twice the angle of P
    return Q(a,hi), Q(b,lo), Q(c,hi), Q(d,lo)


def edges(x):
    return ''.join(str(int(a != b)) for a,b in zip(x,x[1:]))


def xor(a,b):
    assert len(a) == len(b)
    return ''.join(str(int(x != y)) for x,y in zip(a,b))


def partition(m, bounds):
    al,ah,el,eh = bounds
    cuts = []
    for k in range(m):
        for bit in (0,1):
            l,h = bit*el-k*ah,bit*eh-k*al
            assert l//1 == h//1
            cuts.append((l%1,h%1,k,bit))
    cuts.sort()
    assert cuts[0] == (0,0,0,0)
    cuts.append((1,1,0,0))
    words = {}
    for (_,h,_,_),(l,_,_,_) in zip(cuts,cuts[1:]):
        assert h < l
        z = (h+l)/2
        x = ''.join(str(int((z+k*al)%1<el)) for k in range(m))
        words.setdefault(edges(x),set()).add(x)
    return words


def trigger():
    data = {p:walk(p) for p in primerange(5,468)}
    data = {p:(r,h) for p,(r,h) in data.items() if h}
    assert list(data) == [83,197,307,467]
    n = 172831
    bits = [0]*6
    for p,(r,h) in data.items():
        for j in range(6):
            a = (n+2*j)%r
            if a in h:
                assert p!=83 and value(n+2*j,p)!=0
                bits[j] ^= h[a] ^ int(p%4==3)
    assert bits == [0,1,1,0,0,1]
    assert lcm(39,92,163*307,227*467) == 19033609371972
    print('Start, period, correction bits:',n,19033609371972,bits)

    # Count a disjoint subset of progressions. Each prime 197,307,467
    # hits one of three prescribed slots, in any of six permutations.
    r,h = data[83]
    assert r == 39 and all(h.values())
    free = sum(all((a+2*j)%r not in h or value(a+2*j,83)!=0
                   for j in range(6)) for a in range(r*83))
    assert free == 3213
    density = Q(free,r*83)*2*6
    moduli = [r*83]
    for p,order,size in ((197,92,2),(307,163,4),(467,227,2)):
        r,h = data[p]
        assert r == order
        good = [a for a in h if h[a]==int(p%4==1)]
        assert len(good)==size
        for a in good:
            assert all((a+2*j)%r not in h for j in range(-5,6) if j)
            if p%4==3:
                assert sum(value(a+r*k,p)==0 for k in range(p)) == 1
            else:
                assert a%2 == 1
        m = r//gcd(2,r)
        density *= Q(size,m)
        if p%4==3:
            density *= Q(p-1,p)
            m *= p
        assert gcd(lcm(*moduli),m)==1
        moduli.append(m)
    assert density>Q(111,10**6)
    print('Certified subset density among odd starts:',density,float(density))


def check():
    bounds = angular_bounds()
    al,ah,el,eh = bounds
    assert Q(2038,10000) < el < eh < Q(204,1000)
    print('Step and arc enclosures:', *(float(t) for t in bounds))
    small = partition(4,bounds)
    medium = partition(5,bounds)
    assert set(small) == set('000 001 011 100 110 111'.split())
    assert small['111'] == {'0101','1010'}
    assert set(medium) == set('0000 0001 0011 0110 0111 1000 1100 1110 1111'.split())
    assert all(len(v)==1 for v in medium.values())
    print('Four-edge decoder:',sorted((y,next(iter(x))) for y,x in medium.items()))
    for m in range(2,7):
        y = partition(m,bounds)
        missing = {format(i,'0%db'%(m-1)) for i in range(2**(m-1))}-{xor(u,v) for u in y for v in y}
        assert missing == ({'10101'} if m==6 else set())
    assert len(y)==12
    print('Five-edge control words:',sorted(y))
    print('Required residual words under constant W:',sorted(xor(w,'10101') for w in y))
    trigger()
    large = partition(30,bounds)
    assert len(large) == 60 and all(len(v)==1 for v in large.values())
    counts = sorted(set(y.count('1') for y in large))
    assert max(counts) == 14
    print('29-edge words and possible weights:',len(large),counts)

    odd = range(1,10,2)
    g = ''.join(str(int(F(1-q[0])>0)) for q in list(points(9))[::2])
    e = ''.join(str(int(original(n)==1)) for n in odd)
    c = xor(g,e)
    assert (g,c,e) == ('00010','10001','10011')
    y = edges(c)
    assert y == '1001' and y not in medium and y[:3] in small and y[1:] in small
    assert xor(edges(g),y) == edges(e) == '1010'
    print('Archived sample (large primalities assumed), reference, positive C, positive W:',g,c,e)

    # Include ineligible inert hits, since their valuation parity enters C.
    primes = list(primerange(5,LIMIT+1))
    path = Path(__file__).resolve().parents[3]/'notes/data/pr93_dyadic_levels.csv'
    with path.open() as f:
        L = lcm(*(int(row['odd_part']) for row in csv.DictReader(f)))
    U = L*68877947
    exceptions = []
    mean = Q(1)
    for p,u in ROWS:
        assert list(active(u,primes,include_inert=True)) == [p]
        if u%4 == 3:
            r,H = walk(u)
            if H:
                exceptions.append((u,r,H))
                assert r//gcd(r,4*4096*U)>30*len(H)
                continue
        _,H = walk(p)
        mean *= 1-Q(2*sum(H.values()),u)
    assert exceptions == [(16931,8499,{2248:0,6251:0})]
    rho = (1-mean)/2
    assert 0<rho<Q(1,2)
    print('Inert exceptions at the period primes:',exceptions)
    assert 2*el+(1-4*el)*rho>Q(40823,100000)
    print('14-prime bound and conservative edge floor:',float(rho),float(2*el+(1-4*el)*rho))
    print('PASS')


if __name__ == '__main__':
    check()
