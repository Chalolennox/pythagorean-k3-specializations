"""Finite inputs to the conditional primitive-point argument.
AI-assisted with ChatGPT (GPT-6). Python 3.10+, assertions enabled.
No assumption about the distribution of primitive reductions is tested.
"""
from math import lcm
from verify_ruler_extension import prime, factors

if not __debug__:
    raise RuntimeError('Run with assertions enabled')

J = (-2, 2)
D = (4, -4)
P = (1, 1)
R = (2, 4)


def add(q, t, curve, p):
    if q is None:
        return t
    if t is None:
        return q
    a, b = curve
    x, y = q
    X, Y = t
    if x == X:
        if (y+Y) % p == 0:
            return None
        m = (3*x*x+2*a*x+b)*pow(2*y, -1, p) % p
    else:
        m = (Y-y)*pow(X-x, -1, p) % p
    u = (m*m-a-x-X) % p
    v = (m*(x-u)-y) % p
    assert (v*v-u*(u*u+a*u+b)) % p == 0
    return u, v


def mul(n, q, curve, p):
    result = None
    for bit in bin(n)[2:]:
        result = add(result, result, curve, p)
        if bit == '1':
            result = add(result, q, curve, p)
    return result


def check_order(q, curve, p, n):
    assert mul(n, q, curve, p) is None
    assert all(mul(n//ell, q, curve, p) is not None for ell in factors(n))


def count(curve, p, killed_by=None):
    a, b = curve
    roots = [0]*p
    for y in range(p):
        roots[y*y % p] += 1
    if killed_by is None:
        return 1+sum(roots[x*(x*x+a*x+b) % p] for x in range(p))
    return 1+sum(mul(killed_by, (x,y), curve, p) is None
                 for x in range(p) for y in range(p)
                 if (x*(x*x+a*x+b)-y*y) % p == 0)


def psi(q, p):
    if q is None or q[0] == 0:
        return None
    x, y = q
    return ((x*x+4*x-4)*pow(4*x, -1, p) % p,
            y*(x*x+4)*pow(8*x*x, -1, p) % p)


def check():
    assert [p+1-count(J,p) for p in (3,5,7)] == [-2,-2,-4]
    p = 360637
    assert prime(p) and p%8 == 5 and psi(R,p) == P
    N = 2**15 * 11
    assert count(J,p) == count(D,p) == N
    check_order(R,D,p,N)
    check_order(P,J,p,N//2)
    q = mul(15189,P,J,p)
    assert q == psi(mul(15189,R,D,p),p)
    x, y = q
    t = (1-x) % p
    assert (t**6 - 30*t**4 - 24*t*t - 1) % p == 0
    assert pow(2*t*(1-t*t), (p-1)//2, p) == 1
    i = next(j for j in range(p) if (j*j+1)%p == 0)
    symbols = [pow((x-e)%p, (p-1)//2, p) for e in (0,1+i,1-i)]
    assert symbols == [1,p-1,p-1]
    print('Seed p, N, Q, t:',p,N,q,t)
    print('Orders of R and P:', N,N//2, 'target square tests: +--')
    p = 577
    assert prime(p)
    assert count(D,p,8) == 64 and count(J,p,8) == 32
    print('8-torsion counts at 577 on Jprime and J: 64, 32')
    small = (3,5,7,11,13,23)
    m = lcm(24,11,*(q*(q*q-1) for q in small))
    assert m & -m == 16
    print('Auxiliary exponent:',m,'initial binary depth: 7')
    # The coefficient of t in det(I-A(I+tB)) is odd for every
    # possible leading matrix B with odd lower-left entry.
    for a in (0,1):
        for b in (0,1):
            for d in (0,1):
                for j in range(7,20):
                    t = 1 << j
                    det = (-t*(a+1))*(-t*d) - (-1-t*(b+d))*(-t)
                    assert det % (2*t) == t
    print('PASS')


if __name__ == '__main__':
    check()
