# Attempt to exclude the finite odd eligible support of the profinite index nu; assessment of the 599-route (5 Dec 2026)

AI-authored (Claude, a language model), no human review. Nothing here is a result on Problem H. The finite odd support of nu is **not** excluded for all cutoffs; what is proved/computed is stated in section 1, what is heuristic or open in sections 2-4. Section 5 answers the owner's request for a strategic assessment (#83, 5 Dec 11:46 UTC).

Notation as in `PRESCRIBED_VALUATIONS_RESIDUAL_PARITY` and `PROFINITE_599_*`: nu = (alpha at 599, 9 at every other prime), E(nu) = the set of eligible primes p with p | N_n for all n congruent to nu modulo r_p (r_p = ord of P mod p).

## 1. What is established (finite computation, replayed with my own C code)

**Reduction (elementary).** Let p >= 5, p != 599, and let n run over integers congruent to nu mod r_p.
* If 599 does not divide r_p, then n = 9 mod r_p, so x(nP) = x(9P) mod p and p | N_n iff p | N_9. By the certified factorization of N_9 (five primes, all with chi = -1, the 42-digit factor proved prime by recursive Pocklington, Addendum 62) no such p is eligible.
* So E(nu) is contained in {p : 599 | r_p}. Write r_p = 599^a d, 599 not dividing d. The class of n mod r_p is (9 mod d, alpha mod 599^a), so p is hit iff D(1 - x(nP)) = 0 mod p for n = 9 + k d, k = alpha-class mod 599^a.

**Computation.** `code/verify/pr92_layer599_allclasses.c` finds, for every prime 5 <= p <= Y (p != 599), the exact r_p whenever 599 | r_p, and then tests **all** 599^a classes k (not just the class of the 599-adic root n_*) for a sextic hit and for an eligible hit.

| Y | primes with 599 &#124; r_p | classes tested | sextic hits | eligible hits |
|---|---|---|---|---|
| 10^6 | 135 | 80,865 | 0 | 0 |
| 2 * 10^7 | 2,195 | 1,673,007 | 0 | 0 |
| 6 * 10^7 | 6,146 | 4,039,656 | 0 | 0 |

(Data: `notes/data/pr92_layer599_allclasses_output.txt`, `..._6e7_output.txt`. The 2e7 line reproduces the earlier count 2195 and the single layer-2 prime p = 14351261, r_p = 20 * 599^2; no further layer-2 prime appears below 6e7. 6e7 took 8m49s.)

**Consequence (proved, finite).** For every 599-adic component c (any residue class mod 599^a, a <= 2) and every cutoff Y <= 6 * 10^7, the index (c at 599, 9 elsewhere) has **no eligible prime <= Y at all**. In particular S_Y(nu) = 0 is even for all Y <= 6 * 10^7, so the finite-odd-support obstruction cannot occur with any element of E(nu) below 6 * 10^7, and the arbitrary-cutoff argument is unobstructed at all those cutoffs.

**Where an obstruction would have to live.** Any element of E(nu) is a prime > 6 * 10^7 with 599 | r_p. For a = 1 it divides the unfactored cofactor C_star of R1 (111,076,162 bits); by the owner's 5 Dec Frobenius note every prime divisor of C_star has 599 | #J(F_p). For a >= 2 nothing is known beyond the existence of a nonzero resultant R_a.

## 2. Why this is not a proof (what remains)

