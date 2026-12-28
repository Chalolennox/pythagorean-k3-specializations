# Joint primary alignment and weighted quotient GRH sieve (2026-12-07)

AI-authored proof given, independent human review pending. Continues PROBLEM_H_GRH_SPARSE_QUOTIENT_DIVISORS, PROBLEM_H_GRH_WEIGHTED_ACCESSIBLE_QUOTIENT_SIEVE and PROBLEM_H_DECOUPLED_PRIMARY_AUXILIARY_POWER_SIEVE. The generic isolated large cyclic prime index is not solved: the old height and single-level GRH bounds do not cover it. New result instead couples the primary alignment to the weighted index bound, including noncoprime division levels. No new numerical execution, no proof of H_pi or H.

## 1. Joint Galois set and orbit bound

Let q=599^h, m>=1, g=gcd(q,m), and a any integer. On good primes p away from fixed bad primes and qm, call a prime aligned accessible if some signed geometric target A in J(F_p) lies in <P>, q|r_p, and A-[a]P belongs to qJ(F_p). In the decoupled hybrid pairs both endpoints are alpha mod q; choose a=alpha mod q. Every hit at an endpoint with q|r_p is then aligned accessible. As before Q_p=J(F_p)/<P>, c_m(Q_p) is the number of surjections Q_p->Z/m.

Consider the joint tuples
 (A,T_q,V_q,f_m,[V_P]_f,[V_A]_f),
where T_q has exact order q, [q]V_q=A-[a]P, f_m:J[m]->Z/m is a primitive functional, [m]V_P=P, [m]V_A=A, and the last two coordinates are classes modulo ker f_m. Cardinality O(q^4 m^4). We prove that the number of G_Q orbits is O(g²), with constants uniform in a,q,m.

Fix A and work over the fixed normal field K containing all targets. The preceding rank-two adelic Kummer openness proof gives an open joint affine image for P,A in ((Zhat²)^2) semidirect GL2(Zhat): its linear projection is open and its intersection with the full translation subgroup contains D*(Zhat²)^2 for fixed D. Thus the index in the full affine group is finite, uniformly over the finitely many A. Choose compatible division origins of P,A, and use their combination for A-[a]P; this models the joint set as a set of torsion vector/functional pairs together with one q-level vector coordinate and two m-level scalar coordinates, on which the full affine group acts. Passing from this full group to the actual open image increases the number of orbits by at most its fixed index.

For the full linear action, the pair (T_q,f_m) has at most g orbits. Away from 599 only the primitive functional occurs, with a single local orbit. At 599 let the respective levels be 599^h and 599^k (k may be zero). Reduce both to the common level g=599^min(h,k). On this level choose T=e1 by transitivity on primitive vectors. The stabilizer is the set of matrices [[1,b],[0,d]] with d a unit. For a primitive functional (x,y), the invariant x=f(T) can have g possible values. If x is a unit, the free b changes y arbitrarily. If x is a nonunit, y is a unit and d can scale it to any prescribed unit (take b=0). Thus there is exactly one orbit per x, at most g orbits. If one level is higher, the principal congruence subgroup at the common level acts transitively on the lifts of the single longer primitive vector or functional, fixing the shorter datum: extend a primitive vector (or covector) to a basis and use a matrix congruent to identity to send one lift to another. If g=1 the two levels are disjoint and CRT gives transitivity. Combine via CRT to obtain the bound.

For each fixed pair (T_q,f_m), the full translation group acts on the remaining three coordinates by increments
 (u_A-a u_P mod q, f_m(u_P mod m), f_m(u_A mod m)).
This image has index g in (Z/q)^2 x (Z/m)^2. Indeed the only constraint on proposed increments (w,s,t) is
 f_g(w mod g) = t-a s mod g,
where f_g is the primitive reduction of f_m. This is necessary, and sufficient: in the shared 599-primary factor choose a basis lifting the primitive f_m so it is the first-coordinate projection, then solve the first coordinates by the compatibility modulo g and CRT for powers, while the second coordinates have no restriction other than their difference w. At other primes the two scalar coordinates can be assigned independently by surjectivity of f_m, and at primes occurring only in q the vector difference can be assigned arbitrarily. The constraint is one surjective scalar modulo g, so the index is g. This argument includes m=1 or g=1. Hence for each linear orbit there are at most g fibre orbits under translations, giving at most g² full affine orbits. Multiplication by the fixed open-image index, summing over signed targets, proves O(g²) actual Galois orbits. This accounts for entanglement at the common level, rather than assuming q and m data are independent.

The orbit point fields have total degree O(q^4 m^4), ramify only outside the fixed good set at primes dividing qm by finite etale division and quotient schemes; the elementary different estimate gives total log discriminant O(q^4 m^4 log²(2qm)). The variable shift a introduces no new ramification because A-[a]P is a section of the proper good elliptic model. All constants uniform.

