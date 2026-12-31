# Growing exceptional baseline absorption for the zero twist (2026-12-16)

Status: Proof given, AI-derived, human review pending. Named inputs: section47.3 normalized-unit lifting law and section47.4 growing rare-hybrid transfer (including section40.4 rank-two accessible-order height estimate); section59.2 David elliptic-logarithm bound and uniform real equidistribution argument; zero_twist_orbit_dyadic_phase.md local reflection and high-clock negative rare-mass bound. This extends the section59 projected constant-character argument to the zero twist's unit-sensitive baselines. No additional finite order scan. No full exceptional population bound, actual sign-infinitude theorem or Problem H conclusion. Main and PR83 unchanged.

## 1. The finite certificates are not exhaustive

The latest head a6b3f078588a96c3eded09c069ff3f88310dd787 includes order-side extension through 520 and target-order certificates through 10. Those cover all prime sizes within the specified finite order ranges only. PR92 TORUS_EXCEPTIONAL_ORDER_CERTIFICATE and TORUS_EXCEPTIONAL_LIFTING_SIMULTANEOUS_DEPTH already give the exact simultaneous depth-two condition and explain the need for a uniform bound. Section59.3 already controls the all-order large-r/small-target sector; no duplication of that result is claimed.

For the zero twist on nP write W(Z_n)=G_n K_n L23(n) prod_(p>=5,p!=23) A_p(n) H_p(n) as in section47 and the dyadic-phase note. Here G is the real sign, K the wild factor, A_p the exceptional baseline and H_p the summable rare correction. At a simple-root disk h mod r_p, let s=v_p(formal parameter([r_p]P)) and e0=v_p(D(t_h)). Split A_p=A_p^c A_p^u:
* If e0<s, the baseline is a constant sign on this hit disk and goes into A_p^c.
* If e0>=s and s even, the baseline on the first normalized unit layer j=0 goes into A_p^u, and is +1 on j>=1.
* All other disks have both baseline factors +1.
The normalized unit in the second case depends on (n-h)/r_p modulo p, so A_p^u has period dividing r_p p, whereas A_p^c has period dividing r_p. Both are trivial at regular primes. This is the essential difference from section59's constant-character mask: simply declaring all zero-twist baselines periodic modulo r_p would be incorrect. The split retains the actual signs, not merely the support of possible exceptions.

## 2. Unbounded smooth-order and unit-sensitive cutoff

For sufficiently large N put
    T0=floor(log N/(log log N)^4),
    S0=floor(sqrt(log N)/(log log N)^2),
    L=lcm(1,...,max(1,T0)).
Include A_p^c whenever r_p|L. Include A_p^u whenever r_p p|L or r_p<=S0. There is no upper bound on p in either sector. The included set of nontrivial factors is finite for each N: r_p|L implies that p divides the denominator of x([L]P), and similarly for the second sector since S0<=T0. In particular every constant baseline with smooth order (largest prime power dividing r_p <= T0) is included even when r_p greatly exceeds T0. Every unit-sensitive baseline with r_p<=S0 is included regardless of prime magnitude.

Let P(S0) denote the finite set of accessible primes with r_p<=S0, excluding 2,3,23. By the archived rank-two height estimate sum_(p in P(S0)) log p << S0^2. The entire growing baseline product has a period dividing
    M_N=L * prod_(p in P(S0)) p.
Indeed all r_p<=S0 divide L, and the extra p supplies the unit digit. By the elementary Chebyshev estimate for log L and the accessible-order estimate,
    log M_N = O(T0+S0^2) = O(log N/(log log N)^4).
Hence log(3M_N)*(log log(10M_N))^3=o(log N). These bounds also apply to any subproduct or any splitting of a factor into its even- and odd-index restrictions when r_p is even. All constants may depend on the fixed J,P and targets. No attempt is made to compute or factor the potentially huge modulus.

## 3. Uniform real-local transfer even with no limiting baseline distribution

Let A_N be ANY selected product of the preceding factors, possibly varying with N. Let Q_N be the growing rare hybrid of section47.4, including the complete L23, and let Q be its profinite limiting product. Define
    H_N(n)=G_n K_n A_N(n) Q_N(n).
The rare product comparison of section47.4 remains valid after multiplying by A_N: the discrepancy event is unchanged by a common sign multiplier. For any fixed finite rare cutoff B, approximate K times the finite rare product by a periodic sign of fixed modulus L_B, with arbitrarily small Haar and actual natural-density discrepancy (valuation-boundary points are null). Multiplying by A_N does not enlarge the discrepancy.

