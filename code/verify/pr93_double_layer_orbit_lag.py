#!/usr/bin/env python3
"""Exact rational checks of orbital half-turn bounds (inherited arc certificates).

Does not recompute the elliptic integrals, the finite-prime scan or full signs.
Python standard library only; tested in under 1 s.
Run: python code/verify/pr93_double_layer_orbit_lag.py
"""
from fractions import Fraction as Q

# Certified intervals in the earlier angular and nodal companion notes.
a0, a1 = Q(4821562479,16310924966), Q(477465708401,1614387789944)
g0, g1 = Q("0.07685480232828"), Q("0.07685480233128")
B = Q("0.1447004")  # strict lower bound from horizontal_primary_phase_lag
r, p = 47965488, 767397887
assert r % 17 == 5 and p % 17 == 3

# Central negative arc lies in (.464,.536); outer arcs lie in
# (.201,.205), (.795,.799). Four shifted central arcs are disjoint.
assert Q(".072") < min(a0, Q(1,2)-a1)
s = Q(".008")
flip = 4*g0 - 8*s
stay = 1 - 4*g1
assert flip > Q(".2434192") and stay > Q(".69258079")
assert B*flip > Q(".03522285") and B*stay > Q(".1002167")
print("17-free exceptional period and prime residues:",r%17,p%17)
print("lower half-turn vertical-edge flip mass:",float(flip))
print("lower half-turn vertical-edge stay mass:",float(stay))
print("controlled original-only reversal on progression:",float(B*flip))
print("controlled simultaneous reversal on progression:",float(B*stay))
print("PASS")
