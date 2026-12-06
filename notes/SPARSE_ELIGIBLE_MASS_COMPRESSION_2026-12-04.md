# Sparse eligible mass and infinite rational compression (2026-12-04)

Follow-up to RATIONAL_WITNESS_SIDE_EXPERIMENT_2026-12-04.md. AI-derived arguments, independent review pending. No proof of infinite compression or Problem H.

## 1. Observed threshold

Notation: t_n=1-x(nP) or 1-x(nP+T), H_n=max(|u_n|,v_n) for primitive coordinates, N_n=prime-to-6 part of |Phi(u_n,v_n)|, S_n=eligible prime support, M_n=product of S_n (empty product 1), rho_n=log M_n/log H_n when H_n>1. Eligibility is chi_p=(2uv(v²-u²)/p)=+1. The coefficient sum bound is |Phi|<=56 H^6.

From the archived 19-row Python log, recomputed rho values (rounded):

| Member | rho | compressed log-height ratio gamma |
|---|---:|---:|
| 2P | 6.025094 | -- |
| 2P+T | 3.449777 | -- |
| 3P | 1.552463 | .527507 |
| 3P+T | 0 | 0 |
| 4P | 2.415717 | -- |
| 4P+T | 3.277833 | -- |
| 5P | .899982 | .483893 |
| 5P+T | 5.543466 | -- |
| 6P | 4.553623 | -- |
| 6P+T | 4.183943 | -- |
| 7P | 4.550455 | -- |
| 7P+T | 3.119213 | -- |
| 8P | 2.169819 | -- |
| 8P+T | 1.322896 | .618151 |
| 9P | 0 | 0 |
| 9P+T | 1.859659 | .940641 |
| 10P+T | 4.080222 | -- |
| 11P+T | 1.303934 | .666631 |
| 12P | .917302 | .447404 |

All 8 rows with rho<2 succeeded, all 11 with rho>2 failed in the bounded search. All six successful nonempty signatures had a single ineligible probable-prime residual in the archived log. This is an observation on a small, selected, already factored sample, not a theorem or unbiased density estimate.

## 2. Conjectures and exact implications

Sparse eligible mass (SEM): liminf_n log M_n/log H_n<2, on a specified branch. Equivalently some epsilon>0 and infinitely many n satisfy M_n<=H_n^(2-epsilon).

Exact compression (EC): some delta>0 and infinitely many n admit rational r with H(r)<=H_n^(1-delta) and S(r)=S_n. This gives parity transfer; use the original t_n local factor f(t_n) for its root number. Witness need not lie on C2. The conjectures do not themselves imply positive root numbers infinitely often or a factorization-free method.

SEM plus existence of primitive reconstructions of height M_n^(1/2+o(1)) having no extra eligible primes on an infinite common subsequence implies EC (for delta<epsilon/2). Parity-only compression instead allows an even number of extra eligible primes when all required primes are preserved. These extra conditions are open, not implied by SEM.

If N(r) is stripped of all powers of S_n, a residual 1 or a prime with negative eligibility character certifies exact support. More generally all its prime factors may be ineligible. If residual C>1 is less than B² and has no prime divisor <B, it is prime. For H(r)<=K sqrt(M_n), the residual is <=56 K^6 M_n². This is a certificate, not an efficient prime-value existence theorem.

## 3. Primitive lattice vectors (elementary lemma)

