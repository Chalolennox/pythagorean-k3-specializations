# Primitive simultaneous gcd, lattice restrictions and prime-side tail sieves (2026-12-04)

AI-authored (ChatGPT), no human review. Continuation of ORDER_SIEVE_CENTRAL_TAIL and STRUCTURED_CENTRAL_ORDER_TAIL (same date). "Proof given" denotes mathematical arguments awaiting independent review; "Conditional" indicates additional hypotheses; data are Observed. Only the original nP branch is treated. No global density, ER, universal-covering or Problem H conclusion.

## 1. Observed first-obstruction diagnostics

Input: Claude's archived notes/data/pr92_accessible_classes_1e6.txt.gz (5123 accessible primes p<=10^6, exact orders r_p and eligible classes A_p; blob 0476f8f38c9dfaa254cd3898f28255dd0f368ded). Parsed via GitHub connector base64 and JS gzip/DEFLATE decoder; two actual JS passes over the complete dataset on 2026-12-04. Sort by (r,p), form B_p=(A_p-1) union (A_p+1), assert size 2|A_p| and no zero, and compute least obstructing order for each 2<=m<=X (ties choose smallest p). First-obstruction count depends on p cutoff. The Python stdlib reconstruction code/verify/pr92_first_obstruction_lattice_audit.py is supplied for replay, not claimed to have been executed. Runtime not measured. Raw numerical summaries from the actual JS calculations are recorded in notes/data/pr92_first_obstruction_lattice_output.txt. No new independent prime scan.

X | survive | first r<=X | first r>X | g=1 among tail | d<=X^(1/3) | X^(1/3)<d<=sqrt X | d>sqrt X
100 | 21 | 31 | 47 | 28 | 0 | 0 | 47
1000 | 316 | 489 | 194 | 109 | 0 | 2 | 192
10000 | 3203 | 5893 | 903 | 538 | 0 | 0 | 903
100000 | 32132 | 65559 | 2308 | 1330 | 0 | 2 | 2306

Here g=gcd(m,r), d=r/g. For X=100000, 1154 of the 1330 coprime tail cases have composite r; 718 have X<r<=2X; 134 have shortest squared length <0.1r, 15 <0.01r, none <=sqrt X. The upper median of squared length divided by r is 0.5241481481481481. All 1330 witnesses have p<=10X, hence belong to a prime range whose contribution is asymptotically negligible (see section 5). Do not infer the asymptotic composition of the unrestricted tail from this truncated data.

## 2. Primitive gcd reduction (Proof given)

Use C_d as in ORDER_SIEVE_CENTRAL_TAIL: product of denominator ideal norms of [d]V for the fixed translated targets V in D+P or D-P, log C_d << d². Let B_r^prim be the part of b_r (denominator root of x(rP)) supported on good primes with exact order r; remove repeated gcd factors with b_{r/l} for prime l|r. Fixed exceptional primes can be omitted throughout for sufficiently large X. Define H*(g,d)=gcd(rad B_{gd}^prim,rad C_d). Any obstruction at m<=X with g=gcd(m,r_p), d=r_p/g and r_p>X divides H*(g,d). For each fixed d the prime supports for distinct g are disjoint. Thus the product over g divides rad C_d. If desired, restrict denominator ideals of each V to exact reduction order d before taking norms; do not globally strip lower rational-order factors from the combined C_d because distinct targets at a prime can have distinct orders.

Set H_X(d)=prod_{g<=X, gd>X} H*(g,d). All relevant primes are >>X by Hasse, and each prime obstructs at most 24 m in [2,X] when r_p>X. Therefore
T(X,D) << (1/log X) sum_{d<=D} log H_X(d).
The elementary bound is O(D³/log X); a uniform sum O(D^(3-eta)) for eta>0 would give D=X^(1/(3-eta)) with O(X/log X) exceptions (for 0<eta<3). This is an open sufficient hypothesis, not an established saving. H* does not enforce accessibility. In particular bounds for accessible factors must NOT be applied to the whole H* without proving that condition.

