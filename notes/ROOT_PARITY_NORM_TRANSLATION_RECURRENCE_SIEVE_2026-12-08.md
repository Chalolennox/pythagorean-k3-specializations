# Common-field norm recurrence: forbidden-prime sieve and power-suborbit obstruction (2026-12-08)

AI-authored, independent review pending. Continues ROOT_PARITY_CONSTANT_CONTROL_NORM_TRANSLATION. Original branch, no sign condition. Goal: infinitely many n>=2 with M_n=N1*N2*N3 a norm from Q(sqrt(-3)), equivalently no eligible prime p=2 mod3 divides F_n (good primes only, p=23 ineligible). No proof of this infinitude.

## 1. Exact local criterion and quantitative finite recurrence

For a good prime p=2 mod3 let r_p=ord(P mod p), H_p subset of Z/r_p the classes where D(1-x(nP))=0 and gamma=2t(1-t²) has Legendre symbol +1. No hit at O (primitive homogeneous leading coefficient 1) or T (D(1)=-54). Norm translation occurs exactly when n avoids H_p modulo r_p for EVERY such prime. Each H_p has at most 12 elements and excludes zero. This is a countable congruence avoidance problem, not an element-norm equation for the full sextic. No fixed sign condition.

For K>=2 take n_K=lcm(1,...,K), so all forbidden primes of reduction order <=K are absent at n_K, regardless of their size. For p<=K-3sqrt(K) and sufficiently large K, Hasse gives r_p<=p+1+2sqrt(p)<=K; hence every forbidden prime dividing F_(n_K), if any, exceeds K-3sqrt(K). The prime number theorem gives log n_K=psi(K)~K, so on this unbounded sequence the least forbidden prime tends to infinity at least on the scale (1-o(1))log n_K. This is unconditional but does not give an empty full forbidden support. Height of F_n grows on the scale n² in the logarithm, so this logarithmic prime threshold cannot eliminate the entire tail. The full forbidden avoidance set is the intersection of the decreasing finite-cutoff sets. Each finite set contains an infinite progression, but an infinite intersection need not contain any positive integer, let alone infinitely many; do not exchange quantifiers.

## 2. Executed finite sieve

C++17 scan, compiled and actually executed in local container, B=50000, n=2..1000000. For each prime p=2 mod3, p>=5, p!=23, build quadratic-residue array, enumerate eligible roots of D, walk from P until O to recover the exact order and hit residues. Mark first forbidden prime for each index. Additionally check n=a^k modulo each r_p for a=2,3,5,6,10 and k=1..40. Integer arithmetic for hits and orders. Hasse sanity bound on loop; no factorization of actual full sextics. Counts:

B | active forbidden primes | sum |H_p|/r_p | all-index survivors (denom 999999) | multiples of 3 (denom 333333) | multiples of 9 (denom 111111) | multiples of 2520 (denom 396)
1000 | 3 | .148112756808 | 855948 | 275919 | 91973 | 335
5000 | 21 | .190990474064 | 820187 | 264755 | 88245 | 329
10000 | 38 | .202426859891 | 811494 | 261940 | 87316 | 328
20000 | 89 | .229762058928 | 789951 | 256783 | 85662 | 324
50000 | 197 | .256704469892 | 769082 | 250545 | 82478 | 317

Other final survivors: m=6 125676/166666; 18 40719/55555; 30 25680/33333; 60 13203/16666; 90 8320/11111; 180 4385/5555; 360 2199/2777. These are upper bounds on complete norm-translation counts in these finite intervals, not estimates or lower bounds. At B=50000, first forbidden witnesses for powers of 3, k=1..40:
0 0 83 0 197 83 0 0 83 0 0 83 0 0 83 0 0 83 0 3539 83 0 0 83 0 0 83 1229 0 83 0 0 83 0 0 83 0 0 83 0.
Zero means no witness below cutoff only. A separate Python exact elliptic addition replay at p=83,149,4241,3407,197,2393 confirmed primality, orders and hit classes.

## 3. Exact obstruction on a tempting suborbit

p=83 is forbidden (83=2 mod3), r_83=39, H_83={12,16,23,27}, as verified by exact addition. Since 27²=27 mod39, 3^(3j)=27 mod39 for every j>=1. Consequently EVERY n=3^(3j) fails norm translation. The first n=3 and 9 passing the full norm criterion do not extend to the entire powers-of-3 suborbit. This is an exact infinite exclusion, not a proof about the other powers or all indices. p=197 also excludes n=3^5, p=3539 excludes 3^20 and p=1229 excludes 3^28 within the scan.

## 4. Precise unresolved issue

For a finite set of forbidden primes, fix its avoidance progression n=0 mod L where L is the LCM of reduction orders. For primes outside that finite set, conditional exact CRT hit density on this progression is gcd(r_p,L)/r_p times the number of h in H_p divisible by gcd(r_p,L). For any finite extension of the sieve this gives a union bound on deleted progression density. It does not bound actual infinite-prime incidence: both divergence of possible harmonic mass and finite interval boundary terms matter. A sufficient conditional route is to prove that for some sequence of growing finite cutoffs B=B(N), the number S_B(N) of survivors tends to infinity and the number of survivors hit by any forbidden prime >B is <=(1-c)S_B(N), fixed c>0 along an unbounded subsequence. This is stated as the missing quantitative step, not claimed as a new independent hypothesis or a proof. A fixed-cutoff density theorem, GRH for individual division fields, and ordinary norm membership of the control do not supply it. No sign restriction, no H consequence without further work. Main and PR83 unchanged.
