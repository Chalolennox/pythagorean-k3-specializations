"""Rational checks for opposite_interval_cutoff.md. Python 3, no third-party imports.
AI-assisted with ChatGPT (GPT-6). Independent human review pending.
"""
from fractions import Fraction as Q
from itertools import product

if not __debug__:
    raise RuntimeError("Assertions required")


def box(l):
    # Upper bound for both relative signs of a,b after simultaneous negation.
    return 12*(Q("1.19")*l*(l+1)**2*(2*l+1)/6 + Q("2.15")*((l+1)**2-1))


def check():
    # Each coefficient in box(l)/l^4 beyond the constant term decreases.
    c = Q("5.6")
    assert box(17) < c*17**4
    extra = sum(max(0,box(l)-c*l**4)*(Q(1,l*l)-Q(1,(l+1)**2))
                for l in range(1,17))
    assert extra < 339
    # log 2 from the atanh series at 1/3, including the remainder.
    a = Q(1,3)
    log2hi = 2*(sum(a**(2*k+1)/(2*k+1) for k in range(10)) + a**21/(1-a*a))
    assert (2+Q(21,10**6))*log2hi < Q("1.39")
    assert (78-2*Q(339,1000))**2 > 64*c*12*Q("1.39")
    log10lo = 2*sum(Q(9,11)**(2*k+1)/(2*k+1) for k in range(100))
    err = Q(78,1000)/(6*log10lo)
    assert 2*err < Q("0.011292")
    regular = Q("0.001670018428494")+err
    assert regular < Q("0.007316")
    # Count sign frequencies conditionally on each of two real arcs.
    # Equality of the marginal rates of a negative controlled sign is enough.
    for m in range(1,13):
        for k in range(m+1):
            for a,b in product(range(m+1),repeat=2):
                for sign in (1,-1):
                    u,v = (a,b) if sign==1 else (m-a,m-b)
                    assert abs(k-u)+abs(m-k-v) >= abs(m-a-b)
    print("Small-order additive error <",339)
    print("Odd-branch incidence constant <",78)
    print("Two-interval regular shell bound",float(2*err))
    print("One-interval full moving regular bound",float(regular))
    print("PASS")


if __name__=="__main__":
    check()
