# Modular parity dynamics simulation (2026-12-05)

AI-authored (ChatGPT), no human review. Exact finite-cutoff experiment, not a global parity theorem. Follow-up to ISOGENOUS_NEIGHBOUR_PRODUCT_DYNAMICS_2026-12-05.md and earlier pr92_parity_balance.py / PROBLEM_H_FOURIER_TAILS_2026-12-01.md. The earlier finite-prime coverage/parity experiments are not claimed new. Here the additional diagnostic is gap-two forcing and the exact hypothetical missing-tail requirements.

## Definitions and scope

Original branch J:y²=x³−2x²+2x, P=(1,1), t_n=1−x(nP), primitive sextic F_n=v_n^6 D(t_n), D(t)=t^6−30t^4−24t²−1. Let S_n be the eligible primes (p>=5 dividing F_n with chi_p=(2t_n(1−t_n²)/p)=+1). For n>=2 the established root-number identity is W_n=(-1)^e_n with e_n=#S_n mod2. Define
e_B(n)=#(S_n intersect [5,B]) mod2,
g_B(n)=e_B(n−1)+e_B(n+1) mod2,
r_B(n)=#(S_n intersect (B,infinity)) mod2.
All parity equations below are in F2.

The full forcing is g(n)=e_(n−1)+e_(n+1)=g_B(n)+r_B(n−1)+r_B(n+1). If H^- holds (eventually W_n=-1), then on its tail
r_B(n)=1+e_B(n),
r_B(n−1)+r_B(n+1)=g_B(n).
The latter is implied by the former and does not add an independent constraint. It gives the exact required tail state evolution, not a prediction of actual unknown prime contributions. At a centre with g_B(n)=1 at least one of the two endpoints must have odd residual eligible parity under H^-.

Gap-two disjointness from F.57(f) means each eligible prime contributes at most once to the union of the two neighbouring supports. The script checks this at every active prime through B; it does not need that theorem to compute XOR parity. The full sign correlation at gap two is (-1)^g(n)=W_(n−1)W_(n+1); if H^- holds, its Cesaro average tends to 1. The truncated correlation is 1−2 average(g_B), and a finite-cutoff estimate cannot control the full correlation without a prime-tail theorem. Infinitely many full forcing ones would imply infinitely many positive root numbers; the converse is not necessary (e.g. an eventual period-two sign pattern).

## Exact algorithm

For each prime 5<=p<=B:
1. Extract distinct F_p roots of D by gcd(D,t^p−t), then factor the degree-at-most-six gcd. Filter roots by eligibility and the known square conditions on 1−t and 1+t² for nP (both nonzero at a sextic root for p>=5).
2. Recover the two possible points above each admissible x=1−t. Determine d=ord(P mod p) using a baby-step giant-step collision bounded by Hasse. If the baby walk has not returned to O, its m entries are distinct, and the first giant collision gives the unique multiple of d in the first occupied interval ((i−1)m,im]; it is d. Since d<=p+1+floor(2sqrt(p))<m², this search terminates. For each candidate point, BSGS over the interval [0,d−1] gives precisely its class, if accessible.
3. Add one contribution for each residue class of eligible indices. Deduplicate classes per prime. Evolve parity by XOR, with no rational orbit construction or factorization of F_n or G_n. Small finite-field polynomial factorization is used, not large integer factorization.

The program checks symmetry of the BSGS hit classes, gap-two disjointness at active primes, and the hypothetical tail recurrence on both parity subsequences. A separate exhaustive walk checks the exact order and eligible hit classes at every prime 5<=p<=1000, including inactive primes, without using the square-condition filter in the brute calculation.

## Executed experiment

Python 3 + SymPy; from repository root:
python code/verify/modular_parity_dynamics.py --bound 200000 --n 1000000
python code/verify/modular_parity_dynamics_small_check.py

Original output in notes/data/pr92_modular_parity_dynamics_output.txt; original runtime 10.513 s. Fresh local replay 10.722 s, every line agrees after ignoring wall time. Independent exhaustive replay PASS: 166 primes through 1000; exact orders and eligible classes agree.

Index range evolved 1..1000000; statistics on centres 1000..999999 (999000 centres) and tail state counts on 1000..1000000 (999001 states). In the hypothetical recurrence the centre at 1000 also needs state 999. Start=1000 is a reporting choice, NOT an established H^- onset.

B | primes examined | active | mean eligible count | required odd tail count | forcing ones | truncated gap-two correlation
---|---:|---:|---:|---:|---:|---:
100 |23|1|.102563|896540|204922|.589746
1000 |166|8|.238407|796926|339802|.319716
10000 |1227|74|.348217|739440|393644|.211924
20000 |2260|156|.392981|719305|409704|.179772
50000 |5131|344|.441590|702264|422898|.153357
100000 |9590|642|.470034|691161|431234|.136669
200000 |17982|1191|.498367|680560|438614|.121894

Correlations computed as 1−2*forcing_ones/999000 (rounding only). The full original log includes all transition counts 00/01/10/11 and changes in parity between cutoffs. For final B, transition counts are [461252,219307,219307,99134]. The required tail has 680560/999001 odd states (68.1241%) and 438614/999000 gap-two XOR ones (43.9053%). These are conditional requirements if H^- already holds throughout the relevant window, not actual tail counts. As B grows in this finite experiment, the truncated correlation falls; no asymptotic extrapolation is justified.

At B=200000, 27527 of the 999001 states changed parity compared with B=100000. Such changes measure only the added prime band, not all remaining primes. Neither approximate independence nor absence of correlation with the omitted tail is established.

## Remaining mathematical target

Write C_B(N) for the mean of (-1)^g_B over a long interval and C(N) for the full correlation. If for some B (or a justified B depending on N) one proves a positive limsup density of full forcing ones, H follows. A sufficient estimate is a positive limiting gap between the density of truncated forcing ones and the density of tail gap-two XOR ones, since the full forcing is their XOR; alternatively prove a direct bound liminf C(N)<1. More explicitly, if A_B={n:g_B(n)=1} and T_B={n:r_B(n−1)+r_B(n+1)=1}, then |A_B symmetric-difference T_B|/N is the full forcing-one density. H^- requires A_B=T_B outside a finite prefix, for each B. The simulation measures A_B exactly but not T_B. A tail cancellation bound, not merely a larger cutoff or lower C_B, is needed.

No independent human review or CI verification claimed. PR83 and canonical paper unchanged.
