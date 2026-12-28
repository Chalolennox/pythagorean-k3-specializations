# Exceptional lifting: order certificate without prime cutoff, and precise primary-tail target (2026-12-06)

AI-authored proof and executed finite certificate; independent mathematical review pending. Continues TORUS_EXCEPTIONAL_LOCAL_KUMMER_SCAN and TORUS_REGULAR_SQUARE_DIVISOR_TAIL. No H assumption, no proof of exceptional finiteness or full torus sign variation.

## 1. Relation to elliptic Wieferich theory

For p>=5 the group order of J(F_p) is coprime to p (rational two-torsion and Hasse; p=5 checked separately). The earlier local quotient Lambda_p(Q)=log_J([#J(F_p)]Q)/p mod p is an elliptic Wieferich quotient. The simultaneous condition Lambda_p(P)=Lambda_p(A)=0 at an accessible simple target A is a simultaneous exact-zero problem. Nicholas M. Katz, Wieferich past and future, section 7, Conjectures 7.1 and 7.4 (https://web.math.princeton.edu/~nmk/wieferich40.pdf, printed p.8; page image inspected) formulates equidistribution of normalized elliptic Wieferich quotients for a rational nontorsion point and for a basis of a non-CM curve's rational Mordell-Weil group. The target here is algebraic rather than rational; this is not a direct application of Conjecture 7.4. Even an appropriate extension of ordinary equidistribution controls fixed neighborhoods, not shrinking exact-zero events at scale 1/p. It does not establish finite simultaneous exceptions or the weighted primary-tail bound. A uniform model with independent zero probabilities of order 1/p for the two marked points would predict summable simultaneous probabilities, but is heuristic, not an assumption in the certificate below.

## 2. Exact valuation-preserving order certificate

Let w_m=psi_m(P) for the original integral model. The standard division-polynomial recursions start with w_0=0,w_1=1,w_2=2,w_3=3,w_4=-20. Then x(hP)=1-w_(h-1)w_(h+1)/w_h^2. Write U_h=w_(h-1)w_(h+1), V_h=w_h^2. For good p>=5,p!=23 of exact reduction order r, p divides w_r, p does not divide adjacent w's, and v_p(w_r) is the formal depth (since v_p(x(rP))=-2v_p(w_r)). Also p does not divide V_h for 0<h<r.

Define b_r as |w_r| with every factor supported on 2,3,23 or on any w_(r/l) for a prime l|r completely stripped. Its prime divisors have exact order r, and all their original exponents are retained. This is not a radical computation. Use F(U,V)=U^6-30U^4 V^2-24U^2 V^4-V^6. For an exceptional square-hit prime p, [r]P is O modulo p^2, so every sextic hit n reduces modulo p^2 to hP with 1<=h<=floor(r/2), up to sign, using x(-Q)=x(Q). The residue h=0 reduces to O and cannot hit, and h=1 has t=0 and D=-1. Consequently exceptional square-hit occurrence is equivalent to p^2 dividing gcd(b_r,F(U_h,V_h)) for some 2<=h<=floor(r/2). The valuation of the homogeneous value equals that of D(t_h) at p, since V_h is a unit; cancellation of the original rational fraction does not affect this valuation. Conversely p^2 dividing this gcd certifies both [r]P=O mod p^2 and a square hit at h. This need not itself certify a nonneutral even valuation, so the criterion excludes a potentially larger population.

Thus a finite order scan excludes ALL contributing exceptional primes at those reduction orders, without any upper bound on p and without complete factorization of the division-polynomial values.

## 3. Executed certificate

Adapted existing order-side scan, preserving full gcd valuations rather than only eligibility. Source code/verify/torus_exceptional_order_certificate.cpp; compiled g++ -O3 with GMP, executed to R=300 and R=450 in the local container. Complete latter stdout notes/data/torus_exceptional_order_certificate_450.txt. SymPy factorint/isprime replay checked each emitted gcd has precisely one prime factor of exponent one (all below 10000, hence deterministic small-prime verification; the small primality checks can alternatively be done by trial division).

R=300: 18 nontrivial gcds, all prime, no square gcd.
R=450: 36 nontrivial gcds, 25 distinct primes, maximum 9391, all prime, no square gcd.
No unresolved factors. Every prime with 5<=p, p!=23 and exact order <=450 is therefore excluded from the simultaneous exceptional-square population, regardless of magnitude. This is a complementary finite certificate, not a new asymptotic estimate. Earlier archived order-side computations are acknowledged; the new execution specifically retains and checks square divisibility.

## 4. A precise sufficient weighted hypothesis for the full small-prime product

Let E be the set of exceptional primes p>=5,p!=23 with at least one negative-character square-hit disk (one may use the larger set of all simultaneous square hits instead). Write r_p=599^{j_p} d_p, gcd(d_p,599)=1. The following single sufficient hypothesis is stronger than bare summability of 1/r_p:
    sum_(p in E) 1/d_p < infinity.                                      (S)
Indeed sum_E 1/r_p converges, hence all exceptional contributions define a product Haar-almost everywhere by Borel–Cantelli, since at most 12/r_p of the indices can contribute. Furthermore, for q=599^h,
    q sum_(p in E:599^(h+1)|r_p) 1/r_p
       <= sum_(p in E:j_p>h) 1/d_p -> 0.
The exceptional change probability under the 599-primary translation of the preceding proof is bounded by 24 times that tail. Thus it is o(1/q), as required to preserve the positive flip probability at the certified regular prime 599. The regular-primary change estimate is already O(1/(q log q)); prime 23 is unaffected. Under (S) the full Haar product (including exceptional primes) has both signs with positive measure.

For actual n<=N, an exceptional prime has at most 12(N/r_p+1) hit indices, so the normalized omitted exceptional contribution for Y<p<=N is at most 12 sum_(p in E:p>Y) 1/r_p + 12*pi(N)/N. Under (S) this tends to zero in the iterated cutoff limit. Together with the preceding regular-tail estimate this transfers both positive Haar sign frequencies to the full growing cutoff p<=N, including all exceptional primes. It leaves the square-divisor tail p>N unresolved. Bare summability of 1/r_p suffices for existence and cutoff transfer, but does not by itself yield the o(1/q) primary-tail estimate for nonconstancy; the distinction is important. Finiteness of E implies (S), but (S) permits infinite exceptional populations.

No proof of (S), no new prime-side estimate, no resolution of very large prime squares or the distinct constant-radicand product. Main and PR83 unchanged.
