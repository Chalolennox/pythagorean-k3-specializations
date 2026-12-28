# Composite detecting divisors and high rough-support deletion (2026-12-07)

AI-authored proof given, independent human review pending. Continues PROBLEM_H_GRH_HARMONIC_EDGE_DELETION, PROBLEM_H_OVERLAPPING_ROUGH_BLOCK_PARITY_EXTENSION and PROBLEM_H_BOUNDED_POLYNOMIAL_PARITY_MATCHING. Uses the archived rank-two affine adelic openness, target independence, uniform Dedekind-zeta GRH prime-ideal bound, and fixed-depth hybrid construction. No new external theorem or numerical execution. This bounds the cardinality of rough supports, not overlap between different supports. No proof of H_pi or H.

## 1. Weighted auxiliary estimate at arbitrary composite level

For a good prime p write r_p=ord(P mod p), Q_p=J(F_p)/<P>, I_p=|Q_p| and c_m(Q_p)=#surjections Q_p->Z/m. Accessible means some signed geometric sextic target A is rational and lies in <P>. Let b,m be arbitrary positive integers less than Z in a band Z<p<=2Z. Exclude the fixed bad primes as usual.

Use the tuple set (A,T_b,f_m,[V_P]_f,[V_A]_f) of the two-scale and harmonic-edge notes. Here T_b has exact order b; f_m:J[m]->Z/m is surjective; [m]V_P=P, [m]V_A=A; the brackets are cosets modulo ker f_m. Cardinality O(b²m⁴), orbit count O(gcd(b,m)). The latter follows by CRT from the previously proved local vector-covector pairing orbit calculation: at each common prime-power level g_l, fixing a primitive vector as e1, the stabilizer acts transitively on primitive covectors with fixed evaluation on e1; the congruence kernel handles lifts of the longer datum. The full translation module is surjective on the two scalar fibres independently. Multiplication by the fixed open affine image index bounds the number of actual orbits, uniformly for arbitrary b,m (no extra constant per prime base from the open image). Sum over the fixed finite target collection. The associated orbit fields have total degree O(b²m⁴) and ramification only in a fixed bad set and at primes dividing bm. The elementary local different estimate gives total log discriminant O(b²m⁴ log²(2bm)).

If b|r_p, there are at least phi(b) rational torsion vectors T_b. For an accessible target A each character counted by c_m gives m² fixed quotient-fibre coset pairs by finite-field Kummer theory. Thus at least phi(b)m²c_m fixed tuples. Apply the same archived uniform prime-ideal GRH estimate to the orbit fields, count degree-one primes by all prime ideals, and divide by the guaranteed multiplicity. This yields
 sum_(p~Z,accessible,b|r_p) c_m(Q_p)
 << gcd(b,m) Z/(phi(b)m² log Z) + (b²/phi(b))*m² sqrt Z log²(2bmZ).
This does not require b to have boundedly many prime factors. The formula is conditional on GRH for these point fields and the archived openness proof. No assumption of independence of prime events.

The elementary divisor identity gcd(b,m)=sum_(d|b,d|m) phi(d) gives
 sum_(m>=1) gcd(b,m)/m² = zeta(2) sum_(d|b) phi(d)/d²
 <= zeta(2) product_(ell|b)(1+1/ell)
 <= zeta(2) b/phi(b).
Indeed the local sum at ell^j is 1+(1-ell^-1)sum_(i=1..j)ell^-i<=1+ell^-1. For fixed 0<delta<1/6 let sigma=1/2-3delta. Sum over m<=(2Z)^delta and use I_p=sum_(m|exp Q_p)c_m(Q_p). Divide by Z to obtain
 sum_(p~Z, accessible,b|r_p,exp Q_p<=p^delta) I_p/p
 << (b/phi(b))²/(b log Z) + (b²/phi(b))* Z^-sigma log² Z.
All m<Z for large Z, b<Z by assumption. This is an upper bound on a nonnegative weighted mass.

Use the fixed-depth hybrid parameters q=599^h fixed, T=floor(c log N), Y=N log N/(q log log N). Fix 0<kappa<sigma/2. For b<=Z^kappa, Z<=Y (up to a fixed dyadic factor), composed only of primes >T, we have omega(b)<=log b/log T and
 log(b/phi(b)) <= 2 sum_(ell|b)1/ell <= 2 log b/(T log T)=O(1/log log N).
Thus the totient ratio is uniformly bounded (indeed tends to one uniformly). This gives the simple bound
 sum I_p/p << 1/(b log Z) + b Z^-sigma log² Z
for all such rough detecting divisors. The sum of the analytic errors over ANY set of distinct b<=Z^kappa is O(Z^(-sigma+2kappa)log² Z), since sum b<=O(Z^(2kappa)). No graph/overlap hypothesis.

## 2. Detect the smallest factors

Let S be any set of prime bases >T, possibly N-dependent, and define Omega_S(r)=sum_(ell in S) v_ell(r), counting multiplicities. In band Z<p<=2Z Hasse gives r_p<=3Z for all sufficiently large Z (enlarge fixed cutoff if needed). Suppose Omega_S(r_p)>=K, and take b to be the product of the k smallest prime factors from S in r_p, counted with multiplicity, where 1<=k<=K. The average of the logs of these first k is at most the average over all such factors. Hence
 b | r_p, Omega(b)=k, b<=r_p^(k/K)<=(3Z)^(k/K).
For K>=ceil(2k/kappa), this is <=Z^kappa for large Z. This detects an event involving potentially very large rough primes with a small composite level in the GRH range. Also r_p>T^K implies p>>T^K. In particular if the event occurs then p>>T. No assumption that the detecting divisor is squarefree.

