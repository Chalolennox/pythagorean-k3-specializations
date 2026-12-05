# Exact first 599-torsion-layer resultant (2026-12-05)

AI-authored (ChatGPT); no human review. Proof given = deductions pending review. Observed = finite computation. Original nP branch only. Continuation of PRESCRIBED_VALUATIONS_RESIDUAL_PARITY_2026-12-05.md. No global layer closure, compression, SEM, EC, or Problem H conclusion.

## 1. Profinite index and torsion-layer reduction (Proof given)

J:y²=x³−2x²+2x, P=(1,1), D(t)=t^6−30t^4−24t²−1, h(X)=D(1−X). The profinite index nu has component alpha at 599 (the root of the ineligible 599-adic lift through 9) and 9 at all other rational primes. alpha=40707 mod 599, i.e. 574; alpha−9=565 is a unit mod 599. For p≠599, write r=ord(P mod p)=599^a d, gcd(599,d)=1. Then nu−9 is divisible by d and is a unit mod 599. If Q=[nu]P mod p is a sextic point and a>=1, ord(Q−9P)=599^a, exactly. For a=0, Q=9P mod p, so only primes dividing N_9 are possible. The five recorded factors of N_9 are 599,27269502419,505725298418800171,941088050120417071,949422469729513196700385704989772978754361, all reported ineligible. Earlier chat reported Lucas certificates, but the certificate files were not recovered on this archive turn; do not treat that primality proof as independently replayed here.

For fixed geometric sextic targets Q_i (both signs), V_i=Q_i−9P is non-torsion by the previously derived independence argument (using F.2; pending review). Each fixed torsion layer can be classified by factoring the denominator norms of x([599^a]V_i), then testing actual local conditions. The logarithms of those norms are O(599^(2a)) with constants depending on the fixed points. This is effective per layer but does not bound the number of nonempty layers.

An exact equivalent membership test at a known r=599^a d is [599^a](Q−9P)=O AND [d](Q−alpha_a P)=O, where alpha_a=alpha mod 599^a. Indeed the common solution for Q is [nu]P by the CRT, and the intersection of the two kernels is trivial because gcd(599^a,d)=1.

## 2. Resultant (Proof given)

Put m=599^a and A_a/B_a=x([9m]P) in lowest terms, B_a>0. The first multiplication equation forces x([m]Q)=x([9m]P) as projective x-coordinates, including the case of infinity. Therefore every prime in layer a divides
R_a=Res_X(h(X), B_a phi_m(X)−A_a psi_m(X)^2).
At good primes the multiplication-by-m map on the elliptic curve is well-defined; the division-polynomial pair is homogeneous in the projective x-coordinate. For these affine roots, the equality is necessary even when the image is infinity. In characteristic zero, R_a cannot vanish since x([m]Q)=x([9m]P) would imply [m](Q±9P)=O, contradicting independence. The condition p|R_a is necessary only: one still needs rational target, eligibility, exact r_p layer and second CRT condition.

The monic h permits computation in Z[X]/(h), retaining six coefficients throughout. For odd m use psi_m=f_m; for even n set f_n=psi_n/(2y). F=(2y)^2=4X(X²−2X+2). Then phi_m=X f_m²−F f_(m−1) f_(m+1). The normalized division-polynomial recurrence is in code/verify/pr92_construct_r1.cpp. For w=B phi_m−A psi_m² reduced mod h, write w(1−t)=E(s)+t O(s), s=t². Since D(t)=g(t²), g(s)=s³−30s²−24s−1, its quadratic norm is E(s)²−s O(s)² in Z[s]/(g); the norm of this element via the 3x3 multiplication matrix yields exactly R_a. No need to construct the degree m² polynomial.

## 3. Exact R1 data (Observed, actual binary retained)

The GMP C++ generator for m=599,n=5391 executed and wrote the complete integer. Exact positive R1 has bit length 111614673. GMP mpz_out_raw serialization: 4-byte signed big-endian length +13951835, followed by the unsigned big-endian magnitude. Size 13951839 bytes. SHA-256 of the WHOLE raw file (including header):
70cc7f4f6d2fe7cafeb62db2f279275e6a14c17333b2c7e6751ac17d801589d7

The ChatGPT archive PR92_R1_exact_archive.zip contains the actual raw binary, generator, independent modular determinant replay, batch GCD sieve, both C scans, direct validation, SHA256SUMS and README. ZIP integrity test passed. The GitHub connector cannot directly transfer a local 14 MB binary; binary is in the separately provided chat archive, not committed in Git. The generator here reproduces the integer, allowing owner to add the raw binary to the repository later if desired. Do not describe a digest or symbolic expression as a committed copy of the integer.

The original generator was executed before the archive turn. The repository source changes output path to relative and removes a redundant initialization; no second full generation claimed. To reproduce:
g++ -O3 -std=c++17 code/verify/pr92_construct_r1.cpp -lgmpxx -lgmp -o construct_r1
./construct_r1
sha256sum R1.gmp.raw
python3 code/verify/pr92_check_r1.py
g++ -O3 -std=c++17 code/verify/pr92_sieve_r1.cpp -lgmpxx -lgmp -o sieve_r1
./sieve_r1
C++17/GMP/GMPXX and Python stdlib required. Runtime not measured on archive turn for generation; prior generation substantially more costly than modular replay.

## 4. Finite results and fresh replay (Observed)

Independent modular determinant checks at 3,23,101,599,1009,10007,1000003,1000033 all PASS. Batch gcd against the squarefree prime product through 20,000,000 (1,270,607 primes, 28,847,901 bits) gives 1198=2*599. Extracting multiplicities gives R1=2^538200*599²*C, bitlength(C)=111076454. No other prime <=2e7 divides R1. Neither 2 nor 599 can be in the first eligible support layer. Thus any first-layer prime must be >2e7, divide C, have v599(r_p)=1, and meet the character and CRT constraints. C is not factored; no assertion about its larger factors. Attempt at 10^8 timed out.

Independent exact direct orbit C scan through 2e7 excluding 2,3,599: 1,270,604 primes, 2195 affected orders (v599>=1), 1 second-layer candidate p=14351261,r=7176020=20*599²; no new sextic hits and no eligible hits. Reduced-division-polynomial gcd tests on 2194 first-layer primes: zero nonconstant gcd, including 5 cases with [5391]P=O. Direct multiplication cross-check of 146 rational target coordinates over p<2000 excluding 599: PASS. The local scan and direct validation sources are in the full binary archive. See notes/data/pr92_r1_exact_replay.txt for fresh output. All finite results checked again on archive turn (not a claim that independent human review occurred).

## 5. Next target

Exploit the remaining r_p and eligibility requirements for the large residual C using norm/Frobenius structure rather than full factoring 33 million digits. The finite odd-support obstruction remains open; the tests do not show global absence of layer 1 or any statement about all higher layers. Canonical paper and PR83 unchanged.
