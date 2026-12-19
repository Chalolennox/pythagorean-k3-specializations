# A 2-congruent cubic companion and elliptic-division support (2026-12-16)

PR93. New exact construction, local tame root-number formula, and odd-discriminant-valuation Kummer transversality. Does not establish original positive-sign infinitude. Builds on full_circle_nodal_transfer.md and sections 45, 68–70, 92, 99 of conjugated_arithmetic_zeta_relative_hecke_spectrum.md; unlike these twists this changes the j-invariant. Main and PR83 unchanged. Independent review pending.

## 1. Construction

Let t=u/v be primitive, v>0, u!=0, a=v²-u², b=u²+v², F=u^6-30u^4 v²-24u²v^4-v^6. Original E_t:y²=x³+4a/b*x-16uv/b. F is nonzero for rational t (irreducible D). Define

    K_t: Y²=X³+12aF X-16F².

The identity a³+F=-27u²v²b gives

    Delta(K)=2^12*3^6*u²v²*b*F³,
    j(K)=-64a³/(u²v²b).

For the original cubic put f(x)=x³+4ab*x-16uv*b², obtained on the roots by x=b*x_original (this is a root coordinate change, not a Weierstrass isomorphism). For g(X)=X³+12aF X-16F², the transformation

    L(x)=3a*x²/(2b)+9uv*x+4a²

satisfies g(L(x))=0 modulo f(x). It sends the three distinct roots bijectively onto those of g: the resultant Res_x(f(x),X-L(x))=g(X), equivalently the discriminant ratio is (27uvF/b)^2 with the nonzero difference-product of the transformed roots equal to that ratio's square root up to sign. One can check the resultant directly. Therefore the Galois-equivariant bijection of nonzero 2-torsion points extends to an isomorphism E[2] ~= K[2] of symplectic Galois modules (all automorphisms of F2² preserve its alternating form). In particular the two specialized 2-division fields coincide and the same cubic etale algebra computes both descents. No assertion of isogeny: generically j(E) has poles on D=0 and j(K) is finite there, which excludes isogeny even over an algebraic function-field extension. Both branches use the same construction.

## 2. Absolute tame root number, with no normalized-unit character on F

For p>=5 the supports of F and uvb are disjoint: evaluate at u=0, v=0 and u²=-v²; at p|F the number a is a unit too (evaluate t=+/-1). For e=v_p(F)>0, v_p(a4)=e,v_p(a6)=2e,v_p(Delta)=3e. Scaling by p^(2 floor(e/4)), p^(3 floor(e/4)) yields an integral model with discriminant valuation 3(e mod4)<12, hence minimal. The tame types for e mod4=0,1,2,3 are I0, III, I0*, III*. Their local signs are 1,(-2/p),(-1/p),(-2/p), respectively. This uses Kellock–Dokchitser, Root numbers and parity phenomena, Corollary 2.4, DOI 10.1112/blms.12931 (HTML verified). The old split-multiplicative sign has disappeared at every e, and the residual depends only on e mod4 and fixed quadratic characters, not the normalized sextic unit.

At p>=5 dividing uvb, a and F are units. c4 is a unit, so the model is multiplicative, with w_p(K)=-(6*(-16F²)/p)=-(-6/p) and discriminant valuation v_p(u²v²b). All other p>=5 have good reduction. Put F_0=|F| with powers of 2,3 removed; U=rad_{>=5}(|uvb|); M=product of p>=5 with v_p(F)=2 mod4. Exact formula:

    W(K)=-w2(K)*w3(K)*(-2/F_0)*(-1/M)*(-1)^omega(U)*(-6/U).

Symbols with composite positive denominators are Jacobi. Wild signs can be computed from local tables but are not classified here. This formula is absolute for K (not for E) and requires no squarefree assumption. It does not yet bypass factorization of U or M. In particular all primes p=1 mod8 in F contribute +1 at every depth.

## 3. New support is a pure elliptic-division clock