For fixed 0<eps<1, restricting to d>1 with smallest prime factor >D^eps, the elementary upper-bound sieve for rough integers gives O_eps(D/log D) possible d. Hence T_rough << D³/(log D log X), giving o(X) at D=X^(1/3)(log X)^(1/2). This is a logarithmic, not power, improvement.

## 3. Lattice formulation (Proof given)

For accessible prime p choose a degree-one prime ideal in the field of the corresponding translated point V, with reduction V=mP. The fixed points P,V are linearly independent: the twelve original targets Q are conjugate and include -Q; an automorphism sending Q to -Q fixes P. If aP+b(Q±P)=O then subtract the conjugate relation to get 2bQ=O, hence b=0 if Q is nontorsion. P is nontorsion. For nontorsion of Q use the previously verified completely split good primes 2621,93491 (no ramification in the target field there), group orders 2680,94022, gcd 2. Prime-to-residue-characteristic injectivity of torsion implies torsion order divides 2 (the two residue characteristics do not divide the other group order). No Q is 2-torsion. These point counts and six sextic x roots with nonzero square y² were recomputed in JS in the earlier turn. This also agrees with the review's independent argument at p=83. Canonical heights of nonzero aP+bV give denominator log norm O(a²+b²) uniformly in a,b for the finite collection of V.

The lattice Lambda_(m,r)={(a,b): a+bm=0 mod r} has determinant r, basis (r,0),(-m,1). The earlier rank-two short-relation argument (KUMMER_ZQ_REDUCTION_AND_EXPONENT_GAP, Proposition A) yields a nonzero vector with a²+b²<<r, then at most O(R) possible vectors for r<=R with denominator log mass O(R) each. Thus total log p for distinct *accessible* primes with r<=R is O(R²), even without g=1. This is not a bound for all primitive gcd factors. It does not close r>X.

If lambda²=min_{nonzero v in Lambda} ||v||² <=Z, total possible log p is O(Z²) from O(Z) vectors. Thus T_short(X,Z)<<Z²/log X for r>X (no upper bound on r); at Z=sqrt X obtain O(X/log X). More generally restrict to p>=Y>>X and a nonzero relation with |a|<=A,|b|<=B (A,B>=1): O(AB) vectors and log mass O(A²+B²) each give
T_rect(X;A,B,Y)<<AB(A²+B²)/log Y.
Taking A=X^alpha, B=X^beta with alpha,beta>=0 and alpha+beta+2max(alpha,beta)<=1 gives o(X), including alpha=0.3,beta=0.1. No generic lattice coverage asserted. With r<=R and p>=Y the rank-two bound similarly gives T<<R²/log Y. Example R=X^(5/4), Y=exp(X^(3/2+eps)) gives O(X^(1-eps)).

## 4. Exact shortest-vector rigidity (Proof given)

v=(-m,1) is primitive and belongs to Lambda. Any w=(a,b) independent of v has |det(v,w)|=|a+bm|>=r and hence ||w||>=r/sqrt(m²+1). Parallel integer vectors are integer multiples of v. Therefore r>=m²+1 implies lambda²=m²+1; if strict, only ±v are shortest. For m<=X and r>X²+1 the shortest relation gives no compression of the original accessibility equation. The intermediate region X<r<=X²+1 can have nontrivial shorter relations, but generic orientations remain uncontrolled. The ultra-large region needs different arithmetic input.

## 5. Prime cutoff and rough-order Frobenius sieve

Proof given (elementary): for p<=Y, r>X, at most 24 obstructed m per p, so T<<Y/log Y. Y=X(log X)^(1-eps) gives o(X) for fixed 0<eps<1.

