# Arithmetic lift of the fourth norm: exact second-order resultant update and free shift module

2026-12-16. Proof and executed symbolic/rational checks. Independent review pending. Owner requests abandoning real interval compression in favor of a higher-dimensional arithmetic lift. Continues nodal_companion_fourth_norm_gaussian_split.md, nodal_companion_neutral_pair_cylinders.md, and the original two-step invariant in section54 of conjugated_arithmetic_zeta_relative_hecke_spectrum.md. No infinitude or finitude of Gaussian-neutral states proved. Main and PR83 unchanged.

## 1. Exact squarefree-group operation
For a nonzero rational r define mu(r)=product of inert rational primes p=3 mod4 with odd v_p(r), including negative valuations modulo2. These positive squarefree integers form an elementary abelian 2-group under
    A * B = AB/gcd(A,B)^2.
Thus mu(rs)=mu(r)*mu(s), mu(-r)=mu(r), and mu(r^2)=1. On the original orbit v_n is a square, so
    A_n=mu(U_n)=mu(1+t_n),
    B_n=mu(H_n)=mu(N(t_n)),
    M_n=A_n*B_n.
Here the two factors at a fixed index are coprime by the previous theorem, but across indices cancellation is possible. The operation * rather than ordinary multiplication is necessary for a correct lifted recurrence. M is the full odd-inert-prime product; the exceptional local correction for root numbers is separate.

## 2. Eliminate both neighboring elliptic points exactly
Given t=t_n, let s=t_(n-1), r=t_(n+1). For n>=2 on the original orbit, t!=0, and s,r are the two roots with multiplicity of
    Q_t(w)=t² w²+(4-2t)w+4t-3.
This is the known two-step invariant with the known update s+r=(2t-4)/t². Direct multiplication gives
    (1+s)(1+r)=(t-1)(t+7)/t².
Since 1-t is square along the original orbit, this yields
    A_(n+1)=A_(n-1)*mu(t_n+7).
This is a new exact recurrence for the first Gaussian component; it is not a definition by successive norm ratios.

For the degree-eight numerator N of d define
    R(t)=Res_w(Q_t(w),N(w)).
The resultant formula gives R(t)=t^16 N(s)N(r), hence
    B_(n+1)=B_(n-1)*mu(R(t_n)).
The full lifted update is therefore
    M_(n+1)=M_(n-1)*mu((t_n+7) R(t_n)).
The forcing term is a rational expression of the CURRENT elliptic parameter only; no adjacent norm calculation is required. Computing mu still requires the inert-prime valuation information, so this is not a factorization-free algorithm or finite-state recurrence in M alone. The exceptional t=0 seed is handled by elliptic coordinates; the stated equation applies from n=2 onwards. All arguments of mu here are nonzero on these indices: t=-7 is not possible since 1-t=8 nonsquare, and N has no rational root, so R nonzero by the resultant identity.

Executed SymPy exact resultant expansion:
    R=2177622225*t^16+33941402770*t^15+95204928081*t^14
      -635199101952*t^13-1915667958340*t^12+8099150715336*t^11
      +12261741401268*t^10-50689498744134*t^9-31010417969472*t^8
      +161978852837430*t^7+36765289343656*t^6-244979429607636*t^5
      -24267789990744*t^4+158461585064960*t^3+26536186038405*t^2
      -38982952850166*t-11753173128771.
R irreducible over Q, squarefree, coprime to N and (t+1)(t+7). These are executed exact polynomial checks, not a claim that specialized prime supports are disjoint.

## 3. Infinite shift module: why no constant-coefficient algebraic norm closure exists

Let K=Q(J), tau=translation by P on J, t=1-x, f=1+t=2-x, g=N(t). Let D_R(h) be the finitely supported F2-valued divisor of odd valuations at all real points of the smooth projective curve J over R. This homomorphism kills every constant and every Gaussian function-field norm a²+b² (a,b in K), since at a real smooth point the lowest-order terms of squares cannot cancel. It also kills squares. Translation acts by a permutation of real points.

D_R(f) has exactly the two simple zeros at x=2, y=+/-2, both rational; its pole at O has even order2. D_R(g) has exactly four real simple zeros from the two simple real roots alpha,beta of N, each with two nonzero real ordinates; its pole at O has even order16. N irreducible over Q of degree8 (executed check), so none of these four points is rational. Rational translation by P preserves rationality/nonrationality, hence the shift-orbit supports of these two divisors are disjoint. Translation by a nontorsion point acts freely on all geometric points, so on each orbit the space of finite-support F2 divisors is the Laurent polynomial module F2[Z,Z^-1], shift acting as Z or its inverse. A nonzero finite-support element has no annihilator by a nonzero Laurent polynomial, since that ring is an integral domain.

Consequently for any finite binary coefficient families (a_j),(b_j), not both zero,
    prod_j (f o tau^j)^a_j (g o tau^j)^b_j
has a nonzero odd real divisor. It cannot be a rational constant times a square, or a rational constant times a Gaussian rational-function norm. This proves that the two shift-generated classes are independent over F2[Z,Z^-1] in K*/(Q* N_{K(i)/K}(K(i)*)), and in the corresponding squareclass quotient. No finite constant-coefficient multiplicative relation modulo Gaussian function-field norms among these two sequences can close the lifted hierarchy. This does not forbid updates with a new nonconstant forcing term, as section2 explicitly gives, or arbitrary nonlinear arithmetic recurrences.

## 4. Genuine orbit finiteness at the stronger squareclass level

Fix any such finite nonzero pattern and any fixed c in Q*. On the base, the equation
    w²=c prod_j (f o tau^j)^a_j (g o tau^j)^b_j
defines a connected degree-two cover ramified at at least one real point by section3. The number of branch points is even; Riemann-Hurwitz over the genus-one base gives genus >=2. By Faltings it has only finitely many rational points. On the actual orbit, f(nP) and U_n differ by a rational square, as do g(nP) and H_n; thus
    prod_j U_(n+j)^a_j H_(n+j)^b_j in c Q*²
holds for only finitely many n, excluding finitely many undefined indices. The same applies to a finite collection of c. In particular the full d squareclasses cannot eventually obey any fixed nontrivial homogeneous shift relation up to a constant. The degree-two covers here concern actual rational squareclasses, NOT Gaussian norm membership; the latter involves conic fibres and the argument does not establish finitude or infinitude of M_n=1 or of actual neutral pairs. Nor does generic absence of a Gaussian norm identity imply the same finite-specialization statement for Gaussian norms.

## 5. Verification
Actually executed SymPy resultant, irreducibility of N and R, derivative gcd, and real root isolation. Executed exact Python Fraction addition for n=1..10 and checked both neighboring product identities at n=2..9, eight triples; for every such triple compared inert valuation parity of (1+s)N(s)(1+r)N(r) and (t+7)R(t) at all 87 p=3 mod4 <=1000, 696 comparisons PASS. No full factorization or root-number engine. Reproducible script code/verify/pr93_fourth_norm_resultant_lift.py. Full CI and independent human review pending.
