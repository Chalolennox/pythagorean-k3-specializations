# Horizontal lag on the real orbit circle, with uniform regular-correction returns

Continues horizontal_regular_square_lift_tail.md,
horizontal_split_cubic_unweighted_progressions.md, and the earlier
constrained near-return/variable-gap constructions. Original nP,
m=5 mod10. Proof given (AI-derived, independent human review pending):
a moving-lag theorem for the controlled edge (raw split primes p<=Y_N
and regular square corrections p<=X_N); Observed: exact finite-model
primary-reversal lags. No recurrence theorem for the complete original
root sign. Full CI of this revision pending.

## 1. Circle and congruence coordinates

Choose the real elliptic logarithm alpha=q(P), so theta_m=m alpha mod1
on J(R), with alpha irrational (P nontorsion). The lag L rotates this
circle by L alpha mod1. The oriented elliptic circle, rather than t
alone, is required. To retain local signs, lift this rotation to

    (theta,a mod M) -> (theta+alpha,a+1 mod M)

for each finite M. These states are equidistributed in the product
Haar measure: on each fixed residue class m=a+kM, Weyl's criterion
applies. For nonzero integer h the average of exp(2 pi i h (a+kM) alpha)
is a bounded geometric sum divided by its length, with ratio
exp(2 pi i h M alpha) != 1. Hence it tends to zero. This gives the
interval frequency on every residue class, and thus on every finite
union of residue classes. For a fixed finite prime set, approximation
by finite-depth classes gives the same rule for its local signs,
with error bounded by the deep-hit duties in Section 3. The full compact arithmetic state is the inverse limit,
the product of the real circle and the profinite integer coordinate.

Write Z_m=R_m E_m as in the previous note, R_m the raw distinct
split-cubic parity, E_m the even-positive-valuation correction.
Define the horizontal edge and its lag rectangle by

    H(m)=Z_m Z_(m+1) = -W_m W_(m+1),
    D_L(m)=H(m) H(m+L)
          = W_m W_(m+1) W_(m+L) W_(m+L+1)   [10|L].

If W is eventually constant, every such rectangle in the tail is
+1. A negative full rectangle at arbitrarily late starts would
therefore prove both original root signs recur. This is simply the
exact horizontal/vertical bookkeeping; not a proof of its recurrence.

## 2. Regular correction has a Haar model but that alone is not enough

At a regular p the correction-hit classes at depth k have period
r_p p^(k-1). Each compatible hit contributes even-valuation Haar duty
1/[r_p(p+1)] on the profinite integers, at most twelve hits per p.
Therefore by the preceding power-tail theorem,

    sum_(regular p>Y) Haar{local correction is negative}
       <= 12 A/[Y^(1/3) log Y], A<25.

For the local even-valuation sign on the profinite limit, the set
where all lifts occur has measure zero; assign its value arbitrarily.
By the first Borel-Cantelli lemma their infinite product exists
almost everywhere and admits L1 finite-prime approximation. No
independence assumption. This supplies a measurable Haar model of
the regular corrections.

But one cannot infer the same conclusion for sampling the integer
orbit, which is countable. A counterexample illustrates the issue:
choose M_j>j with sum_j 1/M_j<epsilon, and introduce a negative
clock only on j mod M_j if needed to make the product at integer j
negative. Every later clock misses j, so the pointwise finite
product is -1 on ALL positive integers, even though its negative
Haar duty is <=epsilon. This is a formal clock example, not an
assertion about the elliptic prime factors. It shows why the actual
uniform moving-prime estimate in the previous commit is essential.

## 3. Unconditional MOVING-LAG theorem on the actual orbit

Fix 0<eta<1, X_N=N(log N)^(1-eta). Let E^reg_(<=X_N)(m) be the
product of regular corrections at p<=X_N, computed at the actual
integer m. Let R_(<=Y)(m) be the raw split product at p<=Y.
The controlled horizontal edge is

    A_(N,Y)(m)=R_(<=Y)(m) R_(<=Y)(m+1)
              E^reg_(<=X_N)(m) E^reg_(<=X_N)(m+1).

For every target real angle delta in R/Z, and every preassigned
positive function b(N)->infinity, there exist Y_N->infinity and
positive lags L_N<=min(b(N),log N) eventually, with 10|L_N,
L_N alpha mod1 -> delta, such that

    #{m<=N-L_N-1, m=5 mod10:
            A_(N,Y_N)(m) A_(N,Y_N)(m+L_N) != +1}=o(N).

Thus the regular moderate-prime correction ceases to be a recurrent
lag error on the actual orbit, not only in a limiting abstract
Haar model. The result is true on any fixed positive-measure
real arc of starts as well, by restriction of the o(N) exception set
and equidistribution.

