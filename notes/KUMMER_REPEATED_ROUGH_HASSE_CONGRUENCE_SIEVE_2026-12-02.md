# Repeated rough primes: unconditional higher-divisibility Hasse sieve

Proof given, human review pending. Complements KUMMER_REPEATED_ROUGH_LINEAR_STRATUM_2026-12-02.md and KUMMER_PRIMITIVE_TRANSLATION_LIFT_BARRIER_2026-12-02.md. No new numerical computation. No full cq^2 closure, S2, (L), (PG), (M) or Problem H. No PR83 modification.

## 1. Linear primitive-torsion majorant does not improve the exponent

For q different from the residue characteristic, a quotient of J(F_p) admitting a cyclic quotient of order q^2 implies J(F_p) has a point of exact order q^2. On the full linear GL2(Z/q^2) group let Pi_prim be the permutation character on primitive vectors, degree q^4-q^2. A fixed primitive vector gives at least phi(q^2)=q(q-1) fixed primitive vectors by unit multiples. Thus Pi_prim/phi(q^2) is a nonnegative majorant of this linear event, of Haar mean 1/phi(q^2) and degree-weighted Fourier norm (q^4-q^2)/phi(q^2)=q(q+1). The orbit field has degree q^4-q^2 and log discriminant O_F(q^4 log q), by the same unramified-outside-q and fixed bad set argument as in previous notes. Dedekind GRH gives per-q prime-count error O(q^2 sqrt X polylog X); summing at q~X^1/4 yields X^5/4 up to logarithms. This particular cheaper linear event does not by itself close the gap. No optimality claim for all linear majorants.

## 2. Elementary congruence-counting lemma

For any elliptic curve over Q, write N_p=#J(F_p). Fix nonnegative integers h,k with h>=1. For X<p<=2X good, and primes q in (Y,2Y], count pairs (p,q) satisfying q^h | N_p and p=1 mod q^k (k=0 means no congruence). No Galois hypothesis, GRH, primality sieve, independence, or accessibility assumption is required for the following upper bound:
B_{h,k}(X,Y) << Y (X/Y^h+1)(sqrt(X)/Y^k+1).
Indeed Hasse implies N_p in [X-O(sqrt X),2X+O(sqrt X)], so there are O(X/q^h+1) possible multiples n of q^h. For each n, |p+1-n|<=2sqrt(2X), hence p lies in an interval of length O(sqrt X); among integers in the progression 1 mod q^k there are O(sqrt X/q^k+1) candidates. Count q trivially by O(Y). Multiple representations only increase this upper bound. In fact the count is zero for q^h>3X for X sufficiently large, and the bound holds with prime count O(Y/log Y) instead of Y when desired.

## 3. Critical repeated-prime applications

Fix A,B>=0. Suppose d=ord(P mod p) and N_p/d=cq^2 with c<=log^B X, sqrt X/log^A X<=d<=sqrt X log^A X. Then q is in [const*X^1/4/log^((A+B)/2) X,const*X^1/4 log^(A/2) X]. Thus Y=X^1/4 up to logarithms and only O(log log X+1) dyadic q intervals are needed. In any such interval B_{h,k} has power exponent at most
1/4+max(1-h/4,0)+max(1/2-k/4,0).
Consequently the following three subclasses each have O(X^3/4 polylog X) rational primes (including multiplicities in q if desired):
(i) q^2 | d, which implies q^4 | N_p: h=4,k=0;
(ii) q | d and p=1 mod q, which imply q^3 | N_p and p=1 mod q: h=3,k=1;
(iii) p=1 mod q^2, which together with q^2 | N_p gives h=2,k=2.
All three remain true without assuming q does not divide c; no use of cyclicity or any local Kummer certificate. For (ii), in particular, rank-one unipotent Frobenius modulo q has determinant 1 and hence p=1 mod q by the Weil pairing. Conversely if q|N_p and p=1 mod q then the characteristic polynomial of Frobenius mod q is (t-1)^2, so it is either identity or nonidentity unipotent. This identifies the overlap with the rank-one stratum.

For active primes in any of these subclasses, multiplying the count by d^-2<=log^(2A) X/X bounds the dyadic inverse-square contribution by O(X^-1/4 polylog X). This is summable as X runs over powers of 2. Finite union over the three subclasses is harmless. This is an unconditional partial summability theorem; the arithmetic bound holds even without restricting to active primes. The result is independent of the conditional full-rational-q-torsion sieve in the earlier note.

## 4. Residual rank-one cases

After removing the above subclasses, any remaining repeated-prime near-critical prime satisfies v_q(d)<=1 and v_q(p-1)<=1; if v_q(d)=1 then v_q(p-1)=0, while if v_q(p-1)=1 then v_q(d)=0. Here v denotes the usual q-adic valuation. In the residual rank-one linear stratum this leaves semisimple distinct eigenvalues 1,p mod q when p!=1 mod q, including d coprime to q, and nonidentity unipotent when p=1 mod q but q^2 does not divide p-1 and q does not divide d. In particular the generic case v_q(d)=v_q(p-1)=0 is not controlled. The Hasse lemma with h=2,k=0 does not give a saving; with h=3,k=0 or h=2,k=1 it reaches only the critical power X, even before logarithmic losses from the order band. No claim that any of these residual cases is empty or sparse from the local image is made.

## Verification and scope

This is a self-contained elementary proof certificate. No numerical computation is required or claimed. It gives an unconditional power saving on precisely the three restricted subclasses and does not solve the rank-one repeated-prime tail. Human review pending.
