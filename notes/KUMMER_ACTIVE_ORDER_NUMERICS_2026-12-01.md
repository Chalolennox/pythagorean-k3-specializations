# Active-order numerical experiment through 10^7

Owner-executed Magma V2.30-1, seed 1779305004, CPU 96.380 s, all assertions PASS. See data/active_order_bins_1e7_owner_output.txt (selected numerical transcription) and code/magma/problem_h_active_order_bins_compact.m. Earlier verbose run seed 1779305219 passed historical support and diagonal replay but output was truncated.

Of 43693 active primes, none has d_p<sqrt(p); 136 have sqrt(p)<=d_p<p^(3/4), 43557 have d_p>=p^(3/4). Latest decade: 84 of 38570 in the intermediate class, accounting for 60.72% of inverse-square mass and about 32.84%,32.53%,36.50%,0%,63.39% of diagonal energies at m=2,3,17,39,51 respectively. Total S2=0.0014513397, weighted S2=0.0077984421. Latest decade S2=1.991832744e-7 versus preceding 1.64854435e-6 (single-decade decay exponent about 0.918). All defined small-order diagonal fractions are exactly zero as the support class is empty; m=51 at endpoint 10000 undefined.

H_act(T;10^7)/T stays between about 0.205 and 0.234 for dyadic T from 1024 to 524288. This is a censored lower bound on global H_act(T), not evidence sufficient to prove a global upper bound or asymptotic. The conjectural target H_act(T) <<_epsilon T^(1+epsilon) is motivated by the finite sample only.

## Tail implications
Proof given, human review pending. Given the archived signed Galois independence certificate, the rank-r height argument gives H_{>=2}(T) << T^(5/3) for at least two distinct accessible coordinates. Partial summation yields sum_{d_p>T,k_p>=2} log(p)/d_p² << T^(-1/3). Thus the remaining critical weighted inverse-square tail is confined to singly accessible primes. Any global H_{k=1}(T) << T^(2-delta), delta>0, yields weighted tail O(T^(-delta)) and fixed-frequency diagonal summability. Alternatively a uniform d_p >= c sqrt(p)(log p)^epsilon for active primes and epsilon>0 yields unweighted inverse-square summability by the prime number theorem. Neither bound has been proved. No full Fourier cross-term control, growing-frequency tightness, odd-primary support tail, C_prime equality or Problem H conclusion follows.

Next diagnostic: list the 136 intermediate-order primes, their multiplicity, index and index factors, and d_p/sqrt(p). This is a proposed computation, not executed.
