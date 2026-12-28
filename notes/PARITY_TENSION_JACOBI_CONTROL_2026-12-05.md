# Source of the parity-correlation tension: prime bands and Jacobi control (2026-12-05)

AI-authored, no human review. Follow-up to MODULAR_PARITY_DYNAMICS_2026-12-05.md and PROBLEM_H_FOURIER_TAILS_2026-12-01.md. Only the original nP branch. The purpose is to explain the tension, not to infer a contradiction from finite-cutoff statistics.

## Definitions and independent-prime model

J:y²=x³−2x²+2x, P=(1,1), t_n=1−x(nP), F_n the signed primitive sextic value. Use e_B(n) and g_B(n)=e_B(n−1)+e_B(n+1) mod 2 from the preceding note. A_B(n)=(-1)^g_B(n). Write S_p for eligible index classes mod r_p=ord(P mod p), c_p=|S_p|/r_p. By the existing gap-two disjointness theorem F.57(f), the single-prime mean forcing sign is 1−4c_p exactly. Under a model treating prime contributions as mutually independent, the product prediction is C_ind(B)=prod_{p<=B}(1−4c_p). The independent one-state sign mean is prod(1−2c_p). For all active primes in this experiment c_p<1/4; the expansion log C_ind=−4 sum c_p−8 sum c_p²−... then applies. The model is not a theorem about independence, divergence of the sum, or limiting correlation.

For a new band (B1,B2] define Z=A_B1 A_B2; the identity A_B2=A_B1 Z holds pointwise. Thus C_B2=C_B1 E Z+cov(A_B1,Z) exactly on the same observation window. This distinguishes the observed decay (new approximately decorrelated sparse contributions) from the missing-tail issue. Under H^- (eventual W=-1), the full omitted forcing equals A_B pointwise on the late tail, so its covariance with A_B is 1−(E A_B)^2 and Pearson correlation is +1 when the variance is nonzero. A finite-window numerical requirement assumes H^- holds throughout that window, not that its onset is known.

## Experiment 1: numerical model and prime bands

Run from repository root:
python code/verify/parity_tension_diagnostics.py --bound 200000 --n 1000000
Dependencies NumPy, SymPy and existing modular_parity_dynamics.py. All stats below use centres 1000..999999 (999000 centres), with states up to 1000000. No large orbit integers factored. Full original stdout in notes/data/pr92_parity_tension_diagnostics_output.txt.

B | C actual | C independent model | Pearson corr(previous forcing, new band)
---:|---:|---:|---:
100 | .589745746 | .589743590 | undefined (constant previous forcing)
1000 | .319715716 | .332443174 | -.015387096
10000 | .211923924 | .213783540 | .008487441
20000 | .179771772 | .178657538 | .004987471
50000 | .153357357 | .147029521 | .009760136
100000 | .136668669 | .131216514 | -.000363767
200000 | .121893894 | .117148107 | -.000266814

At B=200000: 1191 active primes; sum c_p=.498380844; sum c_p²=.014339031; observed state mean .362480480 vs model .357316073; gap-two covariance of the two state signs -.009498205. Required observed/omitted forcing covariance under H^- on this window is approximately .985142. Near agreement of independent model and actual data is empirical, not a bound on unseen prime bands or higher-order dependencies.

## Fixed-prime diagnostic

For p=83, r=39, S_83={12,16,23,27}; gap-two forcing support U={11,13,15,17,22,24,26,28} mod39. Under H^- all other primes' full forcing bits must equal 1_U eventually. The conditional difference E[other forcing bit|U]−E[other forcing bit|not U] must tend to 1. Any liminf strictly below 1 suffices for H. This is a localized reformulation, not a new independence theorem.

Other observed primes through 200000: conditional forcing-one frequencies .39742926576941473 inside U and .396855220771763 outside U; difference .0005740449976517348. Hence IF full forcing vanishes throughout this window, required omitted-band frequencies .60257073423058527 inside and .396855220771763 outside. Exact finite CRT independence applies to the periodic contributions of orders coprime to 39, in the complete-period natural density limit (not exactly on this finite interval). Counts excluding 83 by gcd(r_p,39)=1,3,13,39: 736,370,59,25. Full subgroup diagnostics in the log. No bound on the actual omitted discrepancy.

## Why finite CRT and tiny densities alone cannot suffice

