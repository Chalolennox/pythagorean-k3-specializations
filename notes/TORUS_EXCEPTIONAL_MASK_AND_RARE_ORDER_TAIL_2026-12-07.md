# Split exceptional parity into deterministic order masks and summable rare corrections

AI-authored proof given, independent mathematical review pending. Continues TORUS_EXCEPTIONAL_ORDER_CERTIFICATE_2026-12-06, TORUS_EXCEPTIONAL_LIFTING_SIMULTANEOUS_DEPTH_2026-12-06 and TORUS_REGULAR_SQUARE_DIVISOR_TAIL_2026-12-06. Uses the rank-two accessibility height bound from PRIMITIVE_GCD_LATTICE_FROBENIUS_TAIL_2026-12-04 (the original targets instead of their translates). No new CAS execution or factorization, no proof of eventual variation of the full K or W.

## 1. Exact decomposition for every good prime

Let B_p(n)=-1 precisely if the sextic is hit with k_p=(-2t_n/p)=-1 and positive even valuation. Then K_n=product B_p(n) by the exact weighted-neutrality identity. Omit 23 for the moment and include its separately treated factor at the end. For p>=5,p!=23 let r=r_p and s be the exact formal depth of [r]P. In a negative-character hit disk h mod r, let e0=v_p(D(t_h)). The exact depth law from the preceding note is:
* e0<s: e(n)=e0 throughout the disk;
* e0>=s: e(h+kr)=s+v_p(k-k_*), with a unique k_* in Z_p.
Positive e is understood throughout. The choice of representative h does not change the classification or baseline.

Define C_p to be +1 off negative-character hit disks; on such a disk it is -1 iff e0<s and e0 is even, or e0>=s and s is even. Define R_p=B_p C_p. Then
    B_p=C_p R_p.
C_p depends ONLY on n mod r. R_p is identically +1 on disks with e0<s, and on the other disks it is -1 precisely when v_p(k-k_*) is odd. In the latter case its conditional Haar probability is 1/(p+1), summing the geometric distribution. In particular C_p=1 at every regular prime (s=1), and any nontrivial C_p requires an exceptional square hit. The R_p negative event is contained in one class mod p*r per hit disk, regardless of s, so
   mu(R_p=-1)<=12/(r_p(p+1)),
   # {n<=N:R_p(n)=-1} <=12(N/(p*r_p)+1).
These bounds apply equally to regular and exceptional primes. Infinite p-adic valuation sets are Haar null, and no actual regular rational orbit index has D=0. Take C_23=1,R_23=B_23; its exact finite-valuation approximations are those of the archived simple 23 target. This fixed factor is unaffected by the 599-primary translations.

## 2. Unconditional rare-correction theorem

The earlier elementary height/order estimate gives sum_p 1/(p*r_p)<infinity and sum_(p:q|r_p) 1/(p*r_p)<<1/(q log q). Thus R=product R_p is Haar-a.e. defined by Borel-Cantelli, including ALL exceptional corrections, not just regular primes.

At the regular prime 599, R_599=B_599. The previously certified hit disk n=9 mod306 has valuation 1+v_599((n-9)/306-k_*). For q=599^h, translation by the profinite integer with 599-component q and other components zero flips R_599 on a set of measure c/q, c=(1-1/599)/(306*599)>0 (use v_599((n-9)/306-k_*)=h+1). For any other p, the exact character and valuations depend on congruences modulo r_p*p^e and the translation fixes these when 599^(h+1) does not divide r_p. A change requires a rare hit at either argument. Hence the union of all other possible flips has measure <=24 sum_(p!=599:599^(h+1)|r_p) 1/(p*r_p)=O(1/(q log q)). For large h this cannot compensate the 599 flip. Thus R takes both signs on sets of strictly positive Haar measure, unconditionally even if infinitely many exceptional primes exist. This does not imply nonconstancy of the product with C_p.

For the growing prime cutoff p<=N on integer indices n<=N, the normalized count of any rare hit with Y<p<=N is O(Y^(-1/3)/log Y+1/log N) by the same summability and counting bound. Finite-prime product natural distributions equal Haar distributions by approximating fixed p-adic valuation data by congruences; their exceptional infinite-valuation sets have Haar measure zero. It follows by two-limit approximation that both sign frequencies of the growing rare product converge to the positive Haar frequencies.

## 3. Remove all very large primes with small reduction order from the rare tail

