# Translated companion: recurrent triple transfer agreement and absolute gap dichotomy

2026-12-18. Proof given using the existing full-circle transfer theorem and the standard local root-number tables; AI-derived, independent review pending. No assumption of root-number independence, GRH, BSD, or tail convergence. The absolute gap bound itself is OPEN. Only PR93; follows direct_nodal_companion_both_branches_through9.md and original_orbit_nodal_transfer_density.md.

## 1. Statement

On Q_n=nP+T on J:y²=z³-2z²+2z, t_n=1-z(Q_n), let W_n be the original and V_n the nodal companion root number, R_n=W_n V_n. Omit n=1, where the companion is undefined. Set

    M=864=2^5*3^3, r=47965488, L=lcm(M,r)=863378784,
    mu = integral_(1/1000)^(1/25) dz/sqrt(z(z²-2z+2))
         / integral_0^infinity dz/sqrt(z(z²-2z+2)).
    c = mu*(1/M-1/L) > 1/21000.

There is a syndetic set of disjoint three-index blocks n,n+1,n+2 of exact start density c, on each of which R_n=R_(n+1)=R_(n+2)=+1. Consequently, with A(N)=#{2<=i<=N:W_i=+1} and B(N)=#{2<=i<=N-2:V_i=V_(i+1)=V_(i+2)=-1},

    liminf_(N->infinity) (A(N)+B(N))/N >= c > 1/21000.

If W is eventually negative (or merely has zero positive upper density), B has positive lower density. If W is eventually negative, these negative triples in fact occur syndetically beyond its cutoff, and companion positive signs are also syndetic (section 6). Thus infinitely many positive return gaps on the companion have length >=4 under eventual original negativity. Conversely, if the companion has eventually no three consecutive negative signs, A has positive lower density. The observed maximum positive-return gap of 2 is not proved to persist.

## 2. Fixed wild local clocks on n=2 mod M

The orbit anchors Q_2,Q_3,Q_4 have t=-7,31/49,161/961, respectively; their z,y coordinates are (8,20),(18/49,246/343),(800/961,-27560/29791). All have z,y in 2Z_2 and in Z_3. The formal parameters -z/y of [2]P,[3]P have 2-adic,3-adic valuation 1 respectively. Since [p] maps the formal group depth j into depth j+1 for j>=1, [kM]P has formal parameter valuation at least 5 at 2 and 3 at 3 (k=0 is trivial).

For an integral point (z,y) and a formal point (X,Y) of depth j, v_p(X)=-2j, v_p(Y)=-3j; direct addition gives

    z((z,y)+(X,Y))-z =
        ((3z²-4z+2)X - z³+2z -2Yy)/(X-z)².

It follows that the difference has valuation >=j at 3, and >=j+2 at 2 if z,y are even and j>=1 (denominator valuation -4j). Hence for n=2 mod M, the three t-values agree with their anchors modulo 2^7 and 3^3.

Define C_p=w_p(E)w_p(V)(-1,d)_p. The local corrections are

    anchor       t          C2  C3   local product
    2           -7          +   +    +
    3           31/49       +   -    -
    4           161/961     +   +    +

Here is a proof that the entire residue cylinders, not merely their rational anchors, have these values. Write k=v_2(1-t²), which is 4,5,6 respectively and is fixed modulo 2^7. The unit-chart formula in full_circle_nodal_transfer.md gives v_2(d)=3(2-k) and squareclass [-12t/(1-t²)]. For k even the twist is represented by an odd unit q. At these anchors A has valuation k-1>=3 and B is odd, so the original and odd-unit-twisted short models have minimal discriminant exponent 10, type I0* (Tate cubic X³+1 mod2 is separable), v2(c4)>6, v2(c6)=8. The local sign in this case is the character modulo 4 of the odd c6 unit; twisting by q changes it by (-1/q), exactly cancelling the Hilbert symbol. Thus C2=1, even if the exact odd unit class changes within the cylinder.

