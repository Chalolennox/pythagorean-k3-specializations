# Four-curve descent: a common rational Kummer class and a reduced comparison

2026-12-16. PR93. Continues cubic_companion_simultaneous_selmer_parity.md. New exact comparison identities and nontorsion certificates. All global parity statements use the corrected theta-group comparison of that note, pending independent review. No proof of positive-sign infinitude for E or any new absolute sign density. Main and PR83 unchanged.

## 1. A second rational realization of the discrepancy

Retain a=v²-u², b=u²+v², F=u^6-30u^4v²-24u²v^4-v^6, f_t(x)=x³+4a x/b-16uv/b. Let theta be the root in the earlier common cubic algebra, so theta/b is a root of f_t. Put r=6uv/a, d_E=f_t(r)=-8uvF/(a³b), and M=E^(d_E). Exclude the finite exceptional parameter set u a=0 and infinity. In d_E y²=f_t(x), (r,1) is rational. With m=9uv-3a theta/(2b)=(3a/2)(r-theta/b), N(m)=-27uvF/b,

    d_E(r-theta/b)=(4/(9a²))² m N(m).

Thus the Kummer class of (r,1) is exactly c=[N(m)/m]. The earlier curve L=K^(-6ab) has Q_L=(2F/a,6uvF/a²) representing the same class. Hence c belongs to Sel2(M) intersect Sel2(L) under the common 2-torsion identification.

This M is not unrelated to the already studied zero nodal twist C0 (section45 of conjugated_arithmetic_zeta_relative_hecke_spectrum.md): f_t(-2r)=-8d_E, so M=C0^(-2) up to rational isomorphism. Do not claim a new independent mechanism merely from its different equation.

Both points are generically nontorsion: specialize at t=3/4 and convert a twist d y²=x³+A x+B to the short model with (X,Y)=(d x,d² y), coefficients d²A,d³B, then scale to integral coefficients. Exact addition yields x(3Q_L)=893567495702100/607277449, x(3Q_M)=3041693545310035200/1027651249. Nagell–Lutz excludes torsion. A torsion generic section would specialize to torsion at every smooth defined specialization. Mazur's rational torsion theorem bounds possible specialized orders by 12, and for each of the finitely many possible orders the nonzero generic multiple of the section can meet O only at finitely many rational base parameters. Therefore both sections remain nontorsion outside a finite parameter set, on both branches.

## 2. Nonzero common class for all but finitely many rational t

At p>=5 with positive odd e=v_p(F), the earlier local calculation gives c with odd valuation in its rational coordinate, whereas the original E Kummer line has only even valuations. Thus c is nonzero and is not in the local E condition. If no such p exists, F has signed squareclass supported on {2,3}; consequently D(t)=F/v^6 has one of the eight squareclasses +/-1,+/-2,+/-3,+/-6. Each equation y²=D(t)/d for those eight d defines a smooth projective genus-two curve after normalization (D separable of degree six). Faltings gives only finitely many rational t in their union. Therefore for all but finitely many rational t, c is a nonzero global class, in Sel2(M) and Sel2(L) but not Sel2(E). This is not a bound on the rest of either Selmer group or a proof of independence from other known points.

## 3. Exact simplification of the corrected parity comparison

Write B,C,A_M,A_L for the local Kummer spaces of E,K,M,L. Since quadratic twists have the same theta obstruction forms under natural 2-torsion identification, q_M=q_E and q_L=q_K, with q_K=q_E+<c,->. For any two of these spaces D1,D2 let delta(D1,D2)=dim D1-dim(D1 intersect D2). The earlier corrected parity theorem has correction sigma=q_first(y) when c=b+y in D1+D2. If c is in either of the two spaces, take y=0 or y=c; in either case sigma=0. Consequently all comparisons except E/K use pure intersection defects (same-form comparisons also do so):

    W(E)W(L)=(-1)^sum_v delta(B,A_L),
    W(E)W(M)=(-1)^sum_v delta(B,A_M),
    W(M)W(L)=(-1)^sum_v delta(A_M,A_L),
    W(K)W(M)=(-1)^sum_v delta(C,A_M),
    W(K)W(L)=(-1)^sum_v delta(C,A_L).

These are global identities, not equality of the individual ordinary local root-number ratios with the displayed local defect signs.

