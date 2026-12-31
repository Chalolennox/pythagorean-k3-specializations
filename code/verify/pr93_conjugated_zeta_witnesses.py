#!/usr/bin/env python3
"""Independent exact re-check of finite-field witnesses in
notes/conjugated_arithmetic_zeta_relative_hecke_spectrum.md (PR #93, head 79eb78a).

Written by Claude (a language model), independent of the PR author's scripts
(the PR ships no script for these witnesses). No human has checked this script.

Checks (stdlib only, exact integer arithmetic, no floating point):
  * sec. 10.2 (p=976177) and sec. 10.3 (p=753937): primality, f(t)=0, f'(t),
    Q on J, i^2=-1, T1=(1+i,0) on J, Legendre symbols of -3 and gamma=2t(1-t^2),
    the displayed [8]/[4]/[2] multiplication relations, and the eight displayed
    points of order 3 (distinct x, killed by [3]).
  * sec. 11.5 tables at p=125329 and p=136057: six distinct roots x of f(1-x),
    x(x^2-2x+2) a nonzero square, i the smaller square root of -1, and the sign
    rows c=x-1-i and gamma (gamma=2t(1-t^2), t=1-x).
Curve J: y^2=x^3-2x^2+2x, P=(1,1); f(t)=t^6-30t^4-24t^2-1.
NOT checked: any Galois-theoretic, Hecke, analytic or GRH-conditional claim; the
first two primes of sec. 11.5 (not named in the note); the symbolic identity of
11.2; sec. 12-18; Problem H. A PASS is evidence from Claude, not a human check
and not a Certified result.
Runtime: under 5 seconds.
"""
import sys

def isprime(n):
    if n < 2: return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n % p == 0: return n == p
    d, s = n-1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x = pow(a, d, n)
        if x in (1, n-1): continue
        for _ in range(s-1):
            x = x*x % n
            if x == n-1: break
        else: return False
    return True

def leg(a, p):
    a %= p
    r = pow(a, (p-1)//2, p)
    return 0 if r == 0 else (1 if r == 1 else -1)

def f(t, p): return (t**6 - 30*t**4 - 24*t**2 - 1) % p
def fp(t, p): return (6*t**5 - 120*t**3 - 48*t) % p
def oncurve(P, p): return P is None or (P[1]**2 - (P[0]**3 - 2*P[0]**2 + 2*P[0])) % p == 0

def add(P, Q, p):
    if P is None: return Q
    if Q is None: return P
    x1, y1 = P; x2, y2 = Q
    if x1 == x2 and (y1 + y2) % p == 0: return None
    if P == Q:
        lam = (3*x1*x1 - 4*x1 + 2) * pow(2*y1, -1, p) % p
    else:
        lam = (y2 - y1) * pow(x2 - x1, -1, p) % p
    x3 = (lam*lam + 2 - x1 - x2) % p
    return (x3, (lam*(x1 - x3) - y1) % p)

def mul(n, P, p):
    R = None
    while n:
        if n & 1: R = add(R, P, p)
        P = add(P, P, p); n >>= 1
    return R

ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name)
    ok = ok and bool(cond)

def witness(p, t, ft, Q, i, rels, tors3=None):
    print(f"--- p={p}")
    check("p prime", isprime(p))
    check(f"f({t})=0", f(t, p) == 0)
    check(f"f'({t})={ft}", fp(t, p) == ft)
    check("Q=(1-t,y) on J", Q[0] == (1 - t) % p and oncurve(Q, p))
    P = (1, 1)
    check("P on J", oncurve(P, p))
    check("i^2=-1", i*i % p == p-1)
    T0, T1 = (0, 0), ((1+i) % p, 0)
    check("T0,T1 on J", oncurve(T0, p) and oncurve(T1, p))
    check("T0,T1 are 2-torsion, distinct", mul(2, T0, p) is None and mul(2, T1, p) is None and T0 != T1)
    gamma = 2*t*(1 - t*t) % p
    print(f"    gamma={gamma}, (-3/p)={leg(-3,p)}, (gamma/p)={leg(gamma,p)}")
    check("(-3/p)=+1", leg(-3, p) == 1)
    check("(gamma/p)=-1", leg(gamma, p) == -1)
    for n, A, tgt in rels:
        check(f"[{n}]{A}= {tgt}", oncurve(A, p) and mul(n, A, p) == tgt)
    if tors3:
        pts = set()
        for A in tors3:
            check(f"{A} on J, [3]A=O, y!=0", oncurve(A, p) and mul(3, A, p) is None and A[1] % p != 0)
            pts.add(A); pts.add((A[0], -A[1] % p))
        check("4 distinct x, 8 distinct nonidentity points", len({A[0] for A in tors3}) == 4 and len(pts) == 8)

p = 976177
witness(p, 235175, 629206, (741003, 195074), 197418,
        [(8, (43393, 555355), (1, 1)), (8, (193722, 607395), (741003, 195074)),
         (4, (210727, 93841), (0, 0)), (4, (5416, 386678), ((1+197418) % p, 0))])
p = 753937
witness(p, 302941, 321224, (450997, 282856), 164055,
        [(4, (129878, 17628), (1, 1)), (4, (293785, 718814), (450997, 282856)),
         (2, (294493, 104897), (0, 0)), (2, (386598, 279237), ((1+164055) % p, 0))],
        tors3=[(198978, 235110), (438244, 181163), (459578, 19623), (662389, 225305)])
check("p=753937 gamma=120042", 2*302941*(1 - 302941**2) % 753937 == 120042)

def table(p, i, xs, crow, grow):
    print(f"--- sec 11.5 p={p}")
    check("p prime", isprime(p))
    check("i^2=-1 and i is the smaller root", i*i % p == p-1 and i < p - i)
    roots = [x for x in range(p) if f((1 - x) % p, p) == 0]
    print("    all roots of f(1-x):", roots)
    check("roots equal displayed list (six, distinct)", roots == xs and len(set(xs)) == 6)
    for x, c, g in zip(xs, crow, grow):
        t = (1 - x) % p
        check(f"x={x}: x(x^2-2x+2) nonzero square", leg(x*(x*x - 2*x + 2), p) == 1)
        cs = leg(x - 1 - i, p); gs = leg(2*t*(1 - t*t), p)
        check(f"x={x}: c sign {c}, gamma sign {g}", cs == (1 if c == '+' else -1) and gs == (1 if g == '+' else -1))

table(125329, 32773, [10263,37280,45627,79704,88051,115068], "-++++-", "+----+")
table(136057, 8190, [10781,49139,53012,83047,86920,125278], "------", "-+--+-")
print("ALL PASS" if ok else "SOME CHECKS FAILED")
sys.exit(0 if ok else 1)