For k=5, the normalized denominator 2^-5(1-t²) is fixed modulo 8 because t difference is divisible by 2^7 and t+t0 is even. Thus the d squareclass is 14 throughout this cylinder, and B=3 mod4. The original short model has exponent 10 and I0*, v2(c4)=10, v2(c6)=8; its sign is +1. The twist by 14 after scaling by 2 has short coefficients 49 A,-343 B and minimal discriminant exponent 4, c4 valuation 8. The even a4 and odd a6, with a6=3 mod4, give type II after shifting y by 1, of local sign -1. The Hilbert symbol of 14 at 2 is -1; hence C2=+1.

At 3 put s=v3(1-t²)=1,2,1 at the anchors; these persist modulo 27. A,B differences have valuation >=3. For x*=144-12t/(1-t²) the difference has valuation >=4-2s, and v3(x*) is 0,-1,0. Hence the d difference has valuation >=2 for s=1, >=-2 for s=2. At the anchors v3(d)=0,-3,1 and the corresponding unit squareclasses modulo 3 are 1,2,2. Therefore local twist representatives q=1,6,6 remain valid on the full cylinders.

Use the short coefficients (4A,-8B) or (4Aq²,-8Bq³). At the anchors the following local profiles (Kodaira, v3(c4),v3(c6),v3(Delta), c6 unit modulo 9; sign) follow by the Tate tests and the local sign table:

    t=-7: E and twist q=1: II,2,3,3,5; -
    t=31/49: E: III,3,3,3,4; +; q=6: III*,5,6,9,5; +
    t=161/961: E: II,2,3,4,5; +; q=6: IV*,4,6,10,4; -

