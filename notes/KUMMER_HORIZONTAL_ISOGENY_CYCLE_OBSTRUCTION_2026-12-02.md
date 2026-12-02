# Horizontal isogeny cycles: support bound and actual counterexample

AI-authored, human review pending. New elementary subclass bound and exact integer certificate; no general odd-window closure or Problem H. Witness data from KUMMER_NARROW_JOINT_WINDOW_BOTH_BRANCHES_2026-12-02.md, not a new elliptic point count.

For J:y^2=x^3-2x^2+2x, j=128 is a non-CM rational j invariant. For good ordinary p and q!=p with q|N_p, p!=1 mod q, the Frobenius characteristic polynomial modulo q has distinct roots 1,p. Its discriminant is congruent to (p-1)^2 mod q, so q is prime to the Frobenius order conductor and splits in the ordinary endomorphism order O_p as two invertible primes. Choose the prime ideal above q with Frobenius eigenvalue 1. Its horizontal q-isogeny phi has rational kernel; the dual has no rational kernel since its eigenvalue is p, and induces a bijection on rational points (isogenous curves have equal group order). Hence the marked-point condition is phi_hat^{-1}(P),phi_hat^{-1}(U) in phi(J(F_p)); membership in the dual image alone is automatic. There is no direct implication of a short ideal-class order.

## Unconditional self-isogeny subclass

A cyclic self-isogeny of prime degree q in characteristic p!=q forces p|Phi_q(128,128), where Phi is the classical modular polynomial. This integer is nonzero in characteristic zero since End(J_Qbar)=Z and no integer endomorphism has prime degree. The classical prime-level height estimate h(Phi_q)=O(q log q) (Breuer and Pazuki, Explicit bounds on the coefficients of modular polynomials for the elliptic j-invariant, https://www.carmamaths.org/florianbreuer/Height_of_modular_polynomials_PAMS.pdf ; also Breuer and Sutherland, https://arxiv.org/abs/0909.3442) and degree q+1 in each variable give log|Phi_q(128,128)|=O(q log q). Counting p~X by log X and summing q in (Q,2Q] yields O(Q^2/log X) pairs. Thus principal split ideal subclass is density zero for Q<=X^(1/2-epsilon), or Q<=sqrt(X)/log^A X for fixed A>0 (with geometric block summation). No assertion that the marked-point event implies this subclass.

If the split ideal has class order k, its kth power is principal, giving a cyclic geometric self-isogeny of degree q^k, hence p|Phi_{q^k}(128,128). Fixed k composite-level height bound O_k(q^k log q) would yield O_k(Q^(k+1)/log X). This extension is not independently verified here; the prime-level bound alone is sufficient for the stated subclass theorem. There is no assumption that k stays bounded at marked-point witnesses.

## Exact negative certificate

Archived actual accessible shifted-branch witness p=8961019, q=421, N=8963090, ord(P)=10645, index of <P,T> =421. The archived census certifies eligibility and accessibility. Here p mod q=34, trace a=-2070, ordinary, discriminant D=a^2-4p=-31559176=-2^3*11*41*8747. The factorization and integer norm tests below were independently executed with exact BigInt arithmetic in the connector environment on 2 December. D is fundamental because -7889794 is squarefree and 2 mod 4; therefore the reduction endomorphism order is maximal, with basis 1,sqrt(-7889794). If the class order of the split prime is k, an integral generator of its kth power has norm 421^k. Its imaginary coefficient b cannot be zero: a rational integer generates an ideal with equal valuations at the two split primes, not (k,0). Thus test a^2+7889794 b^2=421^k for 1<=b<=floor(sqrt(421^k/7889794)), including a=0. Exact results:
| k | upper b | solutions |
|---:|---:|---:|
|1|0|0|
|2|0|0|
|3|3|0|
|4|63|0|
|5|1294|0|
|6|26565|0|

Hence ideal-class order >=7 at a genuine accessible cyclic witness. This rules out any universal class-order bound <=6 under the marked-point condition, but not an asymptotic statistical relation. In particular the simple short-cycle mechanism cannot universally capture the actual obstruction. No exact class order claimed. No density theorem for the remaining cyclic zero-functional witnesses. Recommend discontinuing this deterministic short-cycle route absent a genuinely new link.

Replay: code/verify/pr92_horizontal_cycle_norm_check.py (integer arithmetic only; does not independently replay the archived point census). No PR83 modification.
