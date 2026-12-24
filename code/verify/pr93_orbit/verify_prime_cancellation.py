"""Finite checks for prime cancellation. AI-assisted with ChatGPT (GPT-6).
Python 3.10+, SymPy, assertions enabled. No prime-density assumption.
"""
import csv
from math import gcd, lcm, prod
from pathlib import Path

from verify_dyadic_levels import walk
from verify_ruler_extension import ROWS, hit, prime
from verify_ruler_isogeny import J, D, P, R, check_order, count, mul, psi

if not __debug__:
    raise RuntimeError('Assertions required')

PRIMES = (49109, 52973, 58477, 61949, 77029, 82373,
          107741, 110261, 117413, 126173, 134989, 207869)


def seed():
    p, N = 4637, 4568
    assert prime(p) and p%8 == 5 and psi(R,p) == P
    assert count(J,p) == count(D,p) == N == 8*571
    assert gcd(N, 3*5*7*11*13*23) == 1
    check_order(R,D,p,N)
    check_order(P,J,p,N//2)
    x, y = mul(543,P,J,p)
    assert (x,y) == (1948,3794) and (1-x)%p == 2690 and hit(543,p) == 1
    i = next(j for j in range(p) if (j*j+1)%p == 0)
    assert [pow((x-e)%p, (p-1)//2, p) for e in (0,1+i,1-i)] == [1,p-1,p-1]
    print('Seed p, N, 543P, t:',p,N,(x,y),(1-x)%p)


def check():
    seed()
    path = Path(__file__).resolve().parents[3]/'notes/data/pr93_dyadic_levels.csv'
    with path.open() as f:
        L = lcm(*(int(row['odd_part']) for row in csv.DictReader(f)))
    U = lcm(L, *(r//(r & -r) for _, r, _, _ in ROWS))
    A = 7438520765 - 4*L
    assert U == L*68877947 and A%4 == 1
    offsets = [row[-1] for row in ROWS]
    assert len(PRIMES) == len(offsets) == len(set(PRIMES)) == 12
    data = []
    print('prime, period, assigned offset, j off, j on (mod period/4)')
    for p, a in zip(PRIMES, offsets):
        assert prime(p) and p%8 == 5 and p > 10000 and p not in {row[0] for row in ROWS}
        r, H = walk(p)
        u = r//4
        assert r%8 == 4 and gcd(u,U) == 1 and all(gcd(u,v)==1 for v,_,_ in data)
        assert all(hit(h,p)==(1 if flag else -1) for h,flag in H.items())
        on = next(h-a for h,flag in H.items() if flag and (h-a-A)%4 == 0
                  and all((h-a+b)%r not in H for b in offsets if a!=b))
        off = next(t for t in range(1,r,4) if all((t+b)%r not in H for b in offsets))
        pair = tuple(((t-A)//4 * pow(U,-1,u))%u for t in (off,on))
        assert pair[0] != pair[1]
        print(p,r,a,*pair)
        data.append((u,H,pair))
    # Exact joint law at offsets 0 and 2 for the first two added primes alone.
    counts = [1,0,0,0]
    for u,H,_ in data[:2]:
        weights = [0]*4
        for j in range(u):
            n = A+4*U*j
            weights[H.get(n%(4*u),0) + 2*H.get((n+2)%(4*u),0)] += 1
        assert weights == [u-2,1,1,0]
        counts = [sum(counts[b^k]*w for b,w in enumerate(weights)) for k in range(4)]
    u,v = data[0][0],data[1][0]
    assert counts == [(u-2)*(v-2)+2,u+v-4,u+v-4,2] and sum(counts) == u*v
    print('First two primes at gap two (++,-+,+-,--):', counts, 'out of', u*v)
    M = prod(u for u,_,_ in data)
    basis = [M//u * pow(M//u,-1,u) for u,_,_ in data]
    residues = set()
    for mask in range(4096):
        j = sum(b*pair[mask>>i & 1] for i,(b,(_,_,pair)) in enumerate(zip(basis,data)))%M
        residues.add(j)
        n = A+4*U*j
        for i,(u,H,_) in enumerate(data):
            hits = [(k,H[(n+a)%(4*u)]) for k,a in enumerate(offsets) if (n+a)%(4*u) in H]
            assert hits == ([(i,1)] if mask>>i & 1 else [])
    assert len(residues) == 4096 and gcd(M,4096) == 1
    # Each residue lifts uniquely to each old phase modulo 4096 by CRT.
    print('Added words, phases, joint classes:',len(residues),4096,4096*len(residues))
    print('PASS')


if __name__ == '__main__':
    check()
