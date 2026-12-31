# First split-cubic pair: exact Dedekind-zeta coefficient identity, integer mod-8 version, and valuation-resolved audit

2026-12-17. Proof given, AI-derived, independent human review pending. Original nP orbit; algebraic coefficient identities also apply to any primitive rational parameter after excluding 2,3,23. Continues nodal_companion_split_cubic_clock.md, the latest relative_companion_hasse_weil_quotient.md, and PR92 JOINT_BRIDGE_SECOND_CHARACTER / IDEAL_RECIPROCAL_MECHANISM / DIHEDRAL_TWIST / RAY_CLASS_NORM_OBSTRUCTION (checked at 6e4ad16). Owner requests the missing identity for the first split pair. New exact coefficient identity in FIXED number-field zeta functions, not Hasse-Weil L-functions of the specialized curves and not the orbit Dirichlet transform. It isolates the population at every valuation; no efficient evaluation of enormous coefficients, local reciprocity law, parity-distribution theorem or Problem H closure. Main and PR83 unchanged.

## 1. Identify precisely the population

Let g(s)=s^3-30s^2-24s-1, D(t)=g(t^2), K=Q(theta) for a root of D, k=Q(theta^2), B(t)=t(-t^3+30t+2). The established irreducibility and discriminants of g,D give [k:Q]=3,[K:Q]=6, K/k quadratic, unramified monogenic splitting computations outside S={2,3,23}. For primitive u,v put F=v^6D(u/v), N=|F| stripped of S powers. At p|N the rational t=u/v is defined, nonzero, and t^2 is a nonzero root of g. Denote the first split population P2 by g having three roots in F_p and D having exactly two. Equivalently d=(69/p)=+1 and b=(B(t)/p)=-1 by the archived second-character theorem. The label is independent of which D root is selected. Set
 L2(N)=(-1)^(sum_{p in P2} v_p(N)).
This counts ALL such prime factors with multiplicity, not just the eligible distinct-prime norm N2; it is the b_{+-} bit in the earlier cubic bridge.

The local residue-degree multisets of (k,K) at p|N are exactly
 transposition: (1,2); (1,1,2,2).
 first split pair: (1,1,1); (1,1,2,2).
 six-root split: (1,1,1); (1,1,1,1,1,1).
For the transposition case, the two remaining roots s2,s3 of g lie in F_{p^2}, with product 1/t^2, a nonzero square in F_p. The norm criterion for squareness in F_{p^2} implies both s2,s3 are squares in F_{p^2}. Neither is in F_p. Their four square roots consequently form two degree-two orbits, and the two roots +/-t lie in F_p. In the split-cubic case the same product relation forces the two remaining s roots to have identical quadratic characters; either both square or both nonsquare. This proves the degree tables without additional Galois-group hypotheses. No statement of the same table for primes NOT dividing any sextic value.

## 2. Exact coefficient identity with all multiplicities

All zetas here may omit S factors. Write R(s)=zeta_k(s)^2/zeta_K(s); T=p^(-s). Since the Euler factor of a degree-f place is (1-T^f)^(-1), the table gives, at admissible primes,
 R_p(T)=1 in transposition and six-root cases,
 R_p(T)=(1+T)^2/(1-T)^2 in P2.
Take the unique formal Dirichlet series with constant coefficient1 whose square is R^(-1) (or the corresponding analytic branch in Re(s)>1 using absolutely convergent Euler logarithms). Define
 A(s)=zeta(s) R(s)^(-1/2)=zeta(s) sqrt(zeta_K(s))/zeta_k(s).
At every admissible p, A_p(T)=(1+T)^(-1) for P2 and (1-T)^(-1) otherwise. Hence for every positive N supported on admissible primes, its exact Dirichlet coefficient [N]A is L2(N). All exponents are covered, including even exponents. At inadmissible integers the same assertion is not made; the zeta ratio can have other Euler factors at primes with no D root. The statement is NOT evaluation of a zeta function at N, nor a quotient of the Dirichlet series sum_n W(E_n)n^(-s). It is an identity of a coefficient at the enormous integer N=|F_n|_(S-free). It does not convert a mean over norm-ordered ideals into a mean over the orbit.

## 3. Integer-only mod8 identity

Define the formal Dirichlet series
 H(s)=zeta(s) * product_{j>=0} R(2^j s).
For any fixed coefficient the product is finite because the least possible nonconstant index of R(2^j s) grows as 2^(2^j). The inverse and products use integer Dirichlet coefficients (constant1); no fractional powers or divisions by nonunits modulo8 are needed. The product also converges normally in Re(s)>1 by the Euler series bounds. At a P2 prime, R_p(T)=1+4 sum_{e>=1} e T^e, which modulo8 is 1+4 sum_{e odd}T^e. In the dyadic product, all cross-products of nonconstant terms vanish modulo8, and each positive exponent is uniquely 2^j times an odd positive exponent. Thus the product is 1+4 sum_{e>=1}T^e mod8. Multiplication by (1-T)^(-1) gives local coefficient 1+4e mod8 at p^e; for other admissible p the coefficient is1. Consequently
 [N]H = 1+4 sum_{p in P2} v_p(N) mod8,
 L2(N)=+1 if [N]H=1 mod8, -1 if [N]H=5 mod8.
