# Disjoint two-primary orbital matching on the two root-number layers

2026-12-18. Proof given (AI-derived with ChatGPT GPT-6.2; independent
human review pending) and Observed exact finite computation.
Continues horizontal_primary_phase_lag.md and double_layer_orbit_lag.md
on PR93 at c501700. First branch, gap-one starts m=5 mod10.
The earlier 13-phase companion work uses odd NODE signs and
eligible factors; the present matching concerns the reduced
gap-one EDGE product (all raw split primes and actual even corrections).
No all-prime tail bound or unconditional original sign recurrence.

## 1. Two arithmetic coordinates on the same orbit

Use H_W(m)=-W_m W_(m+1), H_V(m)=-V_m V_(m+1)=K(m)H_W(m)
as in double_layer_orbit_lag.md. The known vertical factor K is
T_m T_(m+1). The real circle is theta_m=m alpha mod1. In addition
to the real coordinate we use phases mod390=30*13 and
mod510=30*17; their common lift is mod6630=30*13*17.
Fix Y0=999983. Use the exact raw edge support
B_p=H_p symmetric difference (H_p-1) and local lag reversal support
C_p(L)=B_p symmetric difference (B_p-L) from the previous note.

The seed p83 has r=39 and raw hits {12,16,23,27}, all eligible;
its correction support is empty. Its raw edge is negative in 8
of the 39 cells m=z mod390 of the progression:
    15,55,65,105,245,285,295,335.
The seed p547 has r=51 and raw hits {10,41}, both eligible, also
with empty correction support. Its 4 negative cells mod510 were
established in horizontal_primary_phase_lag.

For q=13 or17, let q^a be the q-primary part of each scanned raw
order r. A q-directed lag is divisible by the prime-to-q part
of EVERY controlled raw order and satisfies L=c mod q^3, q not
dividing c. All scanned q-primary orders have q-exponent <=3,
so these conditions determine L mod r for them. EVERY controlled
q-free raw order is frozen. We also require L divisible by 30
and by the other primary coordinate to depth3. This is compatible
with the chosen q^3 unit class. The q itself has no D root for
q=13,17, checked directly. Both the exceptional vertical period
47965488 and exceptional prime 767397887 are prime to 13 and17.
Thus their finite-depth clock can be frozen for both directions.

## 2. Exact disjoint pairing, including interference

For each q-direction and source arithmetic cell x mod M, the duty
of a raw reversing factor p is gcd(M,r)/r times the number of
residues in C_p(L) compatible with x. For regular q-primary correction
factors, use an upper bound by the sum of all single-edge even
duties at both source and target cells, as in section 1 of
horizontal_primary_phase_lag.md. These sums are rigorous union
bounds, no independence. For a seed-opposite pair of cells, the
number 1 minus the sum of interfering duties lower-bounds its
reversal frequency. Sum over disjoint source cells when the target
cells are distinct. This gives successful-PAIR counts, not counts
of two separately occupied endpoints.

First match all eight negative seed-83 cells to distinct positive
seed-83 cells with the same mod30 residue. For each source and
target exhaust q^3 units with prescribed mod q displacement,
choose the smallest rational interference cost, then find the
minimum-cost injection by exact finite permutation search within
each coarse mod30 residue. The selected triples (source,target,
L mod2197), in the 390-cell model, are
    (65,35,9), (245,185,5), (335,215,10),
    (15,75,8), (105,165,8), (285,345,8),
    (55,85,4), (295,205,1).
The sum of exact conditional interference bounds is
0.6587679656810019..., giving
    B13=(8-error13)/39=0.18823671882869225....
This stage matches across all 17 phases, not a restriction to a
specific 17 residue.

Mark every source AND target mod390 cell from stage 1 as occupied.
The second stage is performed ONLY on the complementary mod390
cells, which must be preserved by the q=17 lags, so there can be
no endpoint collision between stages. For each of the four
negative seed-547 cells mod510, use all compatible unused mod390
cells to form refined source cells mod6630. The allowed source
counts are 7,7,9,9 for the four source cells in the order below.
Compute raw and even interference by the same rational duty
formula, now using gcd(6630,r) and summing over the refined cells.
Optimize the four injections within the mod30 phases and over
17^3 unit shifts. The chosen triples (source,target,L mod4913)
in the 510-cell model:
    (245,455,6), (315,165,3),
    (265,55,11), (295,85,11).
The sum of interference bounds over the 32 refined source cells
is 1.8162695201421362..., giving
    B17=(32-error17)/663=0.04552598865740251....
All second-stage endpoints lie in unoccupied mod390 cells
because the lag is divisible by390. In stage1 each of 8 source
cells produces 17 refined cells, so the two stages cover 168
distinct refined source cells out of 663; the ideal no-interference
matched pair duty is 168/663. The actual rigorous lower bound for
successful controlled pairs is
    B=B13+B17=0.23376270748609476... > 0.2337627.
This is not an estimate of the exact reversal frequency, and the
optimization is sequential rather than a claim of a globally
optimal two-axis matching. It improves the one-common-lag
bound 0.0723502 on positive-edge duty/necessary omitted duty;
the old and new omitted products have different primary cutoffs.

General combinatorial architecture: if independent primary phases
on a fixed coarse cell have respective seed minorities f_i<=1/2,
pair each negative phase injectively to a positive phase in its
own coordinate, and pass only unused POSITIVE phases to the next
stage. The ideal disjoint pair mass is the telescoping sum
sum_i f_i prod_(j<i)(1-2 f_j)
= (1-prod_i(1-2 f_i))/2. Real arithmetic interference needs its own
bound for every included stage; the formula does not control
additional primes or unboundedly many axes by itself.

