# Mixed ab parity: untwisted dihedral repair by the elliptic square root and mod-8 coefficient extraction

2026-12-17. Proof given, AI-derived; independent review pending. Inputs: PR93 joint_quartic_character_norm_ideal.md (initial head 39520b6), elliptic_quartic_liouville_squareclass_obstruction.md, nodal_companion_first_split_pair_zeta_identity.md; PR92 JOINT_BRIDGE_DIHEDRAL_TWIST, SECOND_CHARACTER, RAY_CLASS_NORM_OBSTRUCTION at 6e4ad16. Original odd nP branch. New repair in the actual half-height field, WITHOUT the cyclotomic twist of the old embedding problem. New simultaneous coefficient formula for each of the three mixed bits, not a global evaluation or density theorem. Main and PR83 untouched.

## 1. The target and its exact relation to P2

Set K=Q(theta), D(theta)=0, k=Q(theta²), beta=B(theta)=theta*(-theta³+30theta+2). In the fixed degree48 field L and the actual ideal I_n from joint_quartic_character_norm_ideal.md, denote the negative bits of 69,beta,eta by a,b,c. Let M_ab=sum a*b*v_q(I_n) mod2. All prime ideals in I_n have degree one, unique over their rational prime, and identical exponent to v_p(F_n); 2,3,23 are absent for odd n. Let ell2 be the first split-pair multiplicity bit. Then b_total=ell2+M_ab, because a=0,b=1 selects P2 and a=1,b=1 selects half of the transposition class. Hence Lambda2=S_n^(2)*(-1)^M_ab. Evaluating M_ab would resolve the first split-cubic multiplicity sign. It would not determine the six-root bit by itself, or the eligible even-valuation correction.

## 2. Determine the exact old quaternion ramification

The PR92 embedding obstruction was for the untwisted quotient K(sqrt69,sqrt beta)/K. Its D4 obstruction with two involution lifts is the quaternion (69,beta). The earlier work instead twisted both squareclasses to get a split quaternion. Here determine the exact ramification of the ORIGINAL quaternion:
    (69,beta) ramifies precisely at theta=+5 over23 and theta=-1 over3.

Proof. Outside 2,3,23 both arguments are units at odd places, hence tame symbols are +1; at real places 69>0. Norm beta=Res(D,B)=3^9*23, and the identity
    beta B(-theta) g'(theta²)^2 = 69*3^8*theta^4
gives Norm_(K/k)(beta) squareclass69. At 23 the two simple degree-one roots +/-5 have local symbols respectively -,+: at +5 beta is the nonsquare unit20 mod23; at -5 the lift409 mod529 has beta/23=7 mod23 and 69/23=3. The odd-prime formula gives (-1/23)*(3/23)*(7/23)=+1. At the remaining ramified quadratic place of k over23, K/k is the unramified quadratic extension (s=-9 is nonsquare in F23). The norm projection formula and equality of local Brauer invariants under corestriction reduce (69,beta) to (69,69)=(69,-1) over that degree2 k-place; the latter is trivial by restriction from Q23 of even degree.

At 2, g mod2=(s+1)(s²+s+1) gives unramified degree1 and degree2 k-places. In either, K/k is nonsplit: if s=r², then r³=1 mod2 in either F2 or F4, so s³=r^6=1 mod4, contradicting s³=1+2s² mod4. Apply the norm projection formula at the unique place above each k-place; (69,69)=(69,-1) is trivial already over Q2 since 69=1 mod4.

At 3, g(3z-2)/27=z³-12z²+12z-3 is Eisenstein, so k has one degree3 totally ramified place and K splits there into the theta=+/-1 places. At +1 beta reduces to1, so its local norm down to Q3 is a unit congruent1. The minus-place local norm has valuation9 and normalized unit2 mod3, by the total norm 3^9*23. Project the symbols with rational69 down to Q3. The plus symbol is +1; the minus symbol equals (-1/3)^9*(23/3)^9*(2/3)=-1. This gives exactly the two ramified places asserted. Exact polynomial and local residue arithmetic replayed; norm projection, local invariant and global quaternion facts are the standard local-global arguments, not a numerical quaternion solver.

## 3. The existing elliptic square root kills both obstructions

Put K0=K(sqrt(1-theta)). This is a quadratic field extension: at the simple +5 place over23 the unit 1-theta=-4 mod23 is nonsquare. At the -1 place over3 the unit 1-theta=2 mod3 is nonsquare too (residue field F3). Thus each of the two ramified places of (69,beta) has even local degree after restriction to K0. Both nonzero 2-torsion Brauer invariants become zero, while every old zero invariant stays zero. Hence by local-global reciprocity
    (69,beta)=0 in Br(K0).
Crucially K0 is ALREADY contained in L: from theta=(1-alpha^4)/(2alpha²), eta²=(alpha^4+2alpha²-1)/2, one has (eta/alpha)²=1-theta. No adjoinment of i or sqrt2 or twists of the two original characters is needed. The squareclasses69,beta are independent over L, by the previous depth-one actual-orbit witnesses, hence also over K0.

Consequently the norm conic x²-69 y²=beta has a K0-rational point by the norm/quaternion criterion and local-global principle. Put z=x+y sqrt69 and
    Dfield=K0(sqrt69,sqrt beta,sqrt z).
