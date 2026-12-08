# Permanent nonneutrality of the mixed norm-one element (2026-12-06)

AI-authored elementary deduction, independent mathematical review pending. Continues MIXED_NORM_ONE_TORUS_ELIGIBILITY. Distinguishes global torus squarehood, individual local neutralization, and aggregate reduced-support parity. No assumption about H or proof of root-number distribution.

On the original nP orbit let t=1-z, z=r², c²=1+t², a=3(z-2), b=6(z-1), and U=(a+b+2sqrt(ab))/(3z), with conjugate U^-1. For regular t,z,a,b nonzero the norm-one quadratic algebra has group T(Q). If V²=U with N(V)=1, then trace(V)²=trace(U)+2=-8t/z. Since z=r², this implies -2t=s² for a nonzero rational s. The triangle with legs 1 and |t|=s²/2 and hypotenuse |c| has area s²/4, a nonzero rational square. Fermat's right-triangle theorem rules this out (scale a rational triangle to integers, then area is an integer rational square, hence an integer square). Thus U is never in 2T(Q) in multiplicative notation T(Q)^2. This argument also works for split quadratic algebras, and does not assert that U is nonsquare in the ambient field without the norm-one condition.

## Simultaneous recurrent local nonneutrality

The previous formula at each p>=5 hitting F_n is k_p(U)=(3/p)*(b/p), w_p=-(b/p). Exact BigInt-compatible integer modular arithmetic in connector independently walked the complete finite elliptic orbits from O to first return, evaluated a,b and U, and exponentiated in F_p[s]/(s²-ab). Results:
 p | n | ord(P mod p) | nP mod p | t | (3/p) | (b/p) | U constant, s coefficient | k_p(U)
 4241 | 2 | 1029 | (3181,2650) | 1061 | -1 | +1 | (4228,2830) | -1
 2851 | 5 | 1451 | (769,2457) | 2083 | -1 | -1 | (1156,283) | +1
 23 | 2 | 10 | (6,8) | 18 | +1 | -1 | (10,18) | -1
All modular exponentiation outputs were scalars (-1,0), (1,0), (-1,0) respectively. Prime primality previously verified by trial division. 1029 and 1451 coprime, so the two first hit progressions intersect exactly at
    n = 774839 mod 1493079.
Indeed 774839 mod 1029=2, mod 1451=5, and 1029*1451=1493079. At EVERY positive index in this progression, both primes divide the primitive sextic, since reduction is affine with unit denominator, and the two characters are opposite despite the same (3/p)=-1. In particular one local root factor is -1 and one +1, each at the very same orbit member. No upper cutoff, no new factorization, and no claim to know any complete sextic factorization on this progression. Its density is 1/1493079.

Thus neither all local torus characters becoming +1, nor all becoming -1, nor all moving local root factors becoming +1 (or -1), can happen eventually. The simultaneous progressions strengthen the separate repeated witness argument. This does not exclude a constant product of the local characters over all distinct hits: other primes can compensate. If global neutrality means product k_p(U)=+1 eventually, rather than individual neutrality, its status is open. On the original branch the exact product is W_n = (-1)^omega(|F_n|) product_(p|F_n)(3/p) product_(p|F_n)k_p(U), since F_n is prime to 6 and 23 has w_p=+1 when hit. The products here are over distinct primes, not valuation-weighted. Ordinary reciprocity for valuation-weighted products alone cannot imply this aggregate relation. Main and PR83 unchanged.