Proof. For a fixed Y>=8 and depth K, choose L divisible by 10,
every r_p of the raw factors p<=Y, and every r_p p^K of the
regular correction factors p<=Y. This is a finite modulus.
The formal depth of [r_p p^K]P is K+1 at regular p, so the shift
preserves v_p(F_m) whenever it is <K+1, preserving the residue
character as well. All low raw prime factors are frozen exactly.
The only potential low regular errors in an edge are points
with valuation >=K+1 at a regular p<=Y. On the progression
their limiting conditional duty is at most

    d(Y,K)=24 sum_(regular p<=Y) p^(-K),

by the local lift theorem, since gcd(10,r_p)/r_p<=1 and p=5
has no hit. A deep hit at the shifted endpoint is also a
deep hit at the source because the lag preserves the p^(K+1)
condition. This finite-depth exception tends to zero with K.

Let T(Y,N) be the preceding note's number of progression starts
with a regular square-hit at either endpoint for Y<p<=X_N.
It controls the possible product of all omitted regular corrections
there, irrespective of the valuations of other primes. For a lag
L divisible by 10 and with both edge starts in the prefix, the number
of starts where either edge has such an error is <=2T(Y,N)
(the two translation maps are injective). This is UNIFORM in
the lag, no factor growing with L. By the power-tail theorem,

    limsup_N 2 T(Y,N)/(N/10) <= 480 A/[Y^(1/3) log Y].

For fixed Y,K the conditioned error bound for the controlled
edge product is the sum of d(Y,K) and this last bound.
Choose an increasing Y_j>=j making the second bound at most 1/j,
then choose K_j making the first at most 1/j. Multiples of the
resulting FIXED finite modulus have dense angle along the real circle;
choose a positive L_j with angle within 1/j of delta. Only AFTER
choosing L_j choose an increasing prefix threshold N_j so large that,
for EVERY N>=N_j,

    Y_j <= X_N,    min(b(N),log N) >= L_j,
    conditioned controlled-edge error <= 3/j.

The last inequality follows from the fixed-stage limsup bound <=2/j;
the first two hold eventually since X_N and b(N) tend to infinity.
In the logarithmic case the second can be enforced by taking
N_j >= ceil(exp(L_j)). Require N_j>N_(j-1). For N_j<=N<N_(j+1)
use Y_N=Y_j and L_N=L_j. Then j->infinity, Y_N->infinity, the
lag satisfies both upper bounds, and the required mismatch is o(N).

This diagonal argument needs no quantitative simultaneous approximation
bound: the order of quantifiers is fixed cutoff/depth, then finite lag,
then arbitrarily large prefix threshold. In particular log log N, or
any slower preassigned diverging bound, works in place of log N. It
does NOT furnish a rate for Y_N or a practical lag at a prescribed N.
Prescribing a growth rate for Y_N as well would be a different problem.
The explicit finite lag in Section 6 is not a practical instance of
this diagonal asymptotic regime. This answers the mathematical issue
raised in the 18 December 17:48 UTC review.

No claim is made for raw split primes p>Y_N, exceptional
regularity failures (elliptic Wieferich primes), or regular
square corrections p>X_N. Those factors are exactly what is
left in the uncontrolled lag rectangle. In particular the theorem
cannot be applied to H(m) without a separate tail estimate.

A constrained variant replaces the low factors and the moving
correction product by their 17-free clock subsets (r_p coprime
to 17 and p!=17 for corrections). Then the modulus can be
chosen coprime to 17 and divisible by 30, and one may ALSO
require L=210 mod510, by CRT. This gives the same uniform
o(N) control for these subsets along a slowly growing
cross-cell lag sequence. The 17-primary factors themselves
are not neutralized by this constraint.

## 4. 17-primary reversal at arbitrary real displacements

Set B={m=85 mod510}, A={m=295 mod510}, and Y=999983 as in the
previous finite certificate. Let H_Y(m)=Z_(<=Y)(m) Z_(<=Y)(m+1)
include the full even correction at this finite prime cutoff.

Pick K=20. Make L a multiple of 30 and of:
- r_p for all scanned raw split factors with 17 not dividing r_p;
- r_p p^K for all scanned correction-support primes with
  17 not dividing r_p (none is p=17, all regular in this scan).

All these periods are 17-free. CRT permits L=210 mod510,
which maps B to A. The arithmetic progression of allowed
lags has dense real angle. Thus for EVERY desired displacement
delta and tolerance epsilon>0 there exists a positive L with
these exact constraints and distance(L alpha,delta)<epsilon.
One may include any other finite 17-free period in the modulus.

