# Prescribed valuations at 599 and arbitrary-cutoff residual parity (2026-12-05)

AI-authored (ChatGPT), no human review. Proof given = mathematical deduction awaiting independent review; Observed = finite computation. Original nP branch only. Uses the canonical paper's root number and period-six Jacobi laws (Appendix B, F.53, F.56), not a fresh proof of them. No conclusion on Problem H, SEM or exact compression recurrence.

## 1. Definitions and local input

J:y²=x³−2x²+2x, P=(1,1), t_n=1−x(nP)=u_n/v_n in lowest terms, H_n=max(|u_n|,v_n). D(t)=t^6−30t^4−24t²−1, Phi(u,v)=v^6 D(u/v), N_n=|Phi(u_n,v_n)| (prime to 6). For p|N_n write chi_p=(2t_n(1−t_n²)/p) using the reduction of t_n, e_p=v_p(N_n). This equals (ab/p) for the Pythagorean triple of t_n. M_n=prod_{chi_p=+1}p. The root-number formula on this branch is W_n=(-1)^omega(M_n), independent of valuations. The Jacobi law gives prod chi_p^e_p=−1 when n=3 mod 6. H^- denotes W_n=−1 for every sufficiently large n, i.e. failure of the positive-root-number recurrence on this branch, not by itself a finiteness theorem for rank-two specializations.

At p0=599 the order of P is r0=306, and 9P reduces to a simple sextic target with chi_599=−1. Seed t_9=360706316862320/1115133122044881. The executed script code/verify/pr92_valuation_lift_599.py verifies the order, nonzero y, eligibility character, and the following congruences modulo 599²:
n=9: t=325759, D(t)=5391=9*599;
n=315: t=159237, D(t)=53910=90*599;
n=40707: t=65194, D(t)=0.
The derivative D'(t) is 157 mod 599, and the normalized first difference of D along addition of 306P is 81 mod 599. These are exact modular checks, not large-integer factorization.

## 2. Arbitrary valuation lifting (Proof given)

Since r0P belongs to the kernel E_1 of reduction at p0, its formal parameter is in p0 Z_p0. If it belonged to E_2, the two affine t values at n=9,315 would agree modulo p0², contradicting the computed first difference. Thus its formal parameter has exact valuation one. For p0 odd with good reduction the formal group multiplication by p0 increases this valuation by exactly one; equivalently the formal logarithm identifies E_1 with p0 Z_p0 preserving valuations. The map t on the residue disk of 9P has unit first derivative with respect to the formal translation coordinate because y(9P) is a unit and t=1−x. The polynomial D has unit derivative there. Consequently for n=9+r0 z and z in Z_p0 the function D(t_n)/p0 has unit derivative and first-digit affine law 9+81z mod p0. More explicitly, translation by j r0 p0^(k−1)P changes D(t_n) modulo p0^(k+1) by j times a unit multiple of p0^k for k>=1. The multiplier mod p0 is independent of the digit j. Thus for each k there is exactly one lift of a solution of D(t_n)=0 mod p0^k to a solution modulo p0^(k+1). Since the affine denominator is a unit, these are also the valuations of N_n. This yields a unique compatible root in the disk n=9 mod r0 in the variable z in Z_p0; write alpha=9+r0 z_* for its p0-adic index component. For each e>=1 the valuation is exactly e on p0−1 of the next digit classes modulo r0 p0^e above the root class modulo r0 p0^(e−1). In particular every positive integer e occurs on infinite arithmetic progressions, all with n=3 mod6 and chi_599=−1.

Executed successive root lifts (the chosen representatives also have exact displayed valuation, checked one digit further):
e=1 n=9;
e=2 n=40707 (digit133);
e=3 n=77207481 (digit421);
e=4 n=27305897769 (digit248);
e=5 n=10549877176809 (digit160);
e=6 n=5959025187288615 (digit151);
e=7 n=6046773581172618279 (digit256).
These are representative indices, not asserted globally least indices of valuation e. The existence for arbitrary e is the formal-group deduction, not numerical extrapolation.

## 3. Million-prime cutoff (Observed and finite consequence)

For 5<=p<=Y, p≠599, decompose r_p=d_p 599^a with gcd(d_p,599)=1. Prescribe n=9 mod d_p and n congruent to the chosen 599-adic lift modulo 599^a. For a=0, the original t_9 reduction is unchanged. Trial division of the exact seed N_9 proves no prime other than 599 divides it through Y=10^6; this does not need the primality of its large archived factors.

For a>0 the group order lies in the Hasse interval and is a multiple of 599. The script enumerates every such candidate N; if [N]P=O, factor N and strip prime factors while preserving annihilation to obtain the exact order r_p (N need not itself be the actual group order). If no candidate annihilates P then 599 cannot divide r_p. This is exhaustive for the affected orders. The script checks both p0-adic digit prescriptions n=40707 or n=77207481 modulo 599^a. Hasse bounds r_p<599³ throughout. It finds 17 affected primes p≠599 through 10^5, 135 through 10^6, maximum a=1, and no new sextic hit for either prescription. The maximum a=1 makes the check valid for every valuation e>=2, since all these lifts agree with 40707 modulo 599. No claim about primes above 10^6.

