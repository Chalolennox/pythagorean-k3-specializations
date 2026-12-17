# Cyclic quartic selection: the principal half-height ideal, exact gcd norm, and fixed-formula obstruction

2026-12-17. AI-derived proof, independent review pending. Continues joint_mixed_ab_untwisted_dihedral_repair.md and joint_quartic_character_norm_ideal.md. Initial PR93 head ea854c6; refreshed 4710073. Uses PR92 second-character and dihedral notes. Original odd nP branch n>=3. No new conic solution, no evaluation of the full mixed parity without support information, no Problem H theorem. Main and PR83 untouched.

## 1. Descend the actual ideal to a principal ideal of degree12

Put K=Q(theta), D(theta)=0, K0=K(rho), rho²=1-theta. The previous proof gives [K0:Q]=12 and K0 contained in the degree48 field L, rho=eta/alpha. Use w=c*d>0 (not the signed EDS), v=w², Z²=v-u. Define the integral element
    xi_n=Z-w*rho in K0.
Its relative norm is Z²-w²(1-theta)=-(u-v*theta); hence its absolute field norm is F_n (the degree of K is even). Let a_n=(xi_n) in O_K0. Then the absolute ideal norm is N=|F_n|. This is an actual principal ideal preserving the shared square-root witness; no class number assumption is needed.

The defining monic polynomial of rho is D(1-X²)=X^12-6X^10-15X^8+100X^6-189X^4+162X²-54. Exact SymPy factorization and discriminant calculation give irreducibility and absolute discriminant 2^25*3^39*23^4. Consequently the power-basis order is locally maximal at every prime dividing N (on odd n the exceptional primes 2,3,23 are absent). Since gcd(w,N)=1, evaluation rho -> Z/w modulo N gives a surjective map Z[rho] -> Z/N. Indeed D(1-(Z/w)^2)=F/v^6 is zero modulo N. Its kernel contains xi_n, and multiplication by xi_n in the power basis has determinant F_n, so this kernel is exactly (xi_n) in the order. Passing to O_K0 changes nothing since the index is prime to N. Thus
    O_K0/a_n = Z/N canonically,
    rho = Z/w, theta = u/v modulo a_n.
In particular for every p|N there is exactly one selected prime q in a_n, of residue degree1, with exponent v_p(N). The norm from L of the actual ideal I_n to K0 equals a_n: the selected L-prime contracts to rho=eta/alpha=Z/w, and both residue degrees are1. This descends the two-generator ideal in degree48 to a single generator in degree12, preserving the a,b bits. It need not preserve the third eta character.

## 2. The rotation field is the reflected second-character field

Let beta=B(theta)=theta*(-theta³+30theta+2). The repaired untwisted dihedral extension over K0 has cyclic order-four subgroup over
    E=K0(sqrt(69*beta)).
Independence of the two squareclasses over L proves that E/K0 is a genuine quadratic field. The earlier polynomial identity beta B(-theta) g'(theta²)^2=69*3^8*theta^4 implies
    E=K0(sqrt(B(-theta))).
Thus the intermediate field measures the SECOND CHARACTER AT THE REFLECTED PARAMETER, not the old second character alone. The two cubic bits a,b agree precisely at primes of a_n splitting in E. A prime with a=b=1 has order-four dihedral lift and the two conjugate E-primes have inverse quartic Artin values (both with square -1). If a=b=0, their squares are both +1. At a!=b the prime is inert in E and its lifted residue Frobenius in the rotation subgroup is the square of a reflection, hence trivial in the unramified dihedral case. The quadratic subcharacter of the cyclic quartic extension is the character of E(sqrt69)/E; it is unramified at all primes in question, even if a chosen quartic lift has additional central ramification.

Put N_equal=prod_(p|N,chi69=chi_beta) p^v_p(N), N_unequal=N/N_equal. Extending the full ideal a_n to E cannot recover the missing sign: at a split prime both conjugate primes occur with equal exponents, so their quartic symbols cancel (where unramified), and their quadratic subcharacters also cancel. At an inert prime the quadratic subcharacter is +1 since the residue field is F_(p²). Selecting exactly one of the two conjugates at each split prime is necessary for this construction. The square of its quartic symbol is independent of WHICH one is chosen. At all good primes the exact sign is
    (-1)^M_ab = (69/N_equal).
This formula uses no explicit conic solution.

## 3. Exact two-generator selection and gcd norm

Define the integer B_n=u*(-u³+30uv²+2v³)=v^4*B(t), and q_n=69*B_n. It is a unit modulo N. Let delta=v² sqrt(69*beta) in E, so delta²=q_n modulo a_n. For any rational integer m form the integral ideal
    J_n(m)=(xi_n, delta-m) in O_E.
