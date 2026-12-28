"""Independent rebuild of the owner's exact level-16 group (notes/KUMMER_EXACT_AFFINE16_2026-11-29.md) from the level-8 group and
the cyclotomic character mod 16:  Gamma_16 = {(g,b) mod 16 : (g,b) mod 8 in Gamma_8, det g = chi16(class mod 8) mod 16}.
Checks |Gamma_16| = 8192, 32 elements per coset, and the owner's 5x5 truncated Smith table."""
import itertools
from collections import Counter
src = open('code/verify/kummer_affine8_replay.py').read().split('for j in range(1,9)')[0]
ns = {}; exec(src, ns); G8, closure, mul = ns['G'], ns['closure'], ns['mul']
Gam8 = closure(G8, 8); assert len(Gam8) == 256
chi_gen = [1, 1, 1, 1, 9, 1, 5, 3]          # owner's cyclotomic character mod 16 on the eight generators
lift = [(1,0,0,1,4,0),(1,0,0,1,4,4),(1,4,0,1,4,4),(13,4,0,5,6,4),(9,4,4,1,6,2),(11,6,0,3,6,2),(15,6,6,7,3,0),(7,7,2,7,4,6)]
for g, c, L in zip(G8, chi_gen, lift):
    assert tuple(t % 8 for t in L) == g and (L[0]*L[3]-L[1]*L[2]) % 16 == c, (g, c, L)
print("owner's compatible lifts: det mod 16 equals the listed character values: ok")
# extend chi16 to Gamma_8 by BFS over words in the generators; check it is a well defined homomorphism
chi = {(1,0,0,1,0,0): 1}; q = [(1,0,0,1,0,0)]
for a in q:
    for g, c in zip(G8, chi_gen):
        b = mul(a, g, 8); v = chi[a]*c % 16
        if b in chi: assert chi[b] == v, "chi16 not well defined"
        else: chi[b] = v; q.append(b)
assert len(chi) == 256
assert all(chi[mul(a, b, 8)] == chi[a]*chi[b] % 16 for a in Gam8 for b in Gam8)
assert all(chi[a] % 8 == (a[0]*a[3]-a[1]*a[2]) % 8 for a in Gam8)
print("chi16: Gamma_8 -> (Z/16)^x is a homomorphism lifting det mod 8: ok")
Gam16 = []
for a in Gam8:
    cnt = 0
    for d in itertools.product((0, 8), repeat=6):
        x = tuple((a[i]+d[i]) % 16 for i in range(6))
        if (x[0]*x[3]-x[1]*x[2]) % 16 == chi[a]: Gam16.append(x); cnt += 1
    assert cnt == 32
assert len(Gam16) == 8192
# group check: closed under multiplication mod 16
S16 = set(Gam16)
import random; random.seed(1)
for _ in range(20000):
    a, b = random.choice(Gam16), random.choice(Gam16); assert mul(a, b, 16) in S16
print("|Gamma_16| = 8192, 32 per coset, closed under products (20000 random pairs): ok")
def smith(a, n):
    x, y, z, w, b, c = a
    m = (x-1, y, b, z, w-1, c)
    im = {((i*m[0]+j*m[1]+k*m[2]) % n, (i*m[3]+j*m[4]+k*m[5]) % n) for i, j, k in itertools.product(range(n), repeat=3)}
    qq = n*n//len(im); u = 0
    while 2**u < n and all(t % 2**(u+1) == 0 for t in m): u += 1
    return u, qq.bit_length()-1-u
T = Counter(smith(a, 16) for a in Gam16)
rows = [[T.get((u, v), 0) for v in range(5)] for u in range(5)]
owner = [[0,5120,512,384,128],[0,1024,768,0,0],[0,0,64,120,40],[0,0,0,22,9],[0,0,0,0,1]]
print("Smith table of rebuilt Gamma_16:"); [print(" ", r) for r in rows]
assert rows == owner, "does not match the owner's table"
print("matches the owner's certified table: PASS")
