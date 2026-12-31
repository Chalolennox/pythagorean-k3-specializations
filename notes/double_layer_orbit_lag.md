# Joint horizontal/vertical orbital lag model on two root-number layers

2026-12-18. Proof given (AI-derived with ChatGPT GPT-6.2, independent
human review pending). Continues horizontal_primary_phase_lag.md,
original_orbit_nodal_transfer_density.md, constrained_near_return_lags.md,
nodal_companion_combined_variable_gap_transfer.md and
transfer_grid_component_anchor_criterion.md. Input head a71251b.
No independent all-prime horizontal transfer or Problem H proof.

## 1. Two layers and two horizontal scales

The common oriented elliptic circle is theta_n=n alpha mod1. Its
arithmetic lift is (theta_n,n mod M), or the compatible system of
all such finite coordinates. The two layers have node signs W_n
(original) and V_n (nodal companion). Write T_n=W_n V_n for the
known vertical relative sign (called R_n in the vertical notes;
use T here to avoid confusing it with the raw-prime product).
The exact vertical identity gives, for every admissible n and L,

    V_n V_(n+L) = T_n T_(n+L) W_n W_(n+L).

This is the lag rectangle across the two layers. The long horizontal
node product is not independently determined by the vertical edges.

On the gap-one progression m=5 mod10, define original and companion
horizontal edges with the same normalization,

    H_W(m)=-W_m W_(m+1), H_V(m)=-V_m V_(m+1),
    K(m)=T_m T_(m+1).

Then H_V=K H_W exactly. Define the multiplicative lag difference
D_L f(m)=f(m) f(m+L), for L divisible by 10. The two lagged horizontal
rectangles obey the exact orbital identity

    D_L H_W(m) * D_L H_V(m) = D_L K(m).

In particular if D_L K=-1, EXACTLY ONE of the two FULL horizontal
edge signs reverses; if D_L K=+1, both reverse or both preserve.
No sign independence, prime cutoff or eventual constancy is needed
for this identity. The second horizontal scale here is lag L
applied to gap-one edges; it is not a new independent vertical
transfer. The compact orbit models the known finite and real data,
not an inferred regularity of the full unknown W signs.

## 2. The real and arithmetic vertical factors of the SAME lag

From original_orbit_nodal_transfer_density.md,

    T_n=(-1)^(n+1) G(theta_n) C_p(n),

where G=sgn d, p=767397887, and the exceptional local factor C_p
is +1 on every odd n. Its periodic base order is r=47965488, with
a regular p-adic lift; finite-depth approximations have periods
dividing r p^k and vanishing deep-disc error. On m=5 mod10,

    K(m)=-G(theta_m) G(theta_m+alpha) C_p(m+1).

Both r and p are prime to 17 (residues 5 and 3). Consequently the
primary moving-lag proof in horizontal_primary_phase_lag.md is
unchanged if at its stage j the 17-free modulus M_j is enlarged by
r p^j (or a higher finite approximation depth). CRT still allows
L_j=7 mod4913 and L_j=0 mod M_j. Choose its angle close to any
prescribed delta, and then choose the prefix threshold. Include
the exceptional deep-disc error in the threshold. The result is
one sequence of lags L_N for the controlled arithmetic horizontal
model and the vertical transfer simultaneously, with L_N=o(N),
L_N<=min(b(N),log N) eventually, for arbitrary b(N)->infinity.

Except on o(N) progression starts,

    D_L K(m) = Q_delta(theta_m),
    Q_delta(x)=G(x)G(x+alpha)G(x+delta)G(x+alpha+delta).

Indeed exceptional factors cancel outside the deep-disc errors;
delta_N=L_N alpha mod1 tends to delta, so discrepancies with the
displayed finite-arc sign can only occur in neighborhoods of its
finitely many boundaries of vanishing limiting density. This
last statement follows by fixing such a neighborhood first, using
equidistribution on the progression, then shrinking it.
The controlled arithmetic reversal lower bound B>0.1447004 from
horizontal_primary_phase_lag is retained on every fixed real arc
(on the same sequence, by including the countable rational arcs
in the diagonal thresholds). The union of finitely many intervals
describing either sign of Q_delta therefore also retains the
same lower conditional bound. This does not assume any such
arc equidistribution for omitted large-prime signs.

