# Weighted half-power endpoint: embedding-degree exclusions

AI-authored proof, independent review pending. Complements KUMMER_JOINT_SUPPORT_VALUATION_ENDPOINT_SIEVE_2026-12-02.md and KUMMER_ACTIVE_ORDER_DIAGONAL_2026-12-01.md. Unconditional counting results on the specified subclasses only. No general support tightness, S2, or Problem H conclusion.

## Setup and scope

J:y²=x³−2x²+2x, P=(1,1), T=(0,0). At good primes p write N_p=#J(F_p), d_p=ord(P), I_p=N_p/d_p. Active means an eligible candidate U lies in <P,T>. Fix positive constants C,L,U0. Restrict to I_p=cq, 1<=c<=C, q prime, L sqrt(p)<=q<=U0 sqrt(p). (If using the index relative to <P,T>, absorb its factor [<P,T>:<P>] in c.) All constants may depend on these fixed margins. Then d_p asymptotic in size to sqrt(p), and on X<p<=2X each inverse-square weight is O(1/X). Counts below count pairs (p,q), which majorize distinct primes. No affine image or GRH assumption is needed.

## Interior and valuation exclusions

For any fixed epsilon>0, I_p<=p^(1/2-epsilon) implies d_p^-2 << p^(-1-2epsilon) and is summable, even without activity. More generally I_p<=sqrt(p)/(log p)^delta for any fixed delta>0 is summable by the prime number theorem. This concerns total index, not largest factor. A bounded-cofactor reduction valid only in density cannot discard its exceptions in inverse-square weight.

In the fixed half-power band, q²|N_p implies N_p=kq² with O(1) possible positive k. Hasse puts p in an interval of length O(sqrt X) for each q,k. Short-interval Brun–Titchmarsh (modulus one) bounds its prime count by O(sqrt X/log X). There are O(sqrt X/log X) q, so the pair count is O(X/log² X), and dyadic inverse-square mass O(log^-2 X), summable for X=2^j. This removes repeated group-order factors on this subclass. The condition q|p−1 is also summable by Brun–Titchmarsh; it is included in the embedding-degree bound below.

## Averaged embedding-degree theorem

For q distinct from p define f_q(p)=ord_{F_q^*}(p). On the residual q|N_p, q not dividing p−1, mod-q Frobenius has distinct eigenvalues 1,p. Its order is f_q(p), hence this is the extension degree needed for full q-torsion.

For integer K>=1 let D_q(K)=sum_{f|q−1, f<=K} phi(f), exactly the number of nonzero residues with multiplicative order <=K. The pointwise bound D_q(K)<=K(K+1)/2 gives a first estimate. A stronger averaged bound follows for primes Q<q<=2Q and K<=sqrt Q:
sum_q D_q(K)=sum_{f<=K} phi(f) #{Q<q<=2Q:q=1 mod f}
 << K Q/log Q.
Indeed Brun–Titchmarsh for the interval of length Q gives O(Q/[phi(f) log(Q/f)]) uniformly in f<=sqrt Q; f=1 uses the ordinary prime upper bound.

For each q in a fixed half-power band, Brun–Titchmarsh over p in (X,2X] gives O(X D_q(K)/(q log X)), since q is comparable to sqrt X. Cover the fixed band by O(1) dyadic q bands. Therefore the total pair count with f_q(p)<=K is O(K X/log² X), uniformly for K<=sqrt(Q_min). This bound does not require q|N_p or activity. Restricting to the specified index family and multiplying by O(1/X) gives dyadic inverse-square mass O(K/log² X).

Taking K=(log X)^delta for 0<delta<1 yields a convergent sum over X=2^j. More sharply, for any epsilon>0, K=floor(log X/(log log X)^(1+epsilon)) gives a dyadic bound O(1/[log X (log log X)^(1+epsilon)]), also summable. Replacing X by p in the threshold is justified by using a fixed constant multiple of K on each dyadic interval. The earlier pointwise K² estimate alone gives delta<1/2.

Thus, after discarding a subclass with finite inverse-square weight, the fixed half-power bounded-cofactor single-rough-prime population has v_q(N_p)=1, q not dividing d_p(p−1) and f_q(p)>log p/(log log p)^(1+epsilon). The q-primary group is cyclic of order q. No incompatibility with joint marked-point q-divisibility follows from large embedding degree.

## Remaining issues

The generic semisimple endpoint is unresolved, as are logarithmically widening bands, unbounded-cofactor exceptions, the two-rough-prime quarter band, and deep small-order tails. The interior summability statement does not prove general odd-support tightness or weighted L1 truncation. The present proof does not use numerical evidence or require a new computation. No independent replay or human review claimed. No change to PR83.
