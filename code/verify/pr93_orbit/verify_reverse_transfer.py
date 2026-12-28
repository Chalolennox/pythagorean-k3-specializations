# Observed runtime about 1.6 s with assertions enabled (python-flint).
"""Reverse vector transfer at 7P. PR #93. AI-assisted with ChatGPT.
Python 3.10+ and python-flint. Run with assertions enabled.
"""
from itertools import product
from verify_7p_vector_transfer import check as check_source

if not __debug__:
    raise RuntimeError("Enable assertions")

F = (-1, 0, 1)
pairs = list(product(F, repeat=2))
zero = (0, 0)


def neg(x):
    return tuple(-a for a in x)


def rot(x):
    return -x[1], x[0]


def plus(x, y):
    return tuple((a+b+1) % 3-1 for a,b in zip(x,y))


def seven():
    # Use the two original marked generators and four extra CRT coordinates
    # certified separately in check_source(). No original rotation is used.
    def J(z):
        x,u,v = z
        return u,neg(x),rot(v)

    def section(x):
        return x,rot(x),zero

    def corrected(z):
        x,u,v = z
        return rot(x),rot(u),rot(v)

    def quotient(z):
        x,u,v = z
        return neg(plus(x,neg(rot(u))))  # (x - T u)/2 in F_3

    def K(x):
        return J(section(x))[0]

    for x in pairs:
        assert J((x,zero,zero))[0] == zero
        assert quotient(section(x)) == section(x)[0] == x
        assert K(K(x)) == neg(x)
        assert J(section(x)) == section(K(x))

    diff, leakage = set(), set()
    for z in product(pairs, repeat=3):
        assert J(J(z)) == corrected(corrected(z)) == tuple(map(neg,z))
        assert corrected(z)[0] == K(z[0])
        assert quotient(J(z)) == K(quotient(z))
        if z[0] == zero:
            leakage.add(J(z)[0])
        diff.add(tuple(plus(a,neg(b)) for a,b in zip(corrected(z),J(z))))
    assert len(diff) == len(leakage) == 3**2
    print("7P: zero compression, stable lift and quotient, minimum repair rank 2")


def intermediate():
    # Eight-dimensional example. E = last two pairs, E0 = last pair.
    # In X the first pair is leakage and the second survives in the quotient.
    # Nontrivial shears exercise the general section and repair formulas.
    def shear(z):
        a,b,c,d = z
        return plus(a,b),b,plus(c,b),plus(d,(b[0],0))

    def unshear(z):
        a,b,c,d = z
        return plus(a,neg(b)),b,plus(c,neg(b)),plus(d,(-b[0],0))

    def J(z):
        a,b,c,d = unshear(z)
        return shear((c,rot(b),neg(a),rot(d)))

    def lift(x):
        return x+(zero,zero)

    def B(u):
        return u,zero

    def incl(u):
        return zero,zero,u,zero

    def K(x):
        return rot(x[0]),J(lift(x))[1]

    def adjusted(x):
        z = lift(x)
        return sub(z,incl(J(z)[0]))

    def section(x):
        u,v = x
        y = zero,v
        # S(Bu) + (s(y) - J s(Ky))/2
        left = add(J(incl(u)),incl(rot(u)))
        right = sub(J(adjusted(K(y))),adjusted(y))
        return add(left,right)

    def corrected(z):
        u = plus(J(z)[0],neg(rot(z[0])))
        return add(J(z),sub(incl(rot(u)),J(incl(u))))

    def add(x,y):
        return tuple(plus(a,b) for a,b in zip(x,y))

    def sub(x,y):
        return add(x,tuple(map(neg,y)))

    for u in pairs:
        assert J(incl(u))[:2] == B(u)
    for x in product(pairs,repeat=2):
        assert section(x)[:2] == x
        assert J(section(x)) == section(K(x))
        assert K(K(x)) == tuple(map(neg,x))
    diffs = set()
    for z in product(pairs,repeat=4):
        assert J(J(z)) == corrected(corrected(z)) == tuple(map(neg,z))
        assert corrected(z)[:2] == K(z[:2])
        diffs.add(sub(corrected(z),J(z)))
    assert len(diffs) == 9
    print("Intermediate rank: all 6561 vectors verified")


if __name__ == "__main__":
    check_source()
    seven()
    intermediate()
