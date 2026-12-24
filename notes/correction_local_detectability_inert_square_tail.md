# Local detectability: full-circle topology obstruction and actual-orbit even-inert correction

2026-12-19. AI-derived; independent review pending. Continues
full_circle_correction_aperiodicity.md,
translated_sextic_correction_reflection_reduction.md, and
horizontal_regular_square_lift_tail.md. Keep distinct:
g=sign F, W original root sign, C=Wg, J=C(t)C(-t)=W(t)W(-t),
T=(-1)^#{p>=5, p=3 mod4, v_p(F)>0 even}. Thus J=g B2 B3 T.
On Q_k=(864k+3)P+T_base, B2 B3=+1, so J_k=g_k T_k.
T_base is the point (0,0), not the sign T.

## 1. Euclidean supply of switchable inert primes on the full rational circle

Given ANY finite set S of primes containing 2,3,23, take an even
integer t>6 divisible by all p in S. Then D(t)>0, D(t)=-1 mod4
and D(t)=-1 mod p for p in S. Its factorization therefore contains
an odd-valuation inert p outside S. D has simple roots at every
such p, since its discriminant is supported on 2,3,23.
Hensel lifting gives classes with valuation exactly one and exactly
two, respectively. This produces arbitrarily large switchable inert
primes with no Chebotarev or orbit-accessibility assumption.

We use the topology on rational parameters given by an open real
sector and finitely many open projective p-adic conditions.
In every nonempty cylinder of this topology, BOTH signs of T and
of J occur on positive lower height-density subsets (not necessarily
with uniform densities). Proof: first refine the real sector so g
is fixed, and refine the 2/3 conditions so B2,B3 are fixed (avoid
the finitely many singular chart boundaries). Choose a switchable
inert p outside all prescribed primes, and then Y>=max(p,23).
Prescribe identical local conditions at all other primes <=Y,
fixing the finite valuation signs, and at p prescribe one or two
valuation digits as above. Primitive projective CRT and real-sector
equidistribution give two nonempty positive-density cylinders.
Their finite inert parity signs are opposite. In each cylinder the
remaining inert p>Y square-divisor upper density is at most
sum_{p>Y, p=3 mod4} 6/[p(p+1)] <=1/16, by the same Greaves tail
and limiting finite-place argument as in the full-circle note.
Thus the designated full signs occur with relative lower density
at least 15/16 in their respective subcylinders. This is not a
claim that a finite prescription determines all primes.

The same conclusion holds for J(t)J(R^s t) for any fixed
infinite-order rational circle rotation R and s>0: include the
prime divisors of the resultant of D and the homogeneous pullback
of D by R^s in S. This resultant is nonzero. Indeed D is irreducible
over Q, so an overlap of the two root sets implies equality by
Galois transitivity and the rational map. A finite root set invariant
under an infinite-order circle rotation could consist only of its
two fixed complex points +/-i, but D(+/-i)=-8. Choose the new inert
p outside S. Then D(R^s t) is a p-unit on the selected D root
disc, so only the first even-depth factor toggles. Freeze the
finite primed and unprimed factors on paired cylinders; the
large-square tail union for t and R^s t has upper density <=1/8
in either cylinder, by Greaves and the invertibility of rational
rotation at inert primes. Both full horizontal reflected signs
therefore occur with positive lower density in every cylinder.

Consequently J and its rational-circle horizontal product are
NOWHERE locally constant on the full rational circle with the
finite-place/real topology. For example, if C were locally constant
both at t and -t, then J would be locally constant at t, impossible.
Similarly, if D_s(C)(t)=C(t)C(R^s t) were locally constant both at
t and -R^s t, then J(t)J(R^s t) would be locally constant there,
impossible. This diagnoses a genuine obstacle to converting the
full-circle density proof into an OPEN finite-local certificate.
It does not prove C itself nowhere locally constant, nor prove
anything analogous on a single thin orbit by topology alone.

## 2. Actual translated orbit: supply of inert odd-depth primes

On m=864k+3 the existing congruence proof gives
    g_k=-(-1)^#{p>=5,p=3 mod4,v_p(F_k) odd}.
Freeze the finite odd-depth signs for any prescribed finite set S
by p-adic continuity at an actual sample and a return modulus.
Irrational real rotation makes g_k take both signs on that fixed
progression. The parity of the inert odd-depth primes outside S
therefore takes both signs, by this identity, on real subarcs of
positive relative density. This proves infinitely many actually
accessible inert primes of odd depth, and an exact local carrier
for their total parity. It does NOT imply even-depth occurrence at
an arbitrary such prime: a formal-group Wieferich prime can fail
to admit the required lift. Nor does it identify original
eligible-prime parity with inert parity.

## 3. Actual orbit scan of the reflected square correction

Complete BSGS scan of Q_k=(864k+3)P+T_base at every inert p<=1m
(p=23 direct) enumerates EVERY root-hit residue. Verify for each
active prime r_p=order(864P mod p) (minimal order checked by its
prime divisors), simple root derivative at every hit, and formal
depth one by x-only ladder for [864r_p]P mod p^3. Check the slope
between each hit and its next return is nonzero modulo p^2.
Results: 3185 root-hit primes, 8041 hit residues, ALL regular
and simple on these hits (including p=23). No exception in the scan.