For t_n=1-z(nP) on J:y²=z³-2z²+2z, p>=5 is good for J. Let r_p=ord(P mod p). Then p|v iff n=0 mod r_p; p|u iff n=+/-1 mod r_p (z=1 has precisely points +/-P); p|b iff nP reduces to one of the non-T nonzero 2-torsion points z=1+/-sqrt(-1), y=0. The last event occurs iff r_p is even, [r_p/2]P != T mod p, and n=r_p/2 mod r_p. These are disjoint events. The same geometric criterion for a translated point is obtained by replacing nP by nP+T. No degree-twelve algebraic target discrete logarithm is required for these new multiplicative fibers.

Equivalently for n>=2, B_m=denominator of z(mP), let B'_n be denominator of the x-coordinate of phi(nP), where phi:J->J/<T> is the standard rational 2-isogeny. The radical of B_{2n} contains that of B'_n outside 2,3, since the latter detects reduction in {O,T}. Then

    U=rad_{>=5}(B_{n-1} B_n B_{n+1}) *
      rad_{>=5}(B_{2n}) / rad_{>=5}(B'_n).

This follows from the three disjoint support cases; each denominator detects reduction to O on its good integral model. Thus the new multiplicative population is expressed by ordinary elliptic divisibility sequences and a fixed isogeny. No theorem on the parity of their distinct prime factors asserted.

## 4. Exact local Kummer separation at every odd old discriminant valuation

Use the root bijection to identify H^1(Q_p,E[2]) and H^1(Q_p,K[2]) with the common cubic norm-square kernel. At p>=5 with e=v_p(F)>0 odd the original integral cubic has a simple rational root and a quadratic cluster in a ramified quadratic field L. The original Kummer image has dimension 1 (equal to dimension E(Q_p)[2] for odd p), and all its valuation coordinates are even. Indeed a rational point with integral x either approaches the simple root (valuation there even by the norm-square condition, the cluster unit), approaches the cluster (simple coordinate unit, cluster valuation even by norm-square), or avoids both. A point with nonintegral x has even negative v_p(x), also giving even valuations. The all-even norm-square subgroup of Q_p^* x L^* modulo squares has dimension 1: the rational unit coordinate must be square since the norm of an L-unit has square residue, whereas the L-unit squareclass is free. Thus the original image is exactly this line.

For K, the coefficient valuations before scaling are (e,2e). Newton polygon gives one root of valuation e and two of valuation e/2; the first is rational and the two others lie in the ramified cluster. For the rational 2-torsion point of K the standard torsion Kummer coordinate at L is the difference of that rational root and a cluster root. Its L-valuation is e, odd. Minimal rescaling changes it by an even L-valuation, so this class is nonzero and not in the original line. Since K's Kummer image also has dimension 1, the two lines have zero intersection. Hence at EVERY odd old discriminant valuation the common Selmer condition forces the local class to vanish. This is a new concrete change of local conditions even though both curves have the same Galois module. It does not imply that their global Selmer groups intersect trivially, or that their parity difference equals the sum of these local defects alone (the relevant quadratic refinements and other places require care).

## 5. Exact next target and scope

The absolute tame root-number formula for K eliminates the sextic's original eligible-prime parity, replacing it by a restricted e=2 mod4 radical and pure elliptic-division supports. Together with the common cubic algebra, it enables a simultaneous descent study of E and K with rigorously transverse odd-F local lines. The nonzero rational 2-torsion map is not an isogeny, and no equality of absolute signs follows. A global comparison of Selmer images, including units/class groups and all new local conditions, is the next target; a common Galois representation does not determine Selmer parity. The unconditional 2-infinity parity theorem over Q (Dokchitser–Dokchitser, On the BSD quotients modulo squares, arXiv:math/0610290) makes a successful global comparison relevant without assuming BSD. No such comparison or new sign-infinitude proof completed.

Executed SymPy identities, local reduction cycle checks, and 2979 finite-field orbit cases p<300: PASS. See companion script. No independent root-number engine, full CI, or specialized Selmer computation. Independent review pending.