The seed p547 (r=51) has one eligible endpoint hit on A (m+1),
none on B. Thus its edge factor reverses exactly. The other
17-free raw factors cancel in the lag comparison, as do the
17-free correction factors except for low-prime depth>=K+1
hits. The latter conditional duty on B is bounded by
2*12088/5^20 < 2.54e-10 (the shift preserves the deep-hit
condition). The other 17-primary raw and even factors have
combined conditional incidence D_0=.0371793703586858... from
the exact previous two-cell calculation. Hence

    liminf conditional_B freq{H_Y(m) H_Y(m+L)=-1}
       >= 1-D_0-2*12088/5^20 > .9628206.

The estimate is valid also when starting angles are restricted
to ANY fixed nonempty interval of the real circle. All terms
in the finite-clock incidence bounds are periodic or limits
of periodic local-depth approximations. By equidistribution
the conditional incidence on a cell does not change with a
fixed real arc; the target arc is its translate. For fixed L
the endpoints lost at the prefix boundary are negligible.

In particular the finite model reverses on >96.28206% of
starts in B arbitrarily close to the SAME real angle. This truncated
frequency is unconditional; the inference that the omitted parity
must reverse at the same frequency requires eventual constancy of W.
This is a lag version of, and stronger pointwise matching
than, the previous separate-cell frequency bound.

## 5. What the lag would have to prove for the full root sign

Write U_Y(m)=H(m)/H_Y(m) for the actual omitted EDGE factor.
If W is eventually constant then H=-1 and every L of section4
must satisfy

    liminf conditional_B freq{U_Y(m) U_Y(m+L)=-1} > .9628206.

This necessary compensation persists for arbitrarily small
real angle displacements. If the actual omitted factor had
a Riemann-integrable sign representation purely on the real
circle (on these two cells), this would be impossible:
translations through angles tending to zero give mismatch
tending to zero in Haar measure, and equidistribution gives
the same on B. The argument also allows a predictor on the
real circle times any finite 17-free arithmetic phase; choose
L divisible by its period in Section4. More quantitatively,
for any such predictor f, its upper conditional error
frequencies on A and B would have to sum to at least .9628206
under eventual constancy. Indeed the predictor's own lag
mismatch tends to zero as the real displacement tends to
zero (its finite phase fixed), and the triangle inequality
at the two endpoints bounds the actual mismatch by the sum
of the two predictor errors plus that small mismatch.
The same obstruction passes to approximations in conditional
density by these predictors.

This is NOT a theorem that the full tail has such regularity.
It may contain new 17-primary raw clocks, or non-approximable
large-prime contributions, and can in principle compensate.
The moving-lag theorem in Section3 proves continuity for the
specified regular moderate-prime population only.
Real-circle geometry alone cannot eliminate unrestricted
arithmetical parity. No inference from summable Haar duties
to all integer samples is made.

## 6. Explicit certified near-return lag for the smaller cutoff 1000

The following example is deliberately smaller than Section4,
so that a concrete lag can be given. The exact scan through
1000 gives 30 raw split hit rows and 22 correction hit rows.
All correction hits are regular and 17-free, and p547 is the
ONLY 17-primary raw split prime. Freeze all other raw clocks
and correction clocks to depth 3 (K=2). The common modulus is

    M=330540387764232956468115628325970026164256816573739360.

The CRT multiplier is 6 mod17, because L=M*k has to be
210 mod510. A search of 10000 such multipliers gives
k=6+17*8787, and the explicit lag

    L=49377775826159940201989453137475032358547504543868054293600.

Its signed real displacement in turns lies strictly between
-0.00001060 and -0.00001059. Its modulo-510 displacement
is exactly 210. Hence it moves B to A, almost returning to the
same point on the oriented circle. The sum of deep correction
duties on B is <0.000001934, so

    conditional_B freq{H_1000(m) H_1000(m+L)=-1}
       > .999998066.

This is a finite-model near-return reversal at >99.9998066%
of starts, not an actual root-number comparison at an
astronomically large lag. No need to generate L P over Q.

The angular certificate uses alpha=I1/(2(I0+I1)) with
I0=int_0^1 2/sqrt(2-2w^2+w^4) dw and
I1=int_0^1 2/sqrt(1-2w^2+2w^4) dw, as in the earlier real
uniformization note. Expand (1-z)^(-1/2) with binomial coefficients
at z=w^2-w^4/2 and z=2w^2-2w^4 respectively. Each z in [0,1/2];
integrate every polynomial term exactly with rational arithmetic.
Truncate through term k=280 and use tail <=2^-280 before the
respective sqrt(2),2 prefactors; enclose sqrt(2) by integer
square-root rational bounds. The resulting alpha interval
has width <10^-80, sufficient to certify this huge lag without
using floating-point angular values. Candidate selection is
not a claim of global lag optimality.

    python code/verify/pr93_horizontal_circle_lag_square.py

Executed end-to-end (reuses the previous audited finite scan).
The proof and explicit lag remove the recurring moderate
regular correction for suitably chosen lags and quantify the
necessary opposing tail behavior. The full unrestricted root
sign remains unresolved.
