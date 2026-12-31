# Gap-one split parity: regular square-lift tail and two-cell certificate

Continues horizontal_split_cubic_unweighted_progressions.md,
horizontal_split_cubic_exact_reduction.md and the earlier 17-primary
clock work. Original nP branch, m=5 mod10. Proof given for the
regular-lift power-saving tail; exact finite scan through 999983.
No all-prime parity recurrence or Problem H conclusion. Independent
review and full CI pending.

## 1. Separate the moving eligibility from the raw split parity

Keep beta(p)=(69/p), chi_m(p)=(-6u_mv_m/p) and e=v_p(F_m)>0.
The existing identity is W_m=C_m Z_m with
Z_m=lambda(N_m^split)(-1)^b_m on the 23-free domain.
Set

    R_m=(-1)^#{p|F_m : beta(p)=+1},
    E_m=(-1)^#{p^e||F_m : e positive even, beta(p)*chi_m(p)=-1}.

Then EXACTLY Z_m=R_m E_m. To see this, replacing a weighted split
prime by its radical contribution incurs one minus sign if e is
even and beta=+1, and the old correction b_m incurs one if e is
even and chi=+1. Their XOR is beta*chi=-1. Thus ALL moving
eligibility in this representation is confined to a positive
even valuation. No squarefree hypothesis. On m=5 mod10,

    W_m W_(m+1) = - R_m R_(m+1) E_m E_(m+1).

One must control both factors. In particular no replacement by
raw split parity is an exact all-prime identity by itself.

## 2. Regular lift and exact local even-valuation duty

Work at p>=5, p!=23 with r_p=ord(P mod p). Let s_p be the
formal parameter valuation of [r_p]P (equivalently the denominator
square-root or normalized EDS valuation at this good prime);
call p regular when s_p=1. D(t)=g(t^2) has simple roots at these
primes since g has discriminant 3^9*23 and g(0)=-1.
At a point reducing to a root of D(1-x), the y coordinate is
nonzero: the possible two-torsion x values would give t=1 or
t^2=-1, and D(1)=-54, D(t)|_(t^2=-1)=-8, nonzero modulo p.
The point is not O. Therefore x is a local étale coordinate,
and the differential of D(1-x) is a unit at every such root.
At these points the primitive denominator v is a p-adic unit.

There are at most twelve root-hit residue classes h mod r_p.
For regular p, translation by [r_p]P has formal coordinate
p times a unit. Hence on a hit h, D(t_(h+j r_p))/p mod p is
affine in j with nonzero slope (Taylor expansion of translation).
There is a unique square-hit class mod p r_p. More generally,
the higher-depth lifts are unique at every successive digit:
if a class at depth k has been chosen, translation by
[p^(k-1) r_p]P has formal depth k, so the next correction to
D(t) mod p^(k+1) is linear with unit slope after dividing by p^k.
Thus for k>=1 the p^k-hit class is unique mod p^(k-1) r_p.
This proves the lifting claims even if p divides r_p.

For p=5 there is no D-root (direct test on F_5). On a fixed
progression n=a mod M with p not dividing M, let g_p=gcd(M,r_p).
If h is compatible, its conditional duty for v_p(F_n)>=k is
g_p/(r_p*p^(k-1)). The compatible k-lifts cause no extra gcd
condition because p is prime to M. By subtraction, the duty
for exact e is (g_p/r_p)*(p-1)/p^e, and for positive even e
it is exactly

    g_p/[r_p (p+1)].

The tail of arbitrarily deep lifts at a fixed regular p has
density tending to zero; the geometric sum is justified.
This formula applies to BOTH endpoint cylinders in the
m=5 mod10 progression. The condition beta*chi=-1 is constant
on each root-hit class. Without regularity the slope may be
zero; indeed if s_p>=2 then D(t_(h+j r_p)) is constant mod p^2
on a hit class. Such exceptional primes are not covered by
the regular-duty bound. They are elliptic Wieferich primes,
and could contribute full classes rather than just 1/p of a class.

## 3. Unconditional power-saving reciprocal-period tail

The summability needed for regular correction factors can be
proved directly, with no prime-order distribution hypothesis.

For each r>=1 write x(rP)=A_r/B_r in lowest terms, B_r>0.
For any good prime with r_p=r, p divides B_r. An elementary
height bound is log B_r <= C r^2 with C=4 log(20)/3:
the projective x-only ladder starts with (1:0),(1:1), uses

    dbl(X,Z)=((X^2-2Z^2)^2,4 XZ(X^2-2XZ+2Z^2)),
    add((X,Z),(U,V))=((XU-2ZV)^2,(XV-UZ)^2)

