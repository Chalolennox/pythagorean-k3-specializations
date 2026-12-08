# Three canonical sign components as nested ideal norms and spherical states (2026-12-08)

AI-authored, independent mathematical review pending. Both branches. Continues ROOT_PARITY_THREE_COMPONENTS and ROOT_PARITY_NORM_CLASS_CERTIFICATE. Exact BigInt replay in connector environment from main:data/factorizations.json: all 19 complete nontrivial rows (9 original, 10 translated) checked product, distinct factors, root residues, characters, local sign and period-six/period-three reciprocity. Archived primality inputs reused, not separately recertified. Companion standalone Node script reproduces the calculation; reconstructed file not separately executed. No distribution theorem or H conclusion.

## Norm filtration

K=Q(theta), D(theta)=0, k=Q(theta²). For primitive t=u/v, alpha=u-v theta, Norm_K/k(alpha)=u²-v² theta² and Norm_k/Q gives F(u,v). Invert S above 2,3,23. Every good p dividing F has a unique degree-one ideal of K dividing alpha, with theta=t mod p, and norm p. Denote the good reduced support by T_n. At such a prime gamma=2theta(1-theta²), Delta=69, beta=theta(-theta³+30theta+2) are units (norm/resultant calculations in archived notes). The eligibility condition is chi_gamma=+1. The canonical population labels are (1,2) if chi_Delta=-1, (3,2) if chi_Delta=+1 and chi_beta=-1, (3,6) if both +1. See JOINT_BRIDGE_CUBIC_NORM and JOINT_BRIDGE_SECOND_CHARACTER. For both orbits the prime 23 is ineligible whenever it occurs, by the local law (checked in the factored rows).

Set L0=K(sqrt gamma), L1=L0(sqrt 69), L2=L1(sqrt beta). All are multiquadratic over K, unramified outside S at finite places. For j=0,1,2 let D_j be the F2-vector space of parity divisors supported on T_n that are ideal norms modulo 2 from L_j (outside S). The norm of a prime above a prime of K is the residue degree times that prime, so in an unramified elementary abelian 2-extension the image on parity divisors is precisely the coordinate space on completely split primes. Indeed residue degree is 1 or 2, and for a split prime any one prime above it gives its individual coordinate. Restrict to T_n by requiring valuations even away from T_n. Thus D2 subset D1 subset D0, dimensions d0=c1+c2+c3, d1=c2+c3, d2=c3, with c_i the count of DISTINCT eligible rational primes in each canonical class. The three signs are (-1)^(d0-d1), (-1)^(d1-d2), (-1)^d2. This is an ideal-norm filtration, not a new formula evaluating counts without factorization. By the archived vanishing relative mod-two class obstruction for M=L0/K, the restricted element norm squareclass space modulo its fixed zero-support kernel identifies with D0. Its subspaces supported on each canonical class have dimensions c_i and therefore give the three individual signs as element-norm ranks in that fixed quadratic extension. One can also take the preimages of D1,D2 in this space, giving the same filtered ranks. This does NOT assert that the global element norms from L1,L2 surject onto D1,D2; that would require further class/norm lifting checks. No claim that alpha itself is a norm from any of these fields. Distinct support rather than valuation parity is essential, including when F is squareful.

## Spherical representation

S=(C1,C2,C3)/sqrt(3) lies on the unit sphere at the eight vertices of an inscribed cube. The product + and product - each select a regular tetrahedron; within either tetrahedron distinct vertices have dot product -1/3. Changing k bits gives dot product 1-2k/3, so angles are arccos(1/3), arccos(-1/3), pi for k=1,2,3. For both branches W=f*C1*C2*C3; original f=+1, translated f periodic mod 18, as F.53. Optional root-number-adjusted point f*S (antipodal map when f=-1) has coordinate-product sign W, so the same tetrahedra classify W for both branches. This is a choice of symmetric geometric representation, not a dynamical law. Raw component sphere and adjusted sphere must not be conflated.

## Executed data

Counts, raw triple, finite f, W:
nP 2 (1,0,0) -++ + -
nP 3 (0,0,1) ++- + -
nP 4 (1,0,0) -++ + -
nP 5 (0,0,1) ++- + -
nP 6 (1,1,0) --+ + +
nP 7 (1,1,0) --+ + +
nP 8 (1,0,0) -++ + -
nP 9 (0,0,0) +++ + +
nP 12 (2,0,1) ++- + -
nP+T 2 (0,0,1) ++- - +
nP+T 3 (0,0,0) +++ - -
nP+T 4 (1,0,0) -++ + -
nP+T 5 (0,1,1) +-- - -
nP+T 6 (1,0,0) -++ + -
nP+T 7 (2,0,0) +++ + +
nP+T 8 (0,1,0) +-+ + -
nP+T 9 (1,1,1) --- - +
nP+T 10 (2,1,1) +-- + +
nP+T 11 (2,0,1) ++- + -

Raw states: original 4 distinct, translated 6 distinct, union 7/8; missing -+-. Raw overlap +++, ++-, -++. Root-number + count 3/9 original and 4/10 translated. At nP+T n=9 all three signs are negative but f=- so W=+; after antipodal adjustment it maps to +++. At nP+T n=5 and 10 the raw sign is identical +-- but f differs, so W differs. Norm ranks provide more data than the signs: for example nP n=3 and 12 share ++- but count vectors (0,0,1) and (2,0,1), respectively. The count vectors are not normalized if all zero; spherical construction uses signs, not raw counts. The finite sample does not exclude the missing vertex at later indices, does not establish a rotation/recurrence or equidistribution, and does not prove H. No PR83 or main change.