## 2. Conditional weighted bound

At each aligned accessible prime there are at least phi(q) choices for T_q and q choices for V_q, since the rational q-division fibre is nonempty and contains a translate of a cyclic group of order q. For the same accessible A, each of the c_m(Q_p) characters supplies m² fixed coset pairs by finite-field Kummer theory, as in the previous weighted note. These choices are independent choices of coordinates in the defined set, not statistical independence of Frobenius conditions. Thus there are at least q*phi(q)*m²*c_m(Q_p) fixed tuples. This remains true when m and q share factors; the tuples were not required to satisfy any artificial compatibility condition, and the orbit count already accounts for the distinct orbits. q*phi(q) is a fixed positive constant times q².

Assume GRH for the Dedekind zeta functions of these tuple orbit fields. Grenie-Molteni, Explicit versions of the prime ideal theorem for Dedekind zeta functions under GRH, arXiv:1312.4463v4, Corollary 1.4 on printed p.3 (original PDF page index 2 inspected on this turn, https://arxiv.org/pdf/1312.4463), gives the prime-ideal error O(sqrt Z*(log disc L+[L:Q]log Z)) for (Z,2Z]. Apply it to all orbit fields, with O(g²) main terms and total degree/discriminant as above, then divide by q²m². For q,m<Z obtain
 sum_(Z<p<=2Z, aligned accessible) c_m(Q_p)
 << g² Z/(q² m² log Z) + q² m² sqrt Z log²(2qmZ).
Exclude the fixed bad set; p|qm impossible in the stated range. This is a nonnegative upper bound uniform in a and both levels, not a parity estimate.

For fixed delta<1/6 sum m<=(2Z)^delta. The crucial overlap sum satisfies
 sum_(m>=1) gcd(q,m)²/m² << h+1 << log(2q),
because write m=599^k u with 599 not dividing u: for k<=h the 599 contribution is 1, and for k>h it decays geometrically. Thus on the population with exp Q_p<=p^delta, whose full character sum equals I_p, we get
 sum_(Z<p<=2Z, aligned accessible, exp Q_p<=p^delta) I_p
 << Z log(2q)/(q² log Z) + q² Z^(1/2+3delta) log²(2qZ).
This also covers cyclic Q_p of moderate exponent. No restriction on small/large adjusted order.

## 3. Actual transition consequence

Use the decoupled growing-q construction, q asymp (log N)^beta for fixed 0<beta<1, T=floor(c log N), Y=N log N/(q log log N), m_N >> N/q disjoint hybrid reversals, as in PROBLEM_H_DECOUPLED_PRIMARY_AUXILIARY_POWER_SIEVE. In contrast to fixed q, the growing q lets us beat the aligned ordinary mass. Let B>0 be fixed sufficiently large that B(1/2-3delta)>3beta (also B>beta, to ensure q<Z). Over dyadic bands between (log N)^B and Y use the weighted estimate above; sum divided by Z to get
 sum_( (log N)^B<=p<=Y, q|r_p, endpoint hit, exp Q_p<=p^delta) I_p/p
 << log(2q) log log N/q²
     + q² (log N)^[-B(1/2-3delta)] (log log N)^2
 = o(1/q).
The log-log power in the second term uses the geometric dyadic tail and q polylogarithmic; the strict B inequality beats it. In each band all endpoint hits at the selected pairs with q|r_p satisfy the aligned condition a=alpha mod q and are accessible. An ordinary transition prime costs <=24(N/r_p+1)<<N I_p/p+1 starts, by Hasse. Add pi(Y)=O(N/(q log log N))=o(N/q). Hence the ENTIRE deep-primary ordinary sector with q|r_p, exp Q_p<=p^delta, (log N)^B<=p<=Y costs o(N/q) selected pairs, including low adjusted orders and small quotient indices. It may be discarded from the residual tail before grouping; use incidence, not monotonicity of grouped parity. The controlled high adjusted order prime count from the earlier aligned sieve can also be used in its original range; this result is a weighted rather than purely cardinality extension.

This differs from the previous moderate-exponent result, which handled large I_p or near-linear prime sizes but not all moderate I_p across this range. It is a primary-aligned saving over a long prime interval. For a concrete choice beta=1/2, delta=1/12, B=8, the error exponent gap B*(1/2-3delta)=2>3beta=1.5; pair scale N/sqrt(log N). Constants not evaluated. The small-prime interval p<(log N)^B, shallow primary order, large quotient exponents (including the isolated large cyclic prime-index obstruction), and primes beyond Y remain unresolved. No unconditional full-root nonconstancy or H_pi conclusion. No main or PR83 modification.
