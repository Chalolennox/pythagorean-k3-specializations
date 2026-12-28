# Variable-multiplier square sieve for the repeated rough prime

Proof given, human review pending. Complements the semisimple linear lift and repeated rough Brun–Titchmarsh notes. No generic cq^2 closure, full S2, (L), (PG), (M), or Problem H. No numerical execution. No PR83 change.

## Setup and literature
For N_p=#J(F_p)=c d_p q^2 put m=c d_p. Then m N_p=(mq)^2. In the critical band m=X^(1/2) up to fixed powers of log X. Cojocaru, Fouvry and Murty, The Square Sieve and the Lang–Trotter Conjecture, https://doi.org/10.4153/CJM-2005-045-7, use a square sieve for a fixed squarefree multiplier of the Frobenius discriminant. The present variable multiplier differs essentially; no theorem of that paper is assumed to bound this moving family.

## 1. Exact local quadratic Frobenius mean
For an odd auxiliary prime l let chi be the quadratic character of F_l, extended by chi(0)=0. On GL2(F_l), define h(g)=chi(det(I-g)). Then
E h = l/|GL2(F_l)|.
Proof: the sum of chi(det(I-g)) over all 2x2 matrices is zero, by the bijection g -> I-g and uniform determinant fibers on invertible matrices. The excluded rank-zero matrix contributes 1. Every rank-one matrix is uv^t for nonzero u,v, with exactly l-1 representations. By the determinant lemma det(I-uv^t)=1-v^t u. For each nonzero u, summing over all v gives zero (the linear functional is onto); excluding v=0 gives -1. Thus the sum over rank-one matrices is -(l^2-1)/(l-1)=-(l+1), and the total excluded singular contribution is -l. This proves the formula. In particular the nonzero bias has size l^-3. At distinct sufficiently large auxiliary primes, under full product linear image the mean of the product is exactly the product of these local means. This is a local identity, not an arithmetic error bound.

## 2. A second-moment obstruction for unrestricted multipliers
Fix an integer interval I=(M,2M], M integer, M=X^(1/2) up to fixed powers of log X. Let L be the primes in (Z,2Z], n=|L|, with Z=X^theta for fixed 0<theta<1/4. The proof also applies whenever log Z is comparable to log X and Z^2 log Z=o(M). Consider the conventional quadratic square-sieve second moment on all pairs (p,m):
S=n^(-2) sum_{X<p<=2X good} sum_{m in I} |sum_{l in L} (m N_p/l)|^2.
For a fixed p, put b_l=(N_p/l) in {-1,0,1}. The diagonal m-sum equals sum_l b_l^2 [M-O(M/l+1)]. Hasse gives N_p=O(X), so at most O(log X/log Z)=O(1) of the auxiliary primes divide N_p. Consequently the diagonal is (1-o(1)) n M, uniformly in p.
For distinct l,r, the function (m/l)(m/r) is a primitive quadratic Dirichlet character of conductor lr. The classical Polya–Vinogradov inequality bounds its sum over I in absolute value by O(sqrt(lr) log(lr))=O(Z log Z). The total off-diagonal absolute bound is O(n^2 Z log Z)=O(n Z^2), by the prime number upper bound. It is o(n M) if Z^2=o(M); our stated stronger condition suffices. Thus uniformly for every p the inner second moment is (1+o(1)) n M. Summing and normalizing yields
S=(1+o(1)) (# good primes p in (X,2X]) M/n.
This is a lower as well as upper estimate, independent of Frobenius distribution. No cancellation between primes can improve this actual nonnegative statistic.

For a square m N_p, each auxiliary prime not dividing it contributes +1; since mN_p=O(X M), only O(1) such primes divide it in the polynomial Z regime, so that square contributes (1-o(1)) to S. Therefore the standard second-moment square-sieve upper bound for the enlarged pair set is valid but has size asymptotic to pi_interval(X) M/n. At Z=X^theta, theta<1/4, this exceeds the trivial count of primes by a polynomial factor (M/n=X^(1/2-theta) up to logs). It cannot establish a summable bound on the number of exceptional primes via counting pairs, even if every Chebotarev correlation is known exactly. This is a barrier for this particular enlarged-set moment, not for all square sieves.

## 3. The precise remaining arithmetic input
Keeping only actual multipliers m=c d_p rather than summing over all integers avoids the factor M/n, but the quadratic factor (d_p/l) now depends on the reduction order of P. It is not, without additional justification, a class function of mod-l linear or affine Frobenius. The existing local Kummer tests determine l-divisibility of an index, not the residue of d_p modulo l. A square-sieve treatment retaining actual multipliers would need new uniform estimates for sums of (d_p N_p/lr), or a genuinely sparse structured set of possible multipliers. No such estimate is proved. Replacing m by its squarefree kernel does not automatically make the candidate set sparse: the interval contains order M squarefree integers.

The result does not rule out large auxiliary primes outside the stated regime, a different weighted sieve exploiting the relation lattice, or direct estimates on the square-divisor tail. No lower bound on the actual number of exceptional primes is inferred. Human review pending.