Use the archived rank-two accessibility height bound, here with the original fixed sextic targets A (not A+/-P). For completeness P,A are independent: A's sign conjugation fixes P, so a relation implies A torsion unless its coefficient is zero. Torsion of A is excluded by the archived completely split reductions at 2621 and 93491, group orders 2680 and 94022 with gcd 2 and cross-coprime residue characteristics, and A is not 2-torsion. For accessible p with r_p<=T choose a degree-one place for A, A=hP mod p. The lattice a+bh=0 mod r_p has determinant r_p, hence a nonzero vector with a²+b²<<T. The nonzero point aP+bA has log norm of its denominator ideal O(T), and p divides that norm. There are O(T) such vectors and a fixed finite number of target fields. Taking the union gives
    sum_(p accessible:r_p<=T) log p << T².
All good p considered have simple target away from the fixed excluded primes. In particular, the number with p>N,r_p<=T is O(T²/log N), with no upper limit on p. Each such p has at most 12 rare-hit indices n<=N because its rare classes have period p*r_p>N. Therefore
    # {n<=N: some p>N,r_p<=T with R_p(n)=-1} << T²/log N.
Take T=T(N)=sqrt(N)*(log N)^alpha, 0<=alpha<1/2. The bound is o(N). This covers ALL rare corrections from low-order large primes, including exceptional corrections. The periodic baseline at exceptional primes is NOT covered by this bound.

The product of all R_p with r_p<=T(N) differs from the prime-cutoff product p<=N only on o(N) indices: the preceding estimate handles p>N,r_p<=T, and p<=N,r_p>T implies p>T/2 by Hasse; use the regular-size rare tail bound. The separately treated 23 causes no discrepancy eventually. For each finite T there are only finitely many primes of order <=T (division polynomial denominators). Hence this order-cutoff rare product is well-defined and its limiting sign frequencies equal those of R, both strictly positive.

## 4. Group the remaining deterministic masks by exact order

For each positive integer r define C_r=product_(p:r_p=r) C_p, a periodic sign modulo r; no prime cutoff is involved, and the product is finite. Let b_r be the number of residues modulo r on which C_r=-1, so mu(C_r=-1)=b_r/r. Parity cancellations at the same reduction order are retained, unlike the separate prime mass hypothesis. Each C_r is in principle exactly computable from the valuation-preserving order certificate, checking prime factors of the emitted gcds and their depths and the negative torus characters, then taking the symmetric difference of the baseline hit classes.

Sufficient hypotheses for the FULL order-cutoff product:
 (G1) sum_r b_r/r < infinity;
 (G2) liminf_(h->infty) 599^h sum_(r:599^(h+1)|r) b_r/r = 0.
G1 defines C=product C_r Haar-a.e. by Borel-Cantelli. For the same 599-primary translation, only C_r with 599^(h+1)|r can change; their union has measure at most twice the displayed sum. Along the subsequence in G2 this is o(1/q). Together with the unconditional rare-flip estimate, K^Haar=C*R takes both signs on sets of positive measure. The prime 599 itself has C_599=1, so no deterministic mask at that prime changes the certified local flip.

G1 also transfers the deterministic product to the order-cutoff on actual n<=N: for Y<r<=T(N)<=N the union of negative events is bounded by sum b_r(N/r+1) <=2N sum_(r>Y)b_r/r. Finite-order products have exact natural distributions, jointly with any fixed finite-prime rare product by congruence approximation. Combining both tail estimates proves that
    product_(p:r_p<=T(N)) B_p(n)
has limiting positive frequencies of both signs under G1,G2. No claim of transfer to prime-cutoff p<=N under G1,G2 alone: partial exact-order groups could destroy cancellations. Nor does this transfer to the full product over all primes of an orbit value. If full K is eventually constant, omitted terms of order >T(N) must compensate on a positive lower fraction of indices. Among rare terms, those with p<=N and order >T(N) have o(N) incidence, so compensation must involve high-order deterministic masks or rare hits with p>N and r_p>T(N).

A single stronger sufficient assumption for G1,G2 is
 (G) sum_r b_r / (r/599^v_599(r)) < infinity.
This follows from previous S=sum_(p in E)1/(r_p/599^v_599(r_p))<infinity by b_r<=12 times the number of contributing exceptional primes of order r. G allows parity cancellation across primes of identical order, and discards all exceptional rare-only disks. G1,G2 require still less and only a subsequence of primary depths. No strict inclusion on the actual orbit is claimed (the actual population might be finite).

No proof of G1,G2 or G; the small-order exclusion already certified through r=450 gives b_r=0 there, and the scan through p=2 million gives no nontrivial C_p in that range, relying on the prior certificates. The remaining problem is now the deterministic order masks and the high-order large-prime rare-hit tail. No new scan, no human review. Main and PR83 unchanged.
