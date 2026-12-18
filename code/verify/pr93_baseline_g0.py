"""Independent check of the PR #93 alternation baseline g0 (PR #93 note
notes/horizontal_periodic_diagonal_tradeoff.md, section 3).

Written by Claude (a language model), independent of the PR author's scripts.
No human has checked it. Runtime: well under one second, stdlib only.

CHECKS (exact rational arithmetic, no floating point in any comparison):
  g0 = 1/2 + kappa*(1-2*delta)/(2*q_U), kappa=2921/1374482830,
  q_U=48779231059/61851727350, evaluated at the note's quoted delta
  enclosure endpoints; confirms the stated g0 enclosure and that g0 > 1/2.
DOES NOT CHECK: the delta enclosure itself (taken as input, decimal endpoints
copied from the note), the value of kappa or q_U, the derivation of the
formula, or anything about curves, root numbers or the "zero-twisted" issue.
It is evidence from Claude, not a human check and not a Certified result.
"""
from fractions import Fraction as F
kappa = F(2921, 1374482830)
qU = F(48779231059, 61851727350)
d_lo = F("0.09181092345482424")
d_hi = F("0.09181382898447715")
g = lambda d: F(1, 2) + kappa * (1 - 2 * d) / (2 * qU)
g_hi, g_lo = g(d_lo), g(d_hi)          # g is decreasing in delta
note_lo = F("0.5000010999359786")
note_hi = F("0.500001099943808")
print("g0 lower", float(g_lo), "upper", float(g_hi))
print("g0-1/2 lower bound x1e6:", float((g_lo - F(1, 2)) * 10**6))
ok1 = g_lo > F(1, 2)
# note quotes truncated decimals; allow the note's interval to be within 1e-15
tol = F(1, 10**15)
ok2 = abs(g_lo - note_lo) < tol and abs(g_hi - note_hi) < tol
print("g0 > 1/2:", ok1)
print("matches note's enclosure to 1e-15:", ok2)
print("PASS" if ok1 and ok2 else "FAIL")
