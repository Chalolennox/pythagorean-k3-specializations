# Sharp periodic diagonal approximation bounds and period-two test

Continues horizontal_diagonal_absolute_sign_dichotomy.md. Extends the
constant-diagonal case to EVERY eventual periodic law, including alternating
compatibility products, and to approximate periodicity. No actual periodicity
or limiting bias of Q is assumed/proved. Positive root-number infinitude
when the actual Q fails these conditions remains open.

## 1. Exact real factor and joint blocks

Use n as the starting index of the original common anchor and set
Q(n)=S1(n)S2(n)=Q_1(n+1) in the notation of
horizontal_infinite_diagonal_anchor_separation.md. On the common joint domain U,

    Q(n)=W_(n+1) W_(n+2) A_n,
    A_n=J1(n)J2(n)=K(n)T(n alpha).

The finite signed EDS product K(n)=K1(n)K2(n) is periodic on U,
with period dividing 865924182900, as established in the earlier note.
T is negative precisely on (1-alpha+beta,1-beta) mod1. Write
delta=alpha-2beta. Refining the existing rigorous integer Riemann sums
to 2,000,000 grid cells (scale 10^10) gives

    0.09181092345482424... <= delta <= 0.09181382898447715...

with exact rational endpoints printed by the verifier. These are
enclosures using integer square roots and separate polynomial
minimum/maximum bounds, not approximate numerical quadrature.

Maximal blocks of consecutive joint starts have at most six starts,
because of the p=23 rung mask. In each such block of j starts,
the j shifted T-negative arcs are pairwise disjoint: for 1<=h<=5,
the distance of h alpha to the nearest integer strictly exceeds
delta, verified throughout the certified alpha,beta rectangle.
Thus for a uniformly distributed real phase the j-bit mask of T
is zero with probability 1-j delta, and any single-bit mask occurs
with probability delta. There is no independence assumption.

Let U_j be the density of j consecutive joint starts.
The exact maximal block density b_j=U_j-2U_(j+1)+U_(j+2)
for j=1,...,6, with U_7=U_8=0. Reusing and independently
reaggregating the existing finite orbit scanner (small good-rung
mask and j usable large-prime rails) gives

| j | b_j |
|---|---|
|1|2457500093/432962091450|
|2|6202320251/61851727350|
|3|118967012/30925863675|
|4|202549651/144320697150|
|5|43296559/30925863675|
|6|63943562/687241415|

Check sum j b_j=q_U=48779231059/61851727350.

## 2. Uniform sharp optimization over ALL periodic predictors

Let P(n) be ANY periodic sequence of signs (not the base point P;
the notation is local to this section), defined at least on U
and extended periodically to all indices. Let E_P(N) count starts
n in U within the prefix at which Q(n)!=P(n). Let m_W(N) be the
smaller count of positive and negative actual root signs in the
same prefix. Shifting the endpoint indices by one or two changes
only O(1) counts.

Refine the finite period of U,K by the period of P. On each residue
class, every maximal joint block length j is fixed and the desired
absolute transition signs P(n)A_n over that block have a fixed
finite mask e (P*K) times the real T mask described above. For an
actual transition mask y of length j, let f_j(y) be the smaller
of the two sign counts in the j+1 vertices obtained by accumulating
prefix products from first sign +. This is independent of the
overall orientation of the block. For lambda>=0 define

    C_(j,lambda)(x)=min_y [ f_j(y)+lambda Hamming(x,y) ].

This is the smallest block contribution to the weighted absolute
minority plus diagonal error objective given target mask x.
A change in a prescribed transition is precisely a diagonal
error, since Q=actual_transition*A. Thus the expected contribution
on each residue class is bounded below by

    (1-j delta) C_(j,lambda)(e)
      + delta sum_(i=0)^(j-1) C_(j,lambda)(e xor 2^i).

The minimum over finite masks e occurs at e=0 for every j<=6
and lambda in {1,2,3}, verified exhaustively by exact affine
inequalities at BOTH rational delta endpoints (378 mask tests).
For e=0 the all-positive target costs zero, and a single negative
edge at position i has cost min(lambda,i,j+1-i): either match that
one transition (smaller side is forced opposite), or ignore it
(one diagonal error). Any nonzero error costs at least lambda.
Consequently the optimum expected block cost is exactly

    delta sum_(i=1)^j min(lambda,i,j+1-i).

Equidistribution on every fixed refined residue class permits
summing these expectations without assumptions on the actual W.
Different maximal joint blocks have disjoint vertex sets, and the
global minority count is at least the sum of block minority counts,
so for each fixed periodic predictor P,

    liminf_N [m_W(N)+lambda E_P(N)]/N >= C_lambda delta,

where the following slopes are exact:

    C_1 = 48779231059/61851727350 = q_U;
    C_2 = 101458337041/86592418290;
    C_3 = 588466725151/432962091450.

