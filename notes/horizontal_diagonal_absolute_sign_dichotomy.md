# Diagonal product and sharp absolute root-sign dichotomy

Continues horizontal_joint_state_sharpness.md. Target: prove that
Q_n=S1(n) S2(n) takes both signs infinitely often on the joint domain U.
That unconditional target remains open. The following sharp quantified
alternative is obtained from the existing horizontal character identities,
independently of eventual negativity.

## 1. Cancellation and arithmetic character

Write A_n=J1(n)J2(n). Then

    Q_n = W_(n+1) W_(n+2) A_n.

The unknown starting sign W_n cancels. U is the same in the original
and reciprocal-normalized graphs, with density q_U=48779231059/61851727350.
Use the formulas and certified angular partition of
horizontal_gap1_gap2_exact_angular_distinction.md and
horizontal_exact_finite_factor_density.md. In particular,

    A_n = K1(n) K2(n) T(n alpha),
    K1(n) = (-1)^n (psi_(n-1) psi_(n+2) / 97543),
    K2(n) = (psi_(n-1) psi_(n+3) / 2377273841).

Here the parentheses are Jacobi symbols. T=G1 G2 is negative exactly
on (1-alpha+beta, 1-beta) mod1. Its negative measure is delta=alpha-2beta
(about 0.09181256). The K1 signed finite sequence has period 20580 on
its unit domain, as previously certified; K2 is the product of the
finite characters at p=307 and 7743563 and uses their point orders
163 and 3872025. Thus the combined finite period divides
lcm(20580,163,3872025)=865924182900.

Reusing the exact finite orbit scanner, K1 modular division-polynomial
recurrences, finite mask convolution with the shared mod15 bin, and
certified affine angular sectors gives

    dens(U and A=+) = 24389512367/61851727350
                       + (131/39270938)(alpha-2 beta)
                    = 0.3943225574673915...
    dens(U and A=-) = q_U - dens(U and A=+)
                    = 0.3943252806596386... .

Rigorous lower bounds respectively 0.3943225569 and 0.3943252801.
These are densities per orbit index, not conditional on U.

## 2. Sharp absolute sign lower bounds under a permanent diagonal sign

Suppose Q_n=e for all sufficiently large n in U, e in {+1,-1}.
Then W_(n+1) W_(n+2)=e A_n. Each maximal block of k consecutive starts
in U prescribes k consecutive adjacent root-sign transitions on k+1
vertices. The longest such block has k=6 by the p=23 rung mask, and
different maximal blocks have disjoint vertex sets. Vertices outside
these sets are unconstrained by the diagonal assumption.

In each block, root signs are determined up to an overall sign.
Take first sign + and accumulate the k factors e A_n. If there are
r negative prefix signs among these k+1 signs, then either orientation
requires at least min(r,k+1-r) occurrences of EACH sign. The minimum
of either named sign is achievable independently in each block; this is
an exact sharp bound over abstract node-sign assignments. No assumption
of independence of signs or of the finite and infinite prime factors
is used.

Let P_j(m) be the density of j consecutive joint starts on which the
A sign mask equals m (low bit earliest). The maximal block density is

    E_j(m) = P_j(m)
             - sum_a P_(j+1)(a+2m)
             - sum_b P_(j+1)(m+2^j b)
             + sum_(a,b) P_(j+2)(a+2m+2^(j+1)b),

where a,b are bits and P_7=P_8=0. This is exclusion of left and right
joint extensions. As checks, sum_(j,m) j E_j(m)=q_U, and the exact
density of vertices in forced-edge components is
sum_(j,m) (j+1) E_j(m)=43049214227/43296209145 = 0.9942952299317289.
The latter is not a density of forced positive signs: each block still
has its free overall phase.

Multiply E_j(m) by the smaller prefix-sign population for factors e A.
Exact results:

    B(+) = 13500672946/43296209145
           + 4860931*(alpha-2 beta)/432962091450
         = 0.31182216289246056...
    B(-) = 2700144424/8659241829
           - 2502424*(alpha-2 beta)/216481045725
         = 0.311821206301349...

Certified B(+)>0.3118221612, B(-)>0.3118212046, and B(-)<B(+).
Consequently, if either diagonal sign occurs only finitely often,
then both actual absolute root-number signs have lower density
strictly greater than 31.18212046% among all original orbit indices.
This sharp conditional result does not assume parity conjectures.

## 3. Robust quantitative alternative without eventual assumptions

