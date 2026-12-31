# 4P common Selmer bounds and uniform S-class saturation criterion

2026-12-16. Status: Proof given, AI-derived; independent review pending. Continues four_curve_common_kummer_descent.md and the concurrent uniform theorem in common_selmer_tame_valuation_reduction.md at c90a841. Exact local Kummer and rank-ten global witness arithmetic observed. The S-class group at 4P is NOT computed; neither exact intersection nor infinitude asserted. Main and PR83 untouched.

## 1. Exact specialized arithmetic at 4P

The point 4P has z=961/400, so t=-561/400. Here a=-154721=-7*23*31², b=474721=689², and F=-641724362823772639=-4372373*146767982243 (both factors verified prime by trial division). Scale the original cubic root x to alpha=689*x/2. Its polynomial is f(X)=X³+a X+D with D=309223200. Irreducibility is checked by reduction modulo a small prime. With beta=(alpha²+alpha)/2, the products in the order basis (1,alpha,beta) are
    alpha²=2beta-alpha,
    alpha beta=beta-(a+1)alpha/2-D/2,
    beta²=-D/2+(-D-a-1)alpha/4+(1-a)beta/2.
All coefficients are integers. Polynomial discriminant is 4F; the basis order discriminant is F, squarefree, hence the order is maximal. Signature is (1,1). The Minkowski bound is approximately 226658426; the small-field ideal-relation enumeration used at 2P and 3P is not attempted at this scale.

## 2. Local conditions and witness certificate

All possible bad primes are P={2,3,5,7,11,13,17,23,31,53,4372373,146767982243}; away from these both twists are good and common classes have even valuations. The script uses the local cubic factorization and the common root correspondence: original roots 2*alpha/689, companion roots 6*a*alpha²+18*689*u*v*alpha+4*a², followed by multiplication by the respective twist parameters. Roots are lifted to precision p^72 at odd primes and beyond 2^80 at 2. At 2 the cubic splits, as certified by the three Hensel branches labelled 0,1,3 modulo4 (each derivative has valuation at most one). For fully split local algebras the Kummer class is the tuple of root differences, with the standard derivative convention at torsion points. For type (1,2), the quadratic factor is written alpha=(-R+w)/2, w²=-3R²-4a; the norm determines the rational squareclass. In the unramified case unit characters are computed by the residue norm; in the ramified case w is a uniformizer. For local images take the torsion-point classes and supplement by x-coordinates whose cubic values are local squares until the known Kummer dimension is attained (d at odd p, d+1 at 2, with d the rational 2-torsion dimension). Square scaling makes all the root calculations integral at the place. All squareclass decisions have valuations well within the lift precision; root scaling exponents have absolute value <16. At the two large F primes use the established odd-F common-line theorem, verifying the nonzero common class in each. The common class is represented by N(m0)*m0 with m0=3uv*689-a*alpha.

Observed common dimensions / allowed valuation dimensions at these places, in the displayed order:
    2: 3/1, 3: 1/1, 5: 1/0, 7: 0/0, 11: 1/1,
    13: 1/1, 17: 1/1, 23: 1/1, 31: 2/0, 53: 1/1,
    4372373: 1/1, 146767982243: 1/1.
The real norm-square local group is zero for signature (1,1). Let S={2,3,11,13,17,23,53,4372373,146767982243}. The full S-supported norm-compatible valuation space V_S has dimension 11 (20 ideals, 9 rational norm equations); the exact allowed space V has dimension 9, the missing coordinates being parity at the alpha=0 branches at 2 and 17.

Ten explicit independent global obstruction witnesses are certified by the script. For a primitive linear element eta=A+B*alpha, let N=N(eta)=A³+a*A*B²-D*B³. The witness is N*eta. It has square norm N⁴. Crucially it is sufficient that the S-free part of |N| be a square, not that N be S-smooth. Indeed every p outside S is prime to the order index; if p divides N then B is a unit and precisely one linear prime alpha=-A/B mod p divides eta. Its valuation equals v_p(N), which is even. Thus N*eta has even valuation everywhere outside S. This is a general witness construction for integral power generators when the finite set S contains all index primes (or the excluded primes are separately checked). A deterministic discovery scan used |A|<=100000, 1<=B<=800, gcd(A,B)=1, stripping S powers and testing integer squarehood, taking about 13 seconds in local C++. The ten selected witnesses and their exact quotient masks are archived, so no discovery scan is necessary for replay. The local quotient is encoded by smallest XOR coset representative, a linear normal form. Ten independent masks prove obstruction rank >=10 on H(V_S). They are not claimed to belong to the individual Selmer groups.