The certified lower bounds C_lambda delta are respectively

    lambda 1: > 0.07240648;
    lambda 2: > 0.10757273;
    lambda 3: > 0.12478615.

These weighted inequalities are sharp over arbitrary abstract root
signs and periodic predictors. For equality at each chosen lambda,
take P=K on U. In each block the desired target is then all-positive
or has just one negative edge. Select the all-constant actual
block or the one-transition block according to which minimizes
the cost, and orient the block so its minority is positive.
Put all unconstrained vertices negative. Because the blocks have
disjoint vertex sets, this defines an abstract sign sequence
attaining the stated minimum (up to bounded endpoint effects).
This extremal construction is NOT an assertion about actual W.
In particular for lambda=3 and E=0 the minimum is exactly C_3 delta:
the transition pattern is T on U, and both signs have lower density
>=C_3 delta for every eventually periodic Q. The sharper 31.18%
bound previously proved remains valid for eventual CONSTANT Q, a
more restrictive subclass. All densities here are per original index.

Consequences:
- Any eventually periodic Q implies both original root signs have
  lower density >12.478615%, with no restriction on the period.
- If Q is approximable arbitrarily well in upper disagreement
  density by periodic predictors, the same 12.478615% lower bound
  follows from lambda=3 by taking predictor errors to zero.
- Writing e=limsup E_P(N)/N, both root signs have lower density
  at least max(0,C_1 delta-e,C_2 delta-2e,C_3 delta-3e).
  In particular any periodic predictor whose upper conditional
  error density on U is <delta (equivalently lower agreement
  >1-delta, about 90.8187%) suffices for positive lower density.
  The explicit conservative agreement threshold 90.8190% suffices.
  A predictor whose period is unknown or large is allowed.
- All of this is a conditional criterion for actual Q, not a proof
  that actual Q has any periodic approximation of the necessary kind.

## 3. Much smaller specific target: alternating correlation

The earlier six-point motivation for this predictor was erroneous:
it substituted zero-twist root numbers for the original ones.
The corrected Q values for n=2,...,7 are +,+,-,+,-,+; agreement
with (-1)^n is 1/6, and with its negative 5/6 (see corrected
section 5 of horizontal_diagonal_absolute_sign_dichotomy.md and
scripts/verify_horizontal_original_sign_replay.py).
Neither is an asymptotic inference. The calculation below is entirely
independent of those samples: it computes the exact limiting
agreement baseline of A with the period-two predictor, which would
also be the Q baseline if W were eventually of either fixed sign.

Reuse K1 finite period 20580 and its signed EDS recurrence at
23,4241, combine with the finite K2 masks at 307,7743563
using CRT (shared mod15). Enumerate parity and sign of K over
the period 2L=865924182900. Exact counts on U:

| n parity | K=+ | K=- |
|---|---:|---:|
|even|170727019176|170727543336|
|odd|170726153962|170728518352|

Thus the finite signed alternation mean per index is

    kappa=2921/1374482830.

The real T mean is 1-2 delta on every periodic residue class.
Consequently the exact limiting alternation agreement of A,
conditional on U, is

    g0 = 1/2 + kappa(1-2 delta)/(2 q_U),

with rigorous enclosure

    0.5000010999359786... < g0 < 0.500001099943808...
    (about 50.000110% of joint starts).

Let G_N be the observed agreement of actual Q with (-1)^n,
conditional on U up to N. Since Q and A differ precisely when
W_(n+1) != W_(n+2), their agreement counts against any predictor
can differ by at most the number of actual absolute sign changes,
at most 2 m_W(N)+O(1). Hence

    m_W(N)/N >= (q_U/2)|G_N-g0| - o(1).

If G_N has limsup above g0 or liminf below g0, both root signs
must recur infinitely often. If the discrepancy is bounded away
from zero on the whole tail, both signs have positive lower density.
In particular proving just limsup G_N >0.5000011000 (50.0001100%)
would suffice. This is much weaker than proving periodicity or
91% periodic approximation. The available six data points cannot
establish any limiting discrepancy. It remains a genuine arithmetic
correlation target, not a heuristic conclusion.

## 4. Reproducibility

    g++ -O3 -std=c++17 scripts/verify_horizontal_face_odd_run_counts.cpp -o face_counts
    python scripts/verify_horizontal_joint_state_optimum.py --shapes > joint_shapes.txt
    ./face_counts joint_shapes.txt > joint_counts.txt
    python scripts/verify_horizontal_periodic_diagonal_tradeoff.py joint_counts.txt

The existing scanner is reused; no factorization of growing sextics.
The verifier recomputes elementary exact angular enclosures, joint
block densities, checks all 378 mask optimization inequalities,
and certifies the alternating finite signed counts and baseline.
All passed locally; independent review and full CI pending.
