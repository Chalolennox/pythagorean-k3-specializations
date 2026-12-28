# Weighted auxiliary torsion sieve and two-scale period budget (2026-12-07)

AI-authored proof given, independent human review pending. Continues PROBLEM_H_GRH_JOINT_PRIMARY_QUOTIENT_SIEVE and PROBLEM_H_DECOUPLED_PRIMARY_AUXILIARY_POWER_SIEVE. Uses the archived rank-two adelic Kummer openness and uniform Dedekind-zeta GRH point-field estimate. No new external theorem or numerical execution. No proof of H_pi or H.

## 1. Weighted auxiliary torsion without index alignment

Let b=ell^k be any prime power, ell arbitrary, m>=1, g=gcd(b,m). At a good prime p in Z<p<=2Z write r_p=ord(P mod p), Q_p=J(F_p)/<P>, I_p=|Q_p| and c_m(Q_p)=#surjections Q_p->Z/m. Assume b,m<Z, so no p in this band divides bm. Call p accessible when a signed rational sextic target A is in <P>.

Take the finite Galois set of tuples (A,T_b,f_m,[V_P]_f,[V_A]_f), where T_b has exact order b, f_m:J[m]->Z/m is primitive, [m]V_P=P, [m]V_A=A, and brackets denote cosets mod ker f_m. This is the joint set in the previous note without the shifted b-division point. Its size is O(b²m⁴). Its number of orbits is O(g): over the fixed normal field K of all targets, the joint affine image for P,A is of bounded index in the full adelic affine group by the previous openness proof. In the full group, linear orbits of (T_b,f_m) are determined by f_g(T_g) at the common prime-power level g. Explicitly at the common level choose the primitive vector e1; its stabilizer [[1,c],[0,d]] with d a unit acts transitively on primitive covectors (x,y) with fixed x (if x is a unit choose c freely, otherwise y is a unit and can scale by d). At the longer level the congruence kernel acts transitively on lifts of the longer single primitive datum; this follows by completing a primitive vector or covector to a basis, and adjusting by a matrix congruent to identity at the shorter level. CRT handles all disjoint primary levels. Thus at most g linear orbits. In contrast to the previous aligned sieve, the two scalar translation coordinates have no common-level constraint: the full translation group maps onto both scalar fibres, independently, by primitivity of f_m. Hence no additional factor g is needed for translation orbits. Restricting to the actual open group multiplies orbit count by at most its fixed index. Take the maximum over the fixed finite set of targets.

The associated point fields have total degree O(b²m⁴); they ramify only at the fixed bad set and primes dividing bm, so total log discriminant O(b²m⁴ log²(2bm)) by the archived local different estimate. At an accessible p with b|r_p, the rational group contains at least phi(b)>=b/2 torsion points of exact order b. For a fixed accessible A every character counted by c_m gives a Frobenius-invariant primitive functional and both complete scalar division fibres fixed (m² choices) by finite-field Kummer theory, as previously proved. Thus at least phi(b)*m²*c_m fixed tuples. Applying the archived uniform GRH prime ideal count (Grenie-Molteni Corollary 1.4) to all orbit fields and dividing by this multiplicity gives
 sum_(Z<p<=2Z, accessible,b|r_p) c_m(Q_p)
 << g Z/(b m² log Z)+ b m² sqrt Z log²(2bmZ).
Here the sum excludes finitely many fixed bad primes. The assertion is conditional on GRH for these fields. No independent maximal-image assumption or statistical independence of Frobenius conditions is used.

For b=ell^k, the sum over m>=1 of gcd(b,m)/m² is uniformly bounded: write m=ell^j u, ell not dividing u, then the ell factor is ell^(min(j,k)-2j)<=ell^-j and the remaining u-sum <=zeta(2). Thus for any fixed delta<1/6, summing m<=(2Z)^delta (for sufficiently large Z, <Z) gives
 sum_(Z<p<=2Z, accessible,b|r_p, exp Q_p<=p^delta) I_p
 << Z/(b log Z)+b Z^(1/2+3delta) log²(2bZ).
Uniform in b<Z. Denote sigma=1/2-3delta>0. No restriction on adjusted orders or smoothness of the quotient is required apart from the exponent cap.

## 2. Two-scale frozen period: remove all excessive small-base powers

Use the decoupled growing q construction, q=599^h asymp (log N)^beta, 0<beta<1, T=floor(c log N), Y=N log N/(q log log N), with frozen modulus
 M_0=q * product_(ell<=T prime,ell!=599) ell^floor(C log T/log ell).