For that periodic approximation the combined modulus divides M_N L_B. The count of integers n<=N in each residue differs from N/(M_N L_B) by at most one, giving an error O(M_N L_B/N)=o(1) in the average. David's bound (section59.2) gives, for fixed nonzero integer Fourier mode k and L'=M_N L_B,
    ||k L' theta|| >= exp[-C log(3|k|L') (log log(10|k|L'))^3].
The geometric-series bound on each residue class is O(L'/(N||k L' theta||))=N^(-1+o(1)), uniformly in the residue. Fixed trigonometric upper/lower approximations to the finite-arc real sign G show that G is Haar-equidistributed uniformly on these residue classes, even though the multiplier is changing. This yields uniform factorization of the real mean from the local mean for the periodic approximation. First let N->infinity, then take the periodic approximation error to zero and the fixed rare cutoff to infinity, using the section47.4 actual-integer discrepancy bound and the summable rare Haar masses. The resulting precise assertion is
    (1/N) sum_(n<=N) H_N(n)
      = (2 alpha-1) integral_(Zhat) K A_N Q dmu + o(1),
    alpha=mu_real(G=+1), .386<alpha<.387.
No assumption of convergence, summability or statistical independence of A_N is needed. The displayed o(1) is uniform over the allowed choices of A_N. It does not assert a limit of the integral.

In particular, if we include ALL growing baseline factors of section2, both hybrid signs have lower natural density at least min(alpha,1-alpha)>.386. This extends section47's fixed-baseline cutoff and section59's constant-character smooth cutoff to the unit-sensitive zero twist, without an exceptional-prime summability hypothesis.

## 4. Retain the stronger phase-compatible margin

Use the dyadic involution of zero_twist_orbit_dyadic_phase.md on odd indices: it changes only the 2-primary index coordinate, preserves n mod8, and reverses K. A_p^c and A_p^u are invariant there whenever 16 does not divide r_p (since p is odd). For 16|r_p, retain the selected factor on EVEN indices and replace it by +1 on odd indices. This restriction still has the same period bound because r_p is even. Let A_N^pc be the product of all selected factors treated this way. It is invariant under the involution on odd indices; its signs on the even half may be arbitrary.

Factor Q=Q_low Q_high, with Q_low containing L23 and rare factors with 16 not dividing r_p, and Q_high the remaining rare factors. Q_low is invariant under the involution on the odd half, first for finite products and then almost everywhere by summability and measure preservation. Consequently
    integral_(odd) K A_N^pc Q_low dmu = 0.
The high-clock negative rare mass on odd indices is at most M_high<.043352 by the prior note. Thus
    |integral_(odd) K A_N^pc Q dmu| <= 2 M_high,
    |integral_(even) K A_N^pc Q dmu| <= 1/2.
Using section3,
    liminf_N (1/N) #{n<=N:H_N^pc(n)=sigma}
       >= (1-(1-2 alpha)*(1/2+2 M_high))/2
       > .433115744 > .433
for EITHER sigma=+1,-1, with the conservative arithmetic .386<alpha and M_high<.043352. The earlier one-sided negative hybrid bias is NOT asserted after arbitrary baseline absorption, since the even-half signs may now be changed.

Thus one can include an unbounded family of exceptional baselines (including normalized-unit factors) without losing the 43.3 percent sufficient discrepancy threshold. This is a stronger scope statement than the earlier fixed-baseline bound, not a stronger numerical bound or a theorem for the full signs.

## 5. What is still required for exhaustiveness

For the phase-compatible enlarged hybrid the omitted negative product has three possible sources:
1. Constant baselines in orders r_p not dividing L, or unit-sensitive baselines with r_p>S0 and r_p p not dividing L.
2. Odd-index restrictions of high-clock baselines with 16|r_p (including those otherwise selected in section2).
3. Rare corrections in the high-high sector of section47.4, p>Y(N) and r_p>T_rare(N).
The fixed neutral baselines, including the archived finite order and target-order exclusions, cannot contribute. The large-r/small-target actual-index sector in section59.3 can also be applied to the support of either baseline kind, since its proof uses only the necessary simultaneous depth condition and counts whole hit disks. If all selected baselines, including high-clock odd restrictions, are included, source2 disappears but the uniform sufficient threshold drops to .386.

If the liminf of the omitted negative PRODUCT incidence for the phase-compatible hybrid is <.433, both actual zero-twist signs have positive upper density; if limsup <.433, both have positive lower density. This follows by subtraction from the two lower bounds in section4. No such incidence bound has been established. The growing cutoffs are unbounded, but they do not cover all possible orders or control the generic simultaneous exceptional-square sector. In particular they do not justify interchanging the unbounded prime product with integer averaging. Nor does this prove positive root-number infinitude for E alone.

Observed arithmetic replay: exact Python Fraction calculation (1-(1-2*386/1000)*(1/2+2*43352/10^6))/2=13534867/31250000=.433115744. No new prime scan, local root-number engine, or full CI run. Independent review pending.
