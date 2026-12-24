# Joint quartic characters: exact degree-48 norm ideal, period-five coupling, and parity rank

2026-12-17. Proof given, AI-derived; independent review pending. Continues elliptic_quartic_liouville_squareclass_obstruction.md, nodal_companion_first_split_pair_zeta_identity.md, and PR92 JOINT_BRIDGE_CUBIC_NORM, SECOND_CHARACTER, RAY_CLASS_NORM_OBSTRUCTION (checked 6e4ad16). Initial PR93 head 703a0f3. Original odd branch. New fixed-field ideal norm identity preserving the shared witnesses, exact combined character laws, and certified depth-one support for all eight character triples. No full-tail or Problem H theorem. Main and PR83 untouched.

## 1. Combined reciprocity laws

Use N=|F|, B(t)=t(-t³+30t+2), C=(69/N), S=(u(-u³+30uv²+2v³)/N), J=(Z/N). For odd n, p23 is absent, and the prior proofs give C=(F/3)(F/23), SC=sgn(F)*kappa(n), J=-(F/3). Consequently
    C J = -(F/23),
    S J = sgn(F) * (1 if 5 divides n else -1).
The second equality follows from the order-ten table: at n=1,3,5,7,9 mod10, (F/23)=(-,+,-,+,-) and kappa=(-,+,+,+,-). This is an exact all-prime reduction of the products of characters to periods three, five and ten and the real sign, including arbitrary positive valuations. It does not add a second independent equation by multiplying two known ones. Replay on all21 odd n<=41 checked without factoring F.

## 2. A fixed field retaining the two shared witnesses

Let G(x)=x^24-126x^20+111x^16-36x^12+111x^8-126x^4+1, h(x)=(x^4+2x²-1)/2. Let A=Q(alpha) for a root of G, L=A(eta) with eta²=h(alpha). Prior simple nonsquare Hensel witness at19 proves [L:Q]=48. Exact polynomial discriminant abs(disc G)=2^204*3^72*23^8 and Res(G,h)=54^4. Thus outside S0={2,3,23}, A is locally monogenic and unramified, eta is a unit, and the order adjoining eta is etale and maximal there. This follows from the unit derivative 2eta of the quadratic polynomial and the discriminant criterion, with denominators 2 inverted. Define theta=(1-alpha^4)/(2alpha²). It satisfies D(theta)=0, embeds the old sextic field K=Q(theta) in A, and [L:K]=8. The constant term of G is1, so alpha is a unit.

For each odd specialization with coprime odd c,d, Z²=(c⁴+2c²d²-d⁴)/2 and u=(d⁴-c⁴)/2, v=c²d², define in O_L[1/138] the two-generator ideal
    I_n=(c-d alpha, Z-d² eta).
Then EXACTLY
    N_{L/Q}(I_n)=N,
    N_{L/A}(I_n)=(c-d alpha) outside S0,
    N_{L/K}(I_n)=(u-v theta) outside S0.
Here norms are norms of ideals, with rational absolute ideal norm interpreted as a positive integer away from S0. No claim I_n is principal in L.

Proof: Norm_{A/Q}(c-d alpha)=G(c,d)=64F. At p outside S0 dividing F, d is a unit; the unique prime of A dividing c-d alpha is the simple degree-one root alpha=c/d modp, with exponent e=v_p(F). Also h(c/d)=Z²/d⁴ is a nonzero square modp: Res(G,h) is a unit. Thus this A-prime splits into two L-primes with eta=+-Z/d². At the selected plus prime,
    (Z-d² eta)(Z+d² eta)=d⁴(h(c/d)-h(alpha))
is divisible by c-d alpha locally (h polynomial over Z[1/2], d unit), and the second factor is a unit. Hence the first factor has valuation at least e, giving ideal exponent exactly e by taking the minimum. At the minus prime the first factor is a unit, so I_n has no support there. At any p not dividing F the first generator is a unit at all primes outside S0. This proves the first two norms since the selected primes have residue degree one. Their contraction to K is the unique degree-one prime with theta=u/v modp, and the norm exponent is e; the old norm identity gives the third. This is an exact selection using the SAME c,d,Z witnesses, not merely an independent norm-membership condition.

