# Explicit saturated ring-genus cell and uniform prime-block decomposition (2026-12-06)

AI-authored mathematical deduction, independent review pending. Original nP branch only. Returns to the ring-genus parity identity after closing the finite higher-class-group study. Uses the previous certified fixed S-class groups, forced unit directions, ring-genus theorem, involution descent and norm-lifting exact sequence. New finite CRT search and independent stdlib replay executed successfully. No sign-distribution theorem or solution of Problem H.

## 1. Explicit saturated cell

Let a=1-theta, delta=a(1+theta^2), gamma=2theta(1-theta^2), K=Q(theta), M=K(sqrt gamma). Use the original branch, b=x(nP)-a, with beta and b the same squareclass. Select
    A = 40567166395435353024916440067215921597105471583920
    L = 56459133772635660688351390673519289995511328689660.
Let I consist of positive n=A mod L with x(nP)>7. This is a nonempty real open arc about the identity (excluding the identity itself, never attained by positive nP); equidistribution of nP on the progression gives positive natural density. The modulus and residue are multiples of 60. At p=3 and 23 the multiples 3P and 10P reduce to the identity. At 2 the point 4P has x=961/400 with v2(x)=-4, hence its formal parameter has valuation 2; the corresponding deeper formal subgroup is closed under integer multiplication even at this bad prime. Thus at all three exceptional rational primes, nP has x of negative valuation (at 2 at most -4). The original branch x is a rational square. Since a is integral, b=x(1-a/x) is locally square at every place above S={2,3,23}, by the local square criterion v(1-a/x-1)>2v(2), including dyadic places. It is positive at both real embeddings of K on the chosen arc because the real roots of D lie in (-5.55,-5.54) and (5.54,5.55). It is therefore locally square at all exceptional places in both K and M. In particular a_K=a_M=a_sp=0.

A greedy scan of primes <=2267 found the following compatible rows (p,r,h,t mod p, eligibility, K S-unit row mask):
    (83,39,12,33,+,1679)
    (307,163,3,132,+,605)
    (757,356,72,458,+,124)
    (1187,611,571,776,+,1039)
    (1483,761,50,846,+,925)
    (1619,847,325,356,+,463)
    (1747,899,229,1383,+,1373)
    (2131,1031,388,1690,+,1437)
    (2267,383,59,287,-,557).
For every row p is prime, r annihilates P modulo p, hP gives the indicated sextic root and D(t_h) has valuation exactly one, with nonzero y. The congruences n=h mod pr preserve this valuation and root because prP=O modulo p^2. CRT gives the A,L above. This fixes nine particular degree-one K-primes T0 at valuation one throughout I, eight split and one inert in M.

The first eight residue rows have rank 8; all nine rank 9. With the fixed gamma Hilbert rows from code/verify/ring_norm_lifting.py (1172,1027,2005,1031,768,0,0,69) the rank is 11. The independent executed stdlib replay code/verify/explicit_ring_genus_cell.py verifies all finite-field hits, division polynomial values modulo p^2, masks in the previously certified integral and S-unit basis, CRT, formal-group inputs and ranks. It uses the previously certified gamma rows, not a new computation of exceptional Hilbert symbols. No varying sextic integer is factored.

## 2. All corrections are explicit

For every n in I, all good support residues annihilate a and delta (forced original-branch directions), while the split subset also annihilates gamma. These three directions are independent by the previous residue certificate. Therefore the enlarged K unit rank is at most 9 and the split-support rank at most 8. Exceptional b-rows are zero on I. The nine persistent primes achieve both bounds, regardless of new support or valuations. Thus uhatK=9 and u_sp=8. The combined rank with gamma is 11, so g=2 and the norm-lifting obstruction target C vanishes. The prior exact norm-lifting formula gives uhatM=u_sp+6=14, the universal upper bound. At the six nonsplit exceptional places gamma is nonzero and b is square, giving e=6 and descent defect d=e-g-1=3.

Let s(n) count the full reduced split good support, and E(n) its subset outside the eight fixed split primes. Then the ring genus formula gives
    tilde_rho(n)=s(n)-5=3+|E(n)|,
    W(n)=-(-1)^tilde_rho(n)=(-1)^|E(n)|.
The sign f=+1 on this branch and Delta_a=0. In particular positive W corresponds to odd relative dimension. This is an explicit instance of simultaneous stabilization including uhatM=14, not merely existence via attained lexicographic maximum. It is not a new parity prediction: the unknown support parity is still present.

## 3. Uniform actual-orbit decomposition, not only a dimension identity

