# GRH quotient-type sieve: moderate divisors and balanced rank-two quotients (2026-12-07)

AI-authored proof given; independent human review pending. Continues PROBLEM_H_GRH_WEIGHTED_ACCESSIBLE_QUOTIENT_SIEVE. Uses its rank-two adelic Kummer openness proof, target independence and uniform GRH prime-ideal counting input. No new numerical execution or new external theorem invoked. Does not prove H_pi or H.

## 1. Arbitrary finite quotient type

Write Q_p=J(F_p)/<P> = C_(a_p) x C_(b_p), a_p|b_p, I_p=a_p b_p. A prime is accessible if at least one rational signed geometric sextic target A belongs to <P>. Fix F=C_a x C_b, a|b, of order d=ab, exponent b. Assume b<Z and work in the good prime band Z<p<=2Z, excluding the fixed bad set. For every finite quotient of Q_p of order d there is such a type F. Conversely every divisor d of I_p is the order of some quotient of Q_p: choose the two prime-power quotient factors of the two cyclic summands with exponents summing to the given exponent of d, and assemble by CRT.

Form the finite Galois set of tuples (A,f,[V_P]_f,[V_A]_f), with f:J[b] -> F a surjective homomorphism, F a constant Galois module, [b]V_P=P, [b]V_A=A, and brackets denote classes modulo ker f. There are at most 12*d^4 geometric tuples: at most d² homomorphisms from the two-generated module, and d choices in each quotient fibre. The number of G_Q orbits is O(1) uniformly in the type. Indeed GL2(Z/b) acts transitively on surjections onto a fixed F. Locally at a prime ell|b with b_ell=ell^j, a_ell=ell^i, i>0, choose preimages of the two standard generators; they form a basis by independence modulo ell and Nakayama. If i=0, a cyclic surjection has a unit coefficient and one can complete a preimage of its generator by a generator of its kernel to a basis. Combine the local bases by CRT. Restricting to the fixed field K of the marked targets and its open adelic linear image increases the number of orbits by at most its fixed index. Over the full torsion field, the rank-two Kummer translation image for P,A contains D*(Zhat²)^2 for fixed D, by the previous proof; its image on the quotient fibres contains DF x DF. The number of orbits there is bounded by |F/DF|²<=D^4 (F two-generated). Hence total orbit count O(1). The point fields of tuple orbits have total degree O(d^4) and are unramified outside the fixed bad set and primes dividing b, as subfields of the relevant finite etale division fields. Sum of log discriminants is O(d^4 log²(2d)) by the local different bound used in the previous note.

At an accessible prime p with Q_p surjecting onto F, finite-field Kummer theory identifies J(F_p)/bJ(F_p) with J[b]/(Frob-1)J[b]. Every surjection Q_p -> F thus yields an invariant surjective f annihilating the connecting classes of P and of accessible A. Both quotient division fibres have all d cosets fixed by Frobenius. Postcomposing one surjection by Aut(F) gives distinct surjections, so at least d² |Aut(F)| fixed tuples. Count these as degree-one prime ideals in the point fields, use the same uniform Dedekind-zeta GRH estimate as the previous note (Grenie-Molteni Corollary 1.4), and divide by this multiplicity. Obtain
 #{Z<p<=2Z: accessible, Q_p surjects onto F}
 << [Z/log Z + d^4 sqrt Z log²(2dZ)]/[d² |Aut(F)|].
The inequality counts all admissible primes regardless of actual transition signs. Constants are independent of a,b,d,Z. No maximal-image hypothesis. F=trivial may be handled by ordinary prime counting.

## 2. Moderate quotient divisors, with no full exponent restriction

The diagonal automorphisms give |Aut(F)|>=phi(a)phi(b)>>_u d^(1-u) for every u>0. For this elementary estimate, use 1-1/ell>=ell^(-u) for sufficiently large ell, then absorb the finite small prime product into a constant. Number of types of order d is <=tau(d)<<_u d^u (standard elementary divisor bound, following by bounding each prime-power factor k+1 by a constant times ell^(uk), absorbing finitely many small primes). Summing the preceding bound over types and d in a dyadic band M<=d<2M, with 2M<Z, yields, after adjusting u,
 # {Z<p<=2Z: accessible, exists divisor d of I_p in [M,2M)}
 <<_u Z/(M^(2-u) log Z)+ M^(2+u) sqrt Z log²(2MZ).
Consequently the count for d in [Z^s,Z^t], 0<s<=t<1, is
 <<_u Z^(1-(2-u)s)/log Z + Z^(1/2+(2+u)t) log² Z,
