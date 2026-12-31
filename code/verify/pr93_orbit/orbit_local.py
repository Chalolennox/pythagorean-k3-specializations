"""Shared prime data and exact arithmetic for the PR 93 orbit checks."""
from math import gcd, lcm, isqrt

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

# Each row is (split prime, period, hit, eligibility, inert prime,
# period, eligible hit, ineligible hit). Split/inert refers to Q(i).
choices = [
    (128657, 10751, 623, 'A', 128659, 64123, 43528, 57304),
    (159673, 39731, 30815, 'A', 159671, 79850, 9483, 6949),
    (1316741, 657516, 403761, 'I', 1316743, 658166, 376903, 358087),
    (1835129, 459279, 150098, 'I', 1835131, 917869, 558551, 543750),
    (2445461, 1223812, 591629, 'I', 2445463, 1221578, 1063727, 728121),
    (869369, 108796, 47591, 'A', 869371, 434641, 386786, 325847),
    (2391089, 74642, 67433, 'A', 2391091, 1194351, 1063760, 252929),
    (3482249, 871271, 790580, 'I', 3482251, 1739597, 337161, 364598),
    (2725693, 453884, 32025, 'I', 2725691, 1361673, 512232, 262635),
    (3026129, 756437, 181701, 'A', 3026131, 1513727, 913356, 1012232),
    (3564137, 445722, 272173, 'I', 3564139, 1783537, 757431, 121196),
    (2733329, 227959, 225537, 'I', 2733331, 1366791, 818796, 1291488),
]
def xcoord(n, m):
    """Projective x for nP modulo an odd prime power. Difference is P."""
    assert n >= 0
    a, b = (1, 0), (1, 1)
    for bit in bin(n)[2:]:
        x, z = a
        y, w = b
        middle = ((x*y-2*z*w)**2 % m, (x*w-y*z)**2 % m)
        x, z = a if bit == '0' else b
        double = ((x*x-2*z*z)**2 % m, 4*x*z*(x*x-2*x*z+2*z*z) % m)
        a, b = (double, middle) if bit == '0' else (middle, double)
    assert gcd(gcd(*a), m) == 1
    return a


def combine(b,m,c,r):
    g=gcd(m,r)
    assert (c-b)%g==0
    return b+m*((c-b)//g*pow(m//g,-1,r//g)%(r//g)), lcm(m,r)

# (prime p, period r, spacing mod r, first start mod r, second start mod r)
rows=[
 (1483,761,661,53,153),
 (2131,1031,257,387,132),
 (4003,2003,1563,217,661),
 (4463,547,511,19,55),
 (5227,2633,279,1175,898),
 (5779,2903,2570,1620,1951),
 (7907,3967,3740,2097,2322),
 (10987,5477,2263,1608,4818),
 (11003,5501,4737,385,383),
 (13763,6959,6479,239,243),
 (17387,8641,8020,4628,4634),
 (20873,5171,1673,1744,1752),
 (3539,1787,339,1450,387),
 (6907,1151,10,1148,1140),
 (22993,5749,2,3940,3934),
]

def period(p,r):
    assert all(p%d for d in range(2,isqrt(p)+1))
    assert xcoord(r,p)[1]==0

def hit(i,p):
    x,v=xcoord(i,p*p)
    u=v-x
    f=(u**6-30*u**4*v**2-24*u**2*v**4-v**6)%(p*p)
    if f%p: return 0
    assert pow(2*u*v*(v*v-u*u),(p-1)//2,p)==1
    assert f!=0
    return 1

def mask(p,m,d):
    return sum(hit(m+j*d+2*k-3,p)<<(5*j+k) for j in range(3) for k in range(5))

def display(w):
    return ' '.join(''.join(str(w>>(5*j+k)&1) for k in range(5)) for j in range(3))


extra=[
 (38993,9733,1814,8829,7015),
 (40193,1997,1056,1469,415),
 (40841,10247,1237,4502,3269),
 (41057,10273,6173,2051,6151),
 (47657,11927,1791,5066,3277),
 (49697,12473,2454,11248,8792),
 (57089,14249,4465,4892,425),
 (61681,15413,124,15352,15224),
 (66457,3307,2711,299,301),
 (79193,19759,723,9517,9521),
 (131561,32999,18993,7000,7006),
 (197,92,32,28,60),
 (3541,1780,300,1040,440)]

def local(p,r,d,u,v):
    period(p,r)
    return mask(p,u,d),mask(p,v,d)
