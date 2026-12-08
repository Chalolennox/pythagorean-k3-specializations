"""Finite sanity check for Addendum 32, case N.
For J: y^2=x^3-2x^2+2x over F_p, p<=X, odd prime l>=5: the necessary condition for J[l] in J(F_p)
is  p = 1 (mod l)  and  l^2 | N_p  (Weil pairing + group order).  Check
  #{p<=X : p=1 (l), l^2 | N_p}  <=  sum_{t<=2X/l^2} (4 sqrt(X)/l + 1)   (integer count, no primality)
and report the sizes. Also the exact count of p with J[l] in J(F_p) is <= the first count."""
import math
X = 12000
sieve = bytearray([1])*(X+1); sieve[0]=sieve[1]=0
for i in range(2, int(X**.5)+1):
    if sieve[i]: sieve[i*i::i] = bytearray(len(sieve[i*i::i]))
primes = [p for p in range(3, X+1) if sieve[p]]
def Np(p):
    sq = [0]*p
    for y in range(p): sq[y*y % p] += 1
    return 1 + sum(sq[(x*x*x - 2*x*x + 2*x) % p] for x in range(p))
N = {p: Np(p) for p in primes if p > 2}
for l in (5, 7, 11, 13, 17, 19, 23):
    cnt = sum(1 for p in N if p % l == 1 and N[p] % (l*l) == 0)
    bound = sum(4*math.sqrt(X)/l + 1 for t in range(1, int(2*X/l**2)+1))
    assert cnt <= bound, (l, cnt, bound)
    print("l =", l, "count", cnt, "<= bound", round(bound, 1))
# Hasse sanity
assert all(abs(p + 1 - N[p]) <= 2*math.sqrt(p) + 1e-9 for p in N)
print("PASS")
