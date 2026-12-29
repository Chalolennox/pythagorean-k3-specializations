# Observed runtime about 0.72 s with assertions enabled (SymPy).
"""Arithmetic F9 planes on the original orbit. Python 3.10+, SymPy.
AI-assisted with ChatGPT. Run with assertions.
"""
import json
from fractions import Fraction
from itertools import product
from math import isqrt, prod, gcd
from pathlib import Path
from sympy import symbols, resultant, isprime, sqrt_mod
from sympy.ntheory.modular import crt
from verify_order_pair_rotation import read, values, sextic, orbit
from verify_ten_full_transfer import verify as verify10

if not __debug__:
    raise RuntimeError("Enable assertions")


def third():
    t = symbols("t")
    assert resultant(sextic(t),1+6*t*(1+t),t) == 71*38231
    for p,k in [(71,16),(38231,12577)]:
        assert isprime(p)
        assert [x for x in range(p) if not (1+6*x*(1+x))%p and not sextic(x)%p] == [k]
        assert pow(1-k,(p-1)//2,p) == p-1
    # Four different nonzero projective types, then the zero type.
    start, step = 4467089039, 4526107716
    types = set()
    for p, d in [(83,39), (197,92), (307,163), (1319,654), (823,426)]:
        assert step % d == 0
        t = orbit(p, d, start % d)
        assert pow(2*t*(1-t*t), (p-1)//2, p) == 1
        A, B = values(t, p)
        if p != 823:
            assert A or B
            slope = B*pow(A, -1, p) % p if A else None
            types.add(-1 if slope == p-1 else slope)
        else:
            assert (A, B) == (0, 0)
    assert types == {0, None, 1, -1}
    p = 823
    t = orbit(p,426,215)
    assert t == 816 and values(t,p) == (0,0)
    m = 2*t*(1-t*t)*pow(3,-1,p) % p
    roots = sqrt_mod(1-t,p,all_roots=True)
    assert {read((1,3*pow(int(h),-1,p)),m,1,p) for h in roots} == {669,154}


def plane(N,D,A,B):
    def add(x,y):
        return (x+y)*(1-3*x*y*pow(2*D,-1,N)) % N

    T = {(a,b):add(a*A,b*B) for a,b in product((-1,0,1),repeat=2)}
    assert len(set(T.values())) == 9
    J = {w:T[-b,a] for (a,b),w in T.items()}
    for w in J:
        assert w*(w*w-D)%N == 0
        assert J[J[w]] == -w%N
        for v in J:
            assert J[add(w,v)] == add(J[w],J[v])
    cycles = []
    for w in (A, add(A,B)):
        cycles.append([w,J[w],(-w)%N,(-J[w])%N])
    assert set(sum(cycles,[])) == set(J)-{0}
    print("cycles modulo",N,cycles)
    return set(J)


def replay(entries):
    archive = {e["n"]:e for e in entries if e["orbit"]=="nP"}
    target = {2:[(1,0,0)],3:[(1,1,-1)],4:[(1,0,-1)],5:[(1,0,0)],
              6:[(1,1,1),(1,0,1)],7:[(1,-1,-1),(1,1,-1)],
              8:[(1,1,0)],9:[],10:[(0,1,1),(0,1,0)],
              12:[(1,0,0),(1,1,-1),(1,1,0)]}
    x = y = Fraction(1)
    for n in range(1,13):
        t = 1-x
        u,v = t.as_integer_ratio()
        l = Fraction(1,2) if n == 1 else (y-1)/(x-1)
        x = l*l + 1-x
        y = l*(1-x)-1
        N = abs(int(sextic(t)*v**6))
        D = 2*u*v*(v*v-u*u)
        if n == 1:
            assert N == 1
            continue
        if n == 11:
            continue
        a,b,c = map(isqrt,(v-u,v,u*u+v*v))
        assert (a*a,b*b,c*c)==(v-u,v,u*u+v*v)
        record = archive[n]
        ps = sorted(map(int,record["primes"]))
        if n == 10:
            # Preserve the historical two-plane reading test; the new verifier
            # proves the 81-root whole transfer using all five factors.
            assert record["status"] == "complete" and prod(ps) == N
            assert verify10(verbose=False)
            ps = [p for p in ps if p in (547,2557,12323894684537)]
        assert all(isprime(p) for p in ps) and len(set(ps)) == len(ps)
        if n == 10:
            assert ps == [547, 2557, 12323894684537]
            assert [p for p in ps if pow(D, (p-1)//2, p) == 1] == [547, 12323894684537]
        M = prod(ps)
        assert N%M==0 and gcd(N//M,M)==1 and (M==N)==(n!=10)
        triples,types = [],[]
        for p in ps:
            if pow(D,(p-1)//2,p) != 1:
                triples.append((0,0,0))
                continue
            m1,m2 = -2*u,6*u*(u+v)
            L1=(u*u-v*v)**2*pow(9*u*b*c,-1,p)%p
            L2=a*b*pow(3,-1,p)%p
            z = (read((c,b),m1,L1,p),read((a*b,1),m2,L2,p),read((v,1),m2,L2,p))
            assert all(w*(w*w-D)%p == 0 for w in z)
            assert tuple(w*pow(v*v,-1,p)%p for w in z[:2]) == values(u*pow(v,-1,p)%p,p)
            basis = next(w for w in z if w)
            types.append(tuple(0 if w==0 else 1 if w==basis else -1 for w in z))
            triples.append(z)
        assert types == target[n]
        A,B,C = [int(crt(ps,row)[0]) for row in zip(*triples)]
        print(n,t,types)
        if n in (6,7,10,12):
            S = plane(M,D,B,C) if n==10 else plane(M,D,A,B)
            if n==12:
                assert C not in S and len(types)==3


if __name__ == "__main__":
    third()
    path = Path(__file__).resolve().parents[3]/"data/factorizations.json"
    replay(json.loads(path.read_text())["entries"])
