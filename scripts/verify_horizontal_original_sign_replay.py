#!/usr/bin/env python3
"""Recompute original (untwisted) root signs and horizontal triangle data.

Uses the archived complete factorizations (not the zero-twist root signs).
Local formula: paper/paper.md, F.28 and Appendix B; compare
code/root_number_formula.py. Standard-library Jacobi and Euler checks;
if SymPy is available, also cross-check Jacobi values and use isprime
(a probable-prime test for large integers, not a primality certificate).
With --stdlib-only, archived primalities are premises, not new checks.
No growing-sextic refactorization. Measured stdlib runtime under 1 s.
Run from repository root:
    python scripts/verify_horizontal_original_sign_replay.py --stdlib-only
"""
from fractions import Fraction as Q
from math import gcd, prod
from pathlib import Path
import json
import sys

if '--stdlib-only' not in sys.argv:
    try:
        from sympy import isprime, jacobi_symbol
    except ImportError:
        isprime = jacobi_symbol = None
else:
    isprime = jacobi_symbol = None

S2 = {(0,1),(1,0),(4,9),(8,1),(9,4),(12,9),(15,0),(15,8)}
P = (Q(1), Q(1))

def add(R, P):
    if R is None:
        return P
    x, y = R
    z, w = P
    m = (3*x*x-4*x+2)/(2*y) if x == z else (w-y)/(z-x)
    X = m*m+2-x-z
    Y = m*(x-X)-y
    assert Y*Y == X**3-2*X*X+2*X
    return X, Y

def F(t):
    u, v = t.numerator, t.denominator
    return u**6-30*u**4*v**2-24*u**2*v**4-v**6

def jac(a, n):
    """Exact binary Jacobi symbol, including composite odd n."""
    assert n > 0 and n % 2 == 1
    original_a, original_n = a, n
    a %= n
    s = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                s = -s
        a, n = n, a
        if a % 4 == n % 4 == 3:
            s = -s
        a %= n
    ans = s if n == 1 else 0
    if jacobi_symbol is not None:
        assert ans == int(jacobi_symbol(original_a, original_n))
    return ans

def primality_scope():
    return ('SymPy isprime screening and Jacobi cross-check (not a new primality certificate)'
            if isprime is not None else
            'Archived primalities assumed; exact factor products and Jacobi/Euler replay')

def signs(t, row):
    u, v = t.numerator, t.denominator
    d = gcd(gcd(v*v-u*u, 2*u*v),v*v+u*u)
    a,b,c = (v*v-u*u)//d,2*u*v//d,(v*v+u*u)//d
    N = abs(F(t))
    for p in (2,3):
        while N % p == 0:
            N //= p
    assert row['status'] == 'complete'
    ps = list(map(int,row['primes']))
    assert N == int(row['N']) == prod(ps)
    assert len(ps) == len(set(ps)) and all(p >= 5 and p % 2 for p in ps)
    if isprime is not None:
        assert all(isprime(p) for p in ps)
    a9,b9 = a*pow(c,-1,9)%9, b*pow(c,-1,9)%9
    a16,b16 = a*pow(c,-1,16)%16, b*pow(c,-1,16)%16
    w2 = -1 if (a16,b16) in S2 else 1
    w3 = -1 if (a9,b9) == (3,8) else 1
    local = [-jac(a*b,p) for p in ps]
    # Euler criterion, independent of the binary reciprocity implementation.
    # Valid as a prime-character check under the archived primality premises.
    for p, s in zip(ps, local):
        assert pow(a*b % p, (p-1)//2, p) == (-s) % p
    two_c = jac(2,c)
    assert all(s in (-1,1) for s in local) and two_c in (-1,1)
    W = -w2*w3*two_c*prod(local)
    return W,w2,w3,two_c,local

def edgeJ(t,s):
    r = (s/t)*(s-t)
    n = abs(F(t)*F(s))
    return jac(r.numerator,n)*jac(r.denominator,n)

def sign_string(xs):
    return ''.join({-1:'-',0:'0',1:'+'}[x] for x in xs)

def main():
    data = json.loads((Path(__file__).resolve().parents[1]/
                       'data/factorizations.json').read_text())
    rows = {(r['orbit'],r['n']):r for r in data['entries']}
    R = None
    t = {}
    W = {}
    Wt = {}
    print(primality_scope())
    print('n branch w2 w3 (2/c) local_p original_W')
    for n in range(1,13):
        R = add(R,P)
        t[n] = 1-R[0]
        for orbit, s in [('nP',t[n]),('nP+T',1-2/R[0])]:
            row = rows.get((orbit,n))
            if row is None or row['status'] != 'complete':
                continue
            w,w2,w3,c,loc = signs(s,row)
            print(n,orbit,w2,w3,c,sign_string(loc),w)
            if orbit == 'nP':
                assert (w2,w3,c) == (-1,1,1)
                assert loc == [-jac(-6*s.numerator*s.denominator,int(p))
                               for p in row['primes']]
                W[n] = w
            else:
                Wt[n] = w
    # Independent comparison with F.31's canonical original-curve table.
    assert [W[n] for n in range(2,10)] == [-1,-1,-1,-1,1,1,-1,1]
    assert [Wt[n] for n in range(2,10)] == [1,-1,-1,-1,-1,1,-1,1]
    # Reproduce the recorded vertical relative law at these finite indices.
    # This is a transfer-derived companion sign, not a fresh factorization.
    Rv = {}
    for n in range(2,10):
        A = (1-t[n]**2)/(1+t[n]**2)
        B = 2*t[n]/(1+t[n]**2)
        x = 144-6*B/A
        d = x**3+4*A*x-8*B
        Rv[n] = (-1)**(n+1)*(1 if d>0 else -1)
    assert [Rv[n] for n in range(2,10)] == [-1,1,-1,-1,-1,1,-1,1]
    V = {n:W[n]*Rv[n] for n in Rv}
    print('n original_W vertical_R companion_V_from_R')
    for n in Rv:
        print(n,W[n],Rv[n],V[n])
    print('n J1 J2 W_(n+1)W_(n+2) Q S1 S2')
    qs = []
    for n in range(2,8):
        a,b = edgeJ(t[n],t[n+1]),edgeJ(t[n],t[n+2])
        assert a*b in (-1,1)
        p = W[n+1]*W[n+2]
        s1,s2 = W[n]*W[n+1]*a,W[n]*W[n+2]*b
        q = p*a*b
        assert q == s1*s2
        qs.append(q)
        print(n,a,b,p,q,s1,s2)
    assert qs == [1,1,-1,1,-1,1]
    print('agreement Q, (-1)^n:',sum(q==(-1)**n for n,q in enumerate(qs,2)),'/',len(qs))
    print('n triangle (J, original pair, relative pair, companion pair)')
    for n in range(2,8):
        print(n,[(edgeJ(t[i],t[j]),W[i]*W[j],Rv[i]*Rv[j],V[i]*V[j])
                 for i,j in [(n,n+1),(n+1,n+2),(n,n+2)]])
    print('PASS')

if __name__ == '__main__':
    main()
