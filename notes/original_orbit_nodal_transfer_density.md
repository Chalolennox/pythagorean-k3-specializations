# Exact relative-sign density on the original elliptic orbit

2026-12-16. PR93. Conditional only on the preceding full-circle transfer theorem (not on GRH, BSD or a prime-tail estimate). The original nP branch has exact relative-sign natural density, distinct from the rational-circle height density. No claim for nP+T or absolute signs; independent review pending.

Let J: y^2=z^3-2z^2+2z, P=(1,1), t_n=1-z(nP), p=767397887, and d=(144-6B/A)^3+4A(144-6B/A)-8B as in full_circle_nodal_transfer.md. Write R_n=W(E_tn)W(V_tn). Non-torsion ensures the poles t=+/-1 are not attained (z=0 is torsion, z=2 occurs at +/-P+T, not in <P>). We use the proven transfer identity R_n=sign(d(t_n))*C2(t_n)*C3(t_n)*Cp(t_n).

## 1. The wild local factors on nP

The squareclass homomorphism z:J(Q)->Q*/Q*^2 sends P to 1 (the standard 2-isogeny descent, also section 7.2 of elliptic_circle_zeta_transform.md). Thus z(nP) is a rational square. At 2, 2P=(1/4,-5/8) belongs to the formal group J_1(Q2) of this integral model (minimal since v2(Delta)=8). P has nonsingular reduction (1,1), so odd multiples have z an odd unit, hence z=1 mod8 and t=0 mod8. Even multiples lie in J_1 and have v2(z) negative even, so 1/t is 0 or 4 mod8. The two even-coordinate charts of the full-circle table give C2=(-1)^(n+1). The new odd-unit wild table is not needed here.

At 3 the curve J has good reduction, and P mod3 has order 3 (2P=-P mod3). For 3|n, t reduces to infinity; otherwise it reduces to 0. Both are good charts for E, so C3=1. Consequently R_n=(-1)^(n+1) sign(d(t_n)) Cp(t_n).

## 2. Exact exceptional prime orbit and all lifts

Direct modular scalar multiplication certifies ord(P mod p)=r=47965488=16*3*23^2*1889. The order certificate is [r]P=O and [r/q]P!=O for q=2,3,23,1889, all prime. The exceptional t residue t0=719407763 corresponds to z=47990125. Both points over this z occur: [ell]P=(47990125,225811493) and [-ell]P=(47990125,541586394), ell=12930364. These are the only possibilities, so Cp=1 outside n=+/-ell mod r. Both classes are even.

The formal step [r]P has exact depth one at p, not merely reduction O. In Jacobian coordinates for the short model X=z-2/3, a=2/3, b=20/27, the modular double-and-add modulo p^2 returns

    (495658588545038583,310891545978419224,158887186277160934).

X,Y are units and Z/p=207046682 mod p is nonzero. Hence the formal parameter -XZ/Y has valuation 1. Since p is odd and good, formal logarithm identifies J_1(Qp) with pZp. Multiples of [r]P are dense therein and uniformly distributed modulo all finite p-power quotients. On either exceptional coset [±ell]P+J_1, the z coordinate maps bijectively to its residue disc and preserves normalized measure: y is a unit and dz/(2y) is the invariant differential. The simple zero of d on that disc (see full-circle note) likewise makes d/p uniformly distributed on Zp. Thus the conditional negative-Cp proportion is 1-1/(2(p+1)) by the preceding exceptional local formula; tails beyond valuation k have measure tending to zero. Total orbit negative-Cp density is

    delta_J = (2/r)*(1-1/(2(p+1))).

Since the exceptional indices are even, the mean of (-1)^(n+1) Cp(t_n) is exactly 2 delta_J.

## 3. Real distribution and exact density

The real curve J(R) is connected (the cubic has a single real root). P is non-torsion, so it generates an irrational rotation and every fixed arithmetic progression is equidistributed in Haar measure on J(R). The real negative-d arcs are alpha<t<-1 and beta<t<1 (alpha,beta as in full-circle density note). Under z=1-t, their Haar mass is

    gamma_J = (integral_2^(1-alpha) dz/sqrt(z^3-2z^2+2z)
             + integral_0^(1-beta) dz/sqrt(z^3-2z^2+2z))
             / integral_0^infinity dz/sqrt(z^3-2z^2+2z).

Both real sheets have identical mass. This is not the primitive-pair height measure. For every finite exceptional valuation truncation, finite local conditions are unions of index progressions, and real Haar distribution is identical on each progression. Passing to the limit is justified by the vanishing p-adic tails and the real boundary having Haar measure zero. Therefore

    mean R_n = 2 delta_J*(1-2 gamma_J),
    D_opp = 1/2 - delta_J*(1-2 gamma_J).

This exact natural density exists. Numerical quadrature (not a certified interval) yields gamma_J ~ 0.07685480232922644, delta_J ~ 4.16966465283725e-8, D_opp ~ 0.4999999647125285 = 49.99999647125285%.

Even without the exact lift, the exceptional classes imply |D_opp-1/2|<=2/r, with existence established by the same compact-group argument. Both equal and opposite relative signs occur on sets of positive natural density. This does not identify which member of the pair has positive sign, does not prove positive-sign infinitude for E alone, and does not resolve Problem H or the translated branch. No factorization of moving sextic values is needed.

## Verification

Executed exact Python modular order, discrete logarithm (discovered with BSGS, verified by direct scalar multiplication), and formal depth-one certificate; all passed. Numerical real integral evaluated using z=u^2. Reproducible certificate accompanies this note. Main and PR83 unchanged; CI and independent review pending.
