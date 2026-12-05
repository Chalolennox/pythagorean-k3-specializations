# Repeated rough indices: unconditional sparse-order and smooth-part sieve

Proof given, human review pending. Complements KUMMER_SMALL_SQUAREFREE_KERNEL_SIEVE_2026-12-02.md and KUMMER_REPEATED_ROUGH_BRUN_TITCHMARSH_2026-12-02.md. The archived KUMMER_SMITH_ROUGH_AND_SPARSE_SIEVE_2026-12-02.md treats smooth parts of the quotient Smith invariant b; the present argument concerns smooth parts of the actual reduction order d. No GRH, Artin holomorphy, Kummer openness or accessibility assumption is used. No full repeated-prime closure, (L), (PG), (M), S2 or Problem H. No numerical computation; no PR83 change.

## 1. Sparse-order lemma

Fix A,B>=0. Let X<p<=2X, d=d_p=ord(P mod p), N_p=#J(F_p)=cdq^2 with q prime, 1<=c<=log^B X, and sqrt(X)/log^A X<=d<=sqrt(X)log^A X. Suppose d belongs to a set D_X of positive integers of cardinality at most X^(1/4-delta) times a fixed power of log X, with fixed delta>0. Then the inverse-square mass of these primes in (X,2X] is O(X^-delta polylog X), hence summable over dyadic X.

Proof: Hasse gives q<=C X^1/4 log^(A/2) X. For each possible (c,d,q), put n=cdq^2. Hasse requires |p+1-n|<=2sqrt(2X), confining p to a fixed interval of length O(sqrt X). By the modulus-one short-interval Brun–Titchmarsh bound (or just integer counting, with one fewer logarithmic saving), there are O(sqrt X/log X) primes per triple. There are O(log^B X) choices of c, |D_X| choices of d, and O(X^1/4 log^(A/2-1) X) choices of q by the prime-count upper bound. Thus the count is O(|D_X| X^3/4 log^(B+A/2-2) X), and multiplying by log^(2A) X/X bounds the mass by O(|D_X| X^-1/4 log^(B+5A/2-2) X). Multiple representations only increase this upper bound. In particular the stated power-saving case follows, and at the endpoint |D_X|<=X^1/4 log^-L X this proof suffices whenever L>B+5A/2-1. QED.

## 2. Smooth-part criterion

Fix K>=1 and y=(log X)^K. Let d_s be the product of all prime powers in d whose prime base is at most y. Suppose d_s>=X^beta, where beta> K/4 is fixed. In the above near-critical band this subclass is unconditionally inverse-square summable.

Proof: choose a divisor s of d by greedily multiplying prime factors of d_s with multiplicity, stopping on first reaching X^beta. Then s is y-smooth and X^beta<=s<=X^beta y. Define Psi(T,y) as the count of positive y-smooth integers <=T. For any fixed eta in (0,1/K), put sigma=1-1/K+eta, so 0<sigma<1. Rankin's inequality gives
Psi(T,y)<=T^sigma prod_{ell<=y prime}(1-ell^-sigma)^-1.
The logarithm of the product is O_sigma(sum_{2<=j<=y} j^-sigma)=O_sigma(y^(1-sigma))=O_sigma((log X)^(1-K eta))=o(log X). Thus at T=X^beta y the candidate s set has size <=X^(beta(1-1/K+eta)+o(1)). The number of possible d<=sqrt(X)log^A X divisible by any such s is at most
sum_s floor(sqrt(X)log^A X/s)
<=X^(1/2-beta/K+beta eta+o(1)).
Here the possible overlap is harmless. Since beta/K>1/4 choose eta sufficiently small that beta/K-beta eta>1/4. The cardinality is O(X^(1/4-delta)) for some delta>0, and section 1 applies. More precisely the mass is O(X^(1/4-beta/K+epsilon)) for every fixed epsilon>0, by choosing eta sufficiently small and absorbing all polylogarithmic factors. QED.

For K=1 the smooth part threshold is beta>1/4; for K=3/2 it is beta>3/8. In particular any fixed 1<=K<2 and wholly (log X)^K-smooth d in the near-critical band are covered: choose K/4<beta<1/2 and use d_s=d>=sqrt X/log^A X>=X^beta eventually. For such wholly smooth orders the direct Rankin count gives |D_X|<=X^(1/2(1-1/K)+epsilon) for every epsilon>0, and mass O(X^(1/4-1/(2K)+epsilon)), a power saving for K<2. These arguments use elementary Rankin bounds, not precise smooth-number asymptotics. No claim at K=2 without additional estimates.

## 3. Limits of the argument

The criterion applies irrespective of sf(cd), hence can remove some large-squarefree-kernel orders left open by the previous conditional square sieve. It does not say such orders are common among actual exceptional primes. It is a statement about d, not the quotient index R or the Smith invariant b.

A large squarefree kernel does not force a large smooth part. For example a prime d near sqrt X has sf(d)=d but no nontrivial (log X)^K-smooth divisor for fixed K. Nor does specifying an arbitrary large prime ell|d immediately give a power saving: the number of admissible d divisible by ell is O(sqrt(X)log^A X/ell), and summing over all ell in a proportional prime band restores the power of the original order count (up to logarithms). No universal estimate on the remaining rough orders is inferred. In the generic repeated-prime case q not dividing d(p-1), the remaining problem therefore includes d with insufficient smooth part and large squarefree kernel. In particular large prime divisors of d alone have not closed that case.

This elementary proof certificate has no executable numerical component. Human review pending.