Then EXACTLY
    Norm_(E/Q) J_n(m)=gcd(N,m²-q_n).
Proof: at an inert prime over p, delta has no residue in F_p and delta-m is a unit, consistent with the gcd being prime to p. At a split prime p, the two local completions are Q_p, delta has opposite nonzero residues there, and at most one delta-m vanishes modulo p. At that place delta+m is a unit, hence min(e,v_p(delta-m))=min(e,v_p(delta²-m²))=min(e,v_p(q_n-m²)), since delta²-q_n is zero modulo p^e. The ideal exponent is the minimum with e=v_p(N). No other primes contribute because xi_n is a unit off a_n. This proves the formula including arbitrary powers.

Consequently N_equal is characterized without naming any prime factors as the largest divisor d of N for which q_n is a unit square mod d, or
    N_equal=max_(0<=m<N) gcd(N,m²-q_n).
All these gcd values divide N_equal. Hensel and CRT give an m attaining the maximum because the square roots at each split prime lift to full depth. Equivalently their lcm is N_equal. Any maximizing m selects a full relative ideal with the required mixed quadratic Artin sign; the sign is independent of its orientation. The same largest-divisor formula holds with q_n replaced by the reflected numerator v^4 B(-t), by the polynomial identity and coprimality to the discriminant of g. This is a concrete cyclic-quartic target expressed entirely as modular square-root support in the integer quotient of the principal elliptic ideal. It is NOT an efficient algorithm: naively enumerating m is prohibitive, and finding the largest square-support divisor is not supplied by its Jacobi symbol. It reformulates the existing problem rather than solving it. In particular the quadratic part of the quartic Artin evaluation is possible once N_equal or a maximizing selector is given; no global reciprocity law for that selector has been proved.

## 4. Obstruction to fixed rational selectors using the shared witnesses

The independence proved in joint_quartic_character_norm_ideal.md says 69*beta is not a square in L. Let f(x,y) be any fixed rational function over Q in the normalized coordinates x=c/d,y=Z/d², regular at the degree48 closed discriminant point (alpha,eta) of the quartic curve. Then f(alpha,eta) belongs to L, so
    f(alpha,eta)^2-69*beta != 0.
Only finitely many prime ideals divide this fixed nonzero element (and the finite exceptional denominators). At any good discriminant prime of the actual I_n, x and y reduce to alpha and eta in its residue field. If f(x,y) supplies the root of 69*B(t) there, the prime must divide this same fixed element. Hence ANY fixed finite list of such functions can supply a selector only at a finite set of rational primes, independent of n. Same statement for normalized selectors of B(-t), which is the same squareclass in L, or m=v²*f(x,y) for the integer gcd formula. This conclusion includes any fixed rational expressions obtained by a finite number of elliptic additions/multiplications and fixed translations, insofar as they are rational functions of the normalized witnesses regular at that closed point. If the signs of normalized coordinates vary, include the finite sign choices. It excludes only this fixed-function mechanism, not variable-index constructions, p-specific modular root algorithms, unbounded-degree expressions, or a separate parity identity. It does not assert infinitely many split primes actually occur on the orbit; if they do, fixed-function selection cannot cover them. The residue obstruction is stronger than saying a rational square root does not exist in the function field: it bounds all primes on the actual orbit for a specified finite list.

In particular the naive use of the reflected half-height square root cannot replace this selector automatically: the two characters of B(-t) and 1+t differ on actual complete odd factorizations. E.g. n=5,p=12281: B(-t) square, 1+t nonsquare; n=5,p=2851: B(-t) nonsquare, 1+t square. These examples use the same actual normalized parameter; they rule out an equivalence of those local square tests, not every reflected-orbit method.

## 5. Executed checks and boundary

Exact SymPy irreducibility/discriminant calculation on the degree12 polynomial. Separate BigInt replay reconstructs signed EDS t and F from the archived complete odd nP data (primality certificates reused, no new primality proof), computes characters and roots via modular exponentiation and Tonelli-Shanks, CRT combines selected roots, and checks the actual integer gcd:
    n    maximizing m                             N_equal                            M_ab
    3    229                                      307                                0
    5    23990660890545124823808650                 33089201864186791647764731         1
    7    448068885766723646629426828                859055914481869894693848911        1
    9    397791405491083469                        505725298418800171                 0
All factors of these four archived F values are squarefree. Tested character equivalence for the reflected numerator at each prime and checked the two reflected-square counterexamples. No numerical ideal class computation, explicit conic solution, full CI or independent review. The proof of the gcd norm and selector obstruction applies at every positive valuation, not only the examples. The next substantive target is a selector whose construction genuinely varies with n, or a global class/ray-class invariant of these maximizing ideals evaluated without extracting their split support. The fixed-formula route is obstructed, and neither the full mixed parity nor split-cubic infinitude has been established.