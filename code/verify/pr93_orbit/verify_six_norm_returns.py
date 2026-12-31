"""Six correction signs with identical inert data, cutoff 10000.
Run with python3 (3.10+, standard library, assertions enabled).
All indices are odd on J: y^2=x^3-2x^2+2x, P=(1,1). The code verifies
finite local statements. For each CRT class one further restricts the
real angle {n omega} to (0.54,0.55). This interval lies within the
previously established ++--++ window. Irrational rotation gives
positive density inside every class. No tail approximation is used.
"""
from math import gcd, lcm, isqrt
from orbit_local import xcoord

if not __debug__:
    raise RuntimeError("Do not disable assertions")

LIMIT = 10000
LAGS = range(0, 21, 4)
OCTIC = (46647, 11663, -92304, -11634, -54, -11640, 92376, 11665, -46665)
# (sextic prime, index modulus, on-residue), in slot order.
SWITCH = [(2293, 97, 65), (4133, 173, 100), (3541, 89, 15),
          (197, 23, 1), (4637, 571, 527), (6701, 853, 816)]


def primes():
    for p in range(5, LIMIT + 1, 2):
        if all(p % d for d in range(3, isqrt(p) + 1, 2)):
            yield p


def clock(p):
    """Walk by P until -P. Include the identity separately."""
    inv = [0, 1]
    for j in range(2, p):
        inv.append(-(p // j) * inv[p % j] % p)
    hits = {}
    if p % 4 == 3 and OCTIC[0] % p == 0:
        hits[0] = 'H'
    x = y = 1
    for i in range(1, 2*p + 6):
        t = (1-x) % p
        z = t*t % p
        labels = []
        if ((z-30)*z*z - 24*z - 1) % p == 0:
            symbol = pow(2*t*(1-z), (p-1)//2, p)
            assert symbol in (1, p-1)
            labels.append('A' if symbol == 1 else 'I')
        if p % 4 == 3:
            if t == p-1:
                labels.append('U')
            h = 0
            for c in OCTIC:
                h = (h*t+c) % p
            if h == 0:
                labels.append('H')
        assert len(labels) <= 1
        if labels:
            hits[i] = labels[0]
        if x == 1 and y == p-1:
            period = i+1
            return period, {k: v for k, v in hits.items() if k%2 or period%2}
        slope = inv[2] if i == 1 else (y-1)*inv[x-1] % p
        x = (slope*slope + 1 - x) % p
        y = (slope*(1-x) - 1) % p
    raise AssertionError(p)



def depth(n, p, label, period):
    # [period]P reduces to O. Good reduction and the formal group imply
    # that period*p^(e-1) preserves the point modulo p^e.
    e = 6 if p == 3 else 3
    m = p**e
    x, v = xcoord(n % (period*p**(e-1)), m)
    u = (v-x) % m
    if label == 'U':
        a = (u+v) % m
    else:
        assert label == 'H'
        a = sum(c*u**(8-j)*v**j for j,c in enumerate(OCTIC)) % m
    assert a and a % p == 0, (n, p, label, a)
    d = 0
    while a % p == 0:
        a //= p
        d += 1
    return d


def replace_digit(n, period, q, target):
    assert period % q == 0
    rest = period // q
    assert gcd(rest, q) == 1
    return (n + rest*((target-n)*pow(rest, -1, q) % q)) % period



def check_window():
    """Use the angular bounds for the nP branch in the project.
    Inputs from pr93_sturmian_return_gap_certificate.py (omega, beta)
    and verify_odd_negative_returns.py (negative arc length > .203).
    Radius below .103 follows from length < .205. The alpha boundary
    is > .201. All end points here are outward integer bounds.
    """
    scale = 10**9
    omega_low, omega_high = 295679871, 295679876
    for k in LAGS:
        x = 540000000 + k * omega_low
        y = 550000000 + k * omega_high
        assert x//scale == y//scale
        x, y = x % scale, y % scale
        if x > scale//2:
            x, y = scale-y, scale-x
        assert 0 < x <= y < scale//2
        if k in (8, 12):
            # |phase| below the sextic radius, so F>0,U<0,H>0.
            assert y < 101500000
        else:
            # Between 1/2-omega and q(1-beta), so F<0,U>0,H<0.
            assert x > scale//2-omega_low and y < 464129364


check_window()

clocks = {}
period = 3**6
for p in primes():
    r, hits = clock(p)
    assert xcoord(r, p)[1] == 0
    if hits:
        clocks[p] = r, hits
        period = lcm(period, r)
assert clocks[31] == (8, {3:'U', 5:'U'})
assert sum(1 for _ in primes()) == 1227

# Freeze depths of the U,H hits. The assertions below check exhaustiveness.
for p in [31,167,191,211,383,479,863,1151,2111,2239,3583,9887]:
    period = lcm(period, clocks[p][0]*p**2)
base = 9524807
base = replace_digit(base, period, 383**2, 144007)
base = replace_digit(base, period, 3583**2, 9616767)
fixed = None
words = set()
for mask in range(64):
    n = base
    for j, (p, q, on) in enumerate(SWITCH):
        n = replace_digit(n, period, q, on if mask & (1<<j) else 0)
    assert (n%81, n%248) == (17,119)
    data = {(3,k,'H'):depth(n+k,3,'H',3) for k in LAGS}
    assert tuple(data.values()) == (2,4,1,1,4,2)
    f_hits = []
    for p, (r, hits) in clocks.items():
        for k in LAGS:
            label = hits.get((n+k)%r)
            if label is None:
                continue
            if label in ('A','I'):
                assert label == 'A' and p%4 == 1
                f_hits.append((k,p))
            else:
                assert period % (r*p**2) == 0
                data[p,k,label] = depth(n+k,p,label,r)
    assert sorted(f_hits) == [(4*j,p) for j,(p,q,on) in enumerate(SWITCH)
                              if mask & (1<<j)]
    if fixed is None:
        fixed = data
    assert fixed == data
    empty = [k for k in LAGS if not any(d%2 for (p,i,label),d in data.items() if i==k)]
    assert empty == [0,4,16]
    word = ''.join('-' if (k, SWITCH[k//4][0]) in f_hits else '+' for k in LAGS)
    words.add(word)
    assert n % 2 == 1
assert len(words) == 64
print("Common period", period)
print("Full parity vectors: ++++ ++++ ---+ ---+ ++++ ++++")
print("Common inert data (prime, offset, factor): valuation", fixed)
print("PASS: 64 words. Empty inert support through 10000 at offsets 0,4,16.")
