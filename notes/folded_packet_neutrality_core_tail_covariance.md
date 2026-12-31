# Packet neutrality versus joint oscillation: finite cutoff diagnostics and covariance target

2026-12-17. Proof given (AI-derived), independent review pending. Checked PR93 head 3d5d1af491c31fe8f32f06b29108c8ea8a293751, folded_squarefree_largest_prime_packets.md and folded_joint_ordinary_tail.md. This is a finite-model test, not a full-tail estimate. Main and PR83 untouched.

## 1. Exact prime-side scan and packet sampling

Executed local C++17 BSGS scan (code/verify/pr93_packet_cutoff.cpp, ac1c6621609023c73059bf384288d826bbfd01b9). Sieve lists all 78496 primes 5<=p<=1000000; exact orders checked via rP=O and (r/q)P!=O for every prime q|r. For p=3 mod4 tested w_r mod p^2 by modular EDS; all first depths 1 in that class. For p=1 mod4, beta is 1 irrespective of depth; gamma/tau distinguished by half-order point for r=2 mod4. No cutoff on p within the stated range. Does not compute full coefficients at any order without separate complete factorization.

Using numpy default_rng seed17093, 65536 independent samples of each small prime's geometric valuation (probability v>=e is p^-e), common across all cutoffs and q. For each of 42 primes 7<=q<=199 excluding17, calculate the exact packet of the prime-truncated coefficient on these sampled cofactors, with masks gcd(d,85)=1 for rho and gcd(d,510)=1 for kappa. Report weighted average over q with weights 1/q, normalized by their sum. The third column restricts the rho packet to an odd 3-free cofactor (as for the masked kappa); fourth is the XOR failure of the two packets at that common cofactor. These are Monte Carlo estimates for the FINITE prime-truncated spectra, not sampling of actual fully factored EDS terms. Sample distributions for different q share random variables. No asymptotic or statistical independence inference.

cutoff    J_rho   J_kappa    J_rho_odd_3free   J_xor_odd_3free
10000     .52194  .43597     .60719            .29213
100000    .51555  .63962     .65557            .33578
1000000   .55285  .69218     .61472            .40625

At cutoff 1000000, bands q=7..31,37..97,101..199 (7,14,21 primes respectively):
rho .57829,.54897,.47677; kappa .88928,.48354,.39218; xor .37746,.47318,.39094.
Weighted sampled cutoff disagreements for rho, kappa, common odd 3-free rho:
10000->100000: .40046,.29730,.36333;
100000->1000000: .42147,.20506,.24148.
No evidence here of near-neutrality or stability. Finite cutoff and size bias prevent an inference about the actual J_h(q). The xor of packets at the same a is a diagnostic, not the actual three-neighbor sign: the three positions are pairwise coprime and q cannot divide more than one.

Exact counterexample to interpreting these cutoffs: from archived complete order7,14 cores, rho(7)=kappa(7)=0. The masked central packet at q=7 has no smaller admissible primes (2,3,5 excluded), hence its true J_kappa(7)=0. The same holds for rho on the common odd 3-free cofactor. At prime cutoff 1000000 the corresponding packets are identically 1, since the non-T primitive prime 1476087601 of order14 has not entered (the other factors are below the cutoff). This reverses the whole packet exactly, independent of sampling error. At q=11 the complete rho(11)=0,kappa(11)=1 imply a true masked central J_kappa(11)>=6/7, because the only smaller admissible prime is 7 and its absence has probability 6/7. These exact checks show both real cancellations and real nonneutral packets, without an asymptotic claim.

## 2. Direct finite core/shell experiment on the comparison cylinders