for points differing by P (x(P)=1). If H>=1 bounds both
integer coordinate pairs, a bit step bounds both new heights
by 20 H^4. After ell=floor(log_2 r)+1 steps the unreduced
logarithmic height is <=log(20)*(4^ell-1)/3 <= C r^2.
Passing to lowest terms can only decrease the denominator.
All operations are on the rational Kummer x-line; P is
nontorsion and rP has a finite x-coordinate.

For integer Y>=8 and T=floor(Y^(1/3)), the primes in
(Y,2Y] with r_p=r have product dividing B_r, hence number
<= C r^2/log Y. The primes in this entire dyadic interval
are at most 2Y log(2)/log Y, by the central binomial
coefficient. Splitting at T gives

    sum_(Y<p<=2Y) 1/(p r_p)
      <= C T(T+1)/(2Y log Y) + 2 log(2)/(T log Y)
      <= [log(20)+3 log(2)]/(Y^(1/3) log Y).

Here T(T+1)<=1.5 Y^(2/3) and T>=2Y^(1/3)/3.
Dyadic summation proves the explicit bound

    sum_(p>Y, good) 1/(p r_p)
      <= A/[Y^(1/3) log Y],
    A=(log(20)+3 log(2))/(1-2^(-1/3)) < 25.

In particular all regular square-lift incidence duties are
summable. This is stronger than the pointwise r_p >> sqrt(log p)
bound, which gives only logarithmic tail decay.

It is essential to handle prime cutoffs and prefix lengths in
the correct order. A summable collection of limiting duties
does NOT alone justify exchanging the infinite union and the
index limit. The following moving-cutoff theorem does so for
a specific substantial population.

Fix 0<eta<1, X_N=N*(log N)^(1-eta), and consider m<=N,
m=5 mod10. Let T_reg(Y,N) count such starts with a regular
prime Y<p<=X_N for which p^2 divides F_m or F_(m+1).
This upper-bounds actual even-correction incidence (ignores
beta*chi and excludes the exceptional primes). Each p has at
most 24 pair hit classes modulo p*r_p, so the count per p
is at most 24*(N/(p*r_p)+1), also valid after restriction
to the progression. Summing, and using the elementary prime
count bound pi(X_N)=O(N/(log N)^eta), gives

    limsup_(N->infinity) T_reg(Y,N)/(N/10)
       <= 240 A/[Y^(1/3) log Y].

Therefore the iterated limit as Y->infinity of this upper
conditional incidence is zero. In particular the product of
ALL regular even corrections in this moving prime range can
be approximated, uniformly in the stated density sense, by
fixed finite-prime products. The result applies to either
endpoint jointly, and to any fixed progression (replace 10
by its modulus in the constant). For p with p*r_p<=N the
+1 error can instead be absorbed in 2N/(p*r_p); no prime
counting error is then needed.

This is an actual uniform deletion of regular square
corrections up to nearly N*log N, not an estimate for actual
Liouville correlations. Neither p>X_N nor exceptional
P-Wieferich corrections are deleted. The bound is deliberately
coarse numerically; at a million it does not control the full
omitted correction. No uniformity in a growing progression
modulus is asserted.

## 4. Exact scan on the gap-one progression

The checker code/verify/pr93_horizontal_square_lift_tail.py
uses the archived finite-field BSGS code with a changed filter
beta*chi=-1, and independently verifies each exact order via
its prime divisors, each root hit by scalar multiplication
and Euler characters, and every square lift with a modular
Kummer ladder. It tests the formal depth independently via
the x-denominator mod p^3 (regular means valuation exactly 2),
and affine slope at three consecutive returns.

Executed through 999983: 5159 correction-support primes,
12088 root-hit rows, all 12088 regular lifts; no exceptional
correction-support prime in this finite list. The known
positive control p=29,r=12, formal depth 2 is independently
verified modulo p^5; it shows that the general exceptional
phenomenon is real. No extrapolation to all primes.

The following are rigorous rounded-up bounds from the sum
of local conditional incidences across BOTH endpoints, no
independence assumption. The even duty uses g/[r(p+1)].

| prime cutoff | square duty upper | even duty upper |
|---:|---:|---:|
|100|0|0|
|1000|0.000540908|0.000539002|
|10000|0.000664031|0.000662062|
|100000|0.000673816|0.000671846|
|999983|0.000674562|0.000672592|

Thus the finite-prime even-correction product can differ
from +1 at under 0.0672592% of the gap-one progression,
even when counting either endpoint. This is an incidence
upper bound, not the actual density, and applies only to
the finite cutoff. Two large positive corrections could cancel.

