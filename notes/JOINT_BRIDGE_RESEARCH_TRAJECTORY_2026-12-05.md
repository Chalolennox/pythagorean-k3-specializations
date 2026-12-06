# Research trajectory: from similar decay to the exact joint bridge (2026-12-05)

AI-authored synthesis of PR #92 and the conversation overview, pending independent human review. No new scan, no assertion of Problem H or H^-. Original nP branch only. This note is a navigation and status record, not a substitute for the individual proofs.

## 1. Starting observation and the actual question

Let J:y²=x³−2x²+2x, P=(1,1), t_n=1−x(nP)=u_n/v_n in lowest terms, D=t^6−30t^4−24t²−1, F_n=v_n^6 D(t_n), N_n=|F_n|. For p|N_n, eligibility is chi_p=(2t_n(1−t_n²)/p). W_n=(-1)^(distinct eligible prime count) is the root-number sign on this branch; eps_n=prod chi_p^v_p(N_n) is the known period-six Jacobi sign (+,+,-,-,-,+). Their counting conventions differ.

The numerical observation was similar normalized decay of the two truncated gap-two correlations, not pointwise synchronization. The actual question is whether a common local mechanism can constrain global sign recovery, especially whether it can rule out eventual W_n=-1. The full Jacobi correlation is −1/3 whereas under H^- the full root forcing has mean +1.

Observed archived scan: 1,857,857 primes 5<=p<=30m, 202601 active rows, 999000 reporting centres 1000..999999. Correlations at B=200k: .121893894 (E), .052148148 (J); at B=30m: .061053053 (E), .026330330 (J). Normalized retention 50.09% and 50.49%. Final cross covariance −.000098038; signs agree at approximately 50.0755% of centres. The finite-cutoff and infinite-index limits must not be interchanged without an estimate. No full-correlation conclusion follows from the similar decay.

Sources: PARITY_TENSION_JACOBI_CONTROL_2026-12-05.md, PARITY_CUTOFF_30M_2026-12-05.md, PARITY_RECOVERY_COVERAGE_DIFFERENCE_2026-12-05.md.

## 2. Local explanation: coverage and transition factors

For r_p=ord(P mod p), e_p,j_p the distinct eligible/ineligible accessible index-class counts, M_E=sum e_p/r_p, M_J=sum j_p/r_p. Between 200k and 30m the increments are .170439994619 and .174091280296. The difference changes by .003651285677. Equal leading half-loglog growth and convergence of M_J−M_E are plausible, not proved. Independent-prime products are a model, not an actual independence theorem.

Reflection t->−t gives exact pointwise e_p=j_p for p=7 mod12 and index 2. Its scope is 14.1093% of the added coverage. Geometric gap disjointness gives common-form local transition factors away from finite gap-dependent exceptions. Nondegenerate formal-group lifts give the odd-valuation density factor p/(p+1). Galois eligibility sign flips and simultaneous Kummer division data give a claimed all-fixed-level signed mean-zero theorem, subject to the rank-13 and lifting proof and independent review.

The all-level audit's nonoverlapping observed matching plus finite-level weight recovery scopes above 200k are 65.8462%,82.5296%,95.5846%,97.6636%,99.1586%,99.8671%,100% for maximal 2-primary depths 1,2,3,4,5,6,9 respectively. The common 127-bit level recovers all 200660 active weights in this band; over the full archive all 202600 nonexceptional active weights are recovered and p=23 contributes +.2 signed mass separately. Actual pointwise observed matched fractions are only 21.27229% in the added band and 18.46256% cumulatively. Scope is not a fraction of primes with pointwise balance, nor an asymptotic arithmetic cancellation result. The remaining analytical issue is growing-level uniformity/weighted prime tails.

Sources: LOCAL_REFLECTION_BALANCE_2026-12-05.md, COVERAGE_FIXED_LEVEL_EQUALITY_2026-12-05.md, COVERAGE_SIGNED_CHARACTER_ORDER_REDUCTION_2026-12-05.md, ELIGIBILITY_FIBRE_DIVISION_BALANCE_2026-12-05.md, ELIGIBILITY_ALL_LEVEL_FIBRE_BALANCE_2026-12-05.md.

## 3. Bridge: exact product rather than statistical coupling

Define Z_n=W_n eps_n. Primewise,
    Z_n=lambda(N_n)(-1)^c_n^+,
where c_n^+ counts eligible prime factors of positive even valuation. Odd valuations contribute −1 irrespective of eligibility. At B=30m the truncated bridge agrees with truncated Liouville on 99.8285287% of observed states. This does not bound the full correction or imply a squarefree theorem.

The joint gap-two correlation at B=200k is .006166166 versus .006302302 for truncated Liouville; at B=30m it is .001509510 versus .001557558. This is a distinct comparison from the original two-function normalized decay.

Source: JOINT_BRIDGE_CUBIC_NORM_2026-12-05.md and earlier recovery note.

## 4. Exact bridge reduction by cubic discriminant

