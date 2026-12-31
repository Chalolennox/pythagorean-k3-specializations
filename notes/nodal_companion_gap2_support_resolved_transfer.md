# Support-resolved gap-two root-number transfer and intermediate square numerator

2026-12-16. Continues c5b5758, nodal_companion_B_gap2_closed.md, Gaussian split and resultant lift notes. Owner asks to incorporate the closed B/B overlap into transfer. New exact identity for U and complete overlap formula for M, plus middle-parameter-only pair sign and exact geometric/ternary joint density on odd indices. No absolute-sign infinitude claimed. Main and PR83 unchanged.

## 1. Resolve A/A overlap without factoring

Write x(nP)=m_n²/v_n in reduced terms with m_n>0, v_n a square, and put m_0=1. All m_n are odd by the established opposite parity of u_n=v_n-m_n² and v_n. U_n=2v_n-m_n² is odd. Set K_j=mu(m_j) (K_0=1); this K is not the clock modulus of other notes.

Claim for every positive n:
    |U_n|=m_(n-1) m_(n+1).
Proof: J has good reduction at every odd prime (discriminant -256). Put T=(0,0), R=P+T=(2,-2). For p odd, U_n divisible by p exactly when Q=nP reduces to R or -R; if Q reduces to O then v_n is divisible by p and U_n is a unit. The points R and -R are distinct mod p and x is an etale local coordinate at both since 2y is a unit. Hence v_p(U_n) equals the formal-group depth of Q-R or Q+R, respectively. These translated points are (n-1)P+T and (n+1)P+T. At odd p the exact rational torsion translation x(jP+T)=2/x(jP) implies that the denominator square-root of x(jP+T) has valuation v_p(m_j). If j=0 the point is T, finite, so m_0=1 gives the right zero valuation. If neither translated point reduces to O both depths contribute zero. They cannot both reduce to O, because that would imply 2P=O mod p, impossible since y(P)=1. Thus at every odd p the asserted equality of valuations holds; the 2-valuations are zero on both sides. This proves the exact absolute identity.

For positive indices j and j+2 (or j+4), a common odd prime of m_j,m_(j+k) requires both points to reduce to T, and so r_p=ord(P mod p) divides k. Since P is not O or order2 mod p, k=2 is impossible. For k=4 it would require r_p=4 and T=2P in that cyclic subgroup. But x(2P)=1/4 is a nonzero finite value at every odd prime, so this too is impossible. The case j=0 is automatic. Consequently m_(n-1),m_(n+1),m_(n+3) are pairwise coprime. Therefore
    gcd(|U_n|,|U_(n+2)|)=m_(n+1),
    A_n=K_(n-1) K_(n+1),
    gcd(A_n,A_(n+2))=K_(n+1).

## 2. Full overlap and paired transfer

Let e_n=1 if v3(H_n),v3(H_(n+2)) are both odd, else 0. By the closed gap2 theorem gcd(B_n,B_(n+2))=3^e_n. By the prior cross-resultant exclusion there is no mixed A/B inert support at equal indices or gap2. Since 3 never divides U, we have
    gcd(M_n,M_(n+2))=K_(n+1) 3^e_n,
    M_n * M_(n+2)=K_(n-1) K_(n+3) [B_n B_(n+2)/3^(2 e_n)].
Here * is squarefree symmetric difference. The three factors on the right are pairwise coprime squarefree integers. All intermediate A support and only the common 3 of B cancel. This is a support-level strengthening of the existing resultant recurrence, not a new independent sign correction. In particular subtracting 2e_n from the count of primes does not affect its parity.

Define lambda(m)=(-1)^omega(m) for squarefree m. Let w_n=W(E_tn), v_n^comp=W(V_tn) (not the denominator v_n), G_n=sgn d(t_n), C_n the exceptional local sign correction at 767397887. Single transfer w_n v_n^comp=C_n (-1)^(n+1) G_n=C_n lambda(M_n). Thus
    w_n w_(n+2) v_n^comp v_(n+2)^comp
      =C_n C_(n+2) lambda(K_(n-1) K_(n+3) B_n B_(n+2)/3^(2e_n))
      =C_n C_(n+2) G_n G_(n+2).
On odd indices C=1 identically. Even indices retain the exceptional factor.

There is a direct factorization-free middle-parameter expression: use R(t)=Res_w(t²w²+(4-2t)w+4t-3,N(w)) from the resultant lift note (distinct from the fixed-lag elimination polynomial). With s=t_n, t=t_(n+1), r=t_(n+2), we have (1+s)(1+r)=(t-1)(t+7)/t² and N(s)N(r)=R(t)/t^16. The squareclass d=-UH and t<1 give
    G_n G_(n+2) = -sgn((t_(n+1)+7) R(t_(n+1))).
Hence the entire two-step relative root-number sign is explicit at the intervening parameter (plus the known exceptional correction). No factorization of the orbit terms is needed for sign evaluation.

## 3. Exact odd-index reversal density, jointly with common 3

Use the certified theta and real arc bounds of long note sections94-95. The negative real sign set is A=[1/2-a,1/2+a] union [b,c] union [1-c,1-b], gamma=2(a+c-b). Here c=1/2-theta exactly, since the point -P+T has x=2, T has circle coordinate 1/2 and theta(P)=theta. The translated negative arcs by 2theta have disjoint interiors from the original ones; the right endpoint c+2theta=1-c is an exact contact. Checked every other pair of outer interval enclosures and wraps -1,0,1 by exact rational arithmetic using the archived theta interval and a,b bounds. A naive outer interval disjointness test without the exact contact identity failed at that contact, correctly; no strict separation at the boundary is asserted. The reversal event G_n != G_(n+2) therefore has natural density 2gamma, also on the odd progression. The common-3 event e_n=1 has density 11/27 by the preceding theorem and is approximable by finite ternary cylinders. Real rotation equidistribution on each fixed congruence progression and vanishing cylinder-tail density imply independence of these TWO specified events (not of all norm factors).

Thus among odd indices:
    dens(relative pair sign negative)=2gamma in [.15370960465656,.15370960466256],
    dens(relative pair sign negative AND e_n=1)=22gamma/27 in [.0626224315267466,.0626224315291912].
The complementary e_n=0 reversal density is 32gamma/27. In a relative reversal pair exactly one of the two families changes sign between endpoints. Under eventual negativity of one family, the other must reverse on every sufficiently late such pair. This is not a proof which family has infinitely many positive signs. The support theorem by itself cannot exclude parity compensation by distinct prime sets.

## 4. Actual verification

Executed local Python/SymPy exact double resultant, recursive Lucas proofs (68 primes) and the two nonsquare common roots; both cross resultants independently reproduced their exact previous factorizations. Exact rational orbit through 22P: |U_n|=m_(n-1)m_(n+1) checked at 21 indices and raw gcd(|U_n|,|U_(n+2)|)=m_(n+1) at 20. For those 20 gaps also checked all inert primes <10000 for A overlap valuations, cross exclusion and B exclusion. Independently replayed the central-parameter sign identity on all 20 pairs using exact resultant and rational arithmetic. The first run of this last replay had a Python variable-shadowing error; fixed and reran to completion. Replayed 23 exclusion and the 81 ternary residues (30 fixed both-odd, four simple-root tails). The formal-group density proof and certified real endpoint bounds are inherited; the interval contact and numerical joint density arithmetic were independently checked. No full factorization of the individual H_n, no new full root-number calculation, no full CI or human review.
