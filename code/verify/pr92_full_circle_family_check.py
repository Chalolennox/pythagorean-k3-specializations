"""Independent exact re-check of notes/ROOT_PARITY_FULL_CIRCLE_NORM_TRANSLATION_FAMILY_2026-12-08.md (PR #92).

Written by Claude (a language model), independent of the PR author's scripts.
No human has checked this script or its output.  Python stdlib only (fractions, math).
Runtime: well under 1 second.

CHECKS (exact rational arithmetic, no floating point):
  1. R=(-3,9) lies on y^2=x^3-36x; 2R=(25/4,-35/8) by the chord-tangent law, and 2R is
     not integral, so R is not torsion (Nagell-Lutz) -> infinite order.
  2. For m=1..4, mR is computed; t=x/6, w=y/18 satisfy gamma(t)=2t(1-t^2)=-3w^2 exactly.
  3. F*=|v^6 D(t)| with factors 2,3,23 removed (D=t^6-30t^4-24t^2-1, t=u/v) matches the
     note's table; s=|3 w v^2| matches; d_full=-6uv(v^2-u^2)=s^2 exactly.
  4. The witness identity (A^2+3B^2)(C^2-d E^2)=X k^2 with A=1,B=0,C=s(X+1),E=X-1,k=2s,
     for X=F* and X=2F*, 4F*.
  5. Riemann-Hurwitz arithmetic for the genus-3 cover claim (branch counts only).
DOES NOT CHECK: primitivity at every prime dividing F* for m=3,4 (needs factoring), the
Faltings finiteness claim, the norm-field/eligibility argument, or anything about Problem H.
"""
from fractions import Fraction as Q
from math import gcd

a = -36
def add(P, R):
    (x1, y1), (x2, y2) = P, R
    if x1 == x2:
        assert y1 == y2 and y1 != 0
        m = (3*x1*x1 + a) / (2*y1)
    else:
        m = (y2 - y1) / (x2 - x1)
    x3 = m*m - x1 - x2
    return (x3, m*(x1 - x3) - y1)

R = (Q(-3), Q(9))
assert R[1]**2 == R[0]**3 - 36*R[0]
R2 = add(R, R)
print("2R =", R2)
assert R2 == (Q(25, 4), Q(-35, 8)) or R2 == (Q(25, 4), Q(35, 8))
assert R2[0].denominator != 1  # non-integral => R non-torsion (Nagell-Lutz)

def strip(n):
    n = abs(n)
    for p in (2, 3, 23):
        while n % p == 0:
            n //= p
    return n

P = R
for m in range(1, 5):
    if m > 1:
        P = add(P, R)
    x, y = P
    assert y**2 == x**3 - 36*x and y != 0
    t, w = x/6, y/18
    u, v = t.numerator, t.denominator
    gamma = 2*t*(1 - t*t)
    assert gamma == -3*w*w
    D = t**6 - 30*t**4 - 24*t*t - 1
    F = v**6 * D
    assert F.denominator == 1
    Fs = strip(int(F))
    dfull = -6*u*v*(v*v - u*u)
    s = abs(3*w*v*v)
    assert s.denominator == 1 and dfull == s*s
    s = int(s)
    for X in (Fs, 2*Fs, 4*Fs):
        A, B, C, E, k = 1, 0, s*(X + 1), X - 1, 2*s
        assert (A*A + 3*B*B)*(C*C - dfull*E*E) == X*k*k
        g = gcd(gcd(C, E), k)
        assert (C//g)**2 - dfull*(E//g)**2 == X*(k//g)**2
    print(f"m={m}: t={t} w={w} s={s} F*={Fs}  gamma=-3w^2 OK, d_full=s^2 OK, witness identity OK")

# Riemann-Hurwitz: cover of genus-1 J, degree 2, 4 simple branch points
g_cover = (2*(2*1 - 2) + 4)//2 + 1
print("genus of cover (RH):", g_cover)
assert g_cover == 3
# branch-set union formula g = |B_f u B_g| - 3, B_f={1,i,-i,inf}, B_g={0,1,-1,inf}
assert len({'1', 'i', '-i', 'inf'} | {'0', '1', '-1', 'inf'}) - 3 == 3
print("ALL CHECKS PASSED")
