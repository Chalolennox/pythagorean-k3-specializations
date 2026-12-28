# Exact weighted torus neutrality and arbitrary-cutoff even-power escape (2026-12-06)

AI-authored deduction, independent mathematical review pending. Continues MIXED_NORM_ONE_TORUS_ELIGIBILITY and MIXED_NORM_ONE_PERMANENT_NONNEUTRALITY. Uses canonical Appendix B/F.53 and archived PRESCRIBED_VALUATIONS_RESIDUAL_PARITY (599-adic lift). No assumption about H and no proof of eventual distinct-product neutrality or nonneutrality.

## 1. The weighted product is identically neutral

For primitive t_n=u_n/v_n=1-x(nP), let F_n=v_n^6 D(t_n) signed and N_n=|F_n|, with D=t^6-30t^4-24t²-1. On nP, N_n prime to 6, and chi_p=(2t_n(1-t_n²)/p)=(-6t_n/p) at all p|N_n, including 23. Let k_p=(3/p)chi_p be the quadratic character of the mixed norm-one element U, e_p=v_p(N_n). The canonical reciprocity law gives product chi_p^e_p=epsilon_n=(+,+,-,-,-,+) on residues 0..5 for n>=2.

Nonsingular reduction at 2 has order two and P is its nonidentity element. Thus n even has v_n even and u_n odd; n odd has v_n odd and u_n even (indeed x(nP) is an odd unit square). Substitution gives F_n=1 mod4 for even n, -1 mod4 for odd n. Good reduction at 3 gives order 3 for P; at 3|n, v_n divisible by 3 and u_n a unit, otherwise u_n ≡ 0 mod3. Hence F_n=1 mod3 for 3|n, -1 otherwise. In particular, F_n is prime to 6. For any positive integer N prime to 6, (3/N) equals +1 for N=±1 mod12 and -1 for N=±5 mod12, unchanged under sign reversal of the argument. Applying the preceding congruences yields (3/N_n)=epsilon_n, exactly.

Therefore
    product_(p|N_n) k_p^e_p = (3/N_n)*epsilon_n = 1.
Equivalently (-2u_n v_n/N_n)=1, since k_p=(-2t_n/p).
No squarefree assumption. The first identity uses the previous local simplification and the proved canonical reciprocity law, not a new prime scan.

## 2. Distinct-product neutrality is entirely an even-valuation problem

Put K_n=product_(p|N_n) k_p. Cancelling the weighted product gives
    K_n=product_(p|N_n, e_p even) k_p
       =(-1)^#{p|N_n : e_p positive even, k_p=-1}.
Thus every squarefree N_n has K_n=+1, but an even-valuation hit can obstruct distinct-product neutrality. Positive even means 2,4,..., not arbitrary valuation >=2. The decomposition W_n=C_n K_n with C_n=product_(p|N_n)(-(3/p)) is unchanged; C_n is a changing support product even though its radicand is constant. Its weighted version is lambda(N_n)*epsilon_n. Neither weighted neutrality nor hypothetical distinct neutrality proves a negative constant W.

## 3. Conditional escape of even valuations past every cutoff

The archived 599-adic certificate gives p0=599, r0=306, seed 9P, chi_599=-1 and arbitrary exact valuation e>=1 in its index disk, via a simple root and a formal parameter of exact valuation one. Since 599=11 mod12, (3/599)=+1 and k_599=-1. Let alpha be its compatible 599-adic root index in n=9 mod306. For every finite Y>=599 write A=max(1,max_(p<=Y,p>=5,p!=599) v_599(r_p)). Choose a positive seed m satisfying n=9 mod the prime-to-599 part of lcm(6,r0,{r_p:p<=Y,p>=5}), and m=alpha mod599^A. More explicitly, impose m ≡ alpha mod 599^(A+1) together with the stated prime-to-599 congruence; CRT gives positive representatives. The simple-root depth law gives valuation at least A+1. To ensure a finite exact valuation, choose a residue at the next 599-adic digit different from that of alpha. For p!=599 up to Y freeze v_p(N_m)=f_p and the hit character by imposing n=m mod r_p*p^(f_p+1), by good reduction and the formal group. This conservative extra digit preserves exact valuation: the formal parameter of the difference is divisible by p^(f_p+1), so the integral local sextic value agrees modulo p^(f_p+1) at a hit; nonhits are preserved by reduction. For p != 599, v_599(r_p*p^(f_p+1)) = v_599(r_p) <= A; also 599 divides neither 6 nor r0=306. Thus the lcm of these moduli and 6,r0 has 599-adic exponent at most A. Consequently each prescribed exact e>=A+1 at 599 is compatible by CRT with the frozen observations at every other p<=Y, since their 599-primary components agree at the required depth. This supplies a positive-density arithmetic progression for each such e. No uniform density in Y is asserted.

Let d count the frozen p!=599 with f_p positive even and k_p=-1. On the progression the small-prime correction is (-1)^(d+1_(e even)). Choose e of either parity arbitrarily large to prescribe either sign. In particular prescribe the small-prime correction -1. Then at every index in that progression one of the following holds: K_n=-1, or some prime p>Y has positive even valuation and k_p=-1 (indeed an odd number of such primes if K_n=+1).

If K_n=+1 eventually, then for each Y and arbitrary sufficiently high prescribed valuation at 599 of the appropriate parity, every sufficiently large index in this progression must have such an escaping prime p>Y. This implication, conditional on eventual constancy of K_n, does not require knowing the parity of the other frozen support, unlike earlier distinct-eligible support constructions, because switching the valuation parity at 599 changes the correction sign while leaving its distinct hit unchanged. The same escape conclusion holds for eventual K_n=-1 by choosing the small correction +1. No claim that the set of square-divisor tails has small enough density to contradict the constructed progressions. The missing input is a bound on high-prime even-valuation hits *on these specific congruence classes*, strong enough to leave some indices without them. A global density-zero theorem for this escape set for sufficiently large fixed Y would also suffice, but no such theorem is established here.

This is not a proof of variation of K_n; arbitrary finite local patterns and the known Jacobi law allow compensation in the remaining even-valuation support. No new Magma execution, factorization, or numerical audit; all new results follow from congruences and the archived formal-group lifting proof. Main and PR83 unchanged.

## 4. Quantitative density threshold (Proof given, relying on the cited inputs)

AI-authored clarification; no independent human review. Let L be the lcm of the frozen moduli and 6,r0, and write L=599^a L' with gcd(L',599)=1. For a prescribed exact depth e>=A+1, the simple-root disk has 598 admissible residue classes modulo 599^(e+1), all compatible with the frozen 599-primary component. CRT therefore gives a union C_e of 598 classes modulo L' * 599^(e+1), of natural density delta_e=598/(L' * 599^(e+1)). Here depth is normalized as in the cited 599 certificate. The other frozen observations are constant on C_e.

Define B_Y to be the set of indices with at least one p>Y of positive even valuation and k_p=-1. If K is eventually constant with sign sigma, choose e of the parity giving small correction -sigma. Then C_e minus a finite set is contained in B_Y. Consequently the lower natural density of B_Y is at least delta_e, and its relative density on C_e is one. Either an upper natural density strictly below delta_e or a relative upper density strictly below one on C_e contradicts eventual constancy. A global estimate tending to zero as Y tends to infinity is not sufficient by itself: delta_e depends on Y and can tend to zero faster. This is a quantitative formulation of the remaining obstacle, not a new bound on B_Y. No numerical computation or independent verification of the cited lifting input is claimed.