by geometric dyadic summation, using u sufficiently small (<2). If additionally I_p<=Z^v, its weighted mass sum I_p is bounded by Z^v times the last expression. In particular if v<2s and v+2t<1/2, then for sufficiently small fixed u there exists eta>0 such that the weighted mass is O(Z^(1-eta)), absorbing logarithmic factors.

Take 0<eps<1/12, v=1/4-eps, s=1/8, t=1/8+eps/4. The two gaps are eps and eps/2 before u-losses. Thus
 sum_(Z<p<=2Z, accessible, I_p<=Z^(1/4-eps), exists d|I_p with Z^1/8<=d<=Z^(1/8+eps/4)) I_p <<_eps Z^(1-eta).
This requires no restriction on b_p except the moderate quotient divisor; b_p may exceed Z^1/6. In particular if I_p>=Z^1/8 and every prime factor of I_p is <=Z^(eps/4), such a divisor exists by multiplying prime factors with multiplicities until crossing Z^1/8. If I_p<Z^1/8 the previous weighted bound applies since b_p<=I_p<Z^1/8, and one can use the previous large-index tail with any fixed delta between 1/8 and 1/6. Therefore the large-index smooth part up to I_p<=Z^(1/4-eps) has weighted saving, combining the previous tail for smaller I and the power saving above for larger I. The statement is formulated on dyadic prime bands with thresholds in Z; conversion to thresholds in p only changes constants or can use strict exponent margins. Not every nonsmooth I is excluded; only failure to possess a moderate divisor can escape this part.

## 3. Balanced quotient improvement

For F=C_s x C_s, d=s², its automorphism group is GL2(Z/s), of order s^4 product_(ell|s) (1-ell^-1)(1-ell^-2)>>_u s^(4-u) for every u>0 by the same elementary product bound. Such F is a quotient of Q_p iff s|a_p. The previous field-count bound now gives
 #{Z<p<=2Z: accessible, s|a_p}
 <<_u Z/(s^(8-u) log Z)+s^u sqrt Z log²(2sZ).
The extra automorphisms remove almost all degree cost from the analytic error. Sum over s in a dyadic band M<=s<2M:
 # {Z<p<=2Z: accessible, exists s|a_p in [M,2M)}
 <<_u Z/(M^(7-u) log Z)+ M^(1+u) sqrt Z log²(2MZ).
This applies for 2M<Z; no need to assume s prime or prime power. Summing over Z^s0<=s<=Z^t0 gives the analogous endpoint bound with main exponent 1-(7-u)s0 and error exponent 1/2+(1+u)t0. After weighting by I_p<=Z^v, a power saving follows if v<7s0 and v+t0<1/2.

In particular take 0<eps<1/16, v=7/16-eps, s0=1/16, t0=1/16+eps/2. The two gaps are again eps and eps/2 before the small u-loss. Then
 sum_(Z<p<=2Z, accessible, I_p<=Z^(7/16-eps), exists s|a_p with Z^1/16<=s<=Z^(1/16+eps/2)) I_p <<_eps Z^(1-eta')
for some eta'>0. If a_p>=Z^1/16 and every prime factor of a_p is <=Z^(eps/2), the divisor condition is automatic. This is a balanced rank-two sector, not a bound on all indices up to Z^7/16. In particular cyclic quotients (a_p=1) are excluded from this improvement. The rank-two estimate does not require additional independent marked points beyond the already established pair P,A.

## 4. Actual transition-incidence consequence

In the fixed-q hybrid construction m_N>>N disjoint reversal pairs, Y=N log N/(q log log N). At an ordinary transition prime the incidence is at most 24(N/r_p+1)<<NI_p/p+1. On dyadic prime bands between (log N)^B and Y, B>0 fixed, either power-saving sector above has sum I_p/p << sum_(dyadic Z>=c(log N)^B) Z^(-eta) = o(1) (take the smaller fixed eta if combining sectors). The additive term pi(Y)=o(N) for fixed q. Thus all ordinary transitions from those sectors together affect o(N) pairs, including low adjusted orders. This is an actual union bound and requires no independence of signs. The same applies to far rare transitions at such primes if any (up to Y they are included already in the hybrid). Smooth indices smaller than Z^1/8 with I_p>(log log N)^6 are handled by the previous weighted tail. The resulting grouped transition inequality can discard these populations with an extra o(N) term, not by claiming monotone decrease of grouped parity masses.

Remaining obstacles: nonsmooth indices with no moderate divisor, larger indices outside the weighted ranges, cyclic large quotient prime factors, smaller index ordinary transitions at small/intermediate prime sizes, and unrestricted p>Y. No weighted bound for those populations, no global favorable orientation estimate. All estimates conditional on GRH for the tuple point fields, plus archived arithmetic inputs. No new external verification or numerical scan. Main and PR83 unchanged.
