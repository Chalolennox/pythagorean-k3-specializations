# Singleton clauses and conditional obstruction to universal covering (2026-12-04)

Follow-up to SUBGROUP_THRESHOLD_SELECTIVE_COVER_2026-12-04.md. Original nP branch only; J:y²=x³−2x²+2x, P=(1,1), t_n=1−x(nP), S_n eligible radical support of F.56. AI-derived proofs pending independent review. No proof of Problem H.

## Removing the cutoff: two distinct targets

Let m_opt(Y) be the minimum positive integer satisfying the exact finite covering clauses for all primes 5<=p<=Y; it is nondecreasing. A universal covering index m>=2 is an integer such that S_{km−1}=S_{km+1}=empty for all positive k. By exact subgroup congruences this is equivalent to satisfying all clauses at all primes. Such an index exists iff m_opt(Y) remains bounded (equivalently eventually stabilizes), since the nested constraints and monotonicity give a fixed minimizing integer when the sequence stabilizes. If the minimizing integer is 1, take any multiple >=2. Universal covering implies ER and H, but is stronger than either.

A different sufficient condition for a *single* globally empty pair is log Y > C(m+1)^2 for a constant C bounding log |F(t_{m±1})| via log H(t_n)=2 hhat(P)n²+O(1) and |Phi(a,b)|<=56H^6. Then no prime factor above Y can occur. In particular m_opt(Y)=O((log Y)^(1/2−epsilon)) along an unbounded subsequence suffices, for any fixed epsilon>0. If resulting indices are unbounded this gives ER; if bounded, monotonicity already gives a universal covering index and hence ER. The qualitative log m_opt(Y)=o(Y) theorem is far too weak to guarantee this. No self-certifying growth bound claimed.

## Singleton characterization (proved)

At a good prime p>=5, let r=ord(P mod p), Q=aP an accessible eligible target, A_p the accessible classes, and c=(a−1) mod r. Since t_1=0, D(0)=−1, c!=0. The covering clause is
C_{p,a}={q^(v_q(c)+1): q|r, v_q(c)<v_q(r)}.
The order of Q−P is r/gcd(r,c). Its distinct prime divisors are precisely the base primes of C_{p,a}. Therefore C_{p,a} is a singleton iff ord(Q−P) is a nontrivial prime power. If r=q^e s with gcd(q,s)=1 and ord(Q−P)=q^f, then C_{p,a}={q^(e−f+1)}. Every valid m must be divisible by that prime power, and singleton clauses alone impose the lower bound M_mand(Y)=lcm of all singleton powers observed up to Y. If their base primes are infinite in number, or the exponents for some fixed base prime are unbounded, no universal covering index exists. The converse need not hold: multichoice clauses could also force divergence. No general infinitude theorem for singleton bases is claimed.

## Independent finite computation

The Python audit code/verify/pr92_singleton_audit.py was actually executed in the current session with B=50000. It exhaustively enumerates the finite-field sextic roots by modular arrays, screens x, y² and eligibility square conditions, counts #J(F_p) by exact quadratic-character enumeration at qualifying primes, determines ord(P) by its prime factors and exhaustively traverses the entire cyclic orbit (independent of the Magma BSGS). It checks symmetry and gap-two disjointness, then builds every distinct clause and records one witness per singleton. Output notes/data/pr92_singleton_audit_50000.txt. Integer array arithmetic is safe at the configured bound; increasing B requires reviewing integer overflow and running costs. Exact computations agree with the user-provided Magma data at 50000. This is a new actual replay; earlier chat assertions of independent execution without recorded replay should not be treated as certificates.

Y | qualifying | accessible | classes | distinct clauses | singleton powers | distinct bases | max singleton | digits M_mand
2000 | 27 | 17 | 42 | 28 | 9 | 9 | 761 | 15
5000 | 65 | 44 | 108 | 68 | 22 | 21 | 2003 | 46
10000 | 110 | 74 | 170 | 113 | 33 | 32 | 3967 | 74
20000 | 237 | 156 | 362 | 237 | 53 | 52 | 8641 | 136
30000 | 331 | 218 | 508 | 324 | 63 | 62 | 12041 | 169
40000 | 435 | 278 | 648 | 406 | 76 | 75 | 19963 | 220
50000 | 542 | 344 | 790 | 491 | 93 | 92 | 24329 | 287

91 singleton powers are primes; the remaining two are 16 and 125, with witnesses (p,r,a,N)=(20357,10240,1481,20480) and (2551,1250,1051,2500). The base 5 occurs both as 5 and 125. The exact mandatory integer and all 93 witnesses are archived. 37 distinct singleton powers have at least one witness with r prime; 56 have only composite-order witnesses in this range. 26 distinct singleton powers have a witness with #J(F_p)=2q, q an odd prime. These counts are about distinct singleton powers, not counts of reduction primes. The largest six mandatory primes are 24329,24203,23021,22531,21577,20717. The archived representatives a are the first in sorted order; negated witnesses are equally valid for prime orders. Continued growth is evidence only, not an asymptotic proof.

## Restricted Koblitz obstruction (conditional)

Suppose #J(F_p)=2q for an odd prime q, and there is at least one qualifying sextic target satisfying x=1−t a nonzero square, y²=x(1+t²) a nonzero square and g=2t(1−t²) a nonzero square. The rational 2-isogeny with kernel generated by T=(0,0) and its dual give the usual descent map whose kernel is the image of the dual isogeny, consisting of O and points with nonzero square x (with the special x=0 class treated separately). Over the finite field, the isogenous curve has the same number 2q of points and the dual isogeny has rational kernel of order 2, so the image has size q. Since P=(1,1) is nonidentity and has square x, it generates this subgroup. Thus every qualifying target is accessible and not ±P. Its translated order ord(Q−P)=q, forcing the singleton {q}. This proves that every valid all-multiplier covering index for this p is divisible by q. The exceptional x=0 case is excluded by D(1)=-54 at p>=5. Good reduction holds for all p>=5.

Conjectural restricted Koblitz hypothesis RK: infinitely many rational primes p have #J(F_p)=2q with q an odd prime and at least one qualifying sextic target on the nP square-x branch. This is stronger than merely a Koblitz-type conjecture for the group order, since it imposes the simultaneous sextic and square conditions. RK implies infinitely many distinct mandatory primes q by Hasse (each fixed q bounds p), so m_opt(Y) tends to infinity and universal covering is impossible. No claim that RK is known, or that its local congruence constant is positive; the compatibility with the sextic/eligibility splitting fields and joint torsion representations needs checking, including small moduli. Reference for the general refined Koblitz framework: D. Zywina, A refinement of Koblitz's conjecture, International Journal of Number Theory 7 (2011), 739–769 (bibliographic reference, not a theorem proving RK). Even a proof of nonexistence of universal covering would not refute ER or H: individual central indices may avoid all eligible primes without excluding them for every multiplier.

## Next questions

1. Establish or refute local compatibility for RK with the qualifying-root condition in the joint torsion and target fields.
2. Investigate singleton mechanisms for composite r, especially small cofactors and higher prime powers; do not infer infinitude from the finite table.
3. If possible derive an unconditional obstruction to universal covering without relying on prime-order infinitude, or else seek a direct construction for individual indices rather than universal multiplier exclusion.

The data support continued growth, but the universal conjecture and global tail remain undecided. No changes to canonical paper or PR83.
