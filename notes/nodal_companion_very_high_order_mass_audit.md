# Actual very-high-order cofactor audit and valuation-sensitive low-order height budget

2026-12-16. Continues da3e172. Owner requests actual elliptic arithmetic of the large-order primes rather than further translations. New exact all-prime finite-prefix audit and a valuation-sensitive aggregate bound for low-order discriminant mass after deleting exceptional maximal hits. No full parity bound; no Problem H closure. Main and PR83 unchanged.

## 1. Exact finite-prefix audit

Use primitive F_n, prime to6 on nP. As already established in section80, p divides the reduced denominator b_j of x(jP) iff r_p divides j, at good p. Thus B_N=product_(j<=N)b_j has exactly the order<=N good-prime support. Repeated gcd stripping from |F_n| produces Q_(n,N), exactly the factor with orders>N, all multiplicities retained. This is an application of the existing extraction, not a new extraction theorem.

Actually ran Python Fraction exact x-only binary ladder, independently crosschecked against full chord addition through24P, and gcd stripping at all 208 indices counting repeated prefix occurrences (16+32+64+96). For each also tested exact nonsquareness by integer square root and computed Jacobi(2uv(v²-u²),Q). Results:
N,nontrivial Q,nonsquare Q, ratio sum(bit_length(Q) with 1 scored0)/sum(bit_length(|F_n|)):
16,15,15,.9974991068238657
32,31,31,.9991123776599472
64,63,63,.9995847114043028
96,95,95,.9997983863773422.
Only n=1 has Q=1 in every prefix. This establishes large arithmetic size and odd valuation support, NOT eligible support parity, asymptotic density, or radical logarithmic size.

Replayed all nine complete nP factorizations in canonical data/factorizations.json: n=2,3,4,5,6,7,8,9,12. Exact product equal to |F_n| for each, and recomputed all 33 eligibility characters, plus order>96 by B_96 nondivisibility. The previously archived primality certifications are reused, not independently repeated this turn. 29 of33 prime entries have order>96, 11 of these eligible; 20 of29 exceed the fixed prime cutoff999983, of which6 eligible. Full sign versus fixed-cutoff sign differs at n=4,6,8,12. This small complete-case sample is not randomly selected, and cannot estimate an asymptotic discrepancy. In particular it is evidence against treating the finite-prime model as a verified approximation of full parity. No factors beyond the existing lists obtained. Exact order-only isolation uses no factorization of F.

## 2. Valuation-sensitive low-order budget

Exclude fixed bad primes 2,3,23. At all other good primes the sextic D has simple roots and the x-coordinate is etale at each target (the ordinate is nonzero, since D is coprime to (1-t)(1+t²)). Let r=r_p and e_r=v_p(b_r)/2 >=1. In any one hit residue h mod r, choose a maximal valuation hit m<=N if nonempty. For any other hit n in that class,
 v_p(F_n) <= e_r + v_p((n-m)/r).
Proof: v_p(F_i)=v_p(t_i-alpha) for the unique simple Hensel root alpha in that reduction class, since the denominator is a unit. Thus min(v_p(F_n),v_p(F_m))<=v_p(t_n-t_m), with min equal to v_p(F_n) by maximality. The x-coordinate difference has the same valuation as the formal parameter of (n-m)P, by translating the smooth point mP and the unit derivative of x. The formal logarithm at good odd p gives v_p(w([k][r]P))=e_r+v_p(k). This is valid for every nonzero integer k, including negative k. The selected maximum itself is not bounded by this argument.

For a cutoff R<=N, delete one maximal hit per nonempty residue for each prime r<=R outside the fixed set. The union E_(N,R) of deleted indices has size <=12 sum_(r<=R) omega(b_r)=O(R³), since log b_r=O(1+r²) and there are at most12 hits per prime. For each p and h, sum the displayed inequality over all other hits. The e_r contribution is O(e_r N/r); the sum of v_p((n-m)/r) is <=2 sum_(j>=1) floor(N/(rp^j)) <=2N/(r(p-1)). Since e_r>=1 and r<=N, this gives O(e_r N/r). Summing with log p weights and over at most12 classes yields
 sum_(n<=N,n notin E) sum_(p>=5,p!=23,r_p<=R) v_p(F_n) log p
 <= C N sum_(r<=R) log b_r/r
 = O(N R²).
This bounds actual powers, not merely distinct-prime radicals. It relies on genuine elliptic formal lifting and simple discriminant targets, not merely the abstract quadratic shared-support envelope. For R=N^(1/3-epsilon), 0<epsilon<1/3, exceptional indices are o(N), and the entire remaining aggregate low-order log mass is o(N²). In particular uniformly over the retained indices the low-order log mass is o(N²). At indices n>=eta N with real parameter in any fixed compact interval avoiding roots of D, canonical height gives log|F_n|=12 hat h(P)n²+O(1), hence the remaining good-prime low-order contribution is negligible in comparison. The excluded prime23 is not claimed bounded by the simple-root argument; it is ineligible for w on this branch. If desired for total log mass, its exceptional deep-valuation locus has vanishing density by the fixed 23-adic nonzero analytic local function on finitely many residue discs: for fixed depth d the density exists, tends to zero as d grows because its zero set is finite. This handles v23(F_n)>=epsilon N² at o(N) incidence for each fixed epsilon>0. The balance construction can discard these exceptional indices with o(N) loss, since vertices are disjoint. This theorem proves that a growing frozen low-order part does not account for the height of F_n; it does NOT control the number or sign of the remaining eligible primes, nor show that r>N rather than merely r>R carries the asymptotic mass.

Actual supplementary replay at N=96: factored ONLY gcd(|F_n|, B_96) (small gcds), classified four distinct good primes other than23, ten nonempty hit residue classes, eight nonmaximal comparisons, all passed. This finite check illustrates the bound; it is not its proof. The initial local audit hardcoded the nine archived prime lists; the archived consolidated script reads those same lists from data/factorizations.json, a minor adaptation not rerun after consolidation.

## 3. A further very-high-order prime-size exclusion

For any function L(N) tending to infinity slowly, e.g. loglog N, put X=N log N/L(N) (if X<N/2 the sector is empty). For r_p>N, Hasse implies p>N/2, and each prime hits at most12 actual indices <=N. Therefore the number of indices affected by ANY such prime with p<=X is <=12 pi(X)=o(N), by the prime number theorem or Chebyshev bound. This enlarges the previously used p>N(loglog N)^2 far threshold for the r>N sector, without assuming a distribution of discrete logarithms. More precisely p<=c N log N gives at most (12c+o(1))N affected indices for fixed c>0. Eligible-only counting could use the earlier qualifying-prime density upper bounds, but is unnecessary for this estimate. The same bound discards o(N) balanced blocks at the growing threshold X because all their vertices are disjoint. It does not remove primes of larger size, and the small-target and short-relation exclusions of section90 can be used in conjunction with it.

The correct residual research target remains a sign-sensitive estimate of the actual very-high-order eligible prime population beyond this threshold, not total logarithmic mass, nonsquareness, or assumed sparsity extrapolated from the fixed prime cutoff. No full CI or independent review. Local audit files order_isolation.csv and known_prime_audit.csv delivered in chat.