For prime r=q and bounded I_p=N_p/r<=K (fixed), N_p=kq for some k<=K. D. Zywina, The large sieve and Galois representations, Theorem 1.2 (https://pi.math.cornell.edu/~zywina/papers/LargeSieve.pdf), gives O_{J,k}(Y/(log Y log log Y)) unconditionally and O_{J,k}(Y/log²Y) under the stated GRH. If the refined constant is zero the exceptional primes are finite; no positive constant assumption needed for upper bounds. Thus Y=X log X (log log X)^(1-eps) and (conditional GRH) Y=X(log X)^(2-eps) give o(X) for this restricted subsystem.

Proof given, extending that sieve: suppose N_p=r_p I_p, smallest prime factor of r_p >z, largest prime factor of I_p <=K (1 allowed). Every auxiliary prime K<l<=z is absent from N_p. J non-CM (j=128); Serre open image ensures full independent GL2 factors outside a fixed finite set. At these primes the allowed Frobenius matrices have no eigenvalue 1, the excluded proportion is 1/l+O(1/l²), and sieve odds w_l=excluded/allowed=1/l+O(1/l²). Apply Zywina Theorem 3.3 with only these auxiliary primes, squarefree products <=Q. Section 4.3 supplies uniform numerator O(Y/log Y) for Q<= (log Y)^(1/25) unconditionally, or under GRH for Q<=Y^(1/23), since error O(Q^11 sqrt Y log Y) is o(Y/log Y). The original PDF p.21 was inspected on this commit turn; smaller levels are permissible. Exclude primes p<=Q if necessary (in the obstruction application p>>X and chosen Q<X). For the general prime count these add O(Q), absorbed by the displayed bound.

For Q>=2, Q<=z, L(Q)=sum_{squarefree n<=Q, all primes K<l<=Q outside fixed set} prod_{l|n} w_l. To prove L(Q)>>_J log Q/log(2K), restrict to l<=Q^delta with small fixed delta. The full subset-product mass is prod(1+w_l) comparable to log Q/log(2K) when K<Q^delta, by Mertens; normalized weighted mean of log n is sum w_l log l/(1+w_l)<<delta log Q, so at least half the mass lies at n<=Q for delta sufficiently small. If K>=Q^delta the empty product suffices (ratio bounded). Thus
# {p<=Y: P^-(r_p)>z, P^+(I_p)<=K} <<_J Y log(2K)/(log Y log Q).
Choose Q=min(z,(log Y)^(1/25)) unconditionally or Q=min(z,Y^(1/23)) conditionally on GRH. This applies to composite r too. With fixed K and z=X^theta for fixed theta>0, obtain the preceding log-log and GRH log-squared cutoffs. Under GRH with K<=log^B Y, Q a fixed positive power of Y, get O(Y log log Y/log²Y); Y=X(log X)^2/(log log X)^(1+eps) gives o(X). These bounds on actual indices use at most 24 per prime, not uniform residue distribution.

Automatic small cofactor: Hasse yields I_p<<(Y/X) whenever r_p>X,p<=Y. At this last Y, I_p<<log² X without extra hypothesis. More generally if r_p=u v, u<=log^B X and P^-(v)>X^theta, then N_p=(I_p u)v with I_p u<<log^(B+2)X. Same sieve applies with K=C log^(B+2)X, giving O(X/(log log X)^eps) first obstructions in the indicated range conditional on GRH. No power saving in X, no full intermediate-order control. The complementary large-index regime is only one of the remaining regions: orders with substantial small-prime parts and generic lattices are also not covered.

## 6. Review and limitations

Claude's reviews at PR92 comment 7425200199 and PR83 comment 7425187782 independently support the earlier central-order resultants, exact d=3,4 classification, finite CRT and structured-order arguments, with the explicit scope in those comments. They predate this note and do not certify its new bounds. Review requested labels "Proof given"/"Conditional"/"Observed", not human-verified "Proved"; new note follows that policy. New Python replay is not independently run, and README/CI wiring and older script header requests remain outstanding. The GRH 2q bound in prior notes and the extended sieve are separately conditional. No canonical paper or PR83 changes. Global first-obstruction tail and positive global survivor density remain open.
