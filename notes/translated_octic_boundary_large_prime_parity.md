# Translated octic boundary: uniform large-inert-prime necessity

2026-12-18. Continues translated_triple_twist_cancellation.md and translated_middle_norm_slip_density.md. AI-derived, independent review pending. Fixed middle progression m=864k+3 on translated branch Q_m=mP+T; focus on the real boundary beta=0.958646949744922... . No absolute-root-sign infinitude.

## 1. Exact octic character on the entire middle progression

Use H=v^8 N(t), U=u+v, t=u/v primitive with v>0, and sigma(Z)=(-1)^(#p>=5, p=3 mod4, v_p(Z) odd). The middle residue cylinder is t=31/49 mod 2^7 and mod 3^3, v odd and a 3-unit. At odd t=7 mod8, N(t)=2 mod8, so v2(H)=1 and H/2=1 mod4. At 3 the anchor H(31/49)=-355430363035040694 has v3=3; this persists since N'(t)=0 mod3 at every 3-unit t and t perturbations are divisible by 27, so N differences are divisible by 81 (and v remains a unit). Thus the elementary mod-four formula gives identically
    sigma(H_m)=sign(H_m)*chi4(H_m/2)*(-1)^v3(H_m)=-sign(H_m).
Equivalently the earlier squareclass and Hilbert identity gives sigma(H)=sign(d)*sign(U)=-sign(H), since the middle sigma(U)=sign(U). Around beta, inside -1<t<1, U>0 and R_m=-sign(d_m)=sign(H_m). So sigma(H)=+ on t<beta and - on t>beta (restrict to a neighborhood of beta); octic sign switches from negative to positive. The sign change is exactly the change of odd-valuation inert parity.

## 2. A finite set of prime clocks cannot carry this real boundary switch

For any finite S of p>=5, the map m->v_p(H_m) has locally constant truncated valuations. More precisely let G_p be the closure of <864P> in the compact group J(Q_p), and look on the coset Q_3+G_p. The group is infinite: the point 864P has infinite order in J(Q) and the inclusion in J(Q_p) preserves its order. A singleton has Haar measure zero in an infinite compact group. The projective t map is finite of degree two, and the homogeneous octic has finitely many zeros; thus points with H(t)=0 in the coset have Haar measure zero. Here valuations of H are evaluated on primitive p-adic homogeneous coordinates for t, a well-defined integer (units change H by an eighth power of a unit), or infinity when H(t)=0. The sets v_p(H)>=e are clopen, nested with that finite zero set as intersection, and their Haar measures tend to zero. Any such clopen set is a finite union of cosets of open reduction kernels, so its ordinary density along the progression is its Haar measure, exactly by periodic reduction. Consequently any bounded function of the finitely many valuation parities can be approximated in upper-density error tending to zero by a periodic function: truncate each valuation at e and use the union bound for the total discarded high-valuation set. The same argument applies jointly with any fixed finite set of eligible-prime clocks, or any fixed congruence restriction. No relation between distinct finite prime periods is assumed.

Every fixed congruence residue of k is equidistributed on J(R) under the irrational rotation 864P. Thus for each fixed finite collection of clocks above, their distribution is independent of the real orbit position in the limiting density sense: first use the periodic approximation, then take the valuation-depth cutoffs to infinity (only finitely many rational primes). This is not a claim of density approximation by cutting off the RATIONAL primes.

For example, fix any finite bound X, freeze H and U valuations and finite inherited eligibility at every p<=X (p>=5) to the values at Q_3 by sufficiently deep finite reduction congruences. All H, U, F anchor values are nonzero. This gives a subprogression m=3 mod B with B a multiple of 864. On that subprogression the finite-prime factors are constant, while the rotation still visits each side of beta in any open neighborhood with positive density. Therefore the parity of the p>X inert odd-depth factors of H must switch across the real boundary even though all finite-prime data are frozen.

## 3. Stronger uniform density: exactly half the visits require an odd large-prime parity

Use u(z) from translated_middle_norm_slip_density.md, so both sheets together have measure u(z2)-u(z1) on z1<z<z2. Let z0=1-beta, q0=u(z0), and fix any eta>0 with eta<min(q0,u(2)-q0). Use two adjacent equal-measure arcs
    B_lo = {q0-eta < u(z) < q0},
    B_hi = {q0 < u(z) < q0+eta},
    B = their union.
Both together have measure 2eta, with sigma(H)=-1 on B_lo (t>beta), +1 on B_hi (t<beta). They lie in 0<z<2. Any wanted smaller eta is allowed. For any fixed X, write S_X=sigma_{5<=p<=X}(H) and L_X=sigma_{p>X,p>=5}(H), with only p=3 mod4 and odd valuation counted. Exactly L_X=S_X sigma(H). By section2, the conditional distribution of S_X is the same on B_lo and B_hi, even jointly with any additional finite congruence or finite-prime clock condition of positive density. The two opposite signs of sigma(H) and equal real masses then yield
    density(L_X=-1 | B) = 1/2
for EVERY finite X. Also the same exact conditional half-density holds given any additional finite local condition of positive density that does not restrict the real arc; the finite condition may involve valuation parities at primes beyond X.

In particular, every X has at least eta/864 density among all translated indices of visits in B where there exists an odd-valuation inert prime p>X dividing H. Taking eta=1/200=.005 is allowed: the earlier integral bounds give q0>.05 and u(2)-q0>.2 (use M<11/2 and f(s)>7/5 on 0<=s<=1; sqrt(z0)>.2 and <.21). Thus there are at least 1/172800 of all indices with such an arbitrarily-large-cutoff witness on this fixed region, and exactly half of the B visits have odd residual parity. If desired, a diagonal choice of a slowly growing bound X(K) yields the same half-frequency along whole prefixes for X(K), but no effective growth rate is supplied. The simple density assertion for each fixed X already shows unbounded inert prime support.

This is an exact failure of finite-prime parity approximation for H on the balanced real boundary region: mismatches between sigma(H) and its finite prime product have conditional density 1/2, not tending to zero. The derivation never uses a heuristic for prime factorization. It also shows the known small prime data cannot predict the boundary-specific sign, while the real orbit does.

## 4. Scope and verification

The large inert primes of H are new tame twist contributions, not inherited eligible sextic primes. The exceptional nodal prime is absent from all middle indices and gcd(U,H)|54, so the H inert support is outside both U and the inherited discriminant support at the same index. The demonstrated half-density is therefore a genuine large-prime forcing result for the variable norm and the relative sign. It does NOT imply a half-density estimate for the inherited eligible-prime tail, which is shared by both curves. Eventual W_m=-1 remains compatible with this relative switch; the absolute sign problem needs a different invariant.

Exact integer replay: H(31/49)=-355430363035040694; H/2=1 mod4, v3(H)=3; N(1),N(3),N(5),N(7) mod8=(6,2,6,2); N'(1),N'(2) mod3=(0,0). The proof of finite-prime valuation approximation and balanced arcs is structural, rather than a finite sample or full factorization. No independent CAS/reviewer or full CI.
