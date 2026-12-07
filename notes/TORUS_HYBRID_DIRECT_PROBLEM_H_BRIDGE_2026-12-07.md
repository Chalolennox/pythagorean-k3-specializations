# Direct bridge from hybrid torus reversal to Problem H (2026-12-07)

AI-authored proof given relying on the archived root-number and weighted-torus identities and TORUS_SMOOTH_ORDER_HYBRID_PRIME_BURDEN_2026-12-07. Independent human review pending. No new computation, no solution of H or eventual neutrality.

## 1. Exact logical connection

On the original nP branch, write
 A(n)=product_(p|F_n) (-(3/p)), K(n)=product_(p|F_n) (-2t_n/p).
Here A is the constant-radicand distinct-support factor, not the deterministic mask product C(n). The archived identities give W=A*K, and weighted neutrality of k_p implies K=product B_p, where B_p=k_p on positive even valuations and 1 otherwise. Thus H iff A(n)=K(n) infinitely often, while H^- iff A(n)=-K(n) eventually. Under eventual K=+1, H is equivalent to infinitely many A=+1. Under eventual A=-1, H is equivalent to infinitely many K=-1, precisely the negation of eventual K neutrality. The simultaneous assumptions H^- and eventual K neutrality imply eventual A=-1. Conversely eventual A=-1 and eventual K=+1 imply H^-. No assertion that the fixed radicand forces its distinct-support product to stabilize. A varies with prime support. Nonconstancy of K alone need not imply H.

## 2. Hybrid root-number sign reversal

Use T=floor(c log N), L_T=lcm(1,...,T), Y=N/log log N, U=sqrt(N/log log N) and the hybrid K_hyb from the preceding note. That proof constructs Omega(N/log N) pairwise disjoint integer pairs (n,n+L) in [1,N] with K_hyb(n+L)=-K_hyb(n), where the same shift L is divisible by L_T. It also freezes the 23 component on the chosen seed cylinder. These are actual pairs, not merely independent lower bounds on the sign counts.

For each p>=5 let A_p(n)=-(3/p) if p divides F_n, and 1 otherwise. For good p the occurrence p|F_n is a function of n mod r_p, also at 23 (where it may be read directly from t mod23). Thus A_p is periodic modulo r_p. Define A_sm(n)=product_(r_p|L_T) A_p(n), and A_rough(n)=product_(r_p not dividing L_T) A_p(n). The former is a finite product by the finite-order denominator argument and is invariant under L. The latter is pointwise finite. Since N is large enough to include r_23=10 in L_T, the special prime causes no discrepancy. Define W_hyb(n)=A_sm(n)*K_hyb(n). Then W_hyb(n+L)=-W_hyb(n) on every constructed pair. In particular each sign of W_hyb occurs Omega(N/log N) times for each large N. W_hyb is an algebraically defined hybrid sign, not the ordinary local-root-number product over a common prime cutoff: the weighted neutrality identity holds globally, not separately for each truncated prime set. At p=599 the actual local root number stays +1 throughout the prescribed hit disk. Its hybrid parity reversal cannot be interpreted as a local root-number reversal at 599.

Write
 D_rough(n)=product_(r_p not dividing L_T) [A_p(n) C_p(n)],
 R_far(n)=product_(p>Y AND r_p>U) R_p(n).
Then the full identity is W(n)=W_hyb(n) D_rough(n) R_far(n). This groups potential cancellations of the support component and deterministic masks at the same prime before counting witnesses. If H^- holds then on each sufficiently late hybrid reversal pair the tail product D_rough*R_far must reverse. Since the pairs are disjoint and finite initial indices affect only O(1) pairs, there are Omega(N/log N) such pairs. Equivalently, on Omega(N/log N) distinct indices with W_hyb=+1, the omitted product is -1. Consequently at least one of these types accounts for Omega(N/log N) indices in each sufficiently large window (constants uniform; the type can vary):
 (i) a prime p with r_p not dividing L_T and A_p(n) C_p(n)=-1;
 (ii) a prime p>Y, r_p>U with R_p(n)=-1.
For (ii) the preceding bound of twelve indices per prime implies Omega(pi(N)) distinct witness primes. For (i), no square divisor or distinct-prime lower bound at the same scale follows in general, since A_p can be negative already at valuation one. At a hit, let d=min(s_p,e0) be the deterministic baseline depth. For d odd, A_p C_p=-(3/p); for d even, A_p C_p=-(3/p)k_p=-chi_p. This is an exact formula combining the support and baseline factors. Outside hits both are 1. The fixed p=23 is not in the rough product eventually.

In particular a sufficient condition for H is that for infinitely many N, the union of the two omitted witness populations has o(N/log N) indices (or an upper count smaller than the lower bound for positive W_hyb indices). It is enough to bound the actual negative tail product, retaining all parity cancellations. This is not proved. Alternatively, since there are Omega(N/log N) disjoint reversal pairs, H holds if along infinitely many windows a positive fraction of them have identical combined tail sign at both endpoints. No proof of such a fraction for the actual arithmetic sequence.

## 3. Scope

This transfers the existing quantitative reversal mechanism directly to H^-, without assuming eventual neutrality of K or constancy of A. It also exposes why a square-divisor bound for K alone cannot settle H: the additional support factor may compensate via primes of valuation one. The remaining rough-order support and far rare terms must be analyzed jointly. No main or PR83 change.