Take L_Y^prime-to-599=lcm(6, all d_p for p<=Y, p>=5 including p0), omitting all powers of 599. For e>=2 choose one exact-valuation class from section 2, with index n_e modulo r0 599^e, and impose n=9 mod L_Y^prime-to-599 and n=n_e mod 599^e. These are compatible since r0 divides L_Y^prime-to-599 and n_e=9 mod r0. CRT gives an infinite progression. For each such n the only prime <=10^6 dividing N_n is 599, with exact exponent e. In particular for every even e>=2, put N_n=599^e C_n; all prime divisors of C_n exceed 10^6, and by the period-six law prod_{p|C_n} chi_p^e_p=−1. Hence C_n contains at least one ineligible prime with odd exponent, unconditionally. Under H^- it also contains at least one eligible prime; the two are distinct. Therefore for all sufficiently large n on each such progression,
599^e p q | N_n, p,q>10^6, chi_p=+1, chi_q=−1, v_q(N_n) odd,
omega(N_n)>=3 and Omega(N_n)>=e+2.
The 599-adic construction is unconditional; the eligible residual factor in this statement is conditional on H^-.

## 4. Arbitrary cutoff without assuming compatibility persists (Proof given)

For any finite Y>=599, let A=max(1, max_{5<=p<=Y,p≠599} v_599(r_p)). Let L' be the prime-to-599 part of lcm(6,r0,{r_p:5<=p<=Y}). Choose a positive seed m=9 mod L', m=alpha mod 599^A, with exact 599 valuation e0>=A+1, possible by section 2 and CRT. At every p≠599 up to Y set f_p=v_p(N_m); these are finite since the sextic has no rational roots. Stabilize these valuations by the congruence n=m mod r_p p^f_p: the reduction modulo p^(f_p+1) of nP is fixed by this modulus, since r_p P lies in E_1 and multiplication by p^f_p carries it into E_(f_p+1). If f_p=0 this is just stability of non-divisibility modulo p, including the case of reduction O. If f_p>0, affine denominator is a unit, so equality modulo p^(f_p+1) indeed fixes the exact valuation. The character is fixed when the prime divides N_m.

Let C be the lcm of these periods for p≠599 and of 6,r0. Its 599-adic exponent is <=A, because p^f_p contributes no factor 599. Thus n=m mod C is compatible with every exact valuation e>=A+1 at 599, by CRT and the common first A digits of the lift. This fixes all other small-prime valuations and their characters while permitting either parity of e at 599. Define S_Y=number of eligible primes <=Y in the frozen local pattern, and J_Y=product over p≠599,p<=Y,p|N_m of chi_p^f_p. The Jacobi sign of the residual prime-to-all-small-primes part is exactly
J_tail = −J_Y*(-1)^e.
Choose e>=A+1 of the parity making J_tail=−1, and arbitrarily large with that parity. The residual then contains an ineligible prime >Y with odd valuation. This proves unconditionally that infinitely many distinct ineligible primes occur at odd valuation along the nP branch, even with arbitrarily high prescribed minimum valuation at 599 and n=3 mod6. Every such finite local construction gives an infinite progression. It does not say that the same N_n contains arbitrarily many distinct such primes.

Under H^-, the eligible residual parity is 1−S_Y mod2. If S_Y is even, the same progression forces both opposite-character residual prime types beyond Y. If S_Y is odd, an eligible prime beyond Y is not forced. This is the precise remaining obstruction to extending the two-type conclusion to every cutoff.

There is a useful dichotomy: the local support for p≠599 is determined by the coherent profinite index with 599-adic component alpha and all other primary components 9. Increasing Y does not change the earlier support, because every r_p has finite prime-power components. If its eligible support is infinite, the parity S_Y is even at arbitrarily large cutoffs (one prime enters at a time). If the support is finite of even size, the same is true. Only a finite odd eligible support of this profinite index prevents arbitrarily large even-parity cutoffs by this method. Neither alternative has been ruled out. This is not a root number assigned to a profinite point.

## 5. Height barrier and compression

The homogeneous sextic satisfies N_n<=56H_n^6. Any exact-support rational witness of height B satisfies M_n<=56B^6. Thus if H^- forces an eligible prime >Y beyond a frozen even support of product K, then B>(YK/56)^(1/6). This excludes witnesses of bounded absolute height on those progressions, not all shorter witnesses relative to H_n.

The earlier exact CRT exclusion test is also valid: for known eligible mass M, each eligible-root CRT lattice has determinant M. If M>2(H_n−1)^2, every primitive vector in the smaller square is parallel to its Euclidean shortest vector: otherwise their determinant is >=M but the product of their lengths is <=2(H_n−1)^2. A shortest vector of nonprimitive integer coordinates cannot yield a primitive vector on that line in the lattice. Test shortest-vector primitivity, denominator nonzero and square membership to decide the necessary known-support condition exhaustively. If no smaller candidate survives, exact compression is excluded, regardless of unfactored remaining primes. Also if U is the product of eligible primes with unique eligible root, U divides the cross determinant with the original parameter, so U>(H_n−1)(|u_n|+v_n) excludes any distinct shorter witness. No uniform lower bound for U established.

A fixed valuation e contributes e log599 to ineligible mass, whereas log H_n=2 n² hhat(P)+O(1) (height comparison with x(nP) and t=1−x). Along each fixed progression the normalized forced contribution tends to zero. Even with e growing, one can choose representatives n at least r0 599^e, so the ratio of this prescribed mass to log H_n is O(e*599^(−2e)); this demonstrates why ordinary CRT lifting does not by itself force a positive fraction of logarithmic height. It is not a lower bound on the least possible representative. The extra residual primes >Y supply only lower bounds of order log Y, not the order n² mass needed for SEM. No contradiction to H^- obtained; no uniform compression exclusion, SEM, EC or rank claim.

## 6. Provenance

The standalone Python certificate was executed locally with PASS after correcting an even-modulus issue in the seed reconstruction (final odd modulus 10^100+1). Exact final output archived in notes/data/pr92_valuation_lift_599_output.txt. The arbitrary-cutoff theorem and formal-group proof need independent review. No new factorization of large N_n performed. The earlier 11 negative compression observations are not newly certified in this note; the exact criterion is recorded, and archived primality qualifications remain. Canonical paper and PR83 unchanged.