Let H_S(Z)=sum_(ell in S,ell<=3Z)1/ell. For any real u with 1<u<=T/2, the harmonic weight of all integers b with exactly k prime factors counted with multiplicity, all from S intersect (T,3Z], is bounded by
 sum_(such b) 1/b <= u^-k product_(ell in S,ell<=3Z)(1-u/ell)^-1
 <= exp(u H_S(Z)-k log u + O(u²/T)).
Indeed the first expression is the k-th coefficient of the nonnegative Euler product, majorized by evaluating at u. Since u/ell<=1/2, -log(1-u/ell)<=u/ell+O(u²/ell²), and sum_(ell>T)ell^-2<=O(1/T) even summing integers. The bound includes all repeated factors. Applying section 1 and summing over the distinct detecting divisors b<=Z^kappa yields
 sum_(p~Z,accessible,exp Q_p<=p^delta,Omega_S(r_p)>=ceil(2k/kappa)) I_p/p
 << exp(u H_S(Z)-k log u+O(u²/T))/log Z
    + Z^(-sigma+2kappa)log² Z.
This holds for k,u chosen separately in each band. No disjointness of prime coordinates or supports required. It is a union bound on actual primes; no statistical model.

## 3. Two automatic weighted deletion sectors, with local prime-dependent thresholds

(A) All rough bases. Take S={ell>T}. The elementary prime harmonic upper bound gives H_S(Z)<=C log log(3Z) with absolute C (for instance by summing dyadic prime-count bounds). Set u=2 for large N and k=ceil(C1 log log(3Z)), with fixed C1 large enough that C1 log 2>2C+4. The exponential main factor is O((log Z)^-4). Thus with K=ceil(2k/kappa) the weighted reciprocal mass is
 << (log Z)^-5 + Z^(-sigma+2kappa)log² Z.
Equivalently one can use a sufficiently large fixed constant C2 and remove all primes with Omega_>T(r_p)>=C2 log log p, since this condition implies the bandwise K condition for all large Z. Constants independent of N. This covers arbitrary sizes and multiplicities of individual auxiliary primes, without bounding their maximum in advance. It is the number of factors that forces a moderate detecting divisor.

(B) Any bounded-harmonic set of rough bases. Suppose H_S(Z)<=C_A uniformly for the considered bands, e.g. S={T<ell<=T^A} for fixed A>1, by Chebyshev prime harmonic estimates on dyadic auxiliary bands. More generally S can consist of widely separated intervals with bounded total reciprocal-prime mass. Let g_Z=log log(3Z) and take k=ceil(8 g_Z/log g_Z), u=k/(C_A+1). For sufficiently large Z this has u>1, and u<=T/2 uniformly up to Z<=Y because k=O(log log N) while T asymp log N. The exponent uH_S-k log u+O(u²/T) is at most -4 g_Z for sufficiently large Z: uH_S<=k; log u=log g_Z-log log g_Z+O_A(1); k log u=(8+o(1))g_Z; k=o(g_Z). Thus the same dyadic reciprocal mass bound holds for K=ceil(2k/kappa). In terms of p, all accessible moderate-exponent primes with
 Omega_S(r_p)>=C3 * log log p / log log log p
are controlled, for a sufficiently large fixed C3 (and p large enough for logs positive). For S=(T,T^A] this removes high multiplicity even if all the rough factors are distinct. K constants depend on kappa, and the onset may depend on C_A. The logarithmic margins in the threshold are strict by the chosen constants. This result is not an assertion that all orders have this few factors.

(C) General criterion. For any S and choices k,u satisfying 1<u<=T/2 and u H_S(Z)-k log u+O(u²/T)<=-4 log log(3Z) throughout the bands where the event is nonempty, the same weighted removal works. The bound depends on harmonic weight rather than the spread of auxiliary primes. One may take a fixed larger threshold across all p using g=log log N, but the local versions above are stronger at small p.

## 4. Actual incidence and combination with parity matching

All relevant primes satisfy p>>T by Hasse; in fact p>>T^K. Sum the band estimate over dyadic Z>>T up to Y. The first term is O((log T)^-4) by summing (log Z)^-5 over dyadic Z; the second is O(T^(-sigma+2kappa) log² T) by geometric summation with strict sigma>2kappa. Both tend to zero. Partial end bands only reduce the nonnegative mass. At an ordinary factor there are at most 12 negative classes mod r_p, and at most 12(N/r_p+1)<<NI_p/p+1 affected endpoint indices in [1,N]. Thus the total endpoint incidence of each deletion sector is o(N)+O(pi(Y))=o(N), for fixed q. This applies to any disjoint reversal matching, including the bounded-polynomial or overlapping-block constructions (not necessarily a single shift). If a hybrid includes such factors one may delete them with o(N) pair loss, or if a hybrid omits them one may include them at the same cost. No monotonicity of grouped parity is required. The rare corrections are unchanged.

The consequence is a genuine arithmetic restriction on the remaining rough supports: their cardinality, counted with multiplicity, can be capped at the local log-log thresholds in the moderate-exponent p<=Y population, without imposing the cap as a structural hypothesis. This works even when factors are widely separated, unlike deletion of comparable edges. It does NOT bound the number of blocks, the read degree, or the total harmonic cross-edge weight: a large number of distinct supports of cardinality two can still have unbounded overlap. Large quotient exponents, deep 599 ordinary factors, primes p>Y and the unrestricted tail remain open. No full block decomposition and no favorable residual sign orientation bound.

All new analytic statements conditional on GRH for the tuple orbit fields, and archived arithmetic inputs. No external source newly checked in this turn; no numerical execution; independent review pending. No main, canonical paper or PR83 change.
