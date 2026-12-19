# Unweighted split-cubic parity correlations on progressions modulo 10

Continues horizontal_logarithmic_chowla_target.md and
horizontal_split_cubic_exact_reduction.md after the corrected
original-root-number replay. All identities below are unconditional,
using the canonical paper's proved local/reciprocity formulas.
The required recurring parity event is NOT proved.

## 1. The character weight simplifies on all 23-free indices

Use m>=2 on the first branch, t_m=u_m/v_m=1-x(mP),
F_m=u_m^6-30u_m^4v_m^2-24u_m^2v_m^4-v_m^6.
By F.20 of paper/paper.md, gcd(F_m,6)=1. Restrict first to
23 not dividing F_m, so N_m=|F_m|, and put

    beta(p)=(69/p), chi_m(p)=(-6u_mv_m/p).

The latter is the multiplicative splitting character (F.6, F.28)
at every p|F_m. Let N_m^split be the product of the full prime
powers p^e||N_m with beta(p)=+1, and b_m the number of p^e||N_m
with e positive and even and chi_m(p)=+1. Set

    Z_m=lambda(N_m^split)(-1)^b_m.

The cubic g(s)=s^3-30s^2-24s-1 has disc(g)=3^9*23; at a prime
p outside {2,3,23} dividing F_m it has a root t_m^2. It is separable,
and beta distinguishes cycle type (1,2) from complete splitting.
Thus the definition really selects the completely split cubic
population (with the full even-valuation correction retained).

The canonical radical formula and the period-six epsilon identity
(Appendix B, F.24, F.28, F.53) give

    W_m=epsilon_m lambda(N_m)(-1)^b_m,
    epsilon_m=+1 iff m mod 6 in {0,1,5}.

Indeed each even valuation contributes the factor -chi_m(p),
and the odd valuations do not require a correction. Since
lambda(N_m)=Jacobi(69,N_m) lambda(N_m^split), it follows that

    W_m=C_m Z_m, C_m=epsilon_m Jacobi(69,N_m).

By quadratic reciprocity, (69/N_m)=(N_m/69)=(F_m/69),
since 69=3*23 is positive, 69=1 mod4, and (-1/69)=+1.
F_m=u_m^6-v_m^6 mod3, and 3|v_m iff 3|m while exactly one
of u_m,v_m is divisible by 3 (Appendix B, Lemma B). Hence
(F_m/3)=+1 iff 3|m. Multiplying the six epsilon values by
these ternary characters gives exactly (-1)^m. Therefore

    W_m = (-1)^m (F_m/23) Z_m       [23 does not divide F_m].

This uses no squarefree hypothesis, unknown prime factors, or new
dyadic calculation. The character on the right is periodic modulo 10
on the indicated domain, as certified next.

## 2. Exact period and adjacent products

The point P has order 10 in J(F_23), as follows from exact addition:
P,2P,3P,4P,5P are (1,1),(6,8),(8,3),(2,2),(0,0), and the
remaining nonzero multiples are their negatives. At a finite reduction,
(F_m/23) equals (D(1-x(mP))/23), where D(t)=F(t,1), since v_m^6
is a unit square. At the identity reduction, 23|v_m, so
F_m is a nonzero sixth power modulo 23 and the character is +1.

| m mod10 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| (F_m/23) | + | - | 0 | + | - | - | - | + | 0 | - |
| C_m | + | + | excluded | - | - | + | - | - | excluded | + |

In particular both endpoints m,m+1 avoid 23 exactly when
m mod10 is one of 0,3,4,5,6,9. On these six progressions

    W_m W_(m+1)=C_m C_(m+1) Z_m Z_(m+1),

where the weight is constant +1 on m=0,3,6,9 mod10 and -1 on
m=4,5 mod10. This removes the moving Jacobi/local weight and the
real rotation weight, rather than fitting one more predictor to data.
Here m is the first endpoint of the adjacent absolute-sign pair;
for the existing diagonal test it equals n+1.

In particular on m=5 mod10 we have the especially simple identity

    W_m W_(m+1) = - Z_m Z_(m+1).

The corrected archive gives Z_5=Z_6=-1, W_5=-1, W_6=+1.
Thus an actual finite sign-flipping edge occurs in this very progression.
If Z_m Z_(m+1)=+1 for infinitely many m=5 mod10, both original
root signs recur infinitely often. The progression is 23-free by
the preceding table; there is no further local compatibility condition.
Conversely, eventual constancy of either root sign forces
Z_m Z_(m+1)=-1 at every sufficiently large m=5 mod10.
The finite witness alone does NOT imply its recurrence.

## 3. Simpler unweighted analytical target

Define the unweighted (apart from harmonic averaging) correlation

    L_5(X) = (1/log X) sum_(m<=X, m=5 mod10) Z_m Z_(m+1)/m.

Its baseline under eventual absolute constancy is -1/10, because
the progression has harmonic density 1/10. Hence the target is

    limsup L_5(X) > -1/10,

or even the qualitative infinite occurrence in Section 2. For a
density statement the relevant edges are disjoint (their starts differ
by at least 10), so each positive Z product contributes one original
root sign of each kind. The harmonic weight for the second endpoint
differs from 1/m by O(1/m^2), with bounded total error. Thus the smaller
original logarithmic sign density up to X satisfies

    d_W^log(X) >= (1/10 + L_5(X))/2 - o(1).

In particular L_5(X)->0 would yield lower logarithmic density
at least 5% for each original sign. On m=3 mod10, an analogous
unweighted correlation has baseline +1/10, with strict subsequential
deficit sufficient. These are exact reductions, not estimates for
the actual Z sequence. Ordinary two-point Chowla for affine integer
arguments remains inapplicable to N_m^split and b_m on this thin
elliptic orbit. No new prime factoring or independence assumption
has been used.

## 4. Verification

    python scripts/verify_horizontal_original_sign_replay.py
    python scripts/verify_horizontal_split_character_progression.py

The latter independently checks the order-10 reduction, all 10
character classes, 27 exact original Jacobi/period-six character checks
among m=2,...,35 with 23 not dividing F_m, and the available archived
split-parity products. In particular it verifies the actual opposite
root signs at m=5 and 6 using the original-root formula. Both
scripts executed successfully locally. Archived large primalities
remain subject to the archive's stated qualification. Independent
review and full CI pending.

## 5. Subsequent regular square-correction tail result

See horizontal_regular_square_lift_tail.md. Writing Z_m as raw distinct
split-prime parity times the even-positive-valuation correction with
beta*chi=-1 yields a power-saving reciprocal-period bound for
regular p^2 lifts. These moderate-prime corrections admit a uniform
density truncation, without a conjectural squarefree-value assumption.
The precise omitted exceptional/very-large corrections and raw split
parity still remain. A verified finite two-cell model at the same
gap-one progression gives an explicit necessary compensation budget,
not recurrence of the actual full sign.