A concrete nonzero correction must NOT be ignored: at p=197,
r=92, root-hit h=33 we have beta=-1, chi=+1. The three
D(t_(h+j*r))/p mod p values are 63,28,190 and the slope is 162.
The square-lift class is h'=11073 mod18124, compatible with
m=5 mod10. At m=65445, D(t_m) mod197^3=154*197^2,
so valuation exactly 2, while D(t_(m+1)) mod197=17.
Hence this prime reverses the correction at that particular
edge. Other primes need not be neutral there.

## 5. A stronger finite horizontal model using two cells

Use prime cutoff Y=999983, with Z_Y the full reduced sign
truncated at p<=Y, retaining all positive even valuations.
The raw split-cubic scan gives 3831 primes and 11918
root-hit rows; p547 has order51, both eligible hits at 10,41.
Its reduced local sign is -1 at a hit at any valuation,
and +1 otherwise. It has no beta*chi=-1 correction.

Take A={m=295 mod510}, B={m=85 mod510}, both within the
gap-one progression and both m=25 mod30. On A m+1=41 mod51
is the unique endpoint hit of p547; on B neither endpoint hits.
D has no root mod17, checked exhaustively, so any finite
factor with 17-free r_p has its periods (for truncated
valuation digits) prime to17. Its finite product with all
other such factors has the same conditional limiting mean
on A and B by CRT, since the cells agree mod30.
The full valuation signs of this FIXED finite set can be
approximated by these periodic products: discard sufficiently
deep p-adic root discs, whose densities tend to zero by
Section 2 for the scanned regular corrections. Raw split
factors already have finite periods. This does not justify
a profinite limit for all primes.

For certificates we sum conditional incidences of all raw
split hits at either endpoint with 17|r_p except p547,
and all even correction hits with 17|r_p. Their respective
exact upper duties on a cell z are sums of

    gcd(510,r)/r,    gcd(510,r)/[r(p+1)]

over compatible hits h at z or z+1 mod gcd(510,r).
No correction prime in the scan is exceptional, and none is
p=17, so the even formula is legitimate. Scan all compatible
pairs of distinct m=5 mod10 cells with same mod30 and
opposite seed sign; the minimum occurred at (295,85).

Combined split incidence on A,B = .0371747247370881...;
combined even incidence = .0000046456215977077...;
total D_0=.0371793703586858... < .0371794 (exact Fraction).
Without those interfering factors the seed flips between
the two cells, and equality of the other factor's means
gives a conditional positive-frequency sum of exactly one.
Changing the interfering factors costs at most D_0. Thus

    freq_A[Z_Y(m)Z_Y(m+1)=+1]
      + freq_B[Z_Y(m)Z_Y(m+1)=+1] >= 1-D_0 > .9628206.

In particular the finite model has positive adjacent
products on >1.88788% of the m=5 mod10 progression
(>0.188788% of all starts). D_0 only bounds the indicated
finite factors, not their unknown omitted counterparts.

If the original W is eventually constant (either sign),
then its actual Z_m Z_(m+1)=-1 on both cells. The omitted
pair factor Z_m Z_(m+1)/(Z_Y(m)Z_Y(m+1)) must consequently
be -1 on precisely the finite-model positive edges on the
tail. Its conditional negative-frequency sum over these
two cells is at least .9628206: average >48.14103%.
This is an explicit necessary compensation obligation for
the full gap-one target, not an independent proof of
compensation failure. It concerns the actual parity tail,
not the number of distinct prime hits. Section 3 controls
one substantial moderate-prime regular-square component
as the truncation grows, but it does not bound the raw
split-prime tail or the exceptional and very-large square
corrections. The finite two-cell constant is not claimed
uniform in the cutoff.

## 6. Reproduction and remaining target

    python code/verify/pr93_horizontal_square_lift_tail.py --bound 999983

Executed end-to-end successfully, including exact prime-order
and lift checks, upward-rounded finite duty sums and the
rational two-cell bound. The earlier exploratory scan had
a display-label replacement applied to only one of two
target branches; it was detected by the Euler-character
assertions and replaced by the final two-branch exact
scanner. No numerical result above relies on the erroneous
labels. No new factoring of growing rational sextics.

The most direct next target is the raw split-cubic parity
correlation R_m R_(m+1), allowing a fixed finite correction
and separating ONLY the exceptional or very-large square
corrections. The uniform moderate-prime regular-square
tail lemma means a separate estimate for every moving
eligibility correction in that range is no longer needed.
Recurrence for the full Z product on m=5 mod10 is still open.

## 7. Subsequent circle-lag construction

See horizontal_circle_lag_square_tail.md for a uniform moving-lag
return theorem for the actual moderate regular corrections, with
arbitrary real angular displacement. Finite 17-primary cross-cell
lags reverse the truncated horizontal edge even on arbitrarily
small real near-returns. This supplies an explicit lag obstruction
for the omitted parity under eventual original constancy, not a
proof that the remaining unrestricted tail is lag-continuous.
