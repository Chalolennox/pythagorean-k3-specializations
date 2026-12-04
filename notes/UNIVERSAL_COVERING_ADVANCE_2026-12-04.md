# Universal covering: finite lower bounds to 10^6, growth, and a conditional impossibility theorem

AI-authored (Claude, a language model), 4 December 2026, no human review. Follows `SINGLETON_COVER_OBSTRUCTION_2026-12-04.md` (RK obstruction) and `SUBGROUP_THRESHOLD_SELECTIVE_COVER_2026-12-04.md`. **No unconditional proof that a universal covering index fails to exist is obtained, and none is claimed.** What is added: (1) rigorous finite lower bounds on any covering index from all primes p <= 10^6; (2) the growth law of the mandatory part, empirically about 0.135 Y/log Y; (3) a second conditional impossibility theorem (Theorem A) that does not use the Koblitz-type hypothesis RK; (4) a conditional upper-bound sketch. Not claimed: ER, H, SEM, EC.

## 0. Setting and notation

J: y^2 = x^3 - 2x^2 + 2x, P = (1,1), D(t) = t^6 - 30t^4 - 24t^2 - 1. For a good prime p >= 5 let r = ord(P mod p) and A_p the set of accessible classes a mod r: aP is an eligible target, i.e. t = 1 - x(aP) is a root of D mod p and 2t(1-t^2) is a nonzero square mod p. (Accessible primes: A_p nonempty.) A *universal covering index* is an integer m >= 2 with S_{km-1} = S_{km+1} = empty for all k >= 1. As in the earlier notes, p lies in S_{km+1} for some k iff km + 1 = a mod r is solvable iff gcd(m, r) divides a - 1; the -1 side is the same by A_p = -A_p.

**Proposition 1.** m is a universal covering index iff for every accessible (p, a) the point (a-1)P does not lie in <mP> = <gcd(m,r)P> (equivalently gcd(m,r) does not divide a-1). In particular gcd(m, r_p) > 1 for every accessible p, and a prime r_p = q forces q | m. (Proof: previous note; <mP> = <gP>, g = gcd(m,r), and (a-1)P in <gP> iff g | a-1.)

## 1. Finite lower bounds to 10^6 (rigorous given the archived data)

Data: `notes/data/pr92_accessible_classes_1e6.txt.gz` (all 5123 accessible primes p <= 10^6 with r and A_p, from `code/verify/pr92_order_side_replay.c` run with no order cap), `notes/data/pr92_singleton_witnesses_1e6.tsv` (one witness (p, r, a) per singleton prime power; each can be checked by hand: compute ord(P mod p), check that a P reduces to a root of D with the square condition, and read off the clause), `code/verify/pr92_covering_check.py` with output `notes/data/pr92_covering_check_output.txt`. The first 344 rows (p <= 5 x 10^4) reproduce the owner's table exactly (Addendum 57).

**Theorem 1 (finite).** Every universal covering index m is divisible by each of the 933 singleton prime powers found for p <= 10^6, hence by their lcm, a number with **4260 decimal digits**; so m > 10^4259. (For p <= 5 x 10^4: 93 powers, 287 digits.) *Proof.* For a singleton clause {q^e}, a multiple of q^e is the only way to avoid gcd(m,r) | a-1 (Proposition 1). QED

| Y | accessible primes | singleton powers | digits of their lcm | log M_mand * log Y / Y |
|---|---:|---:|---:|---:|
| 5e4 | 344 | 93 | 287 | 0.143 |
| 1e5 | 642 | 145 | 491 | 0.130 |
| 2e5 | 1191 | 249 | 932 | 0.131 |
| 3e5 | 1699 | 352 | 1401 | 0.136 |
| 5e5 | 2759 | 539 | 2283 | 0.138 |
| 7e5 | 3710 | 704 | 3095 | 0.137 |
| 1e6 | 5123 | 933 | 4260 | 0.135 |