For a prescribed choice of qualifying roots, let Lambda={(a,b):a=r b mod M}, M squarefree, with integer basis u,v and determinant of absolute value M. Consider u+jv. Since (1,j) is primitive, any common prime divisor of the coordinates divides M. For each p|M the basis matrix has rank one modulo p (the lattice contains (r,1)); the condition u+jv=0 mod p excludes either no residue or exactly one residue class of j. If v=0 mod p, u!=0, so no exclusion. For the set D of primes with an excluded class, CRT/inclusion-exclusion counts admissible j in an interval of length L by L prod_{p in D}(1-1/p)+O(2^#D). Thus for L>2^(omega(M)+1) M/phi(M) an admissible j exists. This is M^o(1) as M grows. The same bound with a larger constant yields at least two such j, allowing exclusion of b=0 (at most one unless both basis denominators vanish, impossible). Normalize b>0. Hence a primitive vector has height <= M^o(1) max(||u||,||v||). A balanced basis of lengths M^(1/2+o(1)) suffices for short primitive reconstruction, but not for residual eligibility. Minkowski alone only guarantees a nonzero short vector, not primitivity.

With B=H_n^(1-delta), SEM gives B²/M_n>=H_n^(epsilon-2delta). For balanced bases and B/max basis length tending to infinity, the lattice point count in [-B,B]^2 is asymptotic to 4B²/M_n. This is a count before primitivity/eligibility sieving. Uniform control of both is required for EC.

## 4. Iteration obstruction and visible Magma evidence

Exact preservation fixes M. For any strict step with gamma=log Hnew/log Hold and Hnew>1, rho_new=rho_old/gamma. Near square-root scale rho_new is near 2. For any exact witness H>=(M/56)^(1/6). If k steps each save a fixed exponent delta, then (1-delta)^k >= (log M-log 56)/(6 log Hinitial). If initial rho is bounded below by a positive constant and heights grow, the number of such steps is bounded. Fixed support with M unbounded precludes bounded terminal height.

Owner Magma V2.30-1 run (2026-12-04 17:51 UTC, seed 1779694685, 3.1s displayed, output truncated): V2 script used radii 5,12,30, trial bound 2000 and 300 checks per round. First 14 members visibly completed with individual exact-support and parity certificates; last five and final summary not visible. Four archived witnesses in visible part verified: 3P,3P+T,5P,8P+T. No second strict compression in visible part. 5P witness -158/67, rho=1.85987790257, six smaller candidates at each radius, two unresolved composites, two resolved candidates with extra eligible primes of even cardinality, no accepted exact improvement. Thus rho<2 alone does not guarantee a second step in this bounded certification search; it is not a mathematical counterexample to existence. Best second-basis exponent beta for 3P=.55010942, 5P=.51779509, 8P+T=.53124320. Some other lattices have nonprimitive shortest vector. V1 failed to parse (Clear and main loop errors) and printed misleading PASS; disregard that run. V2 final all-19 certificate cannot be asserted from truncated transcript.

A mass-reducing parity-only descent would need a separate noncircular identity or theorem; removing pairs of known eligible primes and checking candidate parity retrospectively is not a proof of it. The owner subsequently prioritized first-stage infinite compression, not iteration.

## 5. Small-prime radical mass bound (proved elementary)

For p>=5 put r_p=ord(P mod p). F.54 of canonical paper gives at most 12 apparition classes modulo r_p on either branch, including eligible subset. Define A(X,Y)=sum_{n<=X} sum_{p|M_n,p<=Y} log p. Then A(X,Y)<=12 sum_{p<=Y}(X/r_p+1)log p. For r_p<=T, p divides the denominator of x(mP) for some m<=T. Denominator log size O(m²) by canonical height, hence sum_{r_p<=T}log p=O(T³). Dyadic summation gives sum_{r_p<=T}(log p)/r_p=O(T²). For r_p>T and p<=Y the sum is O(Y/T) by Chebyshev. Take T=Y^(1/3). Thus

A(X,Y) = O(X Y^(2/3)+Y).

Same for the full radical or ineligible radical (not valuation-weighted mass). With Y=X³/log X this is o(X³), while sum_{n<=X}log H_n is asymptotic to a positive constant times X³. On dyadic intervals [X,2X], Markov gives small-prime radical mass o(log H_n) on a density-one subset (e.g. use tolerance tending slowly to zero). Hence a positive proportion of indices in infinitely many dyadic intervals with eligible mass above cutoff <=(2-epsilon)log H_n suffices for SEM. No control of exponentially large factors follows. This estimate uses no GRH.

## 6. Further sufficient criteria for SEM

Write log N_n=A_n+B_n+C_n, A_n=log M_n, B_n=sum_{chi=-1}e_p log p, C_n=sum_{chi=+1}(e_p-1)log p. Infinitely often B_n+C_n>=(4+epsilon)log H_n implies SEM since N_n<=56H_n^6. In particular an ineligible prime-power contribution > (4+epsilon)log H_n suffices. If P^+(N_n)>N_n^(2/3+epsilon) is ineligible, M_n<N_n^(1/3-epsilon)<=56^(1/3-epsilon)H_n^(2-6epsilon), for 0<epsilon<1/3. No such infinite recurrence is established. Random-integer heuristic for theta>1/2 is Pr(P^+(N)>N^theta)~log(1/theta); an independent fair eligibility label would give half this, about 20.27% at theta=2/3, not an orbit prediction justified by a theorem.

A mean normalized mass below threshold suffices: liminf_X sum_{n<=X}log M_n / sum_{n<=X}log H_n<2. Alternatively Z_n=log M_n/(6 log H_n) lies in [0,1+o(1)]; if empirical mean tends to 1/2 and variance tends to v>1/12, then liminf Z_n<1/3. Proof: otherwise for every eta>0 all but finitely many Z_n>=1/3-eta, and the bounded-support variance inequality Var<= (upper-mean)(mean-lower) yields v<=1/12 by taking eta->0. Both moment hypotheses open. Fixed finite eligible support recurring infinitely often also suffices for EC directly, but is not known and may be stronger.

## 7. Fixed-field reformulation and sieve idea

Let K=Q(alpha), D(alpha)=0, D(t)=t^6-30t^4-24t²-1, and L=K(sqrt(2alpha(1-alpha²))). N_{K/Q}(u-alpha v)=Phi(u,v). Away from primes dividing discriminant/index and 2,3, every prime divisor of (u-alpha v) has residue degree one and corresponds to the root u/v mod p; p cannot divide v by primitivity. Its splitting in L/K is exactly eligibility. Thus the problem is mass of split prime ideals in these principal ideals, not ordinary density of split primes. Norm and square-class relations constrain parity of inert valuations, not their logarithmic mass. Neither disjointness of adjacent supports (F.57) nor coprimality of branches (F.25) supplies a mass inequality. Fixed-prime lifting at ordinary progression scale p^k does not yield required O(n²) valuation mass; no exceptional approximation bound proved here. Real orbit density near a real sextic root saves at most a fixed logarithmic constant for a fixed neighborhood, not a power of height; exponential closeness would need separate proof.

For l not dividing M, k_l = number of roots of D modulo l with positive eligibility character (for arbitrary rational witnesses, no curve accessibility requirement). In primitive pairs mod l, forbidden fraction k_l/(l+1). If Galois action on the 12 pairs (alpha, ±sqrt(2alpha(1-alpha²))) is transitive, Burnside and Chebotarev give mean k_l=1/2 and the corresponding Mertens product has scale (log z)^(-1/2) (fixed field, finite exceptions). Transitivity of this precise action and uniform sieve estimates have not been certified here; do not substitute the distinct F.57 qualifying-root density or the 12 geometric curve points. Even a successful small-prime sieve leaves a large-prime remainder, not automatically EC.

## 8. Status

Rigorous elementary reductions: fixed-support iteration barrier, primitive-vector lemma, small-prime radical mass estimate, sufficient mass/large-factor/moment criteria. Observed finite threshold and partial Magma replay. Open: SEM infinitely often on either branch, balanced and eligible residual reconstruction along a common infinite subsequence, any factorization-free transfer, desired positive parity infinitely often. No asymptotic result claimed. No changes to canonical paper or PR83.
