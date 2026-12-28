# Observed runtime about 2.3 s with assertions enabled (standard library).
"""Preserve the 6P and 7P axes and test independent extra axes.
PR #93. AI-assisted with ChatGPT. Python 3.10+, standard library.
"""
from math import isqrt, prod

if not __debug__:
    raise RuntimeError("Enable assertions")

# Rows p, q = ord_p(P), r, t_r mod p
ROWS = [tuple(map(int, line.split())) for line in """17387 8641 4631 10588
23747 11783 8746 11584
24043 12041 9432 14918
30259 15131 12578 27814
32939 16433 13132 32103
33403 16657 15141 9790
35083 17597 15928 18482
38993 9733 8826 5604
39779 19963 14325 35497
40841 10247 5740 37296
41057 10273 8223 35975
41243 20717 14760 5817
42859 21577 19664 17591
44867 22531 17395 44188
45979 23021 19914 38572
47657 11927 6858 3140
48539 24329 12484 24383
48787 24203 16304 26753
49697 12473 11245 33978
55667 27919 14464 13585
57089 14249 9358 46997
60139 30241 22957 5127
61681 15413 15349 20322
68771 34519 28419 31766
72883 36479 27086 61041
77347 38711 32998 61058
79193 19759 10241 45886
79411 39503 34661 63965
90907 45613 35419 70179
90931 45659 28142 55905
92227 46103 44992 54421
93811 47087 23774 23448
94531 47419 44732 36053
95987 16001 8987 5013
96419 48179 25807 74219
97259 48649 45557 33446
101267 50707 27173 81233
101323 50741 42635 22389
102539 51361 39875 3329
102811 51341 38216 27462
106699 53617 29201 60522
111227 55661 48622 35024
112331 56237 40145 15121
119227 59693 33681 61917
121931 60961 43934 7903
123923 61819 50834 22275
128659 64123 43528 70168
129187 64403 61097 126848""".splitlines()]


def prime(p):
    return p >= 2 and all(p % k for k in range(2, isqrt(p)+1))


def eligible(p, t):
    return ((t**6-30*t**4-24*t*t-1) % p == 0
            and pow(2*t*(1-t*t), (p-1)//2, p) == 1)


def orbit(p, q):
    assert prime(p) and prime(q)
    x = y = 1
    ts = [None]
    for i in range(1, q):
        ts.append((1-x) % p)
        assert (y*y-x**3+2*x*x-2*x) % p == 0
        if i == q-1:
            assert (x, y) == (1, p-1)
            return ts
        assert i == 1 or x != 1
        m = (p+1)//2 if i == 1 else (y-1)*pow(x-1, -1, p) % p
        x = (m*m+1-x) % p
        y = (m*(1-x)-1) % p
    raise AssertionError("unexpected order")


def check():
    large = (42860533277935211047396357, 346414885467478394713,
             1504836637469463028067)
    assert len(ROWS) == len({w[0] for w in ROWS}) == len({w[1] for w in ROWS}) == 48
    for p, q, r, t in ROWS:
        assert q > 8640 and p > 8640 and p not in large and q > r > 0
        ts = orbit(p, q)
        assert ts[r] == t and eligible(p, t)
        for a in (1, 6, 7, 13):
            k = 1 if a == 1 else r*pow(a, -1, q) % q
            hits = [b for b in (6, 7, 13) if eligible(p, ts[b*k % q])]
            assert hits == ([] if a == 1 else [a])
    assert prod(sorted(w[1] for w in ROWS)[:17]) > prod(2*p+1 for p in large)
    print("48 prime periods verified, at least 32 coprime to the return modulus.")


if __name__ == "__main__":
    check()
