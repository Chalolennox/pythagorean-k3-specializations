# Joint support: valuation exclusions and semisimple endpoint reduction

Proof given, human review pending. Complements KUMMER_JOINT_SUPPORT_BOUNDED_COFACTOR_REDUCTION_2026-12-02.md and the repeated-rough Hasse and Brun–Titchmarsh notes. The new density bounds below require neither accessibility, independence, GRH, nor affine openness. The application to the bounded-cofactor residual families uses the previously stated assumptions of that reduction. No general power-boundary improvement, full support tightness, inverse-square summability, or Problem H. No numerical computation.

## 1. Uniform Hasse–Brun–Titchmarsh estimates

Let X<p<=2X be a good rational prime, N_p=#J(F_p), and q prime in (Y,2Y]. Hasse confines N_p to [X-O(sqrt X),2X+O(sqrt X)] and, for each possible integer N_p=n, confines p to an interval of length H=C sqrt X for a fixed sufficiently large C. We count pairs (p,q), which upper bounds distinct p. Fix 0<delta<1/2 and W=X^1/4/(log X)^delta. Throughout Y>=W/2 with q bounded by O(X), log Y>>log X.

(i) q^3|N_p: necessarily q<=O(X^1/3). There are O(X/q^3) admissible n (the +1 in the interval count is absorbed since q^3<=O(X)). The modulus-one short interval Brun–Titchmarsh upper bound is O(sqrt X/log X) per n. Since there are O(Y/log X) primes q in the band, the pair count is
O(X^(3/2)/(Y^2 (log X)^2)).
Sum geometrically over bands Y>=W/2 to get O(X (log X)^(2delta-2)), i.e. normalized by X/log X, O((log X)^(2delta-1))=o(1).

(ii) q^2|N_p and p=1 mod q: necessarily q<=O(sqrt X). For q<=X^(3/8), count O(X/q^2) possible n and apply short-interval Brun–Titchmarsh modulo q in each Hasse interval; since log(H/q)>>log X the per-n count is O(sqrt X/(q log X)). The same pair bound and geometric sum as (i) follow. For q>X^(3/8) up to O(sqrt X), instead count all integers in the progression, O(sqrt X/q+1)=O(sqrt X/q), where the constant accommodates q<=C' sqrt X. With the q prime count the pair bound is O(X^(3/2)/(Y^2 log X)); summation over bands starting at X^(3/8) gives O(X^(3/4)/log X). Thus the same normalized o(1) conclusion holds. In particular full rational q-torsion (which forces q^2|N_p and p=1 mod q by Weil pairing) is negligible throughout the residual window. These extend the earlier near-quarter repeated-prime congruence argument to all q>=W, without an order-band assumption.

(iii) q^2|p-1: necessarily q<=sqrt(2X). For each q, the count of integers p~X congruent to 1 mod q^2 is O(X/q^2+1)=O(X/q^2). Summing over primes q>=W gives O(X/(W log W)), hence normalized O(1/W). No condition on N_p needed.

## 2. The upper endpoint has no repeated q in the group order

For any fixed 0<eta<1, put V=sqrt X/(log X)^eta. For q>=V with q^2|N_p we have q<=O(sqrt X). Counting possible n and primes per Hasse interval as in (i), with q^2 instead of q^3, gives O(X^(3/2)/(Y (log X)^2)) pairs per band. Sum geometrically for Y>=V/2 to obtain O(X (log X)^(eta-2)); normalized O((log X)^(eta-1))=o(1). This requires no condition on R_p or generated subgroup.

Thus for the bounded-cofactor family R_p=cq in this upper endpoint band (q>c), q divides N_p exactly once outside a density-zero set, so q does not divide D_p=N_p/R_p.

## 3. Cyclotomic congruence in shrinking exponent intervals

More generally, for fixed 0<alpha<beta<1, let X^alpha<=L<=U<=X^beta, with log(U/L)=o(log X). For each prime q in [L,U], ordinary Brun–Titchmarsh gives #p~X with p=1 mod q << X/(q log X), uniformly (q<=X^beta). The prime upper bound in dyadic bands gives sum_{L<=q<=U}1/q << (1+log(U/L))/log X. Hence the normalized count with any such q dividing p-1 is
O((1+log(U/L))/log X)=o(1).
This is independent of N_p and the Kummer event. In particular for fixed logarithmic margins it excludes p=1 mod q throughout both the near-quarter and near-half bands, with normalized bound O(log log X/log X). It does NOT exclude p=1 mod q in the entire fixed-width exponent interval (1/4,1/2): the bound summed across it need not tend to zero.

## 4. Application to the bounded-cofactor reduction

Use the existing conditional reduction with delta chosen in (0,1/2), and first fix c. In the residual R_p=cq or cqr, q,r>W, q,r do not divide c for large X. Outside density-zero sets:
- every rough prime q has v_q(N_p)<=2 and v_q(p-1)<=1; if v_q(N_p)=2 then p!=1 mod q. Full rational q-torsion is therefore excluded throughout.
- In the upper endpoint band sqrt X/(log X)^delta <= q <= sqrt X(log X)^delta, for R_p=cq we have v_q(N_p)=1 and p!=1 mod q. In particular q is coprime to D_p, the q-primary part of J(F_p) is cyclic of order q, and mod-q linear Frobenius has distinct eigenvalues 1,p. The joint-index event is still nontrivial: both points must have zero projection to this order-q part.
- In the two-factor family R_p=cqr (including repeated factors), both primes are in the logarithmic quarter band by the bounded-cofactor note. Section 3 excludes p=1 mod either. In the repeated case R_p=cq^2, section 1(i) then forces v_q(N_p)=2 and q not dividing D_p. The group q-primary part is cyclic of order q^2 (distinct mod-q eigenvalues 1,p imply dimension one of rational q-torsion). This recovers a generic semisimple repeated configuration for general joint support, not just accessible near-critical primes.

These are density-zero exclusions, not estimates sufficient by themselves for inverse-square summability. The generic single q family with v_q(N_p)=1 and distinct eigenvalues remains in the entire original power window. The generic repeated-prime endpoint likewise remains. The cofactor is only bounded outside a set of arbitrarily small upper density, as specified in the archived reduction; no claim of absolute density-zero for that cofactor exceptional set at fixed c bound. No numerical execution or PR83 change. Human review pending.
