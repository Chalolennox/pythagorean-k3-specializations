# All-phase 17-primary lag reversal with a growing 17-free cutoff

2026-12-18. Proof given (AI-derived with ChatGPT GPT-6.2, independent
human review pending); Observed: exact finite scan and lag-class
optimization. Continues horizontal_circle_lag_square_tail.md and
horizontal_regular_square_lift_tail.md on PR93, head a6eb530.
First branch, m=5 mod10. No full-root-number recurrence or Problem H
claim, and no extrapolation of raw prime incidence past the scanned
cutoff. Main and PR83 untouched.

## 1. Use all congruence cells, not just one pair

Write H(m)=Z_m Z_(m+1)=-W_m W_(m+1) on m=5 mod10, and Z=RE
for the all-prime raw distinct split-cubic factor R and positive-even-
valuation correction E with beta*chi=-1. For the raw p factor let
r=r_p and H_p be the set of discriminant-hit residues mod r, and
define the edge-hit set
    B_p = H_p symmetric difference (H_p-1)    (mod r).
Thus the raw edge factor is negative exactly on B_p, even if both
endpoints hit. For any lag L its reversal set at p is exactly
    C_p(L) = B_p symmetric difference (B_p-L)  (mod r).
This is an XOR of all four vertex bits; counting separate endpoint
hits can overestimate interference. On cell m=z mod510 the raw
reversal duty is
    gcd(510,r)/r * #{h in C_p(L): h=z mod gcd(510,r)}.
No independence or squarefree hypothesis.

Fix Y0=999983 and q=17. The earlier BSGS scans have 11918 raw
split-hit rows (3831 primes) and 12088 correction-hit rows (5159
primes), all correction-support primes regular. The prime q itself
has no D root. There are 227 raw primes with 17|r; excluding the
seed p547, the numbers with exact 17-primary order parts 17,289,4913
are 206,18,2 respectively. The seed has r=51 and H_547={10,41}.
It has no positive-even-valuation correction and its edge-hit set is
B_547={9,10,40,41}. On the 51 cells m=z mod510 with z=5 mod10
the seed edge is negative exactly at z=245,265,295,315.

Choose L divisible by 30 and by the prime-to-17 part of EVERY
scanned raw order, and choose L=a mod4913, 17 not dividing a.
The CRT conditions are compatible. For every primary raw p in the
scan this determines L mod r_p exactly; for every other raw p in
the scan the factor is frozen. Any extra fixed 17-free clock
period can be included in the CRT modulus. The existing real
uniformization gives an irrational rotation alpha. Positive lags in
this CRT class have dense angles L alpha mod1.

For a given a write ell=L mod510, and let S_a consist of the cells
where the seed reverses. For each z in S_a, let d_raw(z) be the sum
of the exact raw-reversal duties over other scanned primary primes.
Let
    d_even(z) = sum_(p,r,h regular correction, 17|r)
                    sum_(j=0,1 with z+j=h mod gcd(510,r))
                      gcd(510,r)/(r*(p+1)).
This is the sum of the exact individual EVEN duties, hence an upper
bound on the probability of any primary even correction at an edge.
The full primary correction can differ across the lag only if at
least one endpoint edge has such a hit. Therefore, by a union bound,
the total lower conditional reversal density on m=5 mod10 is
    B(a) = [#S_a - sum_(z in S_a)
                 (d_raw(z)+d_even(z)+d_even(z+ell))]/51.
All nonprimary correction factors in a FIXED finite collection can
be frozen to arbitrary finite depth; deep-hit errors tend to zero
as that depth grows. Equivalently B(a) is the lower bound on primary
edge reversal without any nonprimary factor. It is NOT a calculation
of the true reversal frequency of the full original root numbers.

## 2. Exact all-phase computation

The new checker code/verify/pr93_horizontal_primary_phase_lag.py
reuses the repository's BSGS scan (prime order and point verification)
and Kummer ladder, checks the raw hits, correction characters and
formal depths, and exhausts every a mod4913 coprime to 17. The
optimization is of the rational UNION-BOUND certificate B(a), not of
the actual frequency or the smallest lag. The maximum (smallest
positive representative breaking ties) is a=7.

    L = 7 mod4913,  L = 330 mod510.
    S_7 = {245,265,295,315,425,445,475,495}.
    #S_7 = 8.
    sum d_raw = 0.6200369874960362...,
    sum (d_even(z)+d_even(z+330)) = 0.0002413161892511557....
    B = B(7) = 0.14470042541793554... > 0.1447004.

The arithmetic is exact rational; displayed decimals are explanatory.
Thus at the finite primary cutoff the reversal lower bound, normalized
by ALL m=5 mod10, is >14.47004%, or >1.447004% of all integer starts.
For equal marginal edge frequencies a sign reversal forces at least
B/2 positive edges. Unlike the previous single-cell estimate, this
gives a global finite edge positive lower bound >7.23502% on the
progression (when the 17-free factors are frozen with negligible
error in the sense below).

## 3. Moving-lag theorem: retain this lower bound while arbitrarily
## many 17-free factors enter the controlled edge

Fix 0<eta<1, X_N=N(log N)^(1-eta), an arbitrary diverging positive
function b(N), and any target angle delta in the circle. Define A_N(m)
as the horizontal edge product using precisely:
  * raw 17-primary primes (17|r_p) with p<=Y0;
  * raw 17-free primes with p<=Y_N;
  * primary positive-even correction primes with p<=Y0;
  * regular 17-free positive-even correction primes with p<=X_N.