Use additive notation for squareclasses. Because b is locally square at every exceptional place throughout I, the character spaces at any n are X_F(T)={classes with even valuations outside S union T and locally zero at all exceptional places}. For M use all primes above T. This definition makes sense for arbitrary finite T, not necessarily a support of an actual beta. In this section T ranges over finite sets containing T0 made up of primes occurring at some n in I. Every such prime satisfies the same forced residue relations; thus the rank arguments of section 2 apply to all such T. The localization and norm-lifting arguments depend only on the allowed local spaces, so are valid with b's local line equal to zero. No assumption that an arbitrary T comes from an orbit or is a quadratic extension's support is made.

At T0, X_K(T0)=0 since dim X_K(T)=|T|-9 by the localization dimension formula. The space Z of K classes allowed in span(gamma) at exceptional places has dim Z(T0)=4 by rank 11 of combined rows (dim V_T0=20, localization modulo six-dimensional gamma subspace has rank 16). Its image in M is the invariant subspace of X_M(T0), of dimension 3 since kernel is span(gamma). The norm-candidate space Y(T0) is zero because eight split residue rows are independent and there is no exceptional b-line. Hence X_M(T0) is entirely invariant and has dimension 3. Denote this fixed space by H0. For any larger T in the stated domain, the same dimension and exact sequence arguments give dim X_M(T)=|T|+|T_sp|-14. Thus the parity-valuation map to the primes above T minus T0 is onto: its kernel is H0 and its rank equals the number of those primes. On the K side the corresponding map is an isomorphism.

For each extra good prime q occurring anywhere in the cell, let c_q be the unique class in X_K(T0 union {q}) having odd valuation at q (the space is one-dimensional). For inert q, its restriction is the invariant generator with odd valuation at the sole prime above q. For split q choose a class l_q in X_M(T0 union {q}) with valuation bits (1,0) above q, possible by the preceding surjectivity, and keep that choice fixed. The conjugate has bits (0,1). Their norm relation is exact: Norm(l_q)=c_q, because its valuation at q is odd, its norm is in X_K(T0 union {q}), and that space has dimension one. Hence res(c_q)=l_q+sigma(l_q). Choose these representatives once for each q; this is not a claim of canonical choices. For every n in the actual cell with support T(n), their independent valuation bits prove
    X_K(T(n)) = direct_sum_(q in T(n) minus T0) <c_q>
    X_M(T(n)) = H0 direct_sum (direct_sum_(inert q in T(n) minus T0) <res c_q>)
                       direct_sum (direct_sum_(split q in T(n) minus T0) <l_q,sigma l_q>).
In particular the relative quotient is, compatibly across n, the fixed 3-dimensional space plus one line for each extra split prime. This holds within one ambient squareclass group quotient by the sum of all K lines on the union of supports. Any finite intersection or sum of relative spaces is thus governed exactly by intersection or union of the extra split supports, together with H0; no unrecorded cross-index character relation arises in this chosen basis. This strengthens the earlier abstract prime insertion result in one respect: it is a uniform decomposition for actual orbit members, with fixed prime-indexed generators in squareclass spaces, without assuming that two members have nested supports or that one can deform beta by multiplying a prime. The direct sum decomposition alone does not establish that any prescribed finite support occurs on the orbit.

## 4. Exact remaining constraint from the moving b

For n in I the class b belongs to X_K(T(n)) and its unique expansion is the sum of c_q over additional q with odd valuation of beta. The nine fixed valuation-one coordinates in T0 impose nine binary equations on this sum (equivalently global unit reciprocity). In particular gamma reciprocity with b locally square at S shows the number of inert odd-valuation good primes is even; since the fixed inert prime 2267 has odd valuation, at least one extra inert prime of odd valuation is mandatory. If eventual W=-1 held, then |E(n)| would have to be odd, hence at least one additional split prime would also occur for every sufficiently large member of I. These are necessary restrictions, not a contradiction. They do not yield an upper bound for the additional support and do not force the parity of |E(n)|. In particular all the new rank/character simplifications are exactly equivalent to split-support parity on this cell. A new arithmetic relation involving the actual b pencil (including even valuations) or a genuine estimate on the extra split-support parity is necessary. Do not present further finite rank growth, isolated finite-cutoff toggles, or an unrestricted ideal deformation as proof of parity variation.

## 5. Reproducibility and scope

Local greedy scan /mnt/data/ring_parity/search.py used finite-field orbit walks through p=2267 with SymPy prime enumeration. Standalone replay /mnt/data/ring_parity/verify_explicit_ring_genus_cell.py executed PASS; archived source reconstructed from that replay; output recorded in notes/data/explicit_ring_genus_cell_output.txt. Gamma Hilbert data and fixed-field arithmetic are established inputs. No new Magma run, no new class-group calculation, no factorization of enormous specializations. The density is Haar measure of the real arc divided by L, not numerically estimated. The uniform direct-sum result, local formal-group argument, and dimension deductions are pending independent mathematical review. Main and PR83 unchanged.
