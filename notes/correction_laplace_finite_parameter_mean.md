# Unconditional finite-parameter mean of the correction Laplace product

2026-12-21. Exact mean-existence proof and rigorous numerical enclosure, independent review pending. Continues correction_laplace_product_boundary_oscillation.md. Original nP branch. The unregularized mean at s=1 remains open unconditionally.

Let K_n=A_n triangle I_n, C_n=(-1)^|K_n|, L_n(s)=prod_{p in K_n}(1-2 exp(-p(s-1))), so L_n(1)=C_n. For every real s>1 all factors have absolute value <=1. For cutoff B, let L_n^B retain p<=B. Telescoping products yields uniform-in-n bound
    |L_n(s)-L_n^B(s)| <= 2 sum_{p>B} exp(-p(s-1)).
For fixed B the empirical mean exists: each local membership function is locally constant outside finitely many p-adic sextic points, and approximable in mean by finite-depth periodic functions, using the Haar measure on the infinite compact closure of the rational nontorsion orbit (non-atomic). The same holds for a finite product. This is the finite-prime Fourier argument in matched_control_irrational_fourier_target.md, applied at frequency zero. The summable uniform tail then implies the full mean
    M(s)=lim_{N->infty} (1/N)sum_{n<=N} L_n(s)
exists for every real s>1 with |M(s)|<=1. In fact it is holomorphic on Re(s)>1: on Re(s)>=1+delta locally uniform bound by exp(2 sum_p exp(-p delta)), similarly locally uniform tail bound, each finite-cutoff mean is entire (finite local patterns each with a limiting density), and the mean converges locally uniformly. No interchange of limits at s=1 is asserted.

## Explicit mean value/enclosure near 1 and at 2
Enumerate the reduction subgroup <P> for each prime less than 83, excluding 2,3. Orders:
    p:       5  7  11 13 17 19 23 29 31 37 41 43 47 53 59 61 67 71 73 79
    ord(P):  4  6   5  8  5 11 10 12  8 24  6 25  7  8 37 32 39 30 15 22
The only p in this list dividing ANY F_n is 23, precisely n=2,8 mod 10, t=18 mod23, gamma=2t(1-t²) ineligible. Thus 23 belongs to K_n iff n=±2 mod10 and v23(F_n) odd. Here D'(18)=9 mod23 and the ordinate is nonzero. Direct rational doubling/addition gives v23(z(10P))=-2, v23(v(10P))=-3, so its formal parameter -z/v has valuation exactly 1. Therefore [10]P topologically generates J_1(Q_23) in the formal logarithm coordinate, which identifies with 23 Z_23. On each of the two cosets n=±2 mod10, D(t(nP)) is uniform in 23 Z_23: t and D are locally analytic coordinates with unit derivatives (y unit, D' unit), preserve the nested Hensel residue-ball measures. Since the primitive denominator is a unit, the F valuation has geometric distribution P(v23 F=k | coset)=(22/23)*23^{-(k-1)} for k>=1. Odd valuation probability 23/24, hence exact K-membership density (2/10)*(23/24)=23/120.

Consequently the truncated mean for all primes below 83 is exactly
    M_<83(s)=1-(23/60)exp(-23(s-1)).
The full real mean satisfies the rigorous enclosure
    |M(s)-[1-(23/60)exp(-23(s-1))]| <= 2 exp(-83(s-1))/(1-exp(-(s-1))).
In fact at s>=1.1 all factors for possible support primes p>=23 are positive, and M(s)<=M_<83(s). Numerical evaluations with mpmath 70-digit precision:
    s=2: center 0.99999999996066279474514275383494447661098542525397; error <=2.84307346709e-36.
    s=1.1: center 0.96156744323959190207018940071; error <=0.00522299462623 (one-sided for this s).
A limit is proved, not inferred from finite data; these numerical enclosures only refine its value.

Reproduce subgroup check by enumerating from O with the rational elliptic curve group law mod p. For each nonidentity point (z,y), t=1-z, compute D(t) mod p. For the formal depth check compute 10P exactly over rationals (the -2,-3 valuation signs follow). The 23-adic derivative D'(18)=9 mod23 and y!=0 ensure each lift has uniform valuation distribution; the exact formal depth 1 ensures no smaller subgroup obstruction.

This finite-parameter mean answers the regularized target. At s=1 each L_n(1)=C_n, and the uniform summable-tail estimate degenerates. Under eventual W constant, the raw correction mean at 1 exists and equals 0 (g_n=(-1)^n f(n omega) balanced on full original branch); a positive mean at a fixed s>1 does not contradict it. We do not assume mean continuity at 1 or claim proof of eventual-negativity exclusion.