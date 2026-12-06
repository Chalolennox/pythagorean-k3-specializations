# Exceptional simultaneous lifting: local Kummer criterion and independent scan to 2 million (2026-12-06)

AI-authored deduction and executed independent scan; human review pending. Continues TORUS_EXCEPTIONAL_LIFTING_SIMULTANEOUS_DEPTH. No hypothesis about H, no proof of exceptional finiteness, summability or full torus sign variation.

## 1. Eliminate the p-divides-order caveat unconditionally on our curve

For J:y²=x³−2x²+2x the rational point (0,0) has exact order 2 and remains nonzero at each good p>=5. Hence N_p=#J(F_p) is even. For p>=7, Hasse gives 0<N_p<2p, so p cannot divide N_p: its only possible positive multiple in that interval is p, which is odd. Direct count at p=5 gives N_5=8. Thus p does not divide N_p or r_p at ANY p>=5.

The simultaneous exceptional condition of the preceding note therefore has no p-divides-r exception on our curve. At p!=23, for every accessible simple target A=(1-theta,sqrt((1-theta)(1+theta²))) in J(Q_p), square divisibility on the exceptional hit disk is equivalent to both [r_p]P and [r_p]A reducing to O modulo p². Indeed the difference of A and hP is in the formal kernel, multiplication by r_p is invertible on that kernel, and the two conditions force their congruence modulo p².

## 2. Exact local p-Kummer formulation

Let J_i(Q_p) denote the formal depth-i subgroup. The formal logarithm gives J_1/p J_1 = J_1/J_2 ≅ F_p, since multiplication by p maps J_1 isomorphically onto J_2. Since p is coprime to N_p, multiplication by p is an automorphism of J(F_p). It follows that Q is in p J(Q_p) iff [N_p]Q belongs to J_2 (multiply the formal group logarithm by the p-unit N_p; equivalently use the exact reduction sequence). Thus the linear map
  lambda_p(Q) = log_J([N_p]Q)/p mod p
has kernel p J(Q_p), and its target is F_p. The formal logarithm is normalized by the parameter -x/y. No p-adic transcendence assertion is needed.

At p!=23, the preceding simultaneous condition is exactly lambda_p(P)=lambda_p(A)=0, on the accessible target disk. Because [r_p]A and [r_p]P lie in J_1, multiplying by N_p/r_p does not change the depth. This reduces the exceptional mechanism to simultaneous local p-divisibility of two fixed marked algebraic points, at degree-one places of the target field. It is stronger than ordinary finite-field accessibility, but the two vanishing conditions are NOT proved statistically independent. A proof of finiteness or the required weighted tail estimate remains missing.

## 3. Independent executed C++ scan

Source code/verify/torus_exceptional_scan.cpp. Compiled with g++ -O3 -std=c++17 and executed at bounds 100000, 1000000, 2000000. Sieve enumerates every prime >=5 except 23. Exact finite-field BSGS finds an annihilator, then removes prime factors to get exact order; a repeated baby step gives the exact order directly. Hasse bounds the search. Independent affine arithmetic on the original model modulo p² determines the lifting degeneracy without relying on the earlier Jacobian code. Left-to-right scalar multiplication uses only affine operations at scalar prefixes strictly below r; their denominators are units. The final operation giving [r]P is either doubling a reduction point of order 2 or adding P to a point reducing to -P. Its slope numerator is a unit (good reduction, P has nonzero ordinate), and denominator divisible by p. The formal parameter has the same valuation as that denominator, by x=m²+2-x1-x2, y=m(x1-x)-y1. It is therefore sufficient to test whether the denominator is zero modulo p². At each exceptional p the full orbit is walked and all sextic root hits enumerated.

Actual stdout:
B=100000
EXCEPTION 29 order 12 hits=0
EXCEPTION 797 order 136 hits=0
TOTAL 9589 EXCEPTIONAL 2 ACTIVE 0

B=1000000
EXCEPTION 29 order 12 hits=0
EXCEPTION 797 order 136 hits=0
TOTAL 78495 EXCEPTIONAL 2 ACTIVE 0

B=2000000
EXCEPTION 29 order 12 hits=0
EXCEPTION 797 order 136 hits=0
TOTAL 148930 EXCEPTIONAL 2 ACTIVE 0

This reproduces the earlier range and extends it twentyfold. The scan checks every relevant p in the finite range, not a sample of orbit indices. At any index n, no exceptional p<=2 million can contribute. Neither scan nor local Kummer criterion gives a tail estimate beyond this bound. The regular growing-cutoff theorem and very-large-square-divisor obstacle are unchanged. Main and PR83 untouched.
