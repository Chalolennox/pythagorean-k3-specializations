# Observed runtime about 5.5 s with assertions enabled (standard library).
"""Four-cell and lag test on 557 + 1032 k. AI-assisted with ChatGPT.
Python 3.10+ with assertions. Uses the census checked by verify_dyadic_levels.py.
"""
import csv
from fractions import Fraction as Q
from math import gcd, prod, lcm
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")


def restrict(data, start, step):
    """Pull the residue tests back under x = start + step * k."""
    out = []
    for m, hits in data:
        g = gcd(m, step)
        d = m // g
        inv = pow(step // g, -1, d)
        rs = [(a-start) // g * inv % d for a in hits if (a-start) % g == 0]
        if rs:
            assert len(rs) == len(set(rs))
            out.append((d, rs))
    return out


def clusters(data):
    groups = []
    for m, rs in data:
        touching = [g for g in groups if any(gcd(m, d) > 1 for d, _ in g)]
        groups = [g for g in groups if g not in touching] + [sum(touching, [(m, rs)])]
    return groups


def mean(data):
    if not data:
        return Q(1)
    if len(data) == 1:
        m, rs = data[0]
        return 1 - Q(2*len(rs), m)
    gs = clusters(data)
    if len(gs) > 1:
        return prod(mean(g) for g in gs)
    # Split by a common divisor, then recompute the coprime components.
    g = min(d for i, (m, _) in enumerate(data) for n, _ in data[:i]
            if (d := gcd(m, n)) > 1)
    return sum(mean(restrict(data, b, g)) for b in range(g)) / g


def brute(data):
    period = lcm(*(m for m, _ in data))
    return Q(sum((-1)**sum(k % m in rs for m, rs in data)
                 for k in range(period)), period)


def units():
    x = y = Q(1)
    units_by_n = {}
    for n in range(1, 30):
        if n % 8 == 5:
            u = (1-x)/8
            units_by_n[n] = u.numerator * pow(u.denominator, -1, 8) % 8
        slope = Q(1, 2) if n == 1 else (y-1)/(x-1)
        X = slope*slope + 1-x
        x, y = X, slope*(x-X)-y
    assert [units_by_n[(557+1032*k) % 32] for k in range(4)] == [7, 5, 3, 1]


def replay(rows):
    units()
    tests = {int(r["p"]): (int(r["r"]), list(map(int, r["eligible_residues"].split())))
             for r in rows if r["eligible_residues"]}
    assert restrict([tests[4021]], 557, 1032) == [(2, [0])]
    assert restrict([tests[7349]], 557, 1032) == [(452, [177])]
    assert all(m % 2 for p, test in tests.items() if p not in (4021, 7349)
               for m, rs in restrict([test], 557, 1032))
    for data in ([(4, [0, 2]), (6, [1, 2]), (9, [7])],
                 [(2, [0]), (2, [0]), (3, [0, 1]), (1, [0])],
                 [(13, [1]), (169, [4, 7]), (17, [8])]):
        assert mean(data) == brute(data)
    for Y in (4020, 4021, 7348, 7349, 10000):
        data = restrict([t for p, t in tests.items() if p <= Y and p != 4021],
                        557, 1032)
        mu = [mean(restrict(data, b, 4)) for b in range(4)]
        assert mu[0] == mu[2] == mu[3]
        assert mu[1] == mu[0]*(Q(111, 113) if Y >= 7349 else 1)
        # On 0 < t < 1/2 the first twist ratio has signs -,+,-,+ .
        a = [m if Y >= 4021 else (-1)**(b+1)*m for b, m in enumerate(mu)]
        cells = {(i, j): (2+i*sum(a[b] for b in range(4)
                                  if (1, -1, -1, 1)[b] == i*j))/8
                 for i in (1, -1) for j in (1, -1)}
        assert sum(cells.values()) == 1
        if Y == 4020:
            assert set(cells.values()) == {Q(1, 4)}
        corr = mean(data + restrict(data, 1, 1))
        changes = (1 + (1 if Y >= 4021 else -1)*corr)/2
        print(Y, "++ +- -+ --", *(f"{float(v):.10f}" for v in cells.values()),
              "changes", f"{float(changes):.10f}")
        if Y == 10000:
            assert Q(6176416156, 10**10) < changes < Q(6176416157, 10**10)
            assert sum(abs(v-Q(1, 4)) for v in cells.values())/2 == sum(mu)/8
            print("Exact change frequency", changes)
            print("Exact first mean on k = 0 mod 4", mu[0])


if __name__ == "__main__":
    path = Path(__file__).resolve().parents[3]/"notes/data/pr93_dyadic_levels.csv"
    with path.open() as f:
        replay(list(csv.DictReader(f)))