For squarefree admissible N already [N](zeta R)=5^(#P2 divisors), so the dyadic factors are necessary only to handle arbitrary valuations with the same mod8 formula.

This is a new alternative to the ordinary quadratic-character identities: exact ideal-count coefficients in a fixed tower, convolved and evaluated mod8, rather than another character of the root stabilizer. The coefficient can be computed without being given a factorization of the target integer by enumerating norm-ordered ideals (or building all coefficients by a prime sieve up to the target, as in the actual finite test). Neither method is claimed practical for huge F_n; no complexity improvement over factoring is established. The existing ray-class no-go result is not contradicted: these coefficients contain nonlinear arithmetic information, not a finite ray-class symbol.

## 4. Additional root-count formulation

For admissible N write r_f(N)=# roots of f modulo N. Simple roots lift uniquely at all these primes. CRT and the local (r_g,r_D,r_{X^2-1})=(1,2,2),(3,2,2),(3,6,2) give
 r_g(N) r_{X^2-1}(N)/r_D(N)=3^b,
 b=# distinct P2 prime divisors of N.
Equivalently r_D/r_{X^2-1} counts exactly the square-valued roots of g in Z/NZ (all roots are units), and the ratio compares all cubic roots to square-valued ones. This formula has no input factorization, but naive enumeration has cost O(N) modular evaluations and does not weight valuations. To recover multiplicity parity use the mod8 coefficient identity, or multiply the distinct sign by (-1) for each P2 prime of positive even valuation. Executed direct enumeration of all residues:
 N,r_g,r_D,r_{X^2-1},ratio
 83,3,6,2,1
 149,3,2,2,3
 547,3,2,2,3
 4241,1,2,2,1
 12367,9,12,4,3
 22201,3,2,2,3
 29353,3,4,4,3.
In particular N=149^2 demonstrates why distinct-root counting is insufficient for the multiplicity bit. These are exact checks of the proof given, not a general algorithmic speedup.

## 5. Executed new audit

No change to prime cutoff999983. Reclassified all11918 raw split-cubic rows from split_cubic_clock/raw.csv via the projective modular ladder and exact Euler criteria. P2:2286 primes,5962 raw hit residues (3000 eligible,2962 ineligible); P3:1545 primes,5956 rows (2862 eligible,3094 ineligible). Exactly matched all3000 eligible P2 triples against archived original scan. In particular 547 really belongs to P2 (order51, two eligible hits 10,41). First-pair total raw endpoint incidences on 1M indices227876. For EVERY P2 raw residue, computed affine lift of D(t_(h+jr))/p modulo p using j=0,1,2: all5962 nonzero slopes, no exceptional lifts among included rows. Found296 actual p^2 endpoint incidences, 295 positive-even valuations and one odd valuation>=3. Evaluated exact modular valuations at every such endpoint. Thus first-pair weighted sign in this finite prime model is negative at180581 of1M indices (18.0581%), compared with distinct count negative180748 and eligible distinct negative115896. Weighted and distinct signs differ at295 indices. On odd indices weighted negative precisely 82058 out of500000, i.e.16.4116%; on even indices98523/500000=19.7046%. All statistics are Observed finite-cutoff, not estimates of the full sign. This new audit differs from the previous reduced sign scan by including ALL split-pair primes and exact positive valuation parities.

Recomputed all nine complete original factorizations from canonical data, reusing archived primality certificates. Exact product and residue tests pass. P2 parity negative at n=3,6,9; positive at 2,4,5,7,8,12. All are squarefree after S stripping. The P2 factors at n=3 and n=9 are ineligible: this is why eligible-only data cannot be used to recover b_{+-}. At n=3 and n=4 the old inputs (C,S,epsilon,sgn F,e23) agree exactly (+,-,-,-,0), yet L2 is opposite. So even arbitrary Boolean combinations of JUST these five inputs do not evaluate the first-pair bit on the entire nP branch. This is not an odd-only counterexample (the two n have different parity), and does not exclude an identity using additional congruences or orbit geometry.

Executed a separate standard-library coefficient calculation through30000. Constructed actual cubic and sextic ideal-count tables from finite polynomial splitting degrees via gcd(X^{p^j}-X,f), then formed R by Dirichlet convolution/division and H by dyadic products modulo8. All1857 admissible integers in this range matched the reference first-pair weighted signs. No target integer factorization needed as input; the finite prime sieve computes the coefficient table. Runtime1.498s, first-pair signs of149 and547 are negative, of149^2 positive. Also tested the three local series and half-power formula through exponent64, all exact. Logs notes/data/pr93_first_split_pair_output.txt; stdlib script code/verify/pr93_first_split_pair_coefficients.py; full audit script code/verify/pr93_first_split_pair_audit.py uses earlier generated CSVs (see review manifest), NumPy/pandas and canonical factorizations.json. Actual local scripts ran separately, archival audit consolidates input lookup and is not rerun from clean checkout. No default CI or independent human review.

## 6. Consequence and next precise problem

The first split-pair unknown has been isolated in an explicit fixed-field coefficient identity, including multiplicities and arbitrary prime sizes. This is a structural identity but NOT a completed reciprocity evaluation on F_n. To use it to decide sign variation on the orbit, seek a method to evaluate [N_n]H modulo8 using the shared witnesses of N_{K/Q}(u-v theta) and N_{K/k}(u-v theta), rather than enumerating all norms up to N_n or factoring N_n. In particular try expressing the mod8 coefficient as a count in the actual norm pencil (not arbitrary principal ideals, for which the earlier ray-class obstruction applies). There is no justified identification of [N_n]H with only the number of generators of the known principal ideal. The six-root population and eligible even-valuation correction remain separate. No new absolute sign or density claim.
