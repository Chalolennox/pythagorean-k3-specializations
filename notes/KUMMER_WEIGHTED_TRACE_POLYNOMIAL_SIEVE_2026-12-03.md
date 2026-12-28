# Weighted single-rough-prime extensions and trace-polynomial sieve

AI-authored proof, independent review pending. Extends KUMMER_WEIGHTED_ENDPOINT_EMBEDDING_DEGREE_2026-12-03.md (dc32a57) and KUMMER_JOINT_SUPPORT_VALUATION_ENDPOINT_SIEVE_2026-12-02.md. All counting bounds unconditional on their stated subclasses. No generic endpoint closure, S2, support tightness or Problem H conclusion.

## 1. Setup

For J:y²=x³−2x²+2x, P=(1,1), T=(0,0), write N_p=p+1−a_p, d_p=ord(P mod p), I_p=N_p/d_p. Exclude fixed bad primes. In X<p<=2X consider I_p=cq, q prime, Q<q<=2Q, c<=C_X. A pair (p,q) count majorizes the corresponding prime count. The weight d_p^-2 is O(C_X² Q²/X²), by Hasse. All q bands below have Q>=constant*X^1/4 and Q<=constant*sqrt X log^B X, B fixed nonnegative, so log Q and log(X/Q) are comparable to log X. Finite initial primes are immaterial. Activity (U in <P,T>) is not required for these bounds. If indexing relative to <P,T>, absorb its factor 1 or 2 into c.

## 2. Repeated group-order factors over the whole window

If q²|N_p then q<=O(sqrt X); write N_p=kq² with O(X/Q²) possible positive k (absorbing the +1 since q²<=O(X)). Each k,q confines p to a Hasse interval of length O(sqrt X), containing O(sqrt X/log X) primes by the modulus-one short-interval upper bound. There are O(Q/log X) primes q. Thus the pair count is O(X^(3/2)/(Q log² X)). Multiplying by the weight gives O(C_X² Q/(sqrt X log² X)). Summing geometric q bands to O(sqrt X) gives O(C_X²/log² X). In particular for fixed C_X=C this is summable over X=2^j. For q below X^1/4 the elementary interior bound I_p<=C X^1/4 gives convergence directly. Hence globally sum d_p^-2 over I_p=cq, c<=C, q²|N_p is finite. The same conclusion holds with C_X<=log^gamma X for gamma<1/2. No density-only cofactor reduction is being upgraded to a weighted reduction.

## 3. Sparse embedding-degree sets, widening bands and growing cofactors

Put f_q(p)=ord_q(p). For a finite permitted set F_X of positive integers <=sqrt Q, the number D_q(F_X) of residues of exact orders in F_X is sum_{f in F_X,f|q−1} phi(f). Brun–Titchmarsh in q gives sum_{q~Q} D_q(F_X) << |F_X| Q/log Q. A second application in p gives pair count O(|F_X| X/log² X). This holds regardless of q|N_p. Multiplication by the weight and geometric summation over Q<=sqrt X log^B X gives
W_F(X) << C_X² |F_X| log^(2B−2) X.
The same uniform F_X may be used over the whole band if max F_X<=sqrt(Q_min); otherwise the restriction needs to be checked per band. In particular with C_X<=log^gamma X and F_X={1,...,floor(log^delta X)}, summability follows from delta+2B+2gamma<1. At equality divide the cardinality bound by (log log X)^(1+epsilon). For B=gamma=0, examples are prime orders <=log X/(log log X)^epsilon (epsilon>0), and perfect r-th-power orders <=log^delta X for delta<r. These follow from cardinality bounds, not arithmetic forcing. Smaller q outside the window are summable by the interior index estimate when the cofactor is polylogarithmic.

For an additional congruence q=1 mod M and fixed f, use modulus lcm(M,f) in the q sieve, provided it is <=sqrt Q. The resulting pair bound is O(X phi(f)/(phi(lcm(M,f)) log² X)); for coprime M,f the ratio is 1/phi(M). No such extra independent congruence has been shown to follow from accessibility.

## 4. Complementary multiplicative-index route (no new useful cutoff)