Here Y_N will grow to infinity, Y_N>=Y0 eventually; all p in these
products are outside the excluded bad primes. The 17-free qualification
for even corrections includes p !=17 (there is no hit at 17 anyway).

There exist Y_N->infinity, positive lags L_N<=min(b(N),log N)
eventually, 10|L_N and L_N alpha mod1 -> delta, such that
    liminf_N (# {m<=N-L_N-1, m=5 mod10:
                         A_N(m) A_N(m+L_N)=-1})/(N/10) >= B.
In particular the same uniform lower bound B survives the inclusion
of a freely growing 17-free raw-prime population, as well as ALL
moderate regular 17-free square corrections. The primary raw/even
cutoff Y0 stays FIXED.

Proof. At stage j choose Y_j>=Y0 increasing so that the uniform
moderate-prime regular correction tail bound from
horizontal_circle_lag_square_tail.md tends to zero (it applies to
any subset, in particular the 17-free regular primes). Choose finite
depth K_j so that the sum of deep-hit duties of the fixed nonprimary
correction primes p<=Y_j tends to zero. Form a finite 17-free modulus
M_j divisible by 30, the prime-to-17 parts of ALL primary raw orders
p<=Y0, all raw 17-free orders p<=Y_j, and all 17-free regular
correction orders times p^K_j for p<=Y_j. CRT admits
    L_j=0 mod M_j, L_j=7 mod4913.
Choose a positive L_j with angular displacement within 1/j of delta.
Afterward choose increasing N_j so large that for every N>=N_j,
Y_j<=X_N, L_j<=min(b(N),log N), and the conditioned error from the
nonprimary regular corrections is <=o_j(1), with o_j(1)->0, by the
fixed-stage uniform tail and deep-hit bounds. Also take N_j large
enough for the fixed primary-model reversal bound to hold within
1/j for EVERY N>=N_j for this fixed L_j. This last step follows
from finite-period exact duty on each cell for raw primes, and
finite-depth approximation or the exact regular even duties for the
fixed primary correction primes, at both endpoints; the interval
endpoint losses vanish for fixed L_j. Choose the thresholds only
after fixing the congruence stage and lag. On N_j<=N<N_(j+1) set
Y_N=Y_j, L_N=L_j. The primary model reverses on at least B-o(1)
of progression starts, every raw nonprimary factor is exactly
preserved, and nonprimary regular correction lag errors occur on
o(N) starts. This proves the assertion. No simultaneous
approximation rate at prescribed Y_N or N has been assumed.

The same statement holds with starts restricted to ANY fixed
nonempty real arc I, using normalization by its length times N/10.
For each fixed stage and each fixed-depth arithmetic event the
irrational rotation on its residue classes gives the same conditional
duty on I as without that restriction. The finite prime deep-hit
errors vanish by the same approximation. The uniform nonprimary
moderate correction error is o(N), hence also o(N|I|). For a given
fixed arc one can choose thresholds to include the arc discrepancy;
indeed a single sequence can handle all arcs by adding the first j
rational-endpoint arcs at stage j and approximating other arcs
from inside and outside. No uniform estimate at a shrinking arc
or prescribed growing cutoff is claimed.

## 4. Consequence for the actual root signs (conditional tail budget)

Set U_N(m)=H(m)/A_N(m) for the actual omitted EDGE product. Its
unresolved factors are raw primary primes p>Y0, raw nonprimary
primes p>Y_N, omitted primary corrections, irregular nonprimary
corrections, and nonprimary regular square corrections p>X_N.
No bound on these residual products is inferred simply by growing
the controlled cutoff.

Let u_N=#{m<=N, m=5 mod10: U_N(m)=-1}/(N/10).
A reversal of A_N which is not a reversal of H requires reversal
of U_N. The two translated endpoints are injective, so this occurs
on at most 2 u_N times N/10 starts. Thus unconditionally the full
H lag reversal frequency is at least B-2u_N-o(1), where a negative
lower bound is vacuous. At least one of m,m+L_N has H=+1 on a
reversing pair, so the positive H count on the full progression is
at least (B/2-u_N-o(1)) N/10. Equivalently each original root sign
has normalized count among all indices n<=N+1 at least
    max(0, B/2-u_N-o(1))/10.
Here H=+1 implies W_m W_(m+1)=-1, and edges with distinct starts in
m=5 mod10 share no vertices. There is no assumption about sign
independence or equality of tail frequencies across phases.

In particular eventual constancy of either original root sign
forces
    liminf_N u_N >= B/2 > 0.0723502.
The omitted moving product must oppose at least 7.23502% of the
progression on every sufficiently long prefix, even as the
controlled 17-free prime cutoff grows without bound. If instead
limsup u_N<B/2, both original root signs have positive lower
natural density; if liminf u_N<B/2, both recur infinitely (indeed
have positive upper density). These statements are necessary
compensation and conditional recurrence criteria, not an estimate
that u_N is small. The unrestricted primary raw tail and the
large nonprimary raw tail are still the central unresolved terms.

## 5. Reproduction

    python code/verify/pr93_horizontal_primary_phase_lag.py

Requires normal sibling imports, standard Python and g++ C++17.
The full committed computational logic was executed in scratch with
the existing scanner and exact-order checks. See
notes/data/pr93_horizontal_primary_phase_lag_output.txt.
Independent human review and full repository CI pending.