Here C can be any sufficiently large FIXED constant; choose c small enough for the period cost O_C(T) to keep the full approximation modulus <=sqrt N. The proof of m_N>>N/q disjoint hybrid reversal pairs remains unchanged (all its error estimates and small-prime freezing work for C>=4).

The ordinary tail has a population with some ell<=T, ell!=599 and ell^(v_ell(r_p))>T^C. Hasse implies p>>T^C. Instead of detecting the first power above T^C (too large for the GRH error at the lower boundary), define b_ell as the first power of ell strictly above T². Then T²<b_ell<=T³, and it divides r_p whenever the displayed excessive-power condition holds, for C>=3. Thus on every contributing dyadic band Z>>T^C we may use section 1 at b_ell<Z, sum over ell<=T and divide by Z:
 sum_(p in band, accessible, exp Q_p<=p^delta, excessive small-base power) I_p/p
 << 1/(T log T log Z) + T^4 Z^(-sigma) log²(2T³ Z).
Here sum 1/b_ell<=pi(T)/T² and sum b_ell<=pi(T)T³<=T⁴. Summing dyadic bands up to Y gives
 << log log N/(T log T) + T^(4-C sigma) log² T
 = o(1/q)
provided C sigma>4+beta, since T asymp log N and q asymp T^beta. Constants from Hasse change the initial Z cutoff by at most a fixed factor. The lower prime bound is automatic, not an extra restriction: no excessive-power prime can occur at smaller p.

Ordinary support/baseline transition at p affects <=24(N/r_p+1)<<NI_p/p+1 starts, irrespective of adjusted order. The additive prime-count term pi(Y)=o(N/q). Therefore all these moderate-exponent excessive small-base-power ordinary transitions at p<=Y cost o(N/q) pairs, regardless of whether the whole order is smooth, and regardless of the 599-primary depth. This extends the previous auxiliary GRH sieve (which used unweighted counts and controlled high adjusted orders only). In particular in the shallow-primary sector v_599(r_p)<=h, every T-smooth ordinary order is now either frozen exactly or, for exp Q_p<=p^delta and p<=Y, part of a negligible incidence population. No claim for large quotient exponents. This result requires two different power thresholds T² for detection and T^C for freezing.

Concrete parameters beta=1/2, delta=1/12, sigma=1/4, C=24 satisfy C sigma=6>4.5. The new frozen-period cost stays O_C(log N) with c chosen correspondingly smaller. No value of c is evaluated. The deeply primary aligned moderate-exponent sector from the preceding joint sieve is still available in its stated range, since its proof did not depend on C except through the valid hybrid construction.

## 3. Repeated large auxiliary prime factors

In a prime band Z<p<=2Z consider an order r_p with ell²|r_p for some prime T<ell<=Z^kappa, where kappa>0 is fixed and 3kappa<sigma. Use b=ell² in section 1. Sum over ell: sum_(ell>T) ell^-2 <<1/(T log T) by the prime-count bound; sum_(ell<=Z^kappa) ell²<<Z^(3kappa), by summing even over all integers. Since 2kappa<1, b<Z in large bands. Thus the weighted reciprocal incidence bound for accessible primes with moderate quotient exponent and such a repeated auxiliary factor is
 sum I_p/p << 1/(T log T log Z)+Z^(-sigma+3kappa) log² Z.
Over dyadic bands from (log N)^B to Y the sum is o(1/q) if B(sigma-3kappa)>beta; proof is the same harmonic sum and geometric tail as above. The +1 per prime costs pi(Y)=o(N/q), so these repeated-rough-factor ordinary transitions also affect o(N/q) hybrid pairs, including low adjusted orders. They need not have smooth quotient index. For beta=1/2, delta=1/12, kappa=1/24, B=8, the margin is 8*(1/4-1/8)=1>1/2. The upper auxiliary prime bound is p^kappa up to dyadic constants; formulation uses Z exactly. No claim for all repeated large factors or smaller prime bands.

## 4. Scope

The new result addresses shallow-primary moderate-exponent smooth reduction orders and a repeated-rough-order sector, not the generic isolated large prime quotient index from the prior note. The remaining shallow-primary moderate-exponent ordinary orders at p<=Y must have a prime divisor >T to escape exact freezing/negligible smooth incidence. In bands (log N)^B<=Z<=Y one may also remove the repeated-auxiliary population specified in section 3. This still leaves orders with large squarefree factors, deep primary at small p, large quotient exponents and p>Y, including the far rare tail. Removing sectors in the actual pair inequality is justified by incidence, not by monotone decrease of grouped parity masses. No estimate of the full residual parity or H_pi. No main or PR83 change.
