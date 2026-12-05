"""Finite check for Addendum 32: Theorem A of Addendum 27 for a reduction subgroup of rank r.
For random (g, a_1..a_r, b) with g in GL2(Z/m), a_i, b in (Z/m)^2:
   (1/m^r) #{(k, v) in (Z/m)^r x (Z/m)^2 : (g-1) v = b + sum k_i a_i}
 = sum over z in (Z/m)^2 with (g-1)^T z = 0 and z.a_i = 0 for all i of exp(-2 pi i z.b/m)
 = |coker(g-1)/<a_i>| * 1[b in <a_i> + im(g-1)]   (the weight B_m of J/<P_1..P_r>)."""
import cmath, itertools, math, random
random.seed(5)

def gl2(m):
    return [t for t in itertools.product(range(m), repeat=4) if math.gcd((t[0]*t[3]-t[1]*t[2]) % m, m) == 1]

def lhs(m, g, A, b):
    ga, gb, gc, gd = g
    r = len(A); tot = 0
    img = {((ga-1)*v0 + gb*v1) % m * m + (gc*v0 + (gd-1)*v1) % m for v0 in range(m) for v1 in range(m)}
    for k in itertools.product(range(m), repeat=r):
        w0 = (b[0] + sum(ki*a[0] for ki, a in zip(k, A))) % m
        w1 = (b[1] + sum(ki*a[1] for ki, a in zip(k, A))) % m
        for v0 in range(m):
            for v1 in range(m):
                if ((ga-1)*v0 + gb*v1 - w0) % m == 0 and (gc*v0 + (gd-1)*v1 - w1) % m == 0:
                    tot += 1
    return tot / m**r

def rhs(m, g, A, b):
    ga, gb, gc, gd = g
    s = 0
    for z in itertools.product(range(m), repeat=2):
        if (((ga-1)*z[0] + gc*z[1]) % m == 0 and (gb*z[0] + (gd-1)*z[1]) % m == 0
                and all((z[0]*a[0] + z[1]*a[1]) % m == 0 for a in A)):
            s += cmath.exp(-2j*math.pi*((z[0]*b[0] + z[1]*b[1]) % m)/m)
    return s

def weight(m, g, A, b):
    """|Q/mQ| 1[U in mQ] by brute force on (Z/m)^2: Q/mQ = (Z/m)^2/(im(g-1)+<a_i>)."""
    ga, gb, gc, gd = g
    sub = set()
    gens = [((ga-1) % m, gc % m), (gb % m, (gd-1) % m)] + [tuple(a) for a in A]
    sub = {(0, 0)}
    changed = True
    while changed:
        changed = False
        for s in list(sub):
            for h in gens:
                t = ((s[0]+h[0]) % m, (s[1]+h[1]) % m)
                if t not in sub:
                    sub.add(t); changed = True
    return (m*m // len(sub)) if tuple(x % m for x in b) in sub else 0

for m, r, trials in ((3, 2, 80), (4, 2, 60), (5, 2, 40), (3, 3, 40), (4, 3, 20)):
    G = gl2(m)
    for _ in range(trials):
        g = random.choice(G)
        A = [(random.randrange(m), random.randrange(m)) for _ in range(r)]
        b = (random.randrange(m), random.randrange(m))
        L, R, Wt = lhs(m, g, A, b), rhs(m, g, A, b), weight(m, g, A, b)
        assert abs(L - R) < 1e-9 and abs(L - Wt) < 1e-9, (m, r, g, A, b, L, R, Wt)
    print("m =", m, "r =", r, "ok", flush=True)
print("PASS")