Write D(t)=g(t²), g(s)=s³−30s²−24s−1, disc(g)=3^9*23. For e=v_23(F_n), N'=N_n/23^e, let C=(69/N'), R=(-1)^e C. Then
    R=(F_n/3)( (F_n/23^e)/23 ),
    Z_n=R lambda_+(N') (-1)^c_n^+,
where lambda_+ retains the primes with (69/p)=+1 (split cubic). At good hit primes the other cubic splitting type is a transposition. Its multiplicity parity, together with the exceptional Liouville factor at 23, is evaluated exactly by R without factoring F_n. Transposition and split cubic comprise 50.0477195% and 49.9522805% of added distinct coverage, respectively. These are scope indicators, not cancellation percentages. R is not eventually periodic, by the formal-group argument at 23; normalized units matter in the two hit classes.

Source: JOINT_BRIDGE_CUBIC_NORM_2026-12-05.md.

## 5. Second character and actual cancellation

For B(t)=t(-t³+30t+2), beta=B(theta), D(theta)=0, Res(D,B)=3^9*23. The full Jacobi character S=(u(-u³+30uv²+2v³)/N') satisfies
    S R=sgn(F_n) kappa(n),
where kappa has period 10, negative precisely at n=1,2,8,9 mod10. Thus the nonperiodic normalized 23-adic unit cancels in the product of two separately varying factors. The real sign is retained; this is not a proof of periodicity of S or of the complete bridge. This is a concrete demonstration of arithmetic compensation, compatible with both H and H^-.

All four good-prime populations indexed by (chi_69,chi_beta) occur on the orbit. Source: JOINT_BRIDGE_SECOND_CHARACTER_2026-12-05.md.

## 6. Nonlinear investigation: progress and exact information barrier

The latest note JOINT_BRIDGE_DIHEDRAL_TWIST_2026-12-05.md gives an obstruction to lifting K(sqrt(69),sqrt(beta))/K to a nonabelian central group of order eight and a proposed repair via the twist (-69,-2 beta), followed by cyclotomic base change K(zeta_8). Its local computations were rerun in the present audit with SymPy 1.14.0 and all printed lines matched the archived output (transcribed exact arithmetic checks from the fetched source, not a new independent number-field implementation). The global field construction and local-global argument still require review; no explicit norm solution or additional ramification certificate was computed.

For clarity, here is the information accounting that any nonlinear bridge must respect. Work over F2, in the original population order (++,+-,-+,--), with multiplicity parity vector b. Existing character rows are (0,0,1,1) and (0,1,0,1). A hypothetical evaluated mixed bit xy contributes (0,0,0,1). These three rows have rank 3 and span exactly the rows whose ++ coordinate is zero. Their common kernel is generated by (1,0,0,0). The desired split-cubic parity row (1,1,0,0) and total Liouville row (1,1,1,1) are both outside this span. This is an exact algebraic limitation, not a proof of orbit-level independence of b. Even perfect knowledge of the original mixed bit would determine the three nonidentity populations but not b_++. A fourth piece of information sensitive to the identity population (e.g. total multiplicity parity or a separate relation on actual orbit values) is required. This is why the identity indicator (1+x)(1+y) cannot be recovered solely by evaluating x,y,xy on prime factors and summing mod 2: its constant term counts all multiplicities. The actual dihedral twist gives the original characters directly only at p=1 mod8, not a global mixed-bit evaluation across all p.

Additional elementary clarification about the suggested cyclic-quartic step: write A=-69, B0=-2 beta, E=K(sqrt(A B0)), and assume the proposed D4 extension M/K is constructed. For an unramified prime of K with twisted bits x,y, it splits in E iff x=y. When it splits, the Frobenius at either place of E is a rotation, and the two choices are inverse. Their *squares* are identical. If the prime is inert, the Frobenius over E is the square of a reflection and hence trivial. Thus for the central-square product alone, choosing one of two split prime ideals needs no canonical orientation; choosing both cancels, but either single choice gives the same squared symbol. Forming a relative ideal supported once above each split prime (with the original multiplicities) still requires extracting the split part of the factorization or an equivalent arithmetic norm/principal-ideal argument. No such global evaluation is established. The squared cyclic-quartic symbol factors through the quadratic subextension of E and is not by itself a new global reciprocity law. This corrects the emphasis on canonical orientation in the previous note, not the local embedding computation.

## 7. Original target and priority

Under H^- (eventual W_n=-1),
    lambda_+(N')(-1)^c_n^+ = -eps_n R_n
for every sufficiently large n. The right side is known local arithmetic including arbitrarily deep 23-adic variation. An infinite set of violations would suffice to refute H^-; none is proved here. A full evaluation of the bridge is sufficient but not necessary to refute H^-. No conclusion about the existence or finiteness of rank-two specializations follows from the present research branch alone.

Priorities: distinguish the common-decay analytic problem from the global parity problem; seek a genuinely identity-sensitive arithmetic relation, or an orbit-specific obstruction to the compensating equality, rather than treating a mixed bit as the last missing bit. Retain the even-valuation correction. The local mechanisms and exact reciprocity identities are substantive progress; they do not establish global synchronization.

## 8. Provenance and scope

The recent conversation and repository notes were compared against PR #92 head 7f1fe79085a8d953f2fac6617d493f7428a876d8. No missing earlier substantial theorem was found in the retrieved conversation context. This synthesis records the previously unarchived overview plus the explicit mixed-bit rank barrier and the orientation clarification. The underlying 30m archive was not rerun in this audit (raw ZIP is in the earlier conversation; its checksum and regeneration instructions are in PARITY_CUTOFF_30M_2026-12-05.md). No new CI or human certification. PR #83, canonical paper and main untouched. 