Independent local split-cubic scanner used the polynomial-root BSGS algorithm in pr93_companion_cutoff_bsgs.cpp with the substitutions of pr93_split_cubic_clock.py. It reproduces 3831 active primes, 11918 raw hit classes, p<=999983. For every hit on the cells n=163 or463 mod510 up to 10^7, compute actual valuation parity of the sextic modulo p^e using the homogeneous x-coordinate ladder from pr93_split_cubic_clock.py; increase e until the value is nonzero. Not merely raw hit counts. Ordinary Q uses all beta,epsilon,gamma and index digits from section 1 (each extra p^j r_p divisibility toggled). All calculations are finite; no computation of K_n,E_n or global root numbers. Natural empirical frequencies below:
cell       cutoff    count   Qminus   Sminus   mismatch
163         10000    19608   .488474  .784578  .506324
163        100000    19608   .498470  .718329  .499541
163       1000000    19608   .492452  .680692  .509333
463         10000    19607   .488907  .212424  .490182
463        100000    19607   .487173  .281889  .498852
463       1000000    19607   .497730  .315092  .493242

Shell change frequencies dq,ds and covariance of their indicator bits:
163 10k->100k .478070,.113984,+.00023017
163 100k->1m .487046,.078641,-.00076627
463 10k->100k .486663,.113939,+.00029556
463 100k->1m .482226,.075534,-.00051901
Define P=S_old*Q_old, V=(S_new*S_old)*(Q_new*Q_old), signs +/-1. Signed covariances Cov(P,V):
163 10k->100k +.001358
163 100k->1m -.018683
463 10k->100k +.001867
463 100k->1m +.013451
Log-weighted mismatch at this finite N is unstable due to early terms: .367527,.374508,.643757 at A; .509396,.534645,.438193 at B. Reported natural frequencies are descriptive, not proof of limiting frequencies in either measure. At the largest cutoff counted 29043,9311 split-hit incidences respectively, with 56,23 even valuation hits. No independent full arithmetic verification, no full CI.

## 3. A weaker direct oscillation target, not requiring packet convergence

Fix the archived finite split cutoff Y=999983 and ANY fixed finite ordinary prime or folded-order cutoff R; on U let P=S_Y*L*Q_R, V=(S/S_Y)*(Q/Q_R) where L is a fixed 17-free periodic sign. Then PV=S*L*Q. Let E_N denote the average conditional on U intersect [2,N] (natural or normalized logarithmic weights). The archived separation theorem applies to L and -L, and therefore bounds BOTH signs of P below by the global density c=.00193402093678... (liminf). Conditional density is divided by 2/510, so limsup |E_N P|<=a=1-510c=.013649322241... . The same follows in logarithmic density by partial summation. No need to assume existence of limiting averages.

Exact identity:
 E_N(PV)=E_N(P)E_N(V)+Cov_N(P,V).
Thus if eventual equality S=LQ holds on U, then V=P except finitely many n, and
 liminf Cov_N(P,V)>=1-a^2>.9998.
Conversely any uniform asymptotic bound limsup Cov_N(P,V)<=C<1-a yields
 liminf E_N[1_(S!=LQ)] >= (1-a-C)/2 >0.
Even liminf Cov_N(P,V)<1-a would give infinitely many mismatches by a subsequence. A finite model is already almost balanced across both cells, so the full omitted tails would have to achieve near-perfect sign alignment with that fixed core to compensate permanently. This covariance route does not require small individual tail mismatch or convergence of sum_q J_h(q)/q. It is a sufficient condition and an exact necessary alignment property; no such full-tail covariance bound proved. The empirical shell covariance above concerns TWO FINITE cutoffs, not V with unrestricted tails. Cannot pass to the full tail by exchanging limits.

## 4. Reproduction and decision

Local scan and diagnostic Python executed successfully. Archived replay code/verify/pr93_packet_core_shell_diagnostic.py (913ca6ac26defff227c540c96a83a0ac3cbc0426) combines the executed Python portions and calls the archived BSGS split scanner using the existing substitutions, rather than the locally reconstructed equivalent split scanner. Local split scan independently reproduced the archived totals. Run python code/verify/pr93_packet_core_shell_diagnostic.py /tmp/pr93_packets, dependencies numpy, SymPy, g++17. No full combined replay of the repackaged script after commit. Both structured neutrality and oscillatory routes remain open. Because the finite packet rates are substantial and unstable and the joint sign is near balanced, prioritize the full core/tail covariance bound instead of assuming packet convergence. The exact q=7 example forbids claiming that finite cutoffs disprove full packet convergence. No Problem H or positive root-number infinitude conclusion.