Let r_q(p)=(q−1)/f_q(p). If r|r_q(p), then r|q−1 and exactly (q−1)/r nonzero residues p mod q qualify. For r<=sqrt Q, two Brun–Titchmarsh estimates give pair count O(XQ/[r phi(r) log² X]). Summing R<=r<=sqrt Q gives O(XQ/[R log² X]) using sum_{r>=R}1/[r phi(r)]<<1/R. This follows for instance from n/phi(n)=sum_{d|n}mu²(d)/phi(d), whose average is bounded, and partial summation. At Q comparable to sqrt X this estimate is insufficient. For r>sqrt Q, replace q prime count by O(Q/r+1), giving O(X/log X*(Q/r²+1/r)); summing max(R,sqrt Q)<r<=2Q gives O(X/log X*(Q/R'+1+log(2Q/R'))) with R'=max(R,sqrt Q). These are divisor-subclass bounds only, not a large-index exclusion. No improved cutoff claimed.

## 5. Trace restriction and combined cyclotomic polynomial sieve

In this and the following sections fix Q comparable to sqrt X and c<=C. Then weight O_C(1/X). The equation q|N_p gives p=a_p−1 mod q. For |a_p|<=A, each integer a and prime q gives O(sqrt X/log X) possible p by Brun–Titchmarsh; zero residue cannot occur since p>q. Summing O(A+1) traces and O(sqrt X/log X) q gives weighted bound O_C((A+1)/log² X). Thus A=log X/(log log X)^(1+epsilon) suffices for summability. More generally the cardinality of a prescribed trace set replaces A+1.

If f=f_q(p)<=K, then q|Phi_f(a_p−1), since exact order f divides q−1, and q does not divide f. For a not in {0,1,2}, these polynomial values are nonzero and log |Phi_f(a−1)| <= phi(f) log(|a|+2) by the complex root product. Thus there are O(phi(f) log(A+2)/log X) prime divisors q in the half-power band. Summing over a and f, using sum_{f<=K} phi(f)<<K², and applying the p progression bound gives pair count
O((A+1) K² sqrt X log(A+2)/log² X).
The corresponding weight is O_C((A+1) K² log(A+2)/(sqrt X log² X)). The three exceptional traces are separately summable by the preceding trace count. With A=X^alpha, K=X^beta, alpha,beta>=0, the nonexceptional bound is summable if alpha+2beta<1/2. This is a restricted joint subclass, not a general trace or embedding-degree estimate. No assertion that marked-point accessibility forces it.

## 6. Prescribed embedding-degree divisors and general polynomial certificates

For a prescribed integer M=M_X>=1 (common to the dyadic interval, not chosen separately for each p), the condition f_q(p)|M implies q|(a_p−1)^M−1. For a outside {0,1,2}, the value is nonzero with logarithmic size O(M log(A+2)). Counting its prime factors q and then p as above gives weighted bound O_C((A+1) M log(A+2)/(sqrt X log² X)). The exceptional traces remain separately summable. Thus for A=X^alpha and M<=X^beta, alpha+beta<1/2 suffices. This is a stronger hypothesis than f_q(p)<=X^beta, not a direct improvement of that unrestricted bound.

More generally let G_X be a prescribed nonzero integer polynomial (common to the interval) of degree D_X, log coefficient height h_X=log max(1,max coefficient absolute value). Assume q|G_X(a_p−1). For |a_p|<=A and G_X(a_p−1) nonzero,
log |G_X(a_p−1)| <= h_X+D_X log(A+2)+log(D_X+1).
Hence the same prime-factor and progression argument gives
W_G(X) <<_C (A+1) [h_X+D_X log(A+2)+log(D_X+1)]/(sqrt X log² X).
If the bracket vanishes, the polynomial is a unit constant and no such pairs exist. Integer roots must be treated separately: if R_X is the number of integer traces in the allowed range with G_X(a−1)=0, their weighted bound is O_C(R_X/log² X). In particular a uniformly bounded root set is summable; a growing root set requires its own estimate. If D_X<<X^beta and h_X<<X^beta log X, the nonroot contribution is summable for alpha+beta<1/2. This lemma requires a prescribed certificate, not a polynomial selected post hoc for each prime.

## 7. Scope and review

These deductions extend the committed fixed-band embedding-degree exclusions, including repeated q² divisibility throughout the bounded-cofactor single-prime range and a general trace-polynomial certificate sieve. No polynomial certificate or trace restriction is known to be forced by the simultaneous accessibility of P,U. Generic large-embedding-degree semisimple endpoint, two-rough-prime quarter band, deep small orders and weighted cofactor exceptions remain unresolved. General support tightness and weighted L1 truncation are separate from the restricted inverse-square summability established here. No new numerical run, CI verification or independent mathematical review claimed. No PR83 changes.