## 3. A common moving controlled edge for all twelve lag families

Fix X_N=N(log N)^(1-eta), 0<eta<1, and a freely diverging bound
b(N). Define a SINGLE controlled horizontal edge A_N by:
  * raw primes p<=Y0 whose order is divisible by 13 or17;
  * raw primes p<=Y_N whose order is prime to 13*17;
  * positive-even correction primes p<=Y0 whose order is divisible
    by 13 or17;
  * regular positive-even correction primes p<=X_N whose order
    is prime to 13*17.
Here Y_N->infinity freely slowly, Y_N>=Y0 eventually.
An order divisible by both 13 and17 is included once. There are
no hits at p=13 or17. The correction primes in the fixed scan
are regular.

At each stage choose a finite cutoff Y_j and depths K_j as in the
one-primary moving-lag proof, then instantiate all twelve fixed
pairing triples. For each q-directed lag, freeze the prime-to-q
parts of all included finite raw orders (and hence all q-free raw
orders), and finite-depth clocks of ALL included q-free corrections
through Y_j. For q-free corrections among the fixed other-primary
population use the same depths. The exceptional vertical clock is
also frozen to a growing finite depth. Require the other coordinate
to be fixed mod its cube and preserve the coarse residue mod30.
These are all q-free modulus requirements. CRT with the chosen
unit class modulo q^3 is compatible; the irrational circle rotation
permits each of the finitely many lags to have any desired limiting
real displacement delta, independently selected before choosing the
prefix threshold. Take positive lags and choose a common increasing
N_j such that after N_j their maximum is <=min(b(N),log N),
Y_j<=X_N, and every fixed-stage finite-cell error controlled within
o_j(1). The preceding uniform moderate-prime square-tail estimate
applies to either q-free subset of the moderate correction population;
only a finite number of pairs/lags is used, so its union error is o(N).
The remaining q-primary correction reversal duties in each q-directed
pair are exactly the fixed scanned population counted in section 2
(including any orders divisible by both selected primes).

Use these lags for N_j<=N<N_(j+1). Each matched source m<=N-L-1
has target m+L in its specified cell. Endpoint losses o(N) follow
from the common lag cap. Within each stage the targets are distinct
and disjoint from sources by their residues. Between stages the
occupied mod390 cells are exactly disjoint. Consequently the
successful controlled pairs, whose two A_N signs are opposite,
are vertex-disjoint at the gap-edge level and have lower limiting
count / (N/10) >= B. This remains true after restricting starts
to any fixed positive-length circle arc with the additional
normalization by its length, by the residue-wise irrational rotation
and fixed-stage diagonal argument; to get every fixed arc take
rational-endpoint arcs successively. There is no uniform claim for
shrinking arcs or a prescribed growth rate of Y_N.

## 4. Joint two-layer model and stronger conditional tail budget

Define A_N^V=K A_N and U_N=H_W/A_N. As before,
    H_W=A_N U_N, H_V=A_N^V U_N.
Choose near-return angles for all twelve lags. The exceptional
vertical period is free of both primary coordinates, so the
D_L K=+1 conclusion of double_layer_orbit_lag applies on all but
o(N) matched pairs. Hence every successful controlled pair reverses
both controlled horizontal rows.

Let u_N be the fraction of ALL gap-one starts m<=N where U_N(m)=-1,
normalized by N/10. A successful controlled pair can fail to reverse
either full row only if U_N differs at its endpoints (apart from
the o(N) vertical errors). This costs at least one negative omitted
edge at one endpoint. The key difference from a single lag comparison:
the matched edge endpoints are DISJOINT, so at most u_N*(N/10)
pairs are lost, not twice that. Each surviving reversing pair
supplies at least one positive full gap-one edge in EACH family,
possibly at different endpoints. Distinct positive gap-one edges
have disjoint node endpoints, so every such edge supplies one
positive and one negative root-number specialization in its family.

Consequently for both W and V and either sign sigma,

    #{n<=N+1: W_n=sigma}/N >= max(0,B-u_N-o(1))/10,

and the same bound with V_n. In particular eventual constancy of
EITHER family requires
    liminf_N u_N >= B > .2337627.
If limsup u_N<B, both positive and negative signs have positive
lower density in EACH family; if liminf u_N<B, they have positive
upper density and recur infinitely in EACH. There is no estimate
here that u_N is below B. The omitted factors are raw 13/17-primary
primes beyond Y0, other raw primes beyond Y_N, the omitted primary
corrections, irregular nonprimary corrections and regular
nonprimary corrections beyond X_N. They remain uncontrolled.

The same disjoint phase matching can instead be carried out with
half-turn angles. The two-layer exact rectangle relation then
identifies, on the real arcs specified in double_layer_orbit_lag,
where the full edges must have opposite reversal status, regardless
of U_N; no new independent equation for U_N appears from this.
The near-return choice above is what gives the joint density
criterion for both signs on both layers. The two-axis model is a
larger controlled matching, not a claim that the full orbit root
sign is a Riemann-integrable function of the compact phase space.

## 5. Verification

    python code/verify/pr93_two_primary_orbital_matching.py

Full finite BSGS scan (bounded prime cutoff 999983), exact-order
certification from the existing checker, independent modular
hit, character and regularity checks, exact Fraction costs and
permutation search executed successfully in 23.4 s. Dependencies:
standard Python, g++ C++17, normal sibling imports. Reproduction
output: notes/data/pr93_two_primary_orbital_matching_output.txt.
No new rational sextic factorization, no full CI or independent
human review. Main and PR83 untouched.