1. C_star is unfactored (about 33 million digits); one cannot list its primes. A prime p | C_star is only a necessary condition for a hit: it additionally needs 599 | ord(P mod p), v_599(r_p) = a, and the specific class alpha mod 599^a to land on a sextic point, and chi_p = +1.
2. Layers a >= 2 are infinitely many; each needs its own R_a of height ~ 599^(2a). No uniform restriction is known.
3. Elementary counting: a layer-1 prime p kills at most 12 of the 599 classes (6 roots t of D, two points +-Q per x, and the 599 points 9P + k dP are distinct points of the group). So, if every class mod 599 were to carry an odd eligible count (the strongest form of the obstruction at level 599), at least ceil(599/12) = 50 eligible layer-1 primes would be needed. Up to 6 * 10^7 there are none.
4. **Heuristic, labelled as such, not a theorem:** the expected number of layer-1 hits above the scanned range for one given class is about 0.03-0.1 (previous estimate, `REVIEW_R1_599_TORSION_LAYER`), about half of them eligible; the 6e7 extension changes it by under 1% (the factor ln(ln C / ln Y) goes from 15.34 at Y = 2e7 to 15.27 at 6e7, ln C = 7.7e7). I did not recompute the all-class expectation; I only note that 50 eligible layer-1 primes would be needed for the all-class form of the obstruction, which this heuristic does not suggest. So "finite odd support for every admissible index" is very unlikely, "for one specific index" has probability a few percent. Neither is excluded.

## 3. Freedom vs. Jacobi (e = 1 versus e = 2)

m = 9 mod 306 forces 599 | N_m. The valuation law v_599(N_{9+306z}) = 1 + v_599(z - z_*) makes e = 1 generic (all classes except one mod 599), e = 2 forces z in a single class mod 599^2, and so on: the class alpha is determined by e. Hence the 599-adic freedom is *not* a free parameter once e >= 2 is wanted for the Jacobi flip, only for the seed layer (e = 1). I record this only to explain why the "all classes free" statement of section 1 is the relevant one for e = 1 and the single class n_* for large e.

## 4. Review of the owner's 5 Dec "Frobenius restrictions" note (commits bc745c3..8984383)

* I re-derived the group theory by hand: the six roots of D come in three opposite pairs, the group of permutations preserving the pairing is the hyperoctahedral group B_3, whose element orders are {1,2,3,4,6} (checked by enumeration), so F^12 fixes the x-coordinates and F^24 fixes Q; 599 does not divide 24 so F is semisimple on W; gcd(598,24) = 2 so rational eigenvalues are +-1; 599^2 - 1 = 358800 is divisible by 24; for even d, F^(d/2) = -1 on W gives Q + F^(d/2)Q = 18P (excluded by L2), for d = 3 gives Q + FQ + F^2 Q = 27P (excluded by T); if W is 2-dimensional with eigenvalues 1, -1 then p = det F = -1 mod 599. This is consistent and I found no gap, with two bookkeeping remarks: (i) G(x,z,w) vanishes iff x(P1 +- P2) = w, so L2 and T exclude a superset of the needed configurations, which is harmless; (ii) the caveat about an intermediate sum O in the triple case is correctly stated.
* I could **not** run `pr92_r1_frobenius_check.py` (needs SymPy, unavailable) and did not recompute L2 or T; the 14.6 kbit and 198 kbit bit-lengths and the gcds are taken from the owner's log. My earlier independent checks of R1 (mod-p equality at 14 split primes, valuations, sieve to 2e6, layer scan to 2e7) are unchanged.
* Consistency with section 1: every prime in my scan with 599 | ord(P) is a prime with 599 | #J(F_p), as the note requires; none hits.

## 5. Assessment requested by the owner (is the compression -> valuation lifting -> torsion-layer route viable for Problem H?)

My honest view: **not viable as it stands; the 599-route should not be pushed to higher layers.** Reasons, in decreasing order of strength.