**Observation (empirical, not a theorem).** log M_mand(Y) is about 0.135 Y/log Y for Y from 10^5 to 10^6, i.e. the mandatory index grows without sign of stabilising. **The owner's 298-digit greedy index** (Magma output, parsed from `pr92_order_and_selective_cover_50000_magma.txt`) leaves **no** accessible prime <= 5 x 10^4 uncovered (an independent confirmation of that certificate, by my own class lists), but **fails at 1131 accessible primes in (5 x 10^4, 10^6]**, the first being p = 50777 (r = 6362), then 51563, 52103, 52583, 52973: the very next accessible primes already kill it.

## 2. Growth: the conditional picture

* Restricted-Koblitz count (data): accessible primes with prime order and #J(F_p) = 2q: 27 (<= 5e4), 40 (<= 1e5), 74 (<= 2e5), 168 (<= 5e5), 297 (<= 1e6; 389 accessible primes of prime order in all, largest q = 498577). Times (log Y)^2/Y: 0.063, 0.053, 0.055, 0.058, 0.057. Stable, as C Y/log^2 Y with C about 0.057 predicts (evidence only). Each such p forces a distinct prime q about p/2 | m, so the quantitative version "at least c Y/log^2 Y such primes up to Y" implies log m_opt(Y) >= c Y/log Y (1 + o(1)) (conditional on that quantitative RK, which is a Koblitz-type statement with the parity barrier).
* **Sketch of a conditional upper bound** (not a theorem here; standard but not re-derived): if N_p = kq with q > eps Y, k <= 2/eps, then N_p has no prime factor in (2/eps, z]. Assuming GRH for the Dedekind zeta functions of all Q(J[d]), the Chebotarev error (Serre's form) allows a dimension-one upper-bound sieve at level Y^c (c small), giving #{p <= Y : P^+(N_p) > eps Y} << pi(Y) log(2/eps)/log Y. In the lcm computation of `SUBGROUP_THRESHOLD_SELECTIVE_COVER` the exceptional primes then contribute << Y log(1/eps)/log Y and the rest << eps Y; with eps = 1/log Y one gets log m_opt(Y) <= log lcm{#J(F_p)} << Y log log Y / log Y. So *conditionally on both* (GRH, quantitative RK) the order of log m_opt(Y) is Y/log Y up to a log log factor, consistent with 0.135 Y/log Y above.
* Even the best imaginable growth bound is useless for the direct route: a single globally empty pair needs log Y > C (m+1)^2, i.e. m << sqrt(log Y), whereas log m ~ Y/log Y.

## 3. Theorem A: a second conditional impossibility result (not using RK)

Let Omega be the Galois closure over Q of F(sqrt(1-alpha), sqrt(1+alpha^2), sqrt(2 alpha(1-alpha^2))), F = Q(alpha), D(alpha) = 0. Its ramification is contained in the primes dividing 2 and the discriminant of D, which I computed as +-2^6 3^18 23^2 (so Omega is ramified at most at 2, 3, 23). J has bad reduction only at 2 (discriminant -256). Let Lambda be the finite set of primes ell such that Q(J[ell]) is not linearly disjoint from the compositum of Omega and all Q(J[ell']), ell' != ell (finite by Serre's open image theorem and a ramification argument: for ell not in {2,3,23} and ell >= 5 not exceptional, Q(J[ell]) is ramified at ell with maximal unramified subextension trivial). Write 2 in Lambda.

**Hypothesis (Lam).** Lambda contains no prime >= 163 (plausibly Lambda is a subset of {2, 3, 23}; I did not compute it).

**Hypothesis (T).** For infinitely many L >= 163 the following holds. Let C_L be the set of primes p whose Frobenius in the finite Galois group G_L of Omega Q(J[4 prod_{ell <= L} ell]) lies in the class set described in the proof below (equal to that of p0 = 307 on the Lambda-part; at each odd ell <= L outside Lambda, ell does not divide N_p), and let delta(C_L) > 0 be its Chebotarev density. Then
limsup_X pi(X)^(-1) #{p <= X : p in C_L and some prime ell > L divides I_p = N_p/ord(P mod p)} < delta(C_L).

**Theorem A.** Assume (Lam) and (T). Then no universal covering index exists.

*Proof.* Fix m >= 2, choose L >= max(163, largest prime factor of m) as in (T). Take p0 = 307: #J(F_307) = 326 = 2 x 163, r_{p0} = 163, A_{p0} = {3, 37, 126, 160} is nonempty (data). Define the class C_L of Frobenius elements g in the (finite) Galois group of Omega Q(J[4 prod_{ell <= L} ell]) with: g restricted to the part of level Lambda equal to Frob_{p0}; at each odd ell <= L, ell not in Lambda, g_ell in GL_2(F_ell) with ell not dividing det(1 - g_ell). Such g exist and form a class set of positive density: by (Lam) all entanglement is inside the Lambda-part, where Frob_{p0} has ell not dividing N_{p0} for odd ell in Lambda (as 163 > ell), and the remaining components range over the full groups GL_2(F_ell), in which non-eigenvalue-1 elements exist (g = 2.I for ell >= 5; g = -I for ell = 3; ell = 2 handled by the Lambda part). For p in C_L:
(i) p splits to give a qualifying target, because the existence of a root t of D mod p with 1 - t, (1-t)(1+t^2), 2t(1-t^2) all nonzero squares depends only on Frob_p in Omega, same as for p0; the point Q = (1-t, y) lies in J(F_p) and has square x-coordinate.
(ii) N_p = 2 n' with n' odd, since v_2(N_p) is determined by det(1 - rho_4(Frob)) = N_p mod 4, same as at p0 (N_{p0} = 326 = 2 mod 4); and ell does not divide n' for every odd ell <= L.
(iii) Hence J(F_p) = Z/2 x G_odd with |G_odd| = n', all prime factors of n' exceed L, and the descent kernel K = {x square} (index 2) equals G_odd. Both P (x = 1) and Q lie in K. r_p divides n'.
If p is not in the exceptional set of (T) (such p exist by (T)), then no prime ell > L divides I_p = 2 n'/r_p, so n'/r_p has no prime factor: n' = r_p, i.e. <P> = G_odd, which contains Q. So p is accessible and r_p = n' has all prime factors > L >= every prime factor of m: gcd(m, r_p) = 1. By Proposition 1 m fails: with Q = aP, gcd(m,r) = 1 divides a - 1, so km + 1 = a mod r has a solution k >= 1 and p lies in S_{km+1} (similarly for the -1 side). QED

**Remarks on Theorem A.**
* (T) is a single-point statement about ord(P): the density of primes in a positive-density Frobenius class with a large prime in the index [J(F_p) : <P>]. Heuristically the conditional probability is about sum_{ell > L} ell^-2, well below delta(C_L) (which decays like 1/log L). It is NOT implied by the joint tightness (index of <P,U>) that the odd-window programme targets, because U in <P> needs the P-only index: as computed in `KUMMER_ZQ_REDUCTION_AND_EXPONENT_GAP_2026-12-03.md`, the unconditional range for P alone is q > X^(2/3) only, and the range X^(1/4) < q < X^(2/3) is open even under GRH (the Kummer degree q^6, rank one). So (T) is not available under any hypothesis I know; Theorem A is a structural statement, not a route to a proof.
* It shows that universal covering fails for the same reason a "random" prime has small index: the obstruction is large-prime index tightness, a Chebotarev-type input at level growing with m, not Koblitz parity. Together with the RK route (which needs infinitely many primes with a prime cofactor) there are now two independent conditional obstructions.
* Why no unconditional argument is in sight: a covering index must meet every accessible prime p, and accessibility (A_p nonempty) is a thin set determined by the large-prime structure of the index; at the finite level only classes with small primes can be controlled.

## 4. Status

Proved: Proposition 1 (restated), Theorem 1 (finite divisibility, 4260 digits), Theorem A (conditional on (Lam) and (T)). Evidence only: the 0.135 Y/log Y growth, the stable 0.057 Y/log^2 Y count of 2q primes. Sketch only: the GRH upper bound. Open: ER, the existence or non-existence of a universal covering index, Problem H. #83 unchanged.