For a prefix of N indices, set E_e(N)=#{n in U up to N: Q_n != e}, and
m_W(N)=min(#{W_n=+},#{W_n=-}) in the same prefix. Ignore O(1) boundary
vertices because the forced blocks have length <=7 vertices.

In any block of prescribed transitions, if no Q error occurs, the
actual W already realizes the prescription. Otherwise construct the
two candidate sign sequences obeying e A_n; they are negatives of
one another. One candidate differs from actual W at no more than
floor((j+1)/2)<=3 vertices. Correcting each erroneous block costs
at most 3 times the number of Q errors. The corrected sequence must
contain at least the sum of its block minima of each sign. Thus

    m_W(N) + 3 E_e(N) >= B(e) N + o(N).

Minimizing over e, with m_Q(N) the smaller of the two Q-sign counts on U,

    liminf_N (m_W(N)+3 m_Q(N))/N >= min_e B(e) > 0.3118212046.

In particular, if an absolute root sign has upper density d <
0.3118212046, then both Q signs have lower density at least
(0.3118212046-d)/3 per original index. If Q has vanishing minority
upper density, both absolute signs have the lower bound above.
If eventual absolute negativity were assumed, Q actually has the
computed A-sign densities (roughly 39.43% each), since W transitions
are + on the tail. There is no contradiction from assuming Q fixed
without an independent restriction on the actual W, but that case
already implies very strong positive-root-number recurrence.

All fixed-length block counts have uniform limiting frequencies on
intervals whose length tends to infinity (finite periodic residue
classes and irrational rotations, with only finitely many arc
endpoints). Hence analogous bounds hold uniformly on long intervals.

## 4. A different test: periodic absolute transitions

If W_(n+1) W_(n+2) is eventually periodic (not necessarily W_n itself
of period one), refine the finite period by that transition period.
On each usable residue class the finite part of Q is then constant,
while T has positive- and negative-arc measures 1-delta,delta.
Thus each Q sign has natural density at least q_U delta, with
certified lower bound >0.0723016131 per all indices.
In particular both Q signs recur on every usable extended progression
with bounded gaps along that progression. The same argument excludes
eventual periodicity of the absolute transition sequence if Q is
eventually constant. These claims are conditional, not an assertion
that the actual periodicity question has been settled.

## 5. Corrected finite exact-data check

The prior version mistakenly read the **zero-twisted** root numbers
from notes/data/pr93_zero_twist_both_branches_9_output.txt as original
root numbers. That archive is explicitly a twist computation, and its
values are unchanged; they must not be substituted for W in this note.

Recompute the untwisted signs from F.28 / Appendix B of paper/paper.md
using data/factorizations.json and exact rational elliptic addition.
This agrees with the original-curve table in F.31:

| n | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|
| Original W | − | − | − | − | + | + | − | + |
| Zero-twist W (not used) | − | − | − | + | + | − | − | − |

The distinction changes the joint states:

| n | J1(n) | J2(n) | W_(n+1)W_(n+2) | Q_n |
|---|---|---|---|---|
|2|+|+|+|+|
|3|+|+|+|+|
|4|-|-|-|-|
|5|-|-|+|+|
|6|+|+|-|-|
|7|+|-|-|+|

Thus Q agrees with (-1)^n in **one of six**, not six of six,
and with (-1)^(n+1) in five of six. Neither frequency is evidence
of a limiting agreement or any recurrence theorem. The earlier
finite-sample alternation claim is withdrawn.

Replay: python scripts/verify_horizontal_original_sign_replay.py.
The calculation verifies all archived factor products, distinctness,
SymPy primality tests and local characters; large-factor primalities
are still taken from the archive rather than independently certified.
Sections 1–4 and their exact conditional density bounds depend only
on character/rotation data and abstract node-sign inequalities, not
on this finite sample; they are unchanged.

## 6. Reproduction and scope

    g++ -O3 -std=c++17 scripts/verify_horizontal_face_odd_run_counts.cpp -o face_counts
    python scripts/verify_horizontal_diagonal_root_dichotomy.py --shapes > diag_shapes.txt
    ./face_counts diag_shapes.txt > diag_counts.txt
    python scripts/verify_horizontal_diagonal_root_dichotomy.py diag_counts.txt

The scanner input is identical to the one used for joint-state
sharpness, so its output can be reused. The verifier checks finite
period replay and balances, exact CRT counts, certified angular
ordering, all maximal-block densities and the rational bounds above.
It also exhaustively verifies the block minimum and robust correction inequality over all short-block sign assignments. Executed successfully locally; independent review and full CI pending.

The further arithmetic target is independent evidence that the actual
transition W_(n+1)W_(n+2) cannot follow e A_n on every sufficiently
late joint index. The graph alone cannot do this, as shown in
horizontal_joint_state_sharpness.md. The present dichotomy quantifies
what that remaining possibility entails for absolute root numbers.
