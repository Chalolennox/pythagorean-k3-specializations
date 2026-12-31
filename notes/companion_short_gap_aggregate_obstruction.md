# Aggregate short-gap obstruction for the full companion

2026-12-18, PR93. Follows companion_five_gap_application.md and original_transfer_frequency_rank_four.md. Exact conditional obstruction and finite-word edit inequality, not proof of full-sign recurrence or a tail estimate. Main and PR83 untouched.

Write m for the odd index n=2m+1. Let u,v be the full original and companion positive bits, g the exact opposition bit; v=u XOR g. If u is eventually zero, v=g eventually. The transfer's first-return gaps are exactly 5,8,9,17,22, each of positive natural density. The cutoff-1000 inherited companion model has exactly the gaps 1,...,13, all positive density. These are different words. Infinitely many occurrences of *any* gap among 1,...,13 is NOT sufficient for contradiction (5,8,9 are shared). It suffices to prove infinitely many occurrences in the union {1,2,3,4,6,7,10,11,12,13}; infinite pigeonhole then gives a particular forbidden gap, without identifying it. Another sufficient condition is that all sufficiently late full-companion return gaps be at most 13: eventual u=0 would require both 17 and 22 to recur. If v has finitely many positive bits already, eventual u=0 is impossible since g has positive density.

## 1. Aggregate target without identifying a gap

Using a,c,h and the exact masses of original_transfer_frequency_rank_four.md, define
 M5=-2-2c+10h,
 M8=M9=1-2a-2h,
 M17=10+2a-2c-32h,
 M22=-8+2c+24h.
 gamma=2-2a-2c-2h.
 S=M5+2M8=-4a-2c+6h.
 lambda=S/gamma=0.504419618... .
Under eventual u=0, the fraction of full-companion successive positive return gaps at most 13 tends to lambda, and the fraction exceeding 13 tends to 1-lambda=0.495580382... . Hence the following independently established claims would each suffice to rule out eventual negativity:
 (i) limsup of the short-gap fraction exceeds lambda;
 (ii) its limit exists and is different from lambda;
 (iii) its limit exists and is algebraic.
The third follows from the established algebraic-linear independence of M5,M8,M17,M22: an algebraic lambda would give
 (1-lambda)(M5+2M8)-lambda(M17+M22)=0,
 a nontrivial algebraic coefficient relation. No claim of algebraicity for full-companion frequencies is made. The cutoff model short-gap fraction equals 1, but passing this to the full word requires an independent estimate.

A second aggregate criterion uses only fixed-length cylinders. Each gap j contributes max(j-13,0) starts of a length-13 all-negative block. Under eventual u=0, the natural frequency of that block in v is
 Z=4M17+9M22=-32+8a+10c+88h=0.275229403... .
Under the cutoff-1000 model the same block never occurs. Thus establishing liminf of the full-companion length-13 all-negative frequency strictly below Z would suffice. This test needs neither individual return-gap counts nor a limiting denominator. Boundary terms for the transfer are bounded by its maximum gap, 22.

Inherited rational endpoint intervals:
 a in [0.201763359055,0.201763361430],
 c in [0.464129364909,0.464129365225],
 h in [0.295679871273,0.295679875780].
Substituting extrema in these affine formulas and dividing positive bounds gives 0.504419 < lambda < 0.504421 and 0.275229 < Z < 0.275230. The more precise decimals above are approximations, not certified to every digit.

## 2. Quantitative stability of the aggregate statistic

For a binary word w on m=0,...,N-1 let A_N(w) count ones, and S_N(w) count consecutive pairs of ones (both endpoints within the word) of separation <=13. Put Q_N(w)=S_N(w)-lambda A_N(w).

Inserting one one-bit between two existing ones splits a gap into two positive gaps. If the old gap was <=13, both new gaps qualify, so the number of short gaps increases by one. Otherwise the increase is zero, one, or two. At a word boundary it is zero or one. Thus one insertion changes Q by k-lambda, k in {0,1,2}; deletion reverses one such change. Because 0<lambda<1, its absolute change is at most 2-lambda. Iteration bounds |Q_N(v)-Q_N(g)| by (2-lambda) times their Hamming distance, exactly A_N(u). By the established transfer gap frequencies, Q_N(g)=o(N). Consequently
 limsup_N A_N(u)/N >= (1/(2-lambda)) limsup_N |Q_N(v)/N|.
In particular, a nonvanishing aggregate centered companion short-gap discrepancy (per index) proves positive upper density of original positive signs. The bound is unconditional given the exact transfer and gap laws. It does not prove that the discrepancy is nonzero.

The short-gap aggregate is an alternative to the individual 5/22 frequency-ratio test and, independently, to the forbidden-gap edit budget. No claimed improvement of the previously certified 55.73834% cutoff-discrepancy threshold. The full-sign structural recurrence or frequency control remains open.
