#!/usr/bin/env python3
"""Independent check of the section 75.3 arithmetic of PR #93.

Written by Claude (a language model), independent of the PR author's scripts.
No human has checked it. Evidence from Claude, not a Certified result.

Checks (exact integer arithmetic, Python standard library only):
  1. p = 767397887 is prime (deterministic Miller-Rabin, bases valid below 3.3e24)
     and r = 47965488 is factored by trial division.
  2. t0 = -47990124 mod p is a common root of D(t) = t^6-30t^4-24t^2-1 and
     8t^2+t-8 mod p (this is the gcd claim of 75.3, checked by root, not by
     polynomial gcd; it does not show the gcd has no other factor).
  3. On y^2 = x^3 - 2x^2 + 2x (the curve implied by the doubling slope
     (3x^2-4x+2)/(2y) and P=(1,1)): P has exact order r mod p, and
     h*P, (r-h)*P have the stated coordinates mod p.
  4. Lift to mod p^2 with affine arithmetic: tt, A, B, xs, d, D(tt) match the
     values stated in 75.3 and the Legendre symbol of -6912*B mod p is +1.
  5. p-adic valuations of D(tt) and d at p are exactly 1 (valuation 1 means
     divisible by p, not by p^2, computed modulo p^2).
Does NOT check: that the curve/point is the one in the note's earlier sections,
the claim C_* = -1, any root-number statement, or anything about Problem H.
Runtime: well under 1 second.
"""
p = 767397887
r = 47965488
h = 12930364

def is_prime(n):
    if n < 2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n % q == 0: return n == q
    d, s = n-1, 0
    while d % 2 == 0: d//=2; s+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x = pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x = x*x % n
            if x == n-1: break
        else: return False
    return True

def factor(n):
    f = {}; q = 2
    while q*q <= n:
        while n % q == 0: f[q] = f.get(q,0)+1; n//=q
        q += 1
    if n > 1: f[n] = f.get(n,0)+1
    return f

def add(U, V, m):
    if U is None: return V
    if V is None: return U
    x, y = U; z, w = V
    if x == z:
        if (y+w) % m == 0: return None
        l = (3*x*x-4*x+2)*pow(2*y,-1,m) % m
    else:
        l = (w-y)*pow(z-x,-1,m) % m
    a = (l*l+2-x-z) % m
    return a, (l*(x-a)-y) % m

def mul(n, Q, m):
    U = None
    for bit in bin(n)[2:]:
        U = add(U,U,m)
        if bit == '1': U = add(U,Q,m)
    return U

def D(t): return t**6-30*t**4-24*t*t-1

ok = True
def check(name, cond):
    global ok
    print(('PASS ' if cond else 'FAIL ')+name); ok = ok and bool(cond)

check('p prime', is_prime(p))
fr = factor(r); print('factorization of r:', fr)
check('r = product of factorization', eval('*'.join(f'{q}**{e}' for q,e in fr.items())) == r)
t0 = (-47990124) % p
check('D(t0) = 0 mod p', D(t0) % p == 0)
check('8t0^2+t0-8 = 0 mod p', (8*t0*t0+t0-8) % p == 0)
P = (1,1)
check('P on curve y^2=x^3-2x^2+2x', (1-2+2-1) == 0)
check('r*P = O mod p', mul(r,P,p) is None)
check('(r/q)*P != O for all prime q|r', all(mul(r//q,P,p) is not None for q in fr))
check('h*P mod p', mul(h,P,p) == (47990125,225811493))
check('(r-h)*P mod p', mul(r-h,P,p) == (47990125,541586394))
m = p*p
Q = mul(h,P,m); tt = (1-Q[0]) % m
A = (1-tt*tt)*pow(1+tt*tt,-1,m) % m
B = 2*tt*pow(1+tt*tt,-1,m) % m
xs = (144-6*B*pow(A,-1,m)) % m
d = (xs**3+4*A*xs-8*B) % m
DD = D(tt) % m
print('tt, D(tt), d =', tt, DD, d)
check('tt = 529169109296010628', tt == 529169109296010628)
check('D(tt) = 744655571*p mod p^2', DD == 744655571*p)
check('d = 352088650*p mod p^2', d == 352088650*p)
check('v_p(D(tt)) = 1', DD % p == 0 and DD != 0 and 744655571 % p != 0)
check('v_p(d) = 1', d % p == 0 and d != 0 and 352088650 % p != 0)
check('Legendre(-6912*B, p) = +1', pow((-6912*B) % p,(p-1)//2,p) == 1)
print('ALL PASS' if ok else 'SOME FAIL')
