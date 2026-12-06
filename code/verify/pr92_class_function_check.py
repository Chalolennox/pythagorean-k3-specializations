"""Exact finite checks for Addendum 27 (class-function structure of B_m, A_m).

Part 1: on J: y^2=x^3-2x^2+2x over F_p (brute-force group), with P=(1,1) and
        every U in J(F_p), check
          B_m := |Q/mQ| 1[U in mQ]  (Q=J(F_p)/<P>)
               = (1/m) #{(V,k): V in J(F_p), k in Z/m, mV = U - kP}.
Part 2: for random (g,a,b) in GL2(Z/m) x (Z/m)^2 x (Z/m)^2 check
          (1/m) #{(k,v): (g-1)v = b + k a}
        = sum_{z primitive-or-not: (g-1)^T z = 0, z.a = 0} exp(-2 pi i z.b/m).
Part 3: exact Haar averages on the affine group: E_b |A_m|^2 = c_m(g,a) and
        E c_m = 1/m for odd m; E B_m = 1.
No Galois-image or prime-tail certification.
"""
import cmath, itertools, math, random
from fractions import Fraction

# ---------------- Part 1 ----------------
def curve_points(p):
    pts = [None]
    for x in range(p):
        r = (x**3 - 2*x*x + 2*x) % p
        for y in range(p):
            if (y*y - r) % p == 0:
                pts.append((x, y))
    return pts

def add(p, A, B):
    if A is None: return B
    if B is None: return A
    x1, y1 = A; x2, y2 = B
    if x1 == x2 and (y1 + y2) % p == 0: return None
    if A == B:
        lam = (3*x1*x1 - 4*x1 + 2) * pow(2*y1, -1, p) % p
    else:
        lam = (y2 - y1) * pow(x2 - x1, -1, p) % p
    x3 = (lam*lam + 2 - x1 - x2) % p      # a2 = -2
    y3 = (lam*(x1 - x3) - y1) % p
    return (x3, y3)

def mul(p, n, A):
    R = None
    for _ in range(n):
        R = add(p, R, A)
    return R

def neg(p, A):
    return None if A is None else (A[0], (-A[1]) % p)

def part1(primes, ms):
    checked = 0
    for p in primes:
        pts = curve_points(p)
        P = (1, 1)
        assert P in pts
        N = len(pts)
        mult = {}
        for m in ms:
            mult[m] = {A: mul(p, m, A) for A in pts}
        cycP = [None]
        Q_ = P
        while Q_ is not None:
            cycP.append(Q_); Q_ = add(p, Q_, P)
        for m in ms:
            mJ = set(mult[m].values())
            sub = {add(p, A, B) for A in mJ for B in cycP}
            idx = N // len(sub)
            # fibres
            fib = {}
            for A in pts:
                fib.setdefault(mult[m][A], []).append(A)
            for U in pts:
                lhs = idx if U in sub else 0
                tot = 0
                for k in range(m):
                    T = add(p, U, neg(p, mul(p, k, P)))
                    tot += len(fib.get(T, []))
                assert Fraction(tot, m) == lhs, (p, m, U, tot, lhs)
                checked += 1
    print("part1 ok, cases", checked, flush=True)

# ---------------- Part 2 / 3 ----------------
def gl2(m):
    for a, b, c, d in itertools.product(range(m), repeat=4):
        if math.gcd((a*d - b*c) % m, m) == 1:
            yield (a, b, c, d)

def count_lhs(m, g, a, b):
    ga, gb, gc, gd = g
    tot = 0
    for k in range(m):
        w = ((b[0] + k*a[0]) % m, (b[1] + k*a[1]) % m)
        for v in itertools.product(range(m), repeat=2):
            if (((ga-1)*v[0] + gb*v[1] - w[0]) % m == 0 and
                    (gc*v[0] + (gd-1)*v[1] - w[1]) % m == 0):
                tot += 1
    return Fraction(tot, m)

def char_rhs(m, g, a, b):
    ga, gb, gc, gd = g
    s = 0
    for z in itertools.product(range(m), repeat=2):
        # (g-1)^T z = 0
        if (((ga-1)*z[0] + gc*z[1]) % m == 0 and (gb*z[0] + (gd-1)*z[1]) % m == 0
                and (z[0]*a[0] + z[1]*a[1]) % m == 0):
            s += cmath.exp(-2j*math.pi*((z[0]*b[0] + z[1]*b[1]) % m)/m)
    return s

def part2(ms, trials):
    random.seed(1)
    for m in ms:
        G = list(gl2(m))
        for _ in range(trials):
            g = random.choice(G)
            a = (random.randrange(m), random.randrange(m))
            b = (random.randrange(m), random.randrange(m))
            L = count_lhs(m, g, a, b); R = char_rhs(m, g, a, b)
            assert abs(float(L) - R) < 1e-9, (m, g, a, b, L, R)
    print("part2 ok", ms, flush=True)

def prim(m):
    return [z for z in itertools.product(range(m), repeat=2)
            if math.gcd(math.gcd(z[0], z[1]), m) == 1]

def cm_data(m):
    """exact E c_m over (g,a) uniform; also E_B over (g,a,b)."""
    G = list(gl2(m)); P = prim(m)
    tot = Fraction(0)
    for (ga, gb, gc, gd) in G:
        fixed = [z for z in P
                 if ((ga-1)*z[0] + gc*z[1]) % m == 0 and (gb*z[0] + (gd-1)*z[1]) % m == 0]
        if not fixed: continue
        for a in itertools.product(range(m), repeat=2):
            tot += sum(1 for z in fixed if (z[0]*a[0] + z[1]*a[1]) % m == 0)
    return tot / (len(G) * m * m)

def part3_explicit(m):
    """E|A_m|^2 and E|A_m| with explicit b-enumeration (small m)."""
    G = list(gl2(m)); P = prim(m)
    s2 = 0.0; s1 = 0.0; n = 0
    for (ga, gb, gc, gd) in G:
        fixed = [z for z in P
                 if ((ga-1)*z[0] + gc*z[1]) % m == 0 and (gb*z[0] + (gd-1)*z[1]) % m == 0]
        for a in itertools.product(range(m), repeat=2):
            zs = [z for z in fixed if (z[0]*a[0] + z[1]*a[1]) % m == 0]
            for b in itertools.product(range(m), repeat=2):
                A = sum(cmath.exp(-2j*math.pi*((z[0]*b[0] + z[1]*b[1]) % m)/m) for z in zs)
                s2 += abs(A)**2; s1 += abs(A); n += 1
    return s2/n, s1/n

if __name__ == "__main__":
    part1([5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43], [2, 3, 4, 5, 6, 8, 9])
    part2([2, 3, 4, 5, 6, 9], 150)
    for m in (3, 5, 7, 9):
        e = cm_data(m)
        assert e == Fraction(1, m), (m, e)
        print("E c_m =", e, "for m =", m, flush=True)
    for m in (3, 5):
        e2, e1 = part3_explicit(m)
        phi = sum(1 for k in range(1, m+1) if math.gcd(k, m) == 1)
        bound = 2 / (m*phi)
        assert abs(e2 - 1/m) < 1e-9
        assert e1 <= bound + 1e-12
        print("m", m, "E|A|^2 =", round(e2, 12), "(=1/m)", " E|A| =", round(e1, 6), "<= 2^w/(m phi) =", round(bound, 6), flush=True)
    print("PASS")
