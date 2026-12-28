# Relative Kummer obstruction and irreducible degree barrier
Proof given, human review pending. Builds on KUMMER_DIRECT_L1_MAJORANT_2026-11-28.md, KUMMER_ODD_SUPPORT_AVERAGE_CHEBOTAREV_2026-11-28.md and the exact level-64 certificate. No new arithmetic cutoff claimed.

## Exact relative obstruction
For Q=J(F_p)/<P>, u=[U], let C_m count exact-order-m characters and A_m sum their values at u. For prime q, d=dim(Q/qQ), R_q=(C_q-A_q)/q=q^(d-1) 1[u notin qQ], by orthogonality. In the cyclic case this is an indicator, but it misses nonzero u in qQ. In the full odd affine Haar model E C_q=1/q, E A_q=0, E R_q=1/q². Existing monomial Hecke GRH bounds give error O(q sqrt X polylog), and summation still stops at X^(1/4-epsilon).

For k>=1, n_k=|Q/q^kQ|, B_{q^k}=n_k 1[u in q^kQ], D_{q^k}=(n_k-B_{q^k})/q^k. When q^k divides exp Q, D is at least one on its nonzero support. E n_k=sum_{i=0}^k q^-i, E B=1, hence E D=(1-q^-k)/(q^k(q-1)). These are Haar identities, not a growing-level arithmetic estimate.

## Exact representation cost
Let G=(V_P direct sum V_U) semidirect GL2(F_q), V=F_q², and sigma=(g,a,b). For (r,s) in F_q² define
Theta_{r,s}(sigma)=sum_{lambda !=0, lambda g=lambda} e_q(lambda(ra+sb)).
For (r,s)!=0 this is induced from the stabilizer of a nonzero translation character, extended trivially on the linear stabilizer. Its restriction to the translation kernel is the sum of distinct orbit characters, each multiplicity one; transitivity forces irreducibility. Degree q²-1. Two such representations are equivalent iff [r:s]=[r':s']. Theta_{0,0}=Pi is the inflated permutation character on nonzero covectors, degree q²-1.
Fourier orthogonality gives
C_q=(Pi+(q-1)Theta_{1,0})/q,
A_q=(sum_{k in F_q} Theta_{k,1})/q.
Thus R_q=(Pi+(q-1)Theta_{1,0}-sum_k Theta_{k,1})/q².
The positive and negative constituents lie in disjoint translation-character orbits, so no irreducible cancellation is possible. For L(f)=sum_rho |coefficient_rho| dim rho, uniqueness of the irreducible expansion yields
L(R_q)=2(q²-1)/q; L(C_q/(q-1))=q+1.
The same proof applies to a linear subgroup containing SL2(F_q), with full translations, since SL2 is transitive on nonzero covectors. This covers determinant restrictions under those hypotheses. It does not establish uniform conductor bounds or preclude cancellation of analytic errors. Averaging the q negative constituents alone cannot remove the positive Theta_{1,0} cost. A different majorant or analytic input is needed.

## Consequences of exact two-primary distribution
For R>=11, Pr(I2>=2^R)=59/4^R-6144/8^R and E[I2 1_{I2>=2^R}]=(177/2)/2^R-7168/4^R. Conditional uniform U gives E W2^s=G2(2^(s-1)) for 0<s<3, E W2=1, E W2²=5, Pr(W2>0)=G2(1/2), and Pr(W2>=2^R)=354/(7*8^R)-28672/(5*16^R). Fixed-level Chebotarev transfers unweighted index tails for fixed R, not weighted uniform integrability. A uniform arithmetic (1+delta)-moment of W2 would suffice for weighted tail control, but remains unproved.
Rank-two height counting on fully accessible primes recovers the existing bound O(D²) for log-prime mass with d_p<=D; on dyadic primes p~X this gives normalized count of W>=M bounded by O(min(1,X/M²)), not a bound on W2. No new height theorem claimed.
Under adelic independence full Haar accessibility probability is G2(1/2) times product over odd q of E[I_q^-1], positive by summable O(q^-2) defects. Transfer to primes requires relative support tightness (Supp_U), still open. No Problem H conclusion.

No Magma replay of the representation proposition performed; the proof is algebraic. The preceding level-64 owner certificate is separately recorded.
