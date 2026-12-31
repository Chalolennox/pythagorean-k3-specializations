# Transcendental p-adic phases and mechanical encoding of the correction

AI-derived proof; independent review pending. Uses
anchored_elliptic_joint_finite_prime_aperiodicity.md,
all_translated_regular_square_and_simultaneous_exception.md,
translated_sextic_carrier_eligibility_correction.md and
companion_mechanical_encoding_local_recurrence.md. This concerns
the original translated progression m=864k+3, Q_k=mP+T_base,
not a height average on the rational circle.

## 1. Complete correction as a countable rotation coding

Normalize g_k=sign(F_k), C_k=W_k*g_k. Distinguish C from the
even-depth eligible sign E and the relative even-inert sign T_corr.
The established Jacobi law gives C_k=(-1)^|A_k symmetric_difference I_k|,
A_k={eligible distinct tame primes dividing F_k},
I_k={p>=5:p=3 mod4 and v_p(F_k) odd}.
Write a_p(k)=1_{p in A_k}, b_(p,d)(k)=1_{p^d|F_k}, d>=1. Exactly

    C_k=(-1)^[sum_(p>=5) a_p(k)
                  +sum_(p>=5,p=3 mod4) sum_(d>=1) b_(p,d)(k)].

Both sums are finite at each actual k since F_k is nonzero.
For each p,d the valuation bit is a union of residue classes modulo
the order of R=864P in J(Z/p^d Z); eligible bits are already
determined mod p. At a projective pole (v=0 mod p) F is a unit.
For a class a mod M the rational-slope mechanical word
    floor((k-a)/M)-floor((k-a-1)/M)
is its exact indicator. Thus this is an independent arithmetic
encoding of C by countably many rational mechanical words, not a
finite substitution or a claimed regular observation on Zhat.
The phase advances by k->k+1 in Zhat; the output is defined
pointwise on the integer orbit. A fixed finite-prime product
(including unbounded depth at those primes) is a Toeplitz word:
each index has a congruence class repeating its sign, by local
continuity at the actual rational point.

## 2. Regular p-adic clocks and their transcendental phases

Let p be a regular accessible prime, r the reduction order of R,
a a hit class, and Q* the algebraic simple sextic zero lifting
Q_a at p. Both D' and the y-coordinate are units at the hit.
The formal step [r]R has depth one. Earlier formal interpolation
gives the unique j_* in Z_p with
    Q* = Q_a + [j_*]([r]R),
    v_p(F_(a+rj)) = 1+v_p(j-j_*).
Multiplication by a p-adic integer on the formal subgroup is
defined by the analytic formal logarithm. This formula is on the
hit class only. Put S=Q*-T_base and use the same invariant
differential for both logarithms. Taking the extended p-adic log,
which kills torsion,
    kappa_p = a+r*j_* = (log_p(S)/log_p(P)-3)/864.

The algebraic points P,S are Z-linearly independent, including
modulo torsion. The established degree-12 Galois certificate for
the sextic zero points gives the automorphism of Q(t,y) over Q(t)
sending Q* to -Q*; it fixes P and sends S to -S. An integer
relation a*S+b*P=O implies 2b*P=O. P is nontorsion. S is
nontorsion as independently verified by its reduction orders 12
at the degree-one prime over 7 (t=3, Q=(5,1)) and 56 at the
degree-one prime over 47 (t=9,Q=(39,7)): the 3-primary torsion
would inject at both primes and the orders have incompatible
3-parts. The zero points are a single Galois orbit, so this
applies to every lift. A relation modulo torsion reduces to a
relation to O after multiplication.

J has no CM: the discriminant of the displayed Weierstrass
model is -256, and its ordinary reductions at 5 and 7 have
8 and 12 points, respectively. Their Frobenius traces are
-2 and -4, so their geometric rational endomorphism fields
are Q(sqrt(-1)) and Q(sqrt(-3)). A characteristic-zero CM
endomorphism algebra would inject in both by good specialization,
which is impossible. Thus End(J over Qbar)=Z.

