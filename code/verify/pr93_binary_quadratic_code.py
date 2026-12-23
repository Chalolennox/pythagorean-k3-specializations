"""Independent check of the k=2 binary quadratic code claims in PR #93
(notes/twist_correction_code.md).

Written by Claude (a language model), independent of the PR author's scripts.
No human has checked it. Python standard library only, exact integer
arithmetic. Runtime: well under 1 second.

What it checks (pure coding theory, k=2, 4 bits z=(x1,y1,x2,y2)):
  1. Q = sum_p (1+x_p)(1+e_p+y_p) over F_2 has polar form
     B(u,v)=sum_p(u_xp v_yp+u_yp v_xp), nondegenerate (full rank).
  2. Span of truth tables of Q(z+a), a in F_2^4, plus the constant, has
     dimension 6, min distance 6, weight enumerator 1+16z^6+30z^8+16z^10+z^16.
  3. Balls of radius 2 around the 64 codewords: 8768 distinct words.
  4. The word 0111100001110111 quoted in the note lies in this code, has
     weight 10, and a Walsh spectrum with all |values| = 4.
  5. Arithmetic quoted in
     the notes: 11520=16*720 not divisible by 11; orders 27 and 64;
     all eight units mod 24 arise as products of subsets of {5,17,31}.
It does NOT check: any root number, any PARI data, the symmetry group being
exactly the affine symplectic group, any statement about the elliptic
curves, or the infinite/limit statements. It is evidence, not a Certified
result or a human check.
"""
from itertools import product, combinations
from collections import Counter

def Q(z, e=(0, 0)):
    x1, y1, x2, y2 = z
    return ((1 + x1) * (1 + e[0] + y1) + (1 + x2) * (1 + e[1] + y2)) % 2

pts = list(product((0, 1), repeat=4))
res = {}
for e in product((0, 1), repeat=2):
    # polar form B(u,v)=Q(z)+Q(z+u)+Q(z+v)+Q(z+u+v) independent of z
    add = lambda a, b: tuple((s + t) % 2 for s, t in zip(a, b))
    Bm = [[None] * 16 for _ in range(16)]
    for i, u in enumerate(pts):
        for j, v in enumerate(pts):
            vals = {(Q(z, e) + Q(add(z, u), e) + Q(add(z, v), e) + Q(add(add(z, u), v), e)) % 2 for z in pts}
            assert len(vals) == 1
            Bm[i][j] = vals.pop()
    expect = lambda u, v: (u[0]*v[1]+u[1]*v[0]+u[2]*v[3]+u[3]*v[2]) % 2
    assert all(Bm[i][j] == expect(pts[i], pts[j]) for i in range(16) for j in range(16))
    # nondegenerate: no nonzero u with B(u,.)=0
    assert all(any(Bm[i][j] for j in range(16)) for i in range(1, 16))
    # code
    words = []
    for a in pts:
        words.append(sum(Q(add(z, a), e) << k for k, z in enumerate(pts)))
    words.append((1 << 16) - 1)
    span = {0}
    for w in words:
        span |= {s ^ w for s in span}
    wt = Counter(bin(w).count("1") for w in span)
    res[e] = (len(span), min(k for k in wt if k), dict(sorted(wt.items())), span)
    print("e=%s: |C|=%d dmin=%d weights=%s" % (e, res[e][0], res[e][1], res[e][2]))
    assert res[e][0] == 64 and res[e][1] == 6
    assert res[e][2] == {0: 1, 6: 16, 8: 30, 10: 16, 16: 1}
    ball = set()
    for c in span:
        ball.add(c)
        for i in range(16):
            ball.add(c ^ (1 << i))
            for j in range(i + 1, 16):
                ball.add(c ^ (1 << i) ^ (1 << j))
    print("  radius-2 received words:", len(ball))
    assert len(ball) == 8768

# quoted word: bit k of the string is the k-th lexicographic z (z=0000 first)
s = "0111100001110111"
w_str = [int(c) for c in s]
w = sum(b << k for k, b in enumerate(w_str))
inC = [e for e in res if w in res[e][3]]
print("quoted word in code for e in", inC, "weight", sum(w_str))
assert inC and sum(w_str) == 10
walsh = [sum((-1) ** (w_str[k] + sum(a * b for a, b in zip(u, pts[k]))) for k in range(16)) for u in pts]
print("Walsh values:", sorted(set(abs(v) for v in walsh)))
assert set(abs(v) for v in walsh) == {4}  # bent

assert 16 * 720 == 11520 and 11520 % 11 != 0
assert (5 + 1) ** 2 - 3 ** 2 == 27 and (7 + 1) ** 2 - 0 == 64
units = set()
for r in range(4):
    for sub in combinations((5, 17, 31), r):
        p = 1
        for q in sub: p *= q
        units.add(p % 24)
assert units == {1, 5, 7, 11, 13, 17, 19, 23}, units
assert 145 % 24 == 1 and 4945 == 23*5*43 and 12865 == 83*5*31
print("ALL CHECKS PASSED")
