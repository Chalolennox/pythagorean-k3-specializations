# Primary-adjusted transition orders and a joint prime-counting-scale obstruction (2026-12-07)

AI-authored proof given, relying on the archived local identities and hybrid reversal-pair construction; independent human review pending. Continues PROBLEM_H_PRIME_COUNTING_SCALE_TARGET and TORUS_HYBRID_DIRECT_PROBLEM_H_BRIDGE. No new numerical execution. Does not prove H_pi or H.

## 1. Restrict to the actual seed progression

Use the hybrid reversal pairs (n,n+L) in [1,N], disjoint, with m_N >> N/log N, from TORUS_SMOOTH_ORDER_HYBRID_PRIME_BURDEN and TORUS_HYBRID_DIRECT_PROBLEM_H_BRIDGE. Here q=599^h is the least 599-power >2T, T=floor(c log N), and q|L with v_599(L)=h. All starting indices satisfy n=alpha mod q, where alpha is the fixed local root index. Let a be its least nonnegative representative and write n=a+qj. Both endpoints are in this residue class; the possible j for n in [1,N] form an interval of length at most X=ceil(N/q)+1. Thus X asymp N/log N and m_N >= c_* X for some fixed positive c_*, after sufficiently large N. Do not replace the selected pairs by all candidate pairs when interpreting sign averages.

For each prime p in the rough-order support/baseline product, define V_p(n)=A_p(n)C_p(n) as in the direct bridge note; it is periodic modulo r_p and is +1 outside the at most twelve hit classes. Set d_p=r_p/gcd(r_p,q). Define the transition factor J_p(j)=V_p(a+qj)V_p(a+qj+L). It is periodic modulo d_p, and negative on at most 24 classes modulo d_p: each hit class modulo r_p pulls back to either no class or one class modulo d_p, by the linear congruence qj=a' mod r_p. In particular the count of starts with J_p=-1 is <=24(X/d_p+1). This covers ordinary first-power support factors and exceptional masks jointly. The prime 23 is already frozen and absent from the rough product.

There is an exact further invariance: r_p|L iff d_p|(L/q). Indeed q|L, and r_p|q times (L/q) iff r_p/gcd(r_p,q)|(L/q). If this holds J_p=1, even if the prime was not in the smooth hybrid support cutoff. In particular d_p<=T and coprime to 599 guarantees this invariance, since L/q is divisible by the prime-to-599 part of lcm(1,...,T). Do not assert the same for d_p divisible by 599. Transition factors, not merely negative endpoint factors, are counted in what follows.

## 2. Group the low adjusted orders, keeping exact cancellations

For each d>=1 set J_d(j)=product_(p rough:d_p=d) J_p(j). This is a finite product: every associated r_p divides qd, so p divides one of finitely many fixed division-polynomial denominators. It is periodic mod d. Let b_d(N) be the number of negative residues in this grouped transition sign. This depends on N through the hybrid cutoff, q,a,L. It is zero whenever d|L/q. It retains cancellations across distinct original reduction orders sharing the same adjusted order.

Put S_N=sum_(1<=d<=X) b_d(N)/d. The number of selected pairs where any low-adjusted-order group reverses is bounded by
 sum_(d<=X) b_d(N)(X/d+1) <= 2X S_N.
This is a finite sieve bound on actual candidate indices, not a limiting Haar argument. In particular all primes with d<=X can be grouped by r|qd, and the low-order data are in principle finite, although the required exact factorizations may be impractical. No estimate that S_N tends to zero is proved.

## 3. Distinct-prime burden for both kinds of high-order transitions

For d_p>X, a prime contributes at most 24 (X/d_p+1)<=48 candidate starts. For the far rare product R_far, its negative events at p>Y=N/log log N and r_p>U=sqrt(N/log log N) lie in at most twelve classes modulo p*r_p>N. At most twelve actual endpoint indices in [1,N] can therefore carry such a factor, and disjointness of the selected pairs gives at most twelve pair transitions. For either kind of prime, we only retain it if it changes the corresponding sign on at least one selected pair. Even if one prime is of both types, it serves at most 60 pair transitions in the union.

For high adjusted ordinary factors with p<=Y the total possible incidence is <=48*pi(Y)=o(X); the far rare factors are already restricted to p>Y. Let B_N count distinct primes p>Y actually serving at least one transition of either the high adjusted ordinary factor (d_p>X) or the far rare factor. This is finite because there are finitely many endpoints and each F_n has finite support. If both low grouped product and all high/far individual transitions are positive on a pair, the combined omitted sign D_N agrees at the two endpoints. Such a pair gives one positive full root number, because the hybrid root sign reverses. Hence
 P_W(N) >= m_N - 2X S_N - 60 B_N - 48*pi(Y).
The lower bound can be negative; P_W is always nonnegative. This is a sufficient lower bound, not an equality or a probabilistic model. It uses the actual transition signs and permits low-order group cancellations.

Consequently H_pi follows if S_N=o(1) and B_N=o(pi(N)) along an unbounded sequence of N. More generally any fixed gap below m_N in the combined upper bound suffices. Conversely if H_pi fails then P_W(N)=o(X), so
 2 S_N + 60 B_N/X >= c_* - o(1).
In particular at least one of the low adjusted grouped transition mass and the distinct large-prime transition count must be bounded below by a positive constant at their respective scales, for every sufficiently large N (type may vary). This extends the distinct-prime burden to ordinary support transitions, not just even-valuation rare corrections, as long as their adjusted orders exceed X.

One may replace Y by eta*N in the definition of B_N for a sufficiently small fixed eta>0, counting far rare transitions with Y<p<=eta*N in the discarded part too. Their incidence is at most 60*pi(eta*N)=O(eta X), by disjoint pairs, the far rare bound and the adjusted-order bound. Choose eta small relative to c_* and the uniform q/log N constants. Then failure of H_pi still forces the same dichotomy with B_N counting primes p>eta*N. This strengthens the prime-size threshold to linear scale, at the expense of an explicit fixed fraction of the guaranteed pairs. It does not bound primes above that threshold.

## 4. Limitations

The literature search for parity along elliptic orbits located Helfgott, Root numbers and the parity problem (arXiv:math/0305435), and On the behaviour of root numbers in families of elliptic curves (arXiv:math/0408141); their abstracts concern averages in families, and no applicable orbit-specific parity estimate was located in this search. No detailed theorem from either paper is invoked. The actual estimates S_N=o(1) and B_N=o(pi(N)) remain open; the generic ordinary support transition may involve a prime of valuation one. The new criterion isolates exact grouped transitions and extends the distinct-prime obstruction to the high-adjusted-order ordinary sector. It does not give a contradiction to failure of H_pi, and it is not equivalent to H_pi because other indices can supply positive root numbers. No main or PR83 change.