At a regular hit, formal group/Hensel interpolation gives a unique
p^j-lift of the class modulo p^(j-1)r_p. Therefore the limiting
positive EVEN valuation duty per hit is exactly 1/[r_p(p+1)].
This is a fixed-prime statement justified by geometric valuation
tail at that prime. Summing is a union bound for T_{<=X}=-, not
an estimate for the unscanned infinite tail.

Exact rounded-up duties on the full k progression:
 X        active p   hits      T_{<=X} negative upper density
 100      2          6         .02032967032968
 1000     9          26        .02062635188707
 10000    44         110       .02071691308632
 100000   402        1005      .02072249847573
 1000000  3185       8041      .02072285078797

Most of this comes from p=23 and 83. Freeze both by choosing
    k=0 mod M, M=5*23*13*83=124085.
The anchor k=0 has v_23(F)=v_83(F)=1; formal translation by [M]R
fixes both root-hit classes mod p^2. Thus T_23=T_83=+ identically
on this subprogression. For other inert p, p is prime to M, so
each compatible class h mod r_p has conditional even duty
gcd(M,r_p)/[r_p(p+1)]. This holds even if p divides r_p.
Exact rounded-up full finite sums on the new subprogression:
 X        active p after freeze    T_{<=X} negative upper density
 1000     5                        .00013102718812
 10000    32                       .00019943466487
 100000   318                      .00020465723919
 1000000  2510                     .00020501234652
So fewer than 0.020502% of this subprogression can have a negative
reflected inert-even correction FROM PRIMES THROUGH 1m. This is
not a bound on the full sign T. All real subarcs of this fixed
progression have the same conditional local duties for any fixed
prime, by refining finite periodic p-adic digits and using real
equidistribution; the large-depth remainder at each fixed p has
density zero as the digit cutoff tends to infinity.

At a fixed cutoff, J_X=g T_{<=X} differs from g on at most epsilon_X
of the samples of this subprogression. The real positive arc of g
has length delta=1-2c=.2038673129195... and the negative complement.
For every proposed period q in j=k/M, choose some fixed positive
multiple s of q with the raw positive arc and its s-shift disjoint,
by irrational rotation. Then the raw lag reversal density is 2delta,
and the relative reflected truncated transfer J_X has lag reversal
lower density >=2delta-2 epsilon_X. At 1m this is approximately
.4073246011 (40.73246 percent). Thus on the ACTUAL orbit truncation,
aperiodicity of J_X is locally visible in real phase and robust
against the finite reflected square correction. If upper density of
T_{>1m}=- on this subprogression is < delta-epsilon_X
(approximately .20366230057), the same argument proves aperiodicity
of the full relative reflected transfer J. This would imply at least
one of the two correction sequences C(t_k), C(-t_k) is aperiodic;
it does not single out C(t_k) or prove W_k=+ infinitely often.
Neither does it state that J_X agrees exactly on a whole cylinder.

## 4. Regular moving-cutoff deletion on the orbit

Apply the reciprocal-order bound in horizontal_regular_square_lift_tail.md:
sum_{p>Y, good} 1/(p ord(P mod p)) <= A/(Y^(1/3) log Y), A<25.
On k=M j, the generator is R'=(864M)P. For p prime to 864M
its order r'_p>=ord(P mod p)/(864M). For regular P-formal primes
the formal depth of [r'_p]R' is one (the scalar relating this
to [ord(P mod p)]P is prime to p). At most 12 root classes can
have square lifts, each with period p r'_p. Therefore the number
of j<=N hit by any regular inert p in Y<p<=N(log N)^(1-eta)
is at most sum_p 12(N/(p r'_p)+1). Prime counting and the
reciprocal-order tail give asymptotic upper density at most
  12*(864M)*A/(Y^(1/3) log Y).
For each fixed M and 0<eta<1 this tends to zero as Y increases.
Thus all regular inert squares within this moving prime range
are uniformly deletable in the iterated density sense.
The remaining obstacle for approximating the FULL reflected
correction is exactly the exceptional formal-group primes and
primes beyond this moving range. The numerical cutoff through
1m does not establish negligibility there.

## Verification and scope

code/verify/pr93_translated_inert_square_bsgs.cpp and
code/verify/pr93_translated_inert_square_duty.py actually run
locally through 1,000,000, all 8041 slope checks pass and the
explicit frozen modulus is checked mod p^2. The bound above uses
integer-directed rounding at 10^14. No rational factorizations
at large indices. No CI or independent review. Main/PR83 unchanged.

The full-circle local-topology obstruction is proved, as is the
actual-orbit finite-prime reflected correction bound and regular
moving-cutoff criterion. Full correction C on the original orbit
has not been proved locally detectable or aperiodic. Reflection
t->-t has only finitely many shared orbit points by genus two,
and rational 2-torsion translation instead gives a different
sextic with disjoint support by
torsion_coordinate_horizontal_resultant.md. The data cannot
remove these geometric or arithmetic obstructions.
