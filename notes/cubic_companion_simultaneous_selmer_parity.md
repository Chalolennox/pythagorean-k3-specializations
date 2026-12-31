# Simultaneous Selmer descent of the 2-congruent cubic companion

2026-12-16, PR93. Exact theta-discrepancy class, rational point representing it, corrected global parity comparison, and explicit all-odd-valuation local contribution. Independent review pending. No absolute-sign infinitude, specialized Selmer rank computation, or full CI. Main and PR83 unchanged.

## 1. Common cubic algebra and theta discrepancy

Use a=v²-u², b=u²+v², F=u⁶-30u⁴v²-24u²v⁴-v⁶, f(x)=x³+4abx-16uvb², g(X)=X³+12aFX-16F² from two_congruent_cubic_companion.md. Exclude u=0 and a=0, and poles of t. The original roots are theta_i/b; the companion roots are L_i=3a theta_i²/(2b)+9uv theta_i+4a². Define m_i=9uv-3a theta_i/(2b). Then for distinct i,j,k,

    L_i-L_j=(theta_i-theta_j)m_k,
    N(m)=-27uvF/b,
    c_i=m_j m_k=N(m)/m_i.

Thus c=[N(m)/m] belongs to the cubic norm-square kernel H^1(Q,E[2]). Its norm is N(m)^2. All algebraic identities here are exact.

Let q_E,v and q_K,v be the local F2-valued quadratic forms given by the theta groups of 2O, using the invariant of the 2-torsion Brauer group. Their common polarization is the local Tate pairing B_v. For background see Poonen–Rains, Random maximal isotropic subspaces and Selmer groups, arXiv:1009.0287, and the period-index obstruction construction. The original theta group can be computed on the x-line scaled by b (rational conjugation of the projective representation, NOT a claim of an elliptic isomorphism with the cubic f). For roots r_i of a short cubic x³+A x+B, a lift of translation by nonzero 2-torsion on the projective x-line is

    M_i=[[r_i,2r_i²+A],[1,-r_i]],
    M_i²=f'(r_i) I,
    M_i M_j=(r_j-r_i) M_k.

Let M'_i be the same construction for g. Over the algebraic closure choose square roots of the three m_i, and s_i=sqrt(m_j)*sqrt(m_k). Then M_i -> M'_i/s_i and identity on scalars defines a theta group isomorphism: the squares match by the derivative ratio, and s_i s_j/s_k=m_k matches the multiplication constants. Under Galois action its discrepancy is the sign character on nonzero 2-torsion with value sigma(s_i)/s_(sigma i), up to inverse (identical for signs). The Weil pairing identifies characters of E[2] with E[2], and the usual norm-square model identifies this cocycle with c. Comparing lifts of any 1-cocycle in the central extensions gives the difference of connecting maps as cup product with c (the extra scalar in the 2-cocycle is the Galois discrepancy character evaluated on the second 1-cocycle). Thus at every place

    q_K,v(h) = q_E,v(h)+B_v(c_v,h).

This is not a common quadratic form; a theorem requiring identical local quadratic refinements cannot be applied without correction.

## 2. The discrepancy is a rational point class on a third curve

The exact cubic-algebra identity

    c=(3/(2b))*(aL-2F)

holds at the representative level (multiply by m and reduce modulo f). Moreover

    g(2F/a)=-216u²v²bF²/a³.

Let d=-6ab and use the twist convention d Y²=g(X). The rational point (X,Y)=(2F/a,6uvF/a²) lies on K^d. Its Kummer coordinate d(X-L) equals 4b²*c, hence represents c. In particular c lies in Sel2(K^d) without any computation of its Selmer group. The theta obstruction of a quadratic twist is unchanged under the natural 2-torsion identification: on the x-line this is rational conjugation by the scaling x->d*x. Hence q_K,v(c_v)=0 and q_E,v(c_v)=0 at all places (the pairing is alternating). This point is not asserted nontorsion; it need not belong to K or E itself.

## 3. Corrected global parity identity

Write B_v=L_v(E), C_v=L_v(K) for the local Kummer subspaces, and D_v=B_v intersect C_v. Define delta_v=dim B_v - dim D_v. These are maximal isotropic for their respective quadratic forms, and both are symplectic Lagrangians for the common Tate pairing. Since q_E and q_K vanish on D_v, c_v lies in D_v^perp=B_v+C_v. Choose b_v in B_v and y_v in C_v with c_v=b_v+y_v and put sigma_v=q_E,v(y_v). This is well defined: replacing y_v by y_v+h with h in D_v does not change q_E,v(y_v) because q_E,v(h)=0 and y_v,h are in the symplectic isotropic C_v.

Then

    dim Sel2(E) + dim Sel2(K) = sum_v(delta_v+sigma_v) (mod 2),
    W(E) W(K) = (-1)^sum_v(delta_v+sigma_v).

