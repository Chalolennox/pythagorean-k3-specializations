"""Finite calculations for shrinking-strip neutrality theorem.
Usage: python neutrality_shrinking_strip.py neutral_active_100k.json
Input: [[p,d,[r,...]],...] from neutrality_function_spectrum.py / prior BSGS scan.
Requires NumPy and SciPy. Exact sieve and lcm computations; floating
quadrature of derivative is a numerical check, not a certified enclosure.
"""
import sys
import json
import math
from fractions import Fraction
import numpy as np
from scipy.integrate import quad

T = json.load(open(sys.argv[1]))
assert T[:4] == [
    [83, 39, [12, 16, 23, 27]],
    [149, 84, [16, 68]],
    [197, 92, [33, 59]],
    [307, 163, [3, 37, 126, 160]],
]
M = 1
for j in range(1, 5):
    p, d, rs = T[j-1]
    M = math.lcm(M, d)
    alive = np.ones(M, dtype=bool)
    for pp, dd, rr in T[:j]:
        for r in rr:
            alive[r::dd] = False
    k = int(alive.sum())
    f = Fraction(k, M)
    print("j,p,M,survivors,alpha,slope,delta",
          j, p, M, k, str(f), 2*math.pi*float(f), f"2e{2-6*j}")
for B in [83, 149, 197, 307, 1000, 10000, 100000]:
    M = math.lcm(*(d for p,d,r in T if p <= B))
    print("lcm", B, math.log10(M), M.bit_length())

r = np.array([12,16,23,27])
d = 39

def integrand(x,y):
    z = x+1j*y
    th = np.pi*(z-r)/d
    h = np.sum(1/np.sin(th)**2)
    hp = -2*np.pi/d*np.sum(np.cos(th)/np.sin(th)**3)
    return -(2*np.pi/np.tan(np.pi*z)+hp/h).imag

# At these heights there are no nonreal roots of the prime-83 approximation,
# as verified analytically below, so only neutral residues contribute.
# For that approximation, a hit has a_n=1/83^2. At |y|<=1/8,
# a nonreal zero must satisfy dist(Re z,Z)<|y| and
# a_n<=2*y^2* (pi^2/(3*83^2))/(1-sqrt(2)*y)^2 <1/83^2.
# Thus it cannot be centered at a hit. At a non-hit the local factor
# w^2*h_n(w) has no nonzero zero for |w|<=sqrt(2)/8:
# every term in h_n has positive real part there.
for N in [10,20,39,100]:
    S = sum(n%39 not in r for n in range(1,N+1))
    for y in [.05,.125]:
        val = err = 0.
        for n in range(1,N+1):
            a,b = quad(lambda x:integrand(x,y), n-.5,n+.5,
                       epsabs=1e-10,epsrel=1e-10,limit=100)
            val += a
            err += b
        val /= 2*np.pi
        bound = 25*y/(3*np.pi)
        assert abs(val-S)<bound+1e-10
        print("derivative", N, y, S, format(val,'.12f'),
              format(val-S,'.9g'), bound, err/(2*np.pi))