All these models are minimal since their discriminant valuations are <12. For E the coefficient congruences modulo 3^3 preserve the types II/III (the Tate tests use coefficients modulo 3^2 and b8 modulo 3^3). For q=6 the coefficient congruences are respectively modulo 3^5 and 3^6, so the tests through the triple-root cubic and IV*/III* decision (at most modulo 3^5 after integral translations) are fixed. Discriminant valuations are preserved: original discriminant differences are divisible by 3^5, and twisted discriminants scale by q^6. The c4,c6 unit residues needed by these sign cases are likewise fixed, since c4=-48a4 and c6=-864a6. For clarity, the sign table at 3 is from the standard wild local root-number algorithm (see https://pari.math.u-bordeaux.fr/lcov-report/basemath/elliptic.c.gcov.html, ellrootno_3); the direct companion replay provides the finite anchor computations. The Hilbert factors at 3 are +,-,-, giving C3=+,-,+. This establishes the displayed local clock product independently of real orbit positions.

## 3. Exclude the exceptional prime for the entire block

At p0=767397887, the order of P is r and the exceptional z-residue occurs only at n=+/-ell on the untranslated branch, ell=12930364. Recheck the order and point certificate by modular addition. Because [r/2]P=T modulo p0 (verified directly), on the translated branch the only possible exceptions occur at n= +/-ell-r/2 mod r. These two classes reduce to 4 and 44 mod gcd(M,r)=48. For n=2 mod M, the three indices reduce to 2,3,4 mod48. Exactly one intersection is possible, at n+2 in the exceptional class 36913108 mod r. This removes exactly one residue class modulo L from the M-progression. We discard all of it, irrespective of whether its correction really is negative. The remaining residue set has exact density 1/M-1/L, and C_p0=+ throughout each block.

## 4. Explicit real cylinder giving three agreements

The real negative-d regions from the prior exact Sturm certificate are, in z-coordinate, (0,1-beta) and (2,1-alpha), where 0.958<beta<0.960 and -1.043<alpha<-1.041; the sharper certified alpha bound -1.042<alpha<-1.041 follows from the displayed value in nodal_companion_fourth_norm_gaussian_split.md or an exact sign check on N at -1.042 and -1.041 (there are only two real roots). Use 2.043 as an upper limit if using only the coarser original certificate; the following inequalities are stronger than either choice.

Require the middle point Q_(n+1) to have 1/1000<z<1/25. It is in the first negative-d interval. On either sheet 0.043<|y|<0.283 follows by rational bounds on z(z²-2z+2). For its two neighbors Q_(n+1)+/-P:

    z_neighbor=(y +/-1)²/(1-z)²+1-z.

The smaller value exceeds 1.474089 and is less than 1020293/512000 < 2. The larger exceeds 2.047849 > 2.043. Both are outside the negative-d intervals, so the three real signs are +,-,+. Together with the local clock product +,-,+ and exclusion of exceptional corrections this yields R=+,+,+.

## 5. Density and uniform recurrence

J(R) is a connected circle group and P has infinite order. On every surviving fixed residue class modulo L the real orbit is an irrational rotation, hence equidistributed; both sheets of the displayed z-interval together have Haar measure mu. The union is finite, so the starts selected above have exact density c=mu*(1/M-1/L), not merely a heuristic product of densities. Any one surviving class (for example n=2 mod L) already has syndetic visits to the nonempty open interval by minimality/compactness of an irrational rotation. Thus these blocks are syndetic (bounded gaps in their start indices); their starts are at least M apart.

Elementary certified lower bound: put z=s² in the integrals. The numerator exceeds (7/5)*(1/5-4/125), since sqrt(1/1000)<4/125 and 2/sqrt(s^4-2s²+2)>7/5 for s<=1/5. The denominator is less than 11/2: its portion s<=2 is at most 4 and the tail at most sqrt(2)<3/2. Therefore mu>1/24 and c>1/21000. Numerical quadrature (not rigorous interval arithmetic) gives mu~0.05946065654662 and c~0.00006882013546664406. The certified inequality, not the approximation, proves positivity.

## 6. Absolute-sign consequence and scope

On a selected disjoint block either at least one W_i=+1, or the entire companion triple is negative. Counting each block once gives A(N)+B(N)>=cN+o(N). Under eventual W=-1, all sufficiently late selected blocks are negative companion triples. Moreover on n=2 mod L, choose the middle real position in any open arc with d>0: C2*C3=-1 there, Cp0=+1, hence R_(n+1)=-1 and eventual W_(n+1)=-1 forces V_(n+1)=+1. Those visits are syndetic too. Consequently infinitely many successive positive-return gaps of length at least four occur, and positive-return gaps are bounded (with no computed sharp maximum) under eventual original negativity. The finite sample's gap 2 does not settle the unconditional companion gap problem. This replaces extrapolation by a quantitative dichotomy. Proving eventual absence (or zero upper density) of negative companion triples would suffice to force a positive lower density on the original translated branch. The transfer alone cannot establish their absence.

## 7. Reproduction

    python code/verify/pr93_translated_companion_triple_gap.py

Actual stdout:
```text
2 2 1 1 [-1, -1] [(-1, 9, 8, 10), (-1, 9, 8, 10)]
2 3 1 1 [-1, -1] [(2, 2, 3, 3), (2, 2, 3, 3)]
3 2 1 14 [1, -1] [(-1, 10, 8, 10), (2, 8, 5, 4)]
3 3 -1 6 [1, 1] [(3, 3, 3, 3), (-3, 5, 6, 9)]
4 2 1 5 [-1, -1] [(-1, 11, 8, 10), (-1, 11, 8, 10)]
4 3 1 6 [1, -1] [(2, 2, 3, 4), (-4, 4, 6, 10)]
M 864 lcm 863378784 exception-compatible pairs [(2, 36913108)]
real bounds 1474089/1000000 1020293/512000 2047849/1000000
local perturbation checks 1818 PASS
density certificate: mu*(1/864 - 1/863378784) > 1/21000
PASS (finite certificate; proof in accompanying note)
```

Standard library precise rational/modular checks. The 1818 finite perturbation checks corroborate the congruence proof, not a substitute for it. No separate PARI/Magma run and no new complete moving sextic factorization. Numerical measure estimate used mpmath separately. Full CI and independent human review pending.