Define beta=B(theta), gamma=2theta(1-theta²). The established resultants make beta and gamma units away from S0 (gamma's support follows from D(0)=-1,D(+-1)=-54), and 69 is a unit. Hence for each prime ideal of I_n the Artin characters for the quadratic extensions by sqrt69,sqrt beta,sqrt eta are precisely the rational characters (69/p),(B(t)/p),(Z/p), because d² is square. This makes the new variable rational character a FIXED-field character on the selected ideal, with the prior exact period-three Artin evaluation.

## 3. Actual orbit witnesses prove independence, not just formal rank

For p=1 mod4, at odd nR on J' the reduction X=2x² has two choices of x, and y=Y*x/(2X) satisfies y²=h(x). Replacing x by -x changes y by a sign; the actual positive rational square roots c/d,Z/d² may independently change signs relative to these residues, but all Legendre values of eta are unchanged since (-1/p)=+1. Thus these finite-field computations certify the actual odd orbit's three character values.

Deterministic exact finite-field additions and the signed EDS recurrence modulo p² verify the following witnesses (p,n,chi69,chi_beta,chi_eta, D(t_n)/p modp):
    2089,377, -,-,-,512
    2477,25,  -,-,+,937
    197,59,   -,+,-,98
    197,33,   -,+,+,63
    1901,823, +,-,-,1232
    1901,85,  +,-,+,911
    1229,329, +,+,-,1032
    1229,137, +,+,+,835
All are exact depth one; trial division verifies these small primes. At p1901 both n823 and n85 give the SAME t=1108 and eligibility=-1, but eta characters opposite. At p197 likewise both t=34 and eligibility=+1. Therefore the new character is not even determined by the reduced t and the old eligibility character. Extra six-root examples (12113,2125) and (11369,263) have old two characters +,+, eligibility +, (2/p)=+, (3/p)=-, (-1/p)=+, but eta characters -,+ respectively; their square-depth digits are 6601,437. Thus the new character cannot be a product of any fixed subset of the old two, eligibility, and rational characters -1,2,3 in L. The actual eight triples in particular prove
    [L(sqrt69,sqrt beta,sqrt eta):L]=8.
Indeed any squareclass relation would impose a linear relation on all unramified residue characters; the witnesses contradict every nonzero relation. This is an algebraic independence result, not a density or statistical independence result for the orbit's complete factorization parities.

## 4. What happens to the two tails

Use bits a,b,c for the negative signs of chi69,chi_beta,chi_eta. Let m_{abc} be the parity of the sum of valuations in each cell of the actual I_n. The three known Artin bits are sum a*m, sum b*m, sum c*m (over F2). The field extension has degree8 and the coefficient matrix has rank3, leaving a five-dimensional formal kernel. In particular the two split-cubic targets are
    l2=sum_c m_{0,1,c},
    l3=sum_c m_{0,0,c}.
Neither lies in the row span of the three characters, and they remain independent modulo that span. For example toggling m000 alone leaves all three characters unchanged and flips l3; toggling m010,m110,m100 leaves all three unchanged and flips l2 alone. These are formal parity perturbations, not asserted realizable by changing an actual n. Thus the new measurement splits each old population into two, and provides the exact relation between the three eta-negative population parities, but neither original split multiplicity parity is now determined. Even restricting to a fixed phase n=13 mod30 and fixed real sign does not alter this linear obstruction. The old ray-class obstruction is consistent with this: complete-split primes have all characters + and can flip the identity-population bit on the larger ideal domain. It does not show impossibility on the actual two-generator ideal family.

The useful target is now a non-character invariant of I_n, with the two shared witnesses retained explicitly. For example the missing mixed parity sum a*b*m is not supplied by these quadratic Artin symbols; similarly the mixed sums a*c*m, b*c*m can refine the first and second tails but need genuinely new information. The norm identities alone do not provide them. No claim of efficiency, analytic continuation or cancellation of the Liouville product.

## 5. Verification

Executed local Python/SymPy exact arithmetic: polynomial discriminant and norm, irreducibility, Hensel witness, eight depth-one character witnesses and two extra eligibility-matched witnesses, all21 odd-index combined Jacobi products through41. All assertions passed. The only new prime computations were small explicit witness discovery and replay (not an extension of the existing split-tail cutoff). No new large-prime factorization, no full CI, independent review pending. The ideal norm result is proved above, not dependent on a numerical number-field ideal computation.