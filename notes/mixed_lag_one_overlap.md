# Vertical coordinates shared across a horizontal lag

Continues horizontal_twist_code.md and twist_correction_code.md. Independent review pending. Let S_i(n) be the stripped sextic prime support and K_i(n) its symmetric-difference correction support (eligible distinct primes XOR primes 3 mod 4 of odd valuation). Index 0 denotes nP and T denotes nP+T. We take n>=2.

## Overlap in the code

The polar forms at two positions use the same pair of twist coordinates (x_p,y_p) for each shared prime p. On the union of their coordinate sets the sum of their polar forms has rank 2 times the size of the symmetric difference of the S sets. More precisely, for a shared prime the two local Boolean terms add to

    (1+x_p)(e_{p,1}+e_{p,2}).

Equal eligibility gives cancellation for every common twist. Opposite eligibility leaves a linear plus constant bit. For the sixteen slots in the 2P through 9P data there are 50 occurrences and 46 distinct primes. Prime 23 occurs in (2,0),(3,T),(7,T),(8,0) with identical eligibility. Prime 83 occurs in (3,T),(9,T) with opposite eligibility. Thus the joint local coordinate space has dimension 92 rather than 100. The full output rank 16 on unit twists is compatible with this overlap because each slot also has a private prime.

## Complete mixed lag-one intersection

Compare Q=nP with Q+P+T=(n+1)P+T. Their common sextic support is exactly the union of the following two contributions:

    23       if n=2 mod 10,
    20743    if n=7810 mod 10414.

For either contribution the residues t at the two positions agree. Thus the shared terms cancel identically in the product of the two normalized twist words, for every common twist.

Proof. Write D(a,b)=a^6-30a^4 b^2-24a^2 b^4-b^6. Since P+T=(2,-2), addition gives t(Q+P+T)=(-x^2-2x-4y)/(x-2)^2. At a common hit, Q is affine and x=2 is impossible for p>=5 because D(-1,1)=-54. Infinity never hits. Eliminating y with the driver equation, then x with D(1-x,1), gives the resultant

    2^42 3^36 23 71^2 113^2 20743 11120077^2 56591669^2.

For nP the nonzero x-coordinate is a square by the chord product identity with x(P)=1, valid also by reduction at a finite unit. Enumerating square-x lifts at the candidate primes leaves exactly (t,y)=(18,8) mod 23 and (4067,13000) mod 20743. These are respectively 2P and 7810P modulo primes with orders of P equal to 10 and 10414. In both cases Q+P+T=-Q modulo p. The residue classes can coincide, for example at n=39052 mod 52070.

## Intersection of the actual correction sets

For each row let m be the indicated order, n0 the indicated index, and n=n0+jm. At both primes the sextic root is simple (derivatives 9 and 4233) and y is a unit. The points [m/2]P mod p^2 have coordinates (0,17p) and (0,15320p) respectively. Thus [m/2]P+T has formal depth exactly one: y is a uniformizer at T by the unit x derivative, and translation identifies its disk with the identity disk. The step mP also has depth one since doubling is a unit on that formal disk.

Let j_A and j_B denote the unique classes mod p lifting each hit to depth >=2. Mod p^2, varying j translates by j mP, and the étale sextic coordinate changes linearly with nonzero slope. Evaluating the two hits in the affine chart at j=0 and 1 and interpolating D(t)/p modulo p gives (j_A,j_B)=(3,8) at 23 and (18775,12338) at 20743. The script verifies the distinct lifts explicitly. Consequently the depth >=2 events are disjoint. On each hit class the measure with valuation >=r is p^(1-r), by formal translation at depth r-1 and the unit derivative. Equivalently one residue lifts at each step. Hence the conditional density of positive even valuation at either position is 1/(p+1).

At 23 the hit is ineligible and 23=3 mod 4. Both positions are in K precisely when both valuations are odd, of conditional density 1-2/24=11/12. At 20743 the hit is eligible and 20743=3 mod 4. Membership in both K sets would require two even valuations, which the disjoint lifts exclude. Therefore K_0(n) intersect K_T(n+1) is either empty or {23}, and the latter event has natural density 11/120. This is a support intersection, not an agreement density for the full parity signs.

Reproduce with scripts/verify_mixed_lag_one.py alongside scripts/verify_period9_global.py. Requires cypari2 and SymPy.
