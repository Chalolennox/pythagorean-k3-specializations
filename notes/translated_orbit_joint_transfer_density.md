# Translated orbit and joint relative-sign density (2026-12-16)

PR93. Builds on full_circle_nodal_transfer_density.md and original_orbit_nodal_transfer_density.md. Exact natural densities follow from the preceding transfer theorem/local tables; independent review pending. Not an absolute root-number distribution theorem.

Write z=z(nP), t=1-z, s=1-2/z, T=(0,0). Addition by T sends z to 2/z. Omit n=1 where the translated twist has a pole (finite omission). Let R=W(E_t)W(V_t), S=W(E_s)W(V_s), p=767397887, r=47965488, ell=12930364, delta=2/r*(1-1/(2*(p+1))). Write g=gamma_J for the real Haar mass of the negative-d arcs from original_orbit_nodal_transfer_density.md. The translated circle coordinates are

    A_s=2(z-1)/(1+(z-1)^2),
    B_s=((z-1)^2-1)/(1+(z-1)^2).

## 1. Exact wild means on the translated branch

At 2, z is a rational square. For even n, z has negative even valuation (2P is in the formal group); v2(A_s)=1-v2(z-1) is odd, so C2(s)=1. For odd n, split n into the two classes +/-1 mod4. 4P=(961/400,21359/8000) has formal depth 2, so the 2-adic formal logarithm at depth >=2 identifies the closure of multiples of 4P with 4Z2, with uniform measure. Translating by +/-P gives local y coordinate y=+/-1+h with h uniform in 4Z2, since the partial derivative of z^3-2z^2+2z at z=1 is 1, and dy/(3z^2-4z+2) is the invariant differential. Then (y^2-1)/8=+/-h/4+2(h/4)^2 is a measure-preserving bijection of Z2 (unit derivative and bijective mod2), and (z^3-2z^2+2z-1)/8 is likewise a measure-preserving function of (z-1)/8. Thus z-1 uniform in 8Z2. k=v2(A_s)=1+v2(z-1)>=4 has law P(k=j)=2^(3-j); normalized A_s unit is uniform modulo4 conditional on k. The completed dyadic table gives conditional mean 1/3 on odd n, and total E[C2(s)]=2/3. Only C2(s)=1 on even indices is needed for the joint formulas below.

At 3, J has good reduction and P has order 3. 3P=(49/9,-287/27) has formal depth one. If 3|n, z has negative even valuation, so v3(A_s)=-v3(z-1) is positive even and the table gives C3(s)=-1. If 3 does not divide n, n lies in one of +/-P+J_1(Q3); 3P generates a dense subgroup of the formal group by its depth-one logarithm. Since y is a unit, z-1 is uniform in 3Z3 on either coset. B_s=-1 mod3. For k=v3(z-1)=v3(A_s), P(k=j)=2/3^j. The full-circle ternary table gives C3(s)=1 for k=1 (both possible a), and (-1)^(1-k) for k>=2. Thus conditional mean on each nonzero residue class mod3 is 2/3-1/6=1/2. Total mean is zero. 2-adic and 3-adic index laws are independent by CRT on finite approximations.

## 2. Exceptional classes and real distribution

The exact order certificate in the preceding note gives [r/2]P=T mod p, also independently verified by modular multiplication. The exceptional residue classes for R are ell and r-ell; for S they are ell-r/2 and -ell-r/2 modulo r, namely 36913108 and 11052380. All four are distinct, even, and nonzero modulo3; r has exactly one factor of 3. At either branch's exceptional class, the depth-one formal certificate for rP applies unchanged; Cp=-1 has conditional measure 1-1/(2(p+1)). The unconditional mass delta is the same on both branches. In each such class, C2(s)=1 and the conditional mean of C3(s) is 1/2, independent of all deeper p-adic conditions by CRT since v3(r)=1. No independence of global root numbers is assumed.

The real rotation is Haar equidistributed on every fixed progression. The negative-d sets for t in the z-coordinate are (0,1-beta) and (2,1-alpha), where alpha~-1.041932 and beta~0.958647. For s they are the images of these intervals under z->2/z, and the two sets are disjoint (use the rigorous root intervals in the earlier note). Translation by T preserves Haar, so both have measure g and the real sign product has mean 1-4g. All real and finite local conditions are independent under index counting at each finite precision. The tails at 2,3,p have vanishing measure by the formal group calculations; the real boundary is null. This proves existence of the joint natural densities.

## 3. Exact marginal and joint moments

Put m=1-2g, h=1-4g. For R the earlier formula gives E[R]=2 delta m. For S, the unexceptional local product baseline E[C2(s)C3(s)] is zero. At exceptional indices changing Cp from +1 to -1 subtracts 2*(1/2)*delta, yielding E[S]=-delta m. Thus

    P(S=-1)=1/2+delta*m/2.

For RS the local baseline E[(-1)^(n+1) C2(s) C3(s)]=0 by the ternary mean. On each of the two disjoint branch exceptional populations, n even gives (-1)^(n+1)=-1, C2(s)=1, E[C3(s)]=1/2. Flipping exactly one Cp contributes +delta per branch, hence E[RS]=2 delta h. For a,b in {+1,-1},

    P(R=a,S=b)=(1+a*2delta*m-b*delta*m+ab*2delta*h)/4.

Numerical quadrature using real roots isolated in the earlier note: g=0.076854802329226391, delta=4.1696646528372546e-8.
    P(R=-1)=0.499999964712528525
    P(S=-1)=0.500000017643735737
    P(++ )=0.250000023261016079
    P(+- )=0.250000012026455395
    P(-+ )=0.249999959095248183
    P(-- )=0.250000005617280342
Decimals illustrative; formulas exact.

## 4. Implications and limitation for absolute signs

At density P(--), both branches independently supply one positive member among E and V, hence exactly two positive members of the four curves, one per branch. By finite pigeonhole, at least one fixed cross-branch choice of E or V on each branch has simultaneous positive signs on a set of upper density >=P(--)/4. This is not necessarily E on both branches. Indeed any abstract sequences for the two original signs, even identically -1 on both, can be extended by choosing V signs to be R and S times those original signs; all joint transfer data then hold. Additional absolute-sign information is required.

A direct generic isogeny (even after twists) cannot identify the original branches. Let H(z)=D(1-z) and G(z)=z^6 D(1-2/z) with D(t)=t^6-30t^4-24t^2-1. Exact resultant absolute value is 2^17*7*103*519521^2, so H and G have no common zero. At each H zero E_t has a pole of j and E_s does not (the circle-coordinate denominator zeros yield finite j; poles of t likewise yield finite j). Potential multiplicative reduction, equivalently a pole of j, is invariant under isogeny and quadratic twist. Thus no generic isogeny over an algebraic extension of Q(z), or over the function field of J, between these originals. This does not rule out exceptional specialized isogenies or other reciprocity identities. The next meaningful target is a genuinely new absolute-sign bridge, not further precision in relative densities.

## Checks

Independently reran modular Jacobian calculations of rP, r/q P, ell P, r/2 P and all four residue classes: PASS. Exact rational 2P,3P,4P and resultant verified. Real quadrature evaluated independently, not interval-certified. See companion script. No new root-number engine evaluations; local input relies on preceding theorem and tables. No changes to main or PR83.
