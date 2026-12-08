# GRH weighted accessible quotient sieve and ordinary transition tails (2026-12-07)

AI-authored proof given relying on Serre open image theorem, archived target independence and GRH for the point fields described here. Independent human review pending. Continues PROBLEM_H_FIXED_DEPTH_DYADIC_AUXILIARY_SIEVE. The 1/6 character-order threshold is familiar from earlier signed coverage work; the new use is a nonnegative weighted upper bound restricted to accessible primes and its transfer to ordinary transition incidence in the fixed-depth construction. No proof of H or H_pi; no new numerical execution.

## 1. Uniform rank-two adelic Kummer openness

Let K be a fixed normal field containing all signed sextic targets. Each target A is independent of P by the archived conjugation/nontorsion proof. J is non-CM (j=128). By Serre's theorem the adelic linear image G over K is open in GL2(Zhat). Over the full torsion field K_inf=K(J[torsion]), compatible division sequences of P,A identify their relative Kummer image H with a closed additive subgroup of (Zhat^2)^2, stable under G. We need only finite index, not exact image.

H splits as a product of its primary components: it is a closed submodule over Zhat by closure under integer multiplication, and the primary idempotents separate components. For each ell, the rational span of its ell-component is a G-stable submodule of V_ell^2 (V_ell=T_ell(J) tensor Q_ell); openness of the ell projection implies its linear matrix span is the full matrix algebra. If the span is proper, a nonzero Q_ell-linear combination of the two Kummer cocycles is zero on G_(K_inf). By inflation-restriction it descends to H^1(G,V_ell). This group vanishes: G contains a central scalar with ell-component (1+ell^e)I and all other components identity for sufficiently large e, by adelic openness, and Sah's central element identity kills cohomology by an invertible nonzero scalar over Q_ell. The Kummer injection J(K) tensor Q_ell -> H^1(G_K,V_ell), from finite-level Kummer sequences and Mordell-Weil, contradicts independence. Thus each ell-primary image has finite index.

For all but finitely many odd ell the same proof works mod ell: G contains the supported GL2(Z_ell), in particular the supported central -I; the mod-ell matrix span is full; P,A are independent in J(K)/ell J(K) for all but finitely many ell by Mordell-Weil and their integral independence modulo torsion. A proper translation subspace would contradict the mod-ell Kummer injection since H^1(G,J[ell])=0 by the central scalar -I. Hence the mod-ell image is full, and Nakayama gives the full ell-adic translation module. Combining all primary components gives finite index in (Zhat^2)^2. This argument extends the fixed-primary openness proof in PROBLEM_H_GRH_PRIMARY_ALIGNED_PRIME_IDEAL_SIEVE and does not require a maximal-image certificate, exact entanglement or new saturation computation. All constants may depend on K,J,P,A; use a maximum over the finite collection of A. Independent review of the cohomology argument pending.

## 2. A quotient-fibre Galois set

For m>=1 let f:J[m]->Z/m range over surjective homomorphisms (the target has trivial Galois action), and form tuples
 (A,f,[V_P]_f,[V_A]_f)
where [m]V_P=P, [m]V_A=A and brackets denote classes modulo ker f. There are at most 12*m²*m*m=12m⁴ geometric tuples (m=1 trivial). This is a finite Galois set since conjugating f and its kernel transports the cosets. Over K the linear image has O(1) orbits on primitive functionals, by adelic openness and transitivity of GL2(Z/m) on them. Over K_inf, rank-two Kummer openness gives a subgroup containing D*(Zhat^2)^2 for fixed D; on the two quotient fibres its image contains D*(Z/m)^2, uniformly in f and m. Thus the number of orbits on fibres is <=D². Combining yields O(1) G_Q orbits of tuples, with total degree O(m⁴) for their point fields. They are unramified outside {2,3,23} and primes dividing m: use the finite etale target and division schemes over good primes, the dual finite torsion module with constant target and quotient by the finite etale kernel. Fixed point fields of quotient tuples are subfields of the full division fields; no new ramification is introduced. The elementary different estimate gives sum log discriminants=O(m⁴ log²(2m)), since the number of possible ramified primes is O(log(2m)) and degrees O(m⁴).

Let p be outside these ramified primes and G_p=J(F_p). Write Q_p=G_p/<P>, I_p=|Q_p|, e_p=exp Q_p, and c_m(Q_p) the number of characters of exact order m (equivalently surjective homomorphisms Q_p->Z/m). Finite-field Kummer theory gives G_p/mG_p isomorphic to J[m]/(Frob-1)J[m] (the connecting map is injective, and the sizes agree by finite-group kernel/cokernel counts). Thus each such character corresponds to a primitive Frob-invariant functional f on J[m] that annihilates the division cocycle of P. If A is an accessible rational target then A is in <P>, so the functional also kills the division cocycle of A. All m cosets of each division fibre mod ker f are fixed by Frob: the linear action on the quotient is identity, and the translation is zero. Hence every c_m(Q_p) for each accessible signed target supplies m² fixed tuples, and thus m² degree-one prime ideals in the point fields. We need only one accessible target per p. There may be more fixed tuples at inaccessible primes; for this upper bound they are harmless.