Abstract example (not an elliptic-curve construction). Begin with a bit supported on n=±2 mod8, whose gap-two forcing has mean sign zero. Process n=2,3,... in order. If its current bit is zero, introduce a new bit supported on m=±n mod q_n, with a distinct prime q_n>2n+3, different from 2 and previous periods. Earlier positive indices are unchanged, each new bit is periodic and symmetric, and the sum is pointwise locally finite on positive integers. The q_n may be arbitrarily large, so the total periodic densities of the new bits may be summable and arbitrarily small. Every finite product of forcing signs has mean zero by CRT (base mean zero), but the pointwise full bit equals one at every n>=2, hence full forcing eventually vanishes. This exhibits noncommutation of the cutoff and index limits even for sparse symmetric periodic supports, and does not claim that such supports arise from actual elliptic reductions.

## Experiment 2: genuine reciprocity control on this curve

The already proved F.53/F.56 law on nP for n>=2 is eps_n=(g_n/|F_n|) with g_n=2u_n v_n(v_n²−u_n²), for t_n=u_n/v_n in lowest terms. Equivalently eps_n=prod_{p|F_n, chi_p=-1} (-1)^v_p(F_n) since F_n is prime to 6. It is +1 for n=0,1,5 mod6 and −1 otherwise. Here g_n in the Jacobi numerator is distinct from the gap-two forcing bit g_B(n). Define J_B(n) as the same product over p<=B. Then full gap-two sign K_n=eps_(n−1)eps_(n+1) is +1 if 3|n and −1 otherwise (n>=3), so its full mean is −1/3. The omitted forcing sign is K_n J_B(n−1)J_B(n+1) exactly, deduced from the known full law, not by factoring omitted primes.

Run:
python code/verify/jacobi_parity_control.py --bound 200000 --n 1000000

Find accessible ineligible points using the same finite-field root and order computation, with chi_p=-1 and the necessary two square-class conditions. Each hit class h mod r contributes one valuation parity bit initially. Modulo p², for h+kr the sextic quotient D(t_(h+kr))/p is affine in k modulo p: translation by rP in the formal kernel modulo p² is linear in k to first order and t is regular at the reduction point. Thus the code identifies all second-valuation hits in that class using the slope from h and h+r, checking h+2r as well; handles constant nonzero and constant zero slopes separately. The higher valuations at every such hit are tested individually with modular division-polynomial recursion, toggling for every further valuation. This computes truncated valuation parity without factoring large integers. No uniform bound on valuations asserted. The script's local lifting argument still needs independent mathematical review.

B | partial Jacobi state mean | partial gap-two correlation | full gap-two correlation (proved)
---:|---:|---:|---:
100 | .616663430 | .233325325 | -1/3
1000 | .543108022 | .217971972 | -1/3
10000 | .382916150 | .100848849 | -1/3
20000 | .351498796 | .079047047 | -1/3
50000 | .318990352 | .064424424 | -1/3
100000 | .300862261 | .057897898 | -1/3
200000 | .285110540 | .052148148 | -1/3

Final cutoff: 1144 active ineligible primes, 8960 prime-index incidences of valuation >=2, 378 of valuation >=3, counted over the evolved index range 1..1000000 (not just the reporting window). Inferred omitted gap-two mean -.009925926; covariance of observed and inferred omitted forcing signs -.332815715. These two latter quantities use the known complete period law. All partial data are finite-cutoff results; monotone observed decrease at these checkpoints is not a proof of convergence to zero. Full Jacobi correlation is exact on the reported window because 999000 is divisible by 3. Full stdout notes/data/pr92_jacobi_parity_control_output.txt.

## Interpretation

The independent-model decay does not distinguish a known global reciprocity law from a hypothetical second global parity law. The Jacobi control gives an actual example on the same orbit: approximately decorrelating truncated prime contributions and nonzero full correlation coexist. The structural reason is the product identity supplied by quadratic reciprocity. Under H^-, W_n=-1 would force lambda(|F_n|)(-1)^c_n=-eps_n eventually, where here c_n counts distinct eligible primes of even positive valuation. Whether the distinct eligible-prime count admits such a second arithmetic law remains unknown. The correction for even valuations cannot be dropped. This is a sharper diagnosis of the tension, not evidence proving H or H^-.

## Replay and provenance

Original attached source files and stdout read from the local container. Both scripts rerun with bound=200000,n=1000000; exit status 0 for each and all numerical lines identical to original stdout (diff excluding final runtime line). Original timings 8.287344404 and 11.458307314 seconds; fresh concurrent replay 11.005690270 and 11.960698799 seconds. NumPy 2.3.5, SymPy 1.14.0. No new independent implementation, no human review or CI claim. No canonical paper or PR83 changes.
