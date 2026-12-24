"""Dyadic levels on odd nP. AI-assisted with ChatGPT (GPT-6).
Python 3.10+, SymPy. No large orbit sextic factorizations.
"""
from fractions import Fraction
from math import lcm, isqrt
from pathlib import Path
from io import StringIO
import csv

from sympy import I, Poly, discriminant, expand, resultant, sqrt_mod, symbols
from orbit_local import xcoord
from orbit64 import multiple, M

if not __debug__:
    raise RuntimeError('Run with assertions enabled')


def prime(p):
    return p >= 2 and all(p % j for j in range(2, isqrt(p)+1))


def F(u, v=1):
    return u**6-30*u**4*v**2-24*u**2*v**4-v**6


def torsion_check():
    x, a = symbols('x a')
    h = x*(x*x-2*x+2)
    f = F(1-x)
    assert discriminant(f, x) == 2**6*3**18*23**2
    assert resultant(f, h, x) == -2**7*3**3
    g = F((1-a)*(x-a)-(3*a*a-4*a+2), x-a)
    R = resultant(f, g, x)
    rational = [7, 103, 519521]
    gaussian = [41, 97, 257, 96001, 280937621]
    assert R.subs(a, 0) == 2**17*7*103*519521**2
    z = expand(R.subs(a, 1+I))
    assert expand(z*z.conjugate()) == 2**52*41**2*97**2*257*96001*280937621**2
    for p in rational+gaussian:
        assert prime(p)
        candidates = [0] if p in rational else [1+r for r in sqrt_mod(-1, p, all_roots=True)]
        assert len(candidates) == (1 if p in rational else 2)
        for t in candidates:
            common = Poly(f, x, modulus=p).gcd(Poly(g.subs(a,t), x, modulus=p))
            assert common.degree() <= 2
            # Enumerate the rational roots of the common polynomial.
            if common.degree() == 2:
                _, b, c = map(int, common.all_coeffs())
                roots = [(-b+d)*pow(2,-1,p) % p
                         for d in sqrt_mod(b*b-4*c, p, all_roots=True)]
            elif common.degree() == 1:
                roots = [-int(common.nth(0)) % p]
            else:
                roots = []
            for X in roots:
                assert int(common.eval(X)) % p == 0
                assert any(pow(v, (p-1)//2, p) == p-1 for v in (X, X*(X*X-2*X+2)))
    print('Two-torsion overlap excluded at all eight candidate primes.')


def walk(p):
    # Affine addition by P. Include both parities for an odd period.
    inv = [0, 1]
    for j in range(2, p):
        inv.append(-(p//j)*inv[p % j] % p)
    x = y = 1
    hits = {}
    for i in range(1, 2*p+6):
        t = 1-x
        z = t*t % p
        if ((z-30)*z*z - 24*z - 1) % p == 0:
            e = pow(2*t*(1-z), (p-1)//2, p)
            assert e in (1, p-1)
            hits[i] = int(e == 1)
        if (x,y) == (1,p-1):
            r = i+1
            assert xcoord(r,p)[1] == 0
            return r, {a:e for a,e in hits.items() if r%2 or a%2}
        assert i == 1 or x != 1
        slope = inv[2] if i == 1 else (y-1)*inv[x-1] % p
        x = (slope*slope+1-x) % p
        y = (slope*(1-x)-1) % p
    raise AssertionError(p)


def value(i, p):
    x, v = xcoord(i, p*p)
    assert v % p
    return F(1-x*pow(v,-1,p*p)) % (p*p)


def catalogue():
    data = {}
    out = StringIO(newline='')
    writer = csv.writer(out, lineterminator='\n')
    writer.writerow(['p','r','s','odd_part','eligible_residues','ineligible_residues'])
    primes = [p for p in range(5,10001) if prime(p)]
    assert len(primes) == 1227
    for p in primes:
        r, hits = walk(p)
        if not hits:
            continue
        assert p != 23
        s = (r & -r).bit_length()-1
        u = r >> s
        for a in hits:
            v = value(a,p)
            assert v % p == 0
            if p%4 == 3:
                w = value(a+r,p)
                assert w % p == 0 and v != w
            if s >= 2:
                assert (a+r//2) % r not in hits
        data[p] = (r,s,u,hits)
        writer.writerow([p,r,s,u]+[' '.join(str(a) for a,e in hits.items() if e == flag)
                                     for flag in (1,0)])
    assert len(data) == 97
    target = Path(__file__).resolve().parents[3]/'notes/data/pr93_dyadic_levels.csv'
    assert target.read_text() == out.getvalue()
    table = []
    for j in range(max(s for r,s,u,h in data.values())+1):
        layer = [(p,any(h.values())) for p,(r,s,u,h) in data.items() if s == j]
        table.append((j,len(layer),sum(e for p,e in layer),
                      sum(e or p%4 == 3 for p,e in layer)))
    assert table == [(0,58,32,54),(1,19,13,18),(2,11,7,7),(3,5,2,3),
                     (4,1,1,1),(5,2,2,2),(6,1,0,1)]
    print('s, sextic support, eligible support, nonconstant local correction')
    for row in table:
        print(*row)
    return data


def check_products(data):
    L = lcm(*(u for r,s,u,h in data.values()))
    eligible = {p for p,(r,s,u,h) in data.items() if any(h.values())}
    assert {p for p in eligible if data[p][1] >= 5} == {7349,7517}
    # A shift of 16L fixes all eligible primes except the two at level 5.
    changed = []
    for p in (7349,7517):
        r,s,u,h = data[p]
        E = {a for a,e in h.items() if e}
        G = E ^ {(a-16*L) % r for a in E}
        assert len(G) == 4
        changed.append({a%16 for a in G})
    assert changed == [{5,11},{7,9}]
    assert Fraction(8,3616)+Fraction(8,3808) == Fraction(58,13447)
    print('Eligible sign difference frequency under 16L on odd indices: 58/13447')
    assert {p for p,(r,s,u,h) in data.items() if s >= 6} == {1823}
    assert data[1823] == (448,6,7,{161:0,287:0})
    assert Fraction(4,224)*Fraction(1823,1824) == Fraction(1823,102144)
    print('Limiting correction difference frequency under 32L times odd lifts: 1823/102144')
    # All residues 1 mod 4 modulo 64 at this fixed odd phase.
    start = 7438520765
    print('L', L)
    print('n mod 32, D(n)/64 mod 8, negative-prime list at n,n+2,n+4')
    seen = {}
    triples = []
    assert (start-1)//4 == 1859630191 and L % 8 == 7
    for j in range(16):
        n = start+4*j*L
        d = (multiple(n)-n*pow(5,-1,M)) % 512
        assert d % 64 == 0
        word = d//64
        block = []
        for i, (p0, residue) in enumerate(((1229,137),(4021,1507),(7349,2421))):
            hits = [(p,(n+2*i)%r,h[(n+2*i)%r])
                    for p,(r,s,u,h) in data.items() if (n+2*i)%r in h]
            active = (word%2 == 0, word%4 == 0, word == 4)[i]
            assert hits == ([(p0,residue,1)] if active else [])
            block.append(p0 if active else 0)
        # The start runs backwards through the low three bits of k+1.
        m = (n-1)//4
        assert m % 8 == -(j+1) % 8
        level = min(3, ((j+1) & -(j+1)).bit_length()-1)
        assert min(3, (m & -m).bit_length()-1) == level
        bits = tuple(int(p != 0) for p in block)
        assert bits == (level >= 1, level >= 2, level == 2)
        triples.append(bits)
        entry = word,block
        assert seen.setdefault(n%32,entry) == entry
    assert len(seen) == 8
    for a,(word,block) in sorted(seen.items()):
        print(a,word,block)
    assert triples[:8] == triples[8:]
    cycle = triples[:8]
    assert [sum(column) for column in zip(*cycle)] == [4,2,1]
    for k in range(8):
        for odd in (1,3,5,7):
            shifted = cycle[(k+4*odd)%8]
            diff = tuple(x^y for x,y in zip(cycle[k],shifted))
            assert diff == (0,0,int(k%4 == 3))
    print('Ruler triples, k=0..7:', *(''.join('-' if b else '+' for b in t) for t in cycle))
    print('Negative counts per period: 4 2 1. Product: ++-')
    print('PASS')


if __name__ == '__main__':
    torsion_check()
    check_products(catalogue())