This is D4 over K0 (D4 of order8), with original biquadratic quotient. The two generators lifting the flips of sqrt69 and sqrt beta act on sqrt z respectively by sqrt beta/sqrt z and by sqrt z, so both square to identity and their commutator is the nontrivial central element z0. The norm beta is nonsquare, which shows z neither square nor beta times a square in K0(sqrt69), so the central extension is genuinely quadratic. For the base change to L, use the following group argument. Every proper subgroup H of D4 whose projection to its V4 quotient is surjective would have order4 and be isomorphic to V4, a complement to the center, impossible because lifts of the two involutions do not commute. The base-changed group Gal(Dfield L/L) injects into D4 and projects surjectively onto V4, since the two squareclasses are independent over L. Thus it is all of D4. This proves the untwisted repair already over the actual norm-ideal field L. No explicit conic solution, ramification-minimal lift or CAS field construction is claimed.

At a prime q of I_n the V4 quotient is unramified. Any lift g_q in D4 of the quotient Frobenius satisfies
    g_q²=z0^(a_q b_q).
This is independent of which central lift is chosen, even if a particular dihedral lift is ramified in its central kernel at an additional prime. (At an unramified prime it is literally the square of Frobenius.) Therefore the exact mixed sign is a central group product
    product_(q|I_n) (g_q²)^v_q(I_n)=z0^M_ab.
This gives an untwisted nonabelian interpretation directly in the orbit's existing field.

It is NOT a global Artin character: (gh)² can differ from g²h² by the central commutator, e.g. the two involution lifts. For any ordering of the finitely many lifts, writing e_q=v_q(I_n),
    M_ab = (sum e_q a_q)(sum e_q b_q)
           + sum_(q<r) e_q e_r (a_q b_r+b_q a_r) mod2.
This follows by expansion, or the commutator formula. The first term is known from the two character products; the off-diagonal term is the missing mixed information. The old principal-ray-class obstruction is not bypassed by the existence of D4. Nor does choosing both conjugate primes in the rotation subfield supply a canonical noncancelling cyclic quartic Artin evaluation.

## 4. A simultaneous exact mod-8 coefficient formula for the mixed bits

The dihedral existence proof is for ab. Independently, a purely abelian coefficient identity works for ANY of the three pairs, without solving additional embedding problems. Use the unique-degree-one prime property of I_n: its ideal divisors are in bijection, multiplicatively on coprime factors, with the positive divisors of N=|F_n|. The two quadratic ideal characters evaluate there as rational Jacobi symbols with numerator A,B, chosen from 69, u*(-u³+30uv²+2v³), Z. For the beta numerator the denominator v^4 is a square unit. Both numerators are coprime to N on the odd branch. Omit all primes dividing 138AB in the following Dirichlet series. Write chi_A(d)=(A/d), chi_B(d)=(B/d) at the remaining odd integers, and define
    R_AB(s)=zeta(s) L(s,chi_A chi_B)/(L(s,chi_A)L(s,chi_B)),
    H_AB(s)=zeta(s) product_(j>=0) R_AB(2^j s).
These are Euler series with omitted factors as stated. A coefficient at N uses only divisors of N and agrees with the corresponding ideal-indexed coefficient at I_n, using ideal power substitution for 2^j s. They have well-defined formal Dirichlet coefficients (finite dyadic products at a fixed index), and converge normally in Re(s)>1. The numerators B and Z depend on the specialization; the associated ideal characters are fixed in L. Do not confuse a varying rational Dirichlet series with the fixed number-field zeta quotient from the first-pair note.

At a prime p with a=b=1, R_p(T)=(1+T)^2/(1-T)^2, whereas in the other three cases R_p=1. Modulo8,
    R_p(T)=1+4 sum_(e odd) T^e
in the selected class. Unique decomposition e=2^j*odd and 16=0 mod8 show that the local factor of H has coefficient 1+4e mod8 at p^e in that class, and 1 in the other classes. Therefore exactly
    [N]H_AB=1+4 M_AB(n) mod8.
This includes arbitrary prime valuations, and applies to ab, ac, bc on the SAME norm ideal. In particular the first split-pair bit follows from the ab coefficient and the known second-character product. This generalizes the earlier rational fixed-field zeta mod8 coefficient construction for P2, rather than claiming a previously unknown evaluation of P2. The coefficient can be defined or computed by a divisor convolution of Jacobi functions, or a sieve of all coefficients up to N, without being supplied a factorization of N. No practical complexity improvement or new asymptotic estimate follows. The mixed bit remains a nonlinear coefficient, not a new ordinary reciprocal character.

## 5. Executed verification and consequences

Local Python/SymPy replay: norm identity, Eisenstein polynomial, 23 Hensel residue, odd-prime Hilbert signs and both nonsquare units PASS. For rational coefficient arithmetic at n=3 (u=-40,v=9,Z=7), use numerators69,1269680,7. Constructed R and H mod8 by Dirichlet convolution with the inverse coefficients mu*chi and dyadic substitution, then independently compared with exact factor counts on all coprime integers through4000: pair(69,1269680) 998 checks; pair(69,7)1092; pair(1269680,7)855; all PASS. These tests are coefficient identities, not a prime scan or a computation at the enormous N_3.

Separate executed JS BigInt reconstruction of F and exact character/multiplicity products on the four archived complete odd nP factorizations (reuse prior primality certificates):
    n  a_total b_total M_ab ell2
    3     0       1     0    1
    5     0       1     1    0
    7     1       1     1    0
    9     1       1     0    1
All checked against canonical products. In particular M_ab is not a constant, even though b_total agrees on all four; no infinite distribution inferred.

The new positive theorem is elimination of the original dihedral embedding obstruction by the actual elliptic square root, already over degree12, and the simultaneous exact coefficient extraction. Remaining target: evaluate the central product (or the mod8 coefficient) along I_n using its two shared generators; existence of the D4 lift and the three known Artin characters do not do this. Neither split tail nor Problem H is closed. No independent conic or class-group solver, no full CI, human review pending.