Apply Theorem 2.2 of Fuchs--Pham, Some applications of the p-adic
analytic subgroup theorem, Glasnik Matematicki 51 (2016), 335--343,
DOI 10.3336/gm.51.2.04, https://arxiv.org/pdf/1412.1248.
For a simple abelian variety, p-adic logarithms of algebraic
points in the exponential neighborhood, independent over
the endomorphism ring, are independent over the endomorphisms
of the algebraic Lie algebra. Multiply P and S by the same
nonzero integer to put both points in that neighborhood; the
formal logarithm is injective there. Their resulting logarithms
are Z-independent by the preceding point independence. In
dimension one the endomorphisms of the algebraic Lie algebra
are the algebraic scalars. Therefore log_p(S)/log_p(P) is
transcendental over Q. So
    kappa_p and j_* are transcendental over Q (in Q_p).
This holds for every regular simple accessible root with
the stated formal lift, not solely p=23,83.

## 3. Explicit analogues of mechanical words

At p=23, a=1,r=5, t=18 mod23 is ineligible; at p=83,
a=11,r=13, t=18 mod83 is eligible. Both primes are inert
mod4. Hence the contribution of this prime to C, ON its
specified root chart, is respectively
    C_23(1+5j)=(-1)^[1+v_23(j-j_*)],
    C_83(11+13j)=(-1)^[v_83(j-j_*)].
Here C_p means the LOCAL factor only (not the total product,
and not the same formula in another root chart).
Each is a parity observation of the p-adic rotation by 1,
at distances from a transcendental singular phase j_*.
The least significant first base-p digits, computed by
six successive unique Hensel lifts, are
    p=23: (19,2,19,0,16,19)
    p=83: (4,11,77,45,12,25).
The script independently checks both ordinary point counts,
the reduction orders of the two algebraic zero examples,
the regularity and root-eligibility conditions for the two
clocks, and the six digits. The digits are illustrative;
the analytic subgroup theorem proves transcendence.

## 4. Symbolic distinction: nonautomatic Toeplitz clocks

Let eta in Z_p be transcendental (irrational suffices),
and w_eta(j)=v_p(j-eta) mod2 on nonnegative integers.
Every actual j has a repeating congruence class modulo
p^(1+v_p(j-eta)). Every finite word block therefore recurs
on an arithmetic progression: w_eta is a Toeplitz word.
It takes both values and cannot be encoded by a nonconstant
finite-interval coding of ONE real irrational circle rotation,
even after removing a finite prefix. Such a real coding has
both signs in every arithmetic progression by density,
whereas w_eta has constant congruence classes.

Moreover w_eta is not p-automatic. Let a_d be the least
nonnegative residue of eta mod p^d, eta_d=(eta-a_d)/p^d.
The p-kernel contains the subsequence
    w_eta(p^d*j+a_d)=d+v_p(j-eta_d) mod2.
For distinct eta_d and eta_e, the valuation of their
difference is some finite s. Choosing j congruent to eta_d
to exact depth s+1 or s+2 gives respectively differing
or equal raw valuation parities for the two phases; thus
their words are neither equal nor complementary. Finite
p-kernel would force eta_d=eta_e for some d<e, implying
eta_d=(a_e-a_d)/(p^d-p^e) rational and hence eta rational.
Contradiction. The standard necessity of finite p-kernel
for automatic words follows immediately from the finitely
many state transformations of a digit-reading automaton
under fixed base-p suffixes. The local word and its
complement are therefore both nonautomatic in base p.
This local result does not prove that an XOR projection
of infinitely many such words is nonautomatic.

## 5. Exact structural conclusion and open bridge

The real sextic carrier is an irrational circle coding.
Each fixed finite-prime correction product is instead an
odometer coding, with a periodic congruence subclass through
every integer index. No individual local transcendental
phase is a second real rotation slope. Its base-p digits
encode a p-adic center and do not establish a transcendental
real frequency.

If the FULL C had even ONE ultimately constant congruence
class, or were Toeplitz at one index, eventual W=-1 would
be excluded: the real g takes both signs along that class.
This is an exact structural recurrence target, no numerical
tail threshold required. The missing passage is from finite
prime products to the full pointwise product. Indeed the
identity g=-(-1)^|I_k| itself expresses the irrational real
carrier by an infinite product of rational valuation clocks,
so rational local periods, or transcendental local phases,
cannot by themselves prove that the full correction is of
profinite/Toeplitz type or that the two full signs are
independent. No untruncated recurrence, frequency algebraicity
or absolute root-number infinitude is asserted.

Verification: code/verify/pr93_padic_mechanical_phases.js
executed successfully in a JS runtime; no new large orbit
factorization and no independent review or CI.