**(a) The route cannot reach the mass bound, even in principle (rigorous modulo one cited theorem).** Fixing p = 599 (or any finite set S of primes), v_599(N_n) - 1 = v_599(n - n_*) = v_599(Lambda) with Lambda = n * log(306P) - log(R'), a linear form with integer coefficient n in two p-adic elliptic logarithms of points of J over the sextic field (R' = the 599-adic root point minus 9P). Lambda is non-zero for every integer n, because Lambda = 0 would make R an integer multiple of P, hence a rational point, hence D would have a rational root; D(t) = t^6 - 30 t^4 - 24 t^2 - 1 has none (t = +-1 fail). p-adic Baker-type lower bounds for linear forms in elliptic logarithms (David, Hirata-Kohno, Yu; **I have not checked the exact hypotheses or constants**) would then give v_599(N_n) <= 1 + C log n. Without any such theorem the 599-adic digit law of Addendum 61 (digits (133, 421, 248, 160, 151, 256, ...)) shows the same behaviour empirically. So any scheme that gets mass only from finitely many fixed primes contributes O(log n) to log N_n, against log H_n ~ 2 n^2 hhat(P). The owner's item 3 says "fixed-prime lifting only gives logarithmic lower bounds"; the point is that, under the cited theorem, it also gives logarithmic *upper* bounds, so it can never power SEM. Mass of size log H must come from primes that grow with n; the layered primes have p >> 599^a, and nothing controls them.

**(b) Parity barrier.** H^- is the statement that (-1)^(number of eligible primes dividing N_n) is constant along the orbit; with the Jacobi law (F.56) the product of chi_p over the odd-valuation ineligible primes is also fixed. Both are *global parities of the factorization of a sextic form at a thin sequence*. Freezing, valuation lifting and CRT constrain finitely many primes (or a profinite pattern) and leave the large cofactor free; as the owner already notes (roadmap item 3), the arbitrary-cutoff argument forces "an eligible *and* an ineligible odd-valuation prime beyond every cutoff", which is consistent with H^-. This is the shape of the sieve parity problem; I do not claim that no local or global relation can decide the parity of omega on the residual factor, only that freezing finitely many primes does not (the argument is structural, not a theorem; wording corrected 6 Dec). Equidistribution of root numbers is known (as far as I remember, not re-checked) for families through degree <= 3 factors with squarefree sieving (Helfgott); here the form is an irreducible sextic evaluated along a thin sequence of heights ~ exp(n^2), far outside that range.

**(c) The finite-odd-support obstruction is a side problem for H.** Even complete exclusion would only give: for every cutoff the frozen pattern can be chosen with even S_Y, hence two-type residual factors beyond the cutoff, which is no contradiction with H^- (as the owner says). Resolving it would need factoring C_star or a Kummer-type classification of its prime factors **and** a uniform treatment of all layers a >= 2. I would not spend more resultant construction on it. Section 1 already gives the most that can be certified cheaply (zero eligible support below 6 * 10^7 for every class).

**(d) What I would propose instead (weaker, realistic).**
1. Keep the unconditional/finite content as is: all-class freedom to 6 * 10^7 (this note), the exact seed layer, the exact first layer R1 and its Frobenius restriction.
2. State and attack the genuinely quantitative question that SEM needs, on the *prime* side: a lower bound for sum_{p | N_n, chi_p = -1} v_p(N_n) log p of the form (4 + eps) log H_n for infinitely many n, equivalently an upper bound for the eligible mass. The Kummer second-moment route (Addenda 31-58) and the order-side bounds (central-order tail, T << D^3 / log X) are the places where such quantities are actually estimated; the 599-route is not.
3. Treat "SEM implies H" separately: even infinite exact compression preserves parity (owner's item 5), so a parity-changing or orbit-transfer mechanism is a different missing ingredient, unrelated to the 599 lifts.

**Not claimed:** nothing here proves or disproves E(nu) finite odd, SEM, EC, ER, universal covering or Problem H. Part (a) rests on a cited p-adic Baker-type theorem I did not verify; (b) is a structural argument, not a theorem.

## Reproduction
`gcc -O2 -o allclasses code/verify/pr92_layer599_allclasses.c -lm; ./allclasses 20000000` (~100 s), `./allclasses 60000000` (~9 min). Output format: one summary line (hits are printed as `hit` / `ELIGIBLE HIT` lines, none occur).