The two forbidden valuation tests at 2,17 on these ten witnesses have masks [1,2,1,0,1,0,0,0,3,2] of rank 2. Products in the kernel give eight independent obstruction witnesses in H(V). This proves the saturation criterion in section 4 at 4P without knowing any class group.

## 3. Exact S-class reformulation

Let A be any irreducible cubic field, S any finite rational prime set, S_A its primes above S, R=O_A[S_A^{-1}], rho the ordinary unit rank. Let H_S consist of norm-square classes with even valuations away from S_A. Then
    dim H_S = rho+|S_A|-|S|+g_S,   g_S=dim Cl(R)[2].
Proof: the standard ideal-square sequence for the S-integer Dedekind ring is
    0 -> R*/R*² -> A(S,2) -> Cl(R)[2] -> 0.
The first dimension is rho+|S_A|+1 by Dirichlet. The norm map to rational squareclasses supported in S is surjective: the rational scalar inclusion is a section on squareclasses since [A:Q]=3 is odd. The target dimension is |S|+1. Subtract to get the equality.

Equivalently, let h=dim Cl(O_A)[2] and k_S the rank of the full norm-compatible S-valuation space in Cl(O_A)/2. Then g_S=h-k_S. In fact the image of this valuation space is exactly the span of all S_A prime classes modulo2. To see this, for each rational p the principal ideal (p) has parity vector of norm parity 1 (the sum of residue degrees times ramification indices is 3); adding this vector fixes any offending norm parity without changing the ideal class. Thus imposing the norm equations loses none of the class-group image. Quotienting the ordinary class group by the S_A prime classes gives Cl(R); dimensions of the 2-torsion and quotient modulo2 of a finite abelian group agree. This identifies the full S residual precisely, not merely an upper bound.

## 4. Uniform valuation saturation criterion

For any allowed V subset V_S of codimension d, let k_V be its ideal-class image rank. The concurrent exact dimension formula (common_selmer_tame_valuation_reduction.md) gives
    dim H(V)=dim V+rho+h-k_V.
The map H_S -> V_S/V taking valuations modulo V has kernel H(V). Consequently
    rank(H_S -> V_S/V)=d-(k_S-k_V).
It follows that k_V=k_S if and only if the d forbidden valuation equations are surjective on global norm-square classes. In particular d explicit independent valuation witnesses certify that the local pruning of V does not weaken class-group compensation, with no class-group computation at all. If the full obstruction map on H_S has rank at least R and includes these d equations, restricting to H(V) leaves rank at least R-d. This is a uniform finite-certificate principle, not an assertion of surjectivity on infinitely many orbit parameters.

At 4P the two tests have rank 2, as above, so k_V=k_S and
    dim H_S=12+g_S, dim H(V)=10+g_S.
The rank-ten full or rank-eight restricted obstruction certificate implies common dimension <=2+g_S. After removing the known nonzero c,
    0 <= dim reduced common Selmer <=1+g_S.
This does NOT prove reduced dimension zero even if g_S=0; one further independent obstruction is sufficient in that case. A full exact intersection needs either a bound on g_S and enough further witnesses, or a different global argument. The relevant class-group target is now Cl(O_{A,S})[2], not all ordinary class groups. Via the ordinary unramified class field correspondence, its dual consists of unramified quadratic characters split at S_A (and real places). No general vanishing or infinitude asserted. A proof that a bounded or zero residual and maximal obstruction rank occur infinitely often would be new arithmetic input; the local theorem and finite examples do not provide it. No inference about absolute signs of E.

## 5. Reproducibility and scope

Observed local execution of the stdlib Python certificate: PASS; about 1.21 seconds including primality checks. Raw output archived. SymPy was used in discovery to cross-check the integral basis and factorizations but is not required by the archived certificate. The actual code verifies the local images via Kummer classes and dimension equality, not by an independent Selmer solver. PARI/Sage were unavailable; no computation of Cl(R)[2] or full CI. The concurrent head c90a841 contains the exact arbitrary-V dimension formula and tame reduction; this note extends it by the S-integer identification, saturation equivalence, square-support witness method and the 4P arithmetic. Main and PR83 unchanged.