At an odd old-discriminant valuation the common cohomology space is a symplectic plane. Both A_M and A_L are one-dimensional and contain the same nonzero c; hence they coincide. B is different. C equals A_L if (2/p)=+1, and is the third line if (2/p)=-1, by the earlier companion calculation. Thus the complete table at EVERY odd e is

    pair   E/K     E/M  E/L  M/L  K/M            K/L
    delta   1       1    1    0   (1-(2/p))/2   (1-(2/p))/2
    sigma   (1-(2/p))/2, zero on all other pairs

In particular the M/L comparison has no odd-F local defect; its remaining defects lie only at even positive F valuations, coordinate supports (including a, since twists have poles/zeros there), and wild/real places. This removes the odd-F Liouville contribution from a comparison between two rank-bearing curves, but not from E/M or E/L. Multiplying pair identities around the cycle gives a tautology, not an extra absolute sign equation.

## 4. Direct tame root-number checks and relative signs of the twists

For both branches let beta be the rational squareclass of b, represented by 1 on nP and 2 on nP+T. Indeed 1+t²=y_J²/z, z is square on nP, and the translation z->2/z multiplies 1+t² by 2/z². All p>=5 dividing b are 1 mod4 and v_p(b) even. Put d_L=-6ab. At old p|F, p>=5, d_L is a unit and its character is (2/p) by a³=-27u²v²b mod p. K has good or potentially good reduction with even conductor exponent (tame types I0,III,I0*,III*); hence w_p(L)=w_p(K) at every positive F valuation, not just odd ones.

At p|uvb, K is multiplicative, and d_L has even valuation, with squareclass -6 beta a. The ratio w_p(K)w_p(L) is (-6 beta/p) for p|u, (6 beta/p) for p|v, (-3 beta/p) for p|b. At p|a (outside 2,3) K is good, so the ratio is the Hilbert symbol (-1,d_L)_p. At all other p>=5 the ratio is one and the Hilbert symbol is one. Therefore

    W(K)W(L)=sgn(d_L)*w2(K)w2(L)*w3(K)w3(L)
       *(-1,d_L)_2*(-1,d_L)_3
       *(-6 beta/U_u)*(6 beta/U_v)*(-3 beta/U_b),

where U_h=rad_{>=5}(|h|) and symbols with positive odd denominators are Jacobi. This is an exact relative sign independent of F (except for finite wild factors) but still contains coordinate radicals. No claim that those radicals are computable without factorization.

For M the ramified twist at an odd F valuation has sign (-1/p); at even positive e it is unramified with sign -( -b*(F/p^e) /p ). This follows by multiplying the nodal split character (2uv/a /p) by the normalized unit d_E/p^e. At hypotenuse primes E and M have sign +1 (even b-valuation, p=1 mod4, tame good or I0*); all remaining good-prime factors are Hilbert symbols. Thus

    W(M)=-w2(M)w3(M)*(-1,d_E)_2*(-1,d_E)_3*sgn(d_E)
        *prod_(p>=5, positive even e=v_p(F)) [-( -beta*(F/p^e) /p )].

On the original orbit, M=C0^(-2); comparing the two formulas gives W(M)W(C0)=w2(M)w2(C0)w3(M)w3(C0)*(-2/U_even), with U_even the distinct even-positive F radical. The same follows directly at tame places, including odd valuations and all hypotenuse primes. Hence the M absolute sign problem still shares the already studied even-valuation tail of C0. Earlier finite/hybrid-tail arguments apply to this support, but no new untruncated tail estimate is proved here. In particular neither the four-curve comparison nor the known nonzero common class evaluates lambda(F_0) for the original curve.

## 5. Executed checks and remaining target

Executed Python/SymPy symbolic norm and class identities, f_t(-2r)=-8d_E, separability and pairwise support coprimality, both exact nonintegral triple-point certificates, and all 70 discriminant residues over primes 5<=p<500 for the nodal split and normalized-unit character identities. All passed. Companion script reproduces these checks; no independent local root-number/Selmer engine or full CI. The new concrete target is the dimension of the common Selmer subgroup Sel2(M) intersect Sel2(L) modulo <c>, with the odd-F conditions already matched, rather than attempting to obtain a new independent absolute equation by multiplying pairwise signs. Main and PR83 unchanged.
