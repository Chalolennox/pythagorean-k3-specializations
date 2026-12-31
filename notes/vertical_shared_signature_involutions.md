# Shared sextic multiplicity as signature of a modular involution

2026-12-20. AI-derived proof given, independent review pending. Continues vertical_transfer_two_bit_squareclass_flag.md and vertical_transfer_nodal_torus_four_torsion.md. The result is an exact permutation-group representation, not a proof of parity recurrence or an efficient sign algorithm.

## 1. Factorization-free involution

Let N be odd, gamma a unit modulo N, and m=#{p|N:(gamma/p)=+1}. Define S_gamma on Z/NZ componentwise: for each p^e||N, fix x if p|x, otherwise send x to -gamma/x mod p^e. This is an involution. It also has a definition not requiring a prime factorization: take k=bit_length(N), b=gcd(N,x^k), c=N/b; use modular exponentiation to compute the gcd. Every p^e divides b iff p|x, so gcd(b,c)=1. Fix x mod b, and send x to -gamma x^{-1} mod c. Recombine by CRT; for c=1 fix x. Empty N=1 acts on one element and has positive signature.

On Z/p^eZ, N_loc=p^e is odd, and the number of fixed points is
    p^(e-1)+2*1_{(-gamma/p)=+1},
because all nonunits are fixed and the unit solutions x^2=-gamma lift uniquely. The signature is
    (-1)^[(p^e-p^(e-1))/2 - 1_{(-gamma/p)=+1}]
    =(-1)^{1_{(gamma/p)=+1}}.
For p=1 mod4 the first integer term is even and the two characters agree; for p=3 mod4 it is odd and the two characters are opposite. For a Cartesian product of finite permutations, sign of each component is raised to the product of the other cardinalities; those cardinalities are odd here. Therefore
    sign(S_gamma)=(-1)^m,
    #Fix(S_gamma)=prod_{p^e||N} [p^(e-1)+2*1_{(-gamma/p)=+1}].
In particular on original nP, W_n=sign(S_gamma_n), N=|F_n|. Multiplicity parity is encoded without ignoring even-depth primes. Eventual negativity is equivalently #Fix(S_gamma_n)=N_n+2 mod4 for every sufficiently late n. This does not assert #Fix is easy to count. The empty case P is defined separately.

Geometrically on P^1(F_p), the matrix [[0,-gamma],[1,0]] exchanges zero and infinity and induces the ordinary inversion with negative gamma on the other points. Removing this single transposition and fixing zero gives the local affine signature - (gamma/p), explaining precisely the distinct-prime contribution. The prime-power construction above fixes the entire nonunit chart and gives the same signature.

## 2. Exact vertical conjugacy, not just equal signs

Let H_s multiply by a unit s modulo N, and M_s multiply by s on the unit CRT components while fixing all nonunit CRT components (use the same saturated gcd computation). Then
    H_s S_gamma H_s^{-1}=S_{s^2 gamma},
    S_{s^2 gamma} S_gamma = M_{s^2}=M_s^2.
At a shared nodal prime outside the exceptional prime 767397887, the explicit nodal-square identity makes the actual companion twist d a square unit, with s=12(144-9B/A) modulo the full sextic prime power modulus. Here A,B are family coordinates, not the prime eligibility set. Remove the full exceptional prime-power component if present; no equality asserted there. The nodal tangent squareclass of the twisted cubic is d times the original one; choosing those representatives gives precisely the above conjugacy with s. Rational denominators are units on the restricted sextic support. Thus on the common tame support the two involutions differ by the square of a permutation, and the shared transfer signature is +1 without any prime enumeration. This proves the shared cancellation structurally at arbitrary depth, using the already established square certificate. It also exposes why conjugacy alone cannot prove absolute sign recurrence: each conjugate pair can have either signature. On the full original branch the exceptional component, if present, still contributes to the original S_gamma sign; use the known scalar local correction in the transfer.

## 3. Checks and remaining problem

Executed exact Python checks of the factorization-free action and its involution identity on every residue for N=1,7,49,121,221,539,97543 and gamma=1,2,2,3,5,3,168 respectively, including square-unit conjugacy for every residue at nontrivial N. Independently compared the signatures with trial/small factorization using SymPy only as a reference oracle. Values of #Fix respectively 1,1,7,11,1,9,9. At 2P the degree 97543 permutation has 9 fixed points, hence odd signature and m_F=1. No new factorization of large orbit values.

The exact target is now a recurrence for the parity of the number of fixed points (mod4), or a horizontal conjugacy/stabilized permutation relation between distinct orbit moduli. The existing vertical conjugacy proves neither. Constructing a finite set of modular tests computing this signature along the orbit is likewise open; naive counting is linear in N. No independent review or absolute sign infinitude claim. Main and PR83 untouched.