## 3. Nonnegative GRH character bound

Assume GRH for the Dedekind zeta functions of all these point fields. Grenie-Molteni, Explicit versions of the prime ideal theorem for Dedekind zeta functions under GRH, arXiv:1312.4463v4, Corollary 1.4 printed p.3, PDF page index 2 inspected on this turn (https://arxiv.org/pdf/1312.4463), gives uniform error O(sqrt Z (log |disc L|+[L:Q] log Z)) for prime ideals in (Z,2Z]. Count all prime ideals as an upper bound for degree-one ideals, sum over the bounded number of fields, divide by m². For m<Z, outside fixed excluded primes, this yields
 sum_(Z<p<=2Z, accessible) c_m(Q_p)
 << Z/(m² log Z) + m² sqrt Z log²(2mZ).
No signed cancellation, maximal Kummer image, Artin holomorphy or independence of arithmetic primes assumed. For m=1 the same bound follows from Chebyshev. For m<Z the exclusions p|m do not occur in the band.

For any fixed 0<delta<1/6 sum m<=(2Z)^delta. Since I_p=sum_(m|e_p) c_m(Q_p), obtain
 sum_(Z<p<=2Z, accessible,e_p<=p^delta) I_p
 << Z/log Z + Z^(1/2+3delta) log² Z
 << Z/log Z.
All terms are nonnegative, so this upper bound holds despite removing the inaccessible primes and exponent condition inside the sum. This is an upper bound, not an asymptotic for the entire weighted prime distribution.

For a tail R>=16, take L=max(1,floor((R/4)^(1/3))). Since Q_p is generated by at most two elements, c_m(Q_p)<=m², and sum_(m<=L) m²<=L³<=R/4. At I_p>R at least half its character mass is at m>L. Hence
 sum_(Z<p<=2Z, accessible,e_p<=p^delta,I_p>R) I_p
 << Z/(R^(1/3) log Z) + Z^(1/2+3delta) log² Z.
If L>=(2Z)^delta the tail is empty by the same character inequality. Constants uniform in R. The threshold e_p<=p^delta is essential; no claim of an unrestricted weighted index tail. Note I_p<=e_p², but small I alone implies small exponent.

## 4. Transfer to ordinary support transitions, including low adjusted orders

Use the fixed-q hybrid pairs of PROBLEM_H_FIXED_DEPTH_DYADIC_AUXILIARY_SIEVE, m_N>>N, X asymp N, Y=N log N/(q log log N), q fixed. An ordinary support/baseline transition at p affects at most 24(N/r_p+1) starts even ignoring the seed progression. For good p by Hasse 1/r_p=I_p/#J(F_p)<<I_p/p. Thus union incidence over any set of accessible primes <=C(N sum I_p/p + #primes). Retaining grouped parity cancellations can only help, but is not required for this bound.

Fix any B>0 and delta<1/6. Take R=(log log N)^6. For p in [(log N)^B,Y] with e_p<=p^delta and I_p>R, sum the tail bound of section 3 over dyadic bands. The weighted reciprocal mass is
 << R^(-1/3) sum_(bands) 1/log Z + sum_(bands) Z^(-1/2+3delta) log² Z
 << (log log N)/R^(1/3) + o(1) = o(1).
The second sum is a geometric tail times a logarithmic factor, tends to zero because the lower prime boundary tends to infinity. The first sum is O(log log N), by summing over powers of 2. The additive prime-count term pi(Y)=O(N/(q log log N))=o(N). Hence this whole large-index, bounded-quotient-exponent sector contributes o(N) ordinary transition incidences, INCLUDING low adjusted orders. It may be deleted from the grouped low order sum and high order count with error o(N); the grouped mass after deletion need not decrease monotonically, but the union incidence justifies the revised inequality.

In addition all accessible primes with e_p<=p^delta (no restriction on I_p) in the near-linear window [N/(log N)^B,Y] contribute o(N) transitions. Here the non-tail weighted bound in section 3 yields sum I_p/p=O(log log N/log N)+o(1), since there are O(log log N) dyadic bands with log Z asymp log N. This eliminates the entire controlled-exponent sector in the near-linear prime window, regardless of r_p or largest prime factor of r_p. The additive term remains o(N).

These are conditional improvements to the low-order obstruction, not just high-order distinct-prime counting. They leave bounded/small index primes at smaller sizes, large quotient exponents, primes beyond Y and far rare terms uncontrolled. They do not show that the whole grouped transition mass is o(1), nor prove any favorable parity correlation. The full H_pi target remains open. No main or PR83 change.