## 3. Near-return and half-turn as two concrete orbital modes

For delta=0, Q_0=+1 identically. The two full horizontal lag
rectangles agree except on o(N) starts, although their common value
is not known.

For delta=1/2, use the inherited certified bounds in
horizontal_gap1_gap2_exact_angular_distinction.md,
nodal_companion_combined_variable_gap_transfer.md and
nodal_companion_mixed_real_primary_compensation.md:
    4821562479/16310924966 < alpha < 477465708401/1614387789944,
    .07685480232828 < gamma < .07685480233128.
The negative set of G has three connected arcs inside
(.201,.205),(.464,.536),(.795,.799). Let J be the central arc and
S the union of the two outer arcs; their measures are c,s with
c+s=gamma, s<=.008, c<=.072. For Q_(1/2), the negative-set bit
is the XOR of A=J union S shifted by 0,-alpha,-1/2,-alpha-1/2.

The four central-arc translates are disjoint, since their minimum
circular separation is min(alpha,1/2-alpha)>.072. Their XOR has
measure 4c. The four translates of S can change this bit only on
a set of measure <=4s, so

    mu(Q_(1/2)=-1) >= 4c-4s = 4gamma-8s
                        > .2434192.
    mu(Q_(1/2)=+1) >= 1-4gamma > .69258079.

These are lower bounds, not exact frequencies. Hence at least
24.34192% (lower limiting relative density on the gap-one progression)
of the HALF-TURN full-rectangle pairs have exactly one reversing
layer, independently of the omitted arithmetic tail. For a
single-node vertical comparison on odd indices the half-turn
reversal duty is 2gamma because its negative arcs and their
half-translates are disjoint, as already recorded in the combined
variable-gap note. The present bound concerns the derivative of
the vertical factor of a GAP-ONE edge, using four circle samples.

## 4. Controlled two-layer reversal and common residual

Use A_N for the controlled horizontal edge from the primary-phase
lag theorem. Define its companion control by the exact transfer:
    A_N^V(m)=K(m) A_N(m), U_N(m)=H_W(m)/A_N(m).
Then BOTH full edges factor with the SAME omitted product:
    H_W=A_N U_N, H_V=A_N^V U_N.
It follows at the lag level that
    D_L H_W=(D_L A_N)(D_L U_N),
    D_L H_V=Q_delta(theta_m)(D_L A_N)(D_L U_N)
outside the o(N) vertical error set.

Near return, both controlled edge signs reverse together on at least
B>14.47004% of the progression. Half-turn, the controlled model
has original-only reversal on at least B*mu(Q=-1)>3.522285% of
progression starts, and simultaneous reversal on at least
B*mu(Q=+1)>10.02167%. These disjoint lower bounds use the fixed-real-arc
version of the primary-phase theorem, not statistical independence
of the products. On a Q=-1 arc, an omitted reversal swaps the two
reversal labels. On a Q=+1 arc, it swaps simultaneous reversal to
simultaneous preservation (and conversely).

The exact two-layer relation thus gives a useful orbital model, and
a joint constraint even on the FULL signs, but NOT a second
independent arithmetic equation determining D_L U_N. Purely
algebraically W_n could all be -1 and V_n=-T_n, satisfying every
vertical identity and all rectangle identities; that formal
countermodel is not asserted for the arithmetic W_n. The previous
7.23502% necessary compensation budget for U_N under eventual
original constancy is not reduced by merely defining the companion
control this way. A new independent bound on D_L U_N, or an actual
independent companion horizontal sign calculation, is still needed
to force original sign recurrence.

## 5. Reproduction and scope

    python code/verify/pr93_double_layer_orbit_lag.py

Stdlib exact Fraction checks of the inherited arc enclosures, CRT
compatibility and numerical lower bounds: PASS, <1 s. This is not
a new computation of the integrals, underlying 17-primary scan,
full root numbers or actual tail correlations. Independent human
review and full CI pending. Output of executed calculation:

```
17-free exceptional period and prime residues: 5 3
lower half-turn vertical-edge flip mass: 0.24341920931312
lower half-turn vertical-edge stay mass: 0.69258079067488
controlled original-only reversal on progression: 0.03522285695529219
controlled simultaneous reversal on progression: 0.1002167174429714
PASS
```