Proof: choose finite S containing infinity,2,3, all bad places of the three curves, and ramification of c. Outside S both local conditions are unramified and equal. In V=direct sum_(v in S) H^1(Q_v,E[2]) set q=sum q_E,v, q'=sum q_K,v, B=direct sum B_v, C=direct sum C_v, c=localization of the global class. Let A be the image of global cohomology unramified outside S. By Poitou–Tate with the self-dual unramified local conditions outside S, A is a symplectic Lagrangian; by global Brauer reciprocity A is q- and q'-isotropic. The localization kernel contributes equally to both Selmer dimensions and cancels modulo 2. Also c is in A and q(c)=0. Write n=dim V/2.

If c is in C, q vanishes on C, so the usual three-maximal-isotropic parity identity yields dim(A intersect B)+dim(A intersect C)=n-dim(B intersect C) mod2, and sigma=sum sigma_v=0 by taking y=c.

If c is not in C, let C0=C intersect c^perp, of codimension 1 in C, and C*=C0+<c>. It is a q-isotropic Lagrangian. Because c belongs to A, A intersect C lies in C0 and dim(A intersect C*)=dim(A intersect C)+1. Put D=B intersect C; D is contained in C0. Choose c=b+y with b in B and y in C (as above), so sigma=q(y). Then dim(B intersect C*)=dim D+epsilon, with epsilon=1 exactly when c belongs to B+C0, equivalently sigma=0: on C, q(y)=B(c,y), and all decompositions differ by D. Apply the three-maximal-isotropic parity identity to A,B,C*: the result is dim(A intersect B)+dim(A intersect C)=n-dim D+sigma mod2. The finite sum is independent of S as at common local conditions both invariants vanish. Finally Cassels–Tate alternating pairing implies dim Sel2 minus rational 2-torsion dimension has the parity of the 2-infinity Selmer corank; the unconditional parity theorem over Q (Dokchitser–Dokchitser, On the BSD quotients modulo squares, Annals 2010, https://annals.math.princeton.edu/2010/172-1/p11) identifies it with W. Rational 2-torsion dimensions agree. This gives the asserted second formula without assuming finite Sha.

## 4. Exact odd-F local correction

Let p>=5 and e=v_p(F)>0 odd. The old cubic f has one simple rational root r_s and a ramified quadratic pair r_i,r_j in L_p. At the nodal residue, r_i=r_j=r=6uvb/a and r_s=-2r. The companion's small rational root is L_s: the derivative g'(L_s) has odd valuation e, since f'(r_s) is a unit square and g'(L_s)/f'(r_s)=c_s=m_i m_j has valuation e. Indeed m_s=27uv mod p is a unit, and v_p(N(m))=e. The rational coordinate of c therefore has odd valuation; the old Kummer line B_v has all-even valuations. Thus c is not in B_v and q_K on the nonzero B_v class is nonzero. This proves explicitly that the uncorrected shared-quadratic-form assumption fails at every such prime.

The companion Kummer line C_v is generated by the nonzero rational 2-torsion class y, whose coordinates are g'(L_s) at the rational root and L_s-L_i in the quadratic field (standard torsion Kummer formula). The rational coordinates of y and c agree modulo squares because f'(r_s) is square. Their quotient in the quadratic factor is

    (L_s-L_i)/c_i=(r_s-r_i)/m_s = -2b/(3a) mod the maximal ideal.

It is a unit and its residue character equals (-6ab/p)=(2/p): the nodal equation a³=-27u²v²b mod p implies -3ab=(9uvb/a)² mod p. Therefore y=c if (2/p)=+1, and y=c+e_B if (2/p)=-1, where e_B is the nonzero old Kummer class. Since B_v,C_v are distinct lines in a symplectic plane, B_v(c,e_B)=1. Also q_E(c)=q_E(e_B)=0. Consequently

    delta_p=1,
    sigma_p=(1-(2/p))/2,
    (-1)^(delta_p+sigma_p)=-(2/p).

The odd old-discriminant contribution to the global E/K parity bridge is precisely

    lambda(F_0)*(2/F_0),

where F_0 is |F| with 2,3 powers removed and lambda is the Liouville function. This follows by multiplying over odd positive exponents only; no squarefree assumption. This replaces eligibility by total multiplicity parity and a Jacobi symbol, but lambda remains unresolved. The formula is a local contribution to the global parity comparison, NOT an equality with the ordinary local root-number ratio at each place.

## 5. Scope and next target

The simultaneous descent has reduced the theta mismatch to an explicit rational-point class and given an exact corrected comparison. At good primes for both curves delta and sigma vanish. The remaining sectors are even old-discriminant valuations, the new multiplicative support uvb, and the wild/real places. These still need local classification, and no proof that their products or the Liouville parity are neutral or nonconstant is given. No rank or sign-infinitude conclusion. A further route is to study the three Selmer structures E, K, K^(-6ab) jointly, since the discrepancy class is guaranteed in the third. The class alone does not imply a new independent global Selmer class for E or K.

Executed in local Python/SymPy: norm, representative identity, rational point and theta matrices all PASS; exhaustive parity lemma for fixed standard A in dimensions 2,4,6 over F2 (8,144,7200 cases respectively; total 7352) PASS; nodal residue identities for all p<500 (70 residues; 34 positive and 36 negative character values) PASS. Script companion reproduces these. No independent local Selmer engine, no specialized global Selmer computations, no full CI. Independent review pending.
