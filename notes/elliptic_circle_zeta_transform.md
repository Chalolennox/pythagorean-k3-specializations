# Zeta transforms of the elliptic unit-circle recurrence

12 December 2026. Derived with ChatGPT (GPT-6.2); no human has independently checked this note. Source: paper/paper.md, F.57(a), revision 305, main at bd8f48948d3d8037558f5c041b374e5def797871. Status labels distinguish geometric proofs from the open arithmetic question.

## 1. Orbit and uniformization (Proved)

Let J: y²=x³−2x²+2x, P=(1,1) of infinite order, T=(0,0), and R_n=nP+S where S is either O or T. Put t_n=1−x(R_n), with t=∞ at O. Define U(t)=(1+it)/(1−it), with U(∞)=−1, and U_n=U(t_n). For real t, |U(t)|=1.

F.57(a) gives the symmetric invariant

    Ψ(t,u)=(tu−1)²+4(t+u−1)=0.

The two neighbors of a given t are the roots in u of t²u²+(4−2t)u+4t−3=0, so Vieta gives

    t_{n+1}=(2t_n−4)/t_n²−t_{n−1}.

Use this affine formula only when its coordinates are finite and t_n≠0; the orbit definition supplies the exceptional steps projectively. For S=O the first three t_n are 0, 3/4, −40/9, and for S=T they are −1, −7, 31/49. The two branches must not be interleaved as a single orbit.

Write x=X+2/3 and Y=2y. Then Y²=4X³+(8/3)X+80/27, hence g₂=−8/3, g₃=−80/27, x(u)=℘(u)+2/3, y(u)=℘′(u)/2. The discriminant is negative and J(R) is connected (the cubic has one real root). Choose the primitive positive real period ω and a second period ωτ with Im τ>0. Take a real elliptic logarithm u_P of P, and α=u_P/ω. Irrationality of α follows from infinite order of P. The real 2-torsion T corresponds to u=ω/2.

Define the meromorphic elliptic function of normalized variable w,

    F(w)=(1+i(1/3−℘(ωw)))/(1−i(1/3−℘(ωw))).

It has periods 1, τ and extends across the poles of ℘ with value −1. On the real axis |F|=1. With β=0 or 1/2 according to the branch, U_n=F(nα+β).

## 2. Fourier decomposition and nonvanishing (Proved)

Since F is holomorphic on a strip around the real axis, its Fourier coefficients c_k=∫_0^1 F(w)exp(−2πikw) dw obey |c_k|≤C exp(−δ|k|) for some δ>0 (shift the contour within the strip in the appropriate direction). Thus F(w)=Σ_{k∈Z}c_k exp(2πikw) for real w, absolutely and uniformly.

In fact every c_k for k≠0 is nonzero. The sole pole of F modulo its lattice is the preimage of x=1+i, a nonreal 2-torsion point. Indeed 1−it=0 iff t=−i, and the numerator there is 2. At a nonzero half period w₀ corresponding to this point, x−(1+i) has a zero of order two: ℘′ vanishes there and ℘″ does not (the cubic is nonsingular). The elliptic function F is even about w₀, because 2w₀ is a period and ℘ is even. Its Laurent expansion therefore has principal part a/(w−w₀)², a≠0, with no simple-pole term. The pole of ℘ is removable for F, and the degree-two map x has no other preimage of this branch value.

Choose a fundamental parallelogram with bottom edge [b,b+1] on the real axis, sides parallel to τ, and no poles on its boundary (choose the real b accordingly). There is exactly one pole w₀ in its interior, choosing the appropriate representative. Integrate F(w)exp(−2πikw) counterclockwise around it. The two sides parallel to τ cancel by 1-periodicity, and the top edge is −exp(−2πikτ) times the bottom integral. The residue is −2πik a exp(−2πikw₀). Hence

    (1−exp(−2πikτ)) c_k = 4π² k a exp(−2πikw₀).

For every nonzero integer k, both the right-hand side and the factor on the left are nonzero, proving the claim. No claim about nonvanishing of c_0 is needed. This is an exact spectral calculation, not a fitted recurrence.

For the shifted branch write d_k=c_k exp(2πikβ); then |d_k|=|c_k| and d_k≠0 for k≠0. In either branch U_n=Σ d_k exp(2πiknα).

## 3. Two transforms (Proved)

Write λ_k=exp(2πikα). The ordinary generating transform and Dirichlet transform are

    G_β(z)=Σ_{n≥1} U_n z^n = Σ_{k∈Z} d_k zλ_k/(1−zλ_k),  |z|<1;
    Z_β(s)=Σ_{n≥1} U_n/n^s = Σ_{k∈Z} d_k Li_s(λ_k),  Re(s)>1.

Here Li_s(λ)=Σ_{n≥1} λ^n/n^s in this domain; Li_s(1)=ζ(s). Both interchanges follow by absolute convergence, since Σ|d_k|<∞ and |λ_k|=1. The ordinary generating series has radius exactly 1 because |U_n|=1. These are generating/Dirichlet transforms of a chosen observable, not the Artin–Mazur dynamical zeta function, nor an Euler product or the Hasse–Weil L-function. Translation by a nontorsion point has no periodic points on J in characteristic zero; its Artin–Mazur periodic-point zeta, if requested, is identically 1. No continuation of the Dirichlet transform is asserted here; it requires a separate small-divisor analysis.

## 4. Natural boundary of the ordinary transform (Proved)

For fixed k put z_k=λ_k⁻¹. For 0<r<1,

    (1−r)G_β(rz_k)=Σ_j d_j (1−r)r λ_j/λ_k /(1−r λ_j/λ_k).

The modulus of the factor multiplying d_j is at most r≤1. Irrationality of α gives λ_j≠λ_k for j≠k, so by dominated convergence the radial limit as r tends to 1 is d_k. In particular G_β is unbounded along that radius whenever k≠0, excluding holomorphic extension at z_k. The set of such z_k is dense on the unit circle, proving that |z|=1 is a natural boundary (for both branches). In fact no meromorphic continuation across an arc is possible either, because the singularities would have to be isolated poles in the extended domain. They are not claimed to be isolated poles of the original series on a neighborhood of the boundary.

The proof does not use Pólya–Carlson (coefficients here are Gaussian rationals of modulus one, not integers), RH, GRH, or prime factorization.

## 5. Joint transform and Problem H (identities Proved; cancellation Open)

Let W_n=W(E_{t_n})∈{−1,+1}. Put

    H_k(z)=Σ_{n≥1}W_n λ_k^n z^n = H_0(λ_k z);
    M_k(s)=Σ_{n≥1}W_n λ_k^n/n^s.

Then for |z|<1 and Re(s)>1 respectively,

    Σ_{n≥1} W_n U_n z^n = Σ_k d_k H_k(z);
    Σ_{n≥1} W_n U_n/n^s = Σ_k d_k M_k(s).

Absolute convergence again justifies these identities. The k=0 component is precisely the original root-number generating/Dirichlet transform. The other components express twisted correlations, not independent information automatically available from the geometry. For example if W_n=−1 identically, the joint generating transform is −G_β and has the very same natural boundary. If W_n is eventually −1 the joint transform differs from −G_β by a polynomial. Thus even a natural boundary of the joint transform does not exclude eventual negativity. No implication for Problem H follows from this geometric result alone.

A precise remaining question is to bound the signed correlations M_k, or their Abel/Cesàro analogues, using arithmetic properties of W_n, not just equidistribution of nα. See REVIEW_2026-11-14_global_sign_natural_boundary_note.md for the distinct integer-coefficient natural-boundary reformulation of eventual periodicity of W_n itself. The present result is specific to the geometric observable and proves its nonvanishing spectrum, not the nonperiodicity of W_n. The resemblance to zeta zero oscillations is only a spectral analogy.

## 6. Checks and scope

Exact local Python checks using fractions.Fraction and sympy (12 December 2026) passed:
- expansion of the shifted cubic giving g₂ and g₃;
- 20 consecutive exact orbit points for each of S=O,T, starting from those points and repeatedly adding P by the chord/tangent law;
- A²+B²=1 for all 40 points, with A=(1−t²)/(1+t²), B=2t/(1+t²);
- Ψ(t_n,t_{n+1})=0 for every consecutive pair, and the Vieta recurrence for all interior triples where defined.

The finite checks support the algebraic setup only. The Fourier and natural-boundary statements follow from the analytic proofs above, not the checks. No full repository CI suite has been run locally. Paper text and revision remain unchanged. No human independent review has been performed.


## 7. Half-height rational recurrence and exact sign-only certificates (15 December 2026)

Status: recurrence, height identities, two-branch arithmetic and resultant bounds Proved; exact finite replay PASS. No new complete large sextic factorization or proof of infinite sign compression. Derived with ChatGPT, independent review pending. Owner asks whether conjugation by the two constant-root-number controls can shrink rational coordinates and isolate only the part affecting the sign. Reopened main paper F.24, F.25, F.28, F.57 and PR92 CONSTANT_ROOT_NUMBER_SHARED_ORBIT_2026-12-06.md, ROOT_PARITY_CONSTANT_CONTROL_NORM_TRANSLATION_2026-12-08.md, SPARSE_ELIGIBLE_MASS_COMPRESSION_2026-12-04.md, ROOT_PARITY_RESIDUAL_NORM_FILTRATION_2026-12-08.md. The previous finite-prime modular scans and sparse witness searches are not repeated here.

### 7.1 The controls increase height, and cannot cancel moving bad primes by a gcd

For the absolute logarithmic Weil height h, the control circle coordinates C+=(4+3t^3 sqrt(-3))/(4-3t^3 sqrt(-3)) and C-=(28+3t^3 sqrt(-3))/(28-3t^3 sqrt(-3)) are degree-three maps of P^1 over Q(sqrt(-3)), so h(C+)=3h(t)+O(1) and similarly for C-. Their quotient is a degree-six map (no numerator/denominator common root), so h(C+/C-)=6h(t)+O(1). These are heights of algebraic circle coordinates, not ordinary real absolute values, which are one. The orbit has h(t_n)=2 n^2 hat h(P)+O(1), in the usual canonical-height convention. Thus growth is quadratic in n on the logarithmic scale.

Write D(U,V)=U^6-30U^4V^2-24U^2V^4-V^6. Exact SymPy resultants at t=U/V are

    Res(D(t,1),27t^6+16)=4301330706489961=4657^2*14083^2,
    Res(D(t,1),1323t^6+38416)=3159840016625933533880589969980809
                            =7^12*101^4*46838347^2.

For primitive U,V, gcd(D(U,V),G_+(U,V)) and gcd(D(U,V),G_-(U,V)) divide the respective constants, by the resultant Bezout identities (a prime dividing V cannot divide the monic D). So multiplying or dividing by these controls cannot cancel an unbounded population of moving prime factors by ordinary common-factor cancellation. This is not a no-go theorem for every possible norm or arithmetic sign construction. The controls have different reduction types and their constant global signs do not identify the original eligible support.

### 7.2 Signed square-root recurrence

Choose r_1=1, r_2=-1/2 and

    r_(n+1)=2 r_n/(1-r_n^2)-r_(n-1).

The invariant for consecutive r,s is

    (r^2-1)(s^2-1)+2rs+1=0.

Indeed substituting t=1-r^2, u=1-s^2 into the original invariant Psi gives the product of the two factors (r^2-1)(s^2-1)+1 +/- 2rs. The displayed factor holds at r_1,r_2; Vieta preserves it with the new recurrence. Squaring neighbors therefore gives the original t recurrence: the two squared neighbors are distinct, since the two r-neighbors have sum 2r/(1-r^2) nonzero (r!=0) and the discriminant of the quadratic in the neighbor is 4((r^2-1)^2+1)>0. Starting at t_1=0,t_2=3/4, induction identifies t_n=1-r_n^2 with the original nP orbit. Non-torsion P ensures r_n is never zero, and never +/-1 for n>=2 (these would be x=0 or x=1). Thus the finite recurrence after the two initial values has no zero denominator. Equivalently on the dual-isogenous curve J':Y^2=X^3+4X^2-4X, R=(2,4), the map x=Y^2/(4X^2) gives the rational square root coordinate Y/(2X); the signs selected by the recurrence agree in the finite replay.

Since h(r^2)=2h(r) and translation by 1 changes height by at most log 2, h(r_n)=h(t_n)/2+O(1). This exactly halves the leading quadratic height coefficient. The translated branch is t'_n=1-2/r_n^2 by the 2-torsion addition law, so one smaller sequence suffices for both branches. The height result applies to the stored coordinates, not necessarily the intermediate arithmetic of an implementation.

### 7.3 Exact sign computation with the smaller coordinates, and its limit

For r=a/b primitive, b>0, set

    H(a,b)=a^12-6a^10 b^2-15a^8 b^4+100a^6 b^6
           -189a^4 b^8+162a^2 b^10-54b^12,
    K(a,b)=2(b^2-a^2)(2b^2-a^2).

Then H(a,b)=D(b^2-a^2,b^2), exactly the original sextic value, not a smaller integer. The translated raw pair is (a^2-2b^2,a^2), with common divisor g=1 or 2; its sextic is D(a^2-2b^2,a^2)/g^6. The corresponding polynomial before dividing is a^12 h(2b^2/a^2), where h(x)=D(1-x,1). For p>=5 dividing either sextic the original ab Legendre character is exactly (K(a,b)/p). This follows from the exact identities on the raw coordinate pairs:

    2 U V (V^2-U^2) = K(a,b)*(ab)^2  on nP;
    2 U V (V^2-U^2) = K(a,b)*(2ab)^2 on nP+T.

Primitivity and the sextic value exclude p|a or b on either branch, so the square factors are nonzero. Normalizing the translated pair by g or normalizing the Pythagorean triple changes the character only by a nonzero square at these primes. Thus both branches share the smaller character numerator K, with separate discriminant prime supports and the existing local factor f(t) from F.28.

The degree-twelve H(a,1) was factored in exact SymPy arithmetic over Q and over Q(sqrt(-1)), Q(sqrt(-3)), Q(sqrt(2)), Q(sqrt(3)), Q(sqrt(-6)), Q(sqrt(69)); it was irreducible in all seven cases. In particular the common norm field does not split this pullback into smaller polynomial factors. The half-height coordinate trades degree six for degree twelve, preserving the actual integer to factor.

The exact eligible support integer E=prod_(p>=5,p|H,(K/p)=+1) p is a sign-only invariant: W=f(t)*(-1)^omega(E). E can be much smaller than H. The previous residual norm filtration gives another exact description of a smaller prime support plus Jacobi factors, but its support extraction is not known to be factorization-free. The existence of a short witness or the small size of E after computation does not imply an efficient method for finding E.

### 7.4 Exact cofactor certificate that can avoid splitting a semiprime

After stripping the entire powers of all primes <=B from the relevant sextic (and handling 2,3 by f(t)), let C>=1 be the positive remaining integer, with all prime factors >B. Keep the known eligible parity. If C<B^3, it contains at most two prime factors counting multiplicity. This gives an exact sign-only certificate requiring no factorization into the two distinct primes:

- C=1 contributes +1.
- If C is proven prime, the contribution is -(K/C).
- If C is proven composite and is not a perfect square, it has exactly two distinct primes; its contribution is the Jacobi symbol (K/C).
- If C is a perfect square, its positive square root is prime under these hypotheses, and the contribution is -(K/sqrt(C)), counted ONCE, not twice.

Here parentheses denote the Jacobi symbol for odd positive denominator; K is coprime to C by the preceding good-prime identity. The strict bound and complete small-prime stripping must be verified. A probable-prime test alone is not a proof for arbitrarily large C. Outside the bound, the Jacobi symbol does not determine the distinct-prime parity. The test can also be applied to separately certified cofactors of a partially factored integer. It avoids needing the individual large prime factors of a certified squarefree semiprime, but does not give a practical certificate for every large index.

For many orbit values, one can combine the half-height recurrence for exact values where needed with the existing prime-side modular scans (calculate nP mod p without ever constructing the growing rational numbers). Only the contributing eligible primes enter the parity. Such scans give truncated signs unless a certificate for the remaining support is obtained; the previously archived million-index scan is not a complete root-number computation. For exact work, use partial factoring and the cofactor criterion rather than asserting that an unobserved large-prime tail is neutral.

### 7.5 Executed exact checks

Independent Python Fraction chord/tangent orbit generation and the new signed recurrence verified r_n^2=x(nP), the consecutive invariant, both sextic identities (including translated gcd normalization), and the two exact square-factor identities at every n=1..100. The seven exact polynomial factorization tests above passed, and both control resultants were independently recomputed by SymPy. The decimal digit length of H(t) here means length of max(abs(numerator),denominator), not the logarithm itself. Measured table:

    n   digits(t)  digits(r)  digits(X on J')  digits(|D|)  digits(G+)  digits(G-)
    10      19        10          10              113          115         116
    20      76        38          38              451          452         454
    30     169        85          85             1014         1015        1017
    50     470       235         235             2817         2816        2820
    100   1878       939         939            11267        11267       11270

On the original branch, replaying archived complete factorizations (main:data/factorizations.json, no new primality test) gives n=3: D ten digits, E=307; n=9: D 91 digits, E=1; n=12: D 163 digits, E=83*18397*3022285517285783321 (25 digits). Verified prime products equal the reconstructed D values and Euler character checks using K. These illustrate why sign support can be much smaller than the coordinates, but the examples are not new factorizations or evidence of a proved infinite compression theorem.

No numerical zero experiment or new analytic tail estimate. Full CI and human independent review pending. No main or PR83 change.


## 8. What the two constant sextic controls actually isolate: quadratic-twist channels (15 December 2026)

Status: exact normalized sign identities Proved using canonical F.28 and the standard unramified quadratic-twist law at multiplicative reduction; archived-factor replay PASS. No factorization-free full sign computation or H proof. Derived with ChatGPT, independent review pending. Consulted PR92 CONSTANT_ROOT_NUMBER_COMPARISON_FAMILIES, CONSTANT_ROOT_NUMBER_SHARED_ORBIT, ROOT_PARITY_CONSTANT_CONTROL_NORM_TRANSLATION, REVERSE_DISCRIMINANT_VARIABLE_QUADRATIC_NORM, COMPOSED_REVERSE_NORM_FIELDS, ROOT_PARITY_RESIDUAL_NORM_FILTRATION, JOINT_BRIDGE_RAY_CLASS_NORM_OBSTRUCTION. User asks whether the two constant sextics should identify the sign-varying part of the original.

Both controls are norms from Q(sqrt(-3)), with the same normalized higher-prime correction; they do not supply two independent character measurements. The exact published formula (2.2) of Desjardins–Naskrecki, https://doi.org/10.5802/aif.3635, verified in the published article text at https://www.researchgate.net/publication/380682634_Geometry_of_the_del_Pezzo_surface_y_2_x_3_A_m_6_B_n_6, gives normalized correction 1 for valuations 0,1,3,5 mod6, and (-3/p) for valuations 2,4 mod6, at p>=5. The norm identity ensures the latter is also +1 for these controls, including the fixed prime 7 of the negative control. This is not a claim that all unnormalized local signs equal +1. The original has multiplicative bad fibers with local sign -psi at EVERY positive valuation, where psi=(gamma/p), gamma=2t(1-t²). The earlier exact variable norm identity -3xD=(9ty)^2-3(x-2)[x²(x-2)]² supplies the variable radicand -3(1+t). At every p>=5 hitting D along nP, (3(x-2)/p)=+1, so psi=(-6t/p) and ((1+t)/p)=(-3/p). This explains how the constant-field splitting bit and the variable part enter, but does not evaluate the split-multiplicative prime parity. These norm identities are prior results, not newly discovered here.

### 8.1 Actual twist as a diagnostic, with a small exact parity formula

At each p>=5 dividing the original homogeneous sextic F_n, put chi=(-3/p), psi=(gamma/p). For the original E_t and its quadratic twist E_t^(-3), the normalized multiplicative factors at that prime are -psi and -chi*psi respectively. Indeed twisting by the p-adic unit -3 preserves multiplicative reduction and changes the split character by chi. The same holds at p=23, where the point-field discriminant ramifies but the elliptic multiplicative local formula still applies. Define the two channel products S_+ and S_- by partitioning the original distinct discriminant primes according to chi=+1 and chi=-1, taking product of -psi in each. Then

    U = S_+ S_-,
    U_tw = S_+ S_- (-1)^(number of distinct inert discriminant primes),
    U_tw/U = (-3/rad|F_n|).

Here U,U_tw are products ONLY over original discriminant primes p>=5, not the full global root numbers. Other local factors for the original are the paper's f_n, and those of the actual twist would have to be evaluated separately for a global comparison. The equality uses no conjecture and handles arbitrary positive valuations. The two constant controls themselves are not these twists.

On nP, F_n is prime to 6 by the paper's F.20. Let E_even be the product of the distinct primes dividing F_n with even positive valuation. Then exactly

    U_tw/U = (-3/|F_n|) * (-3/E_even)
           = sign(F_n) * (1 if 3|n else -1) * (-3/E_even).

For the first equality compare prime exponents mod 2; the quadratic character of a squareful odd integer is evaluated by Jacobi. For the second, J has good reduction at 3 and P mod 3 has order 3: x(2P)=1/4 and y(2P)=-5/8 reduce to -P. If 3|n, nP reduces to O, hence its primitive t denominator v is divisible by 3 and u a unit. Otherwise x reduces to 1, hence u=0 mod3 and v a unit. F=u^6-30u^4v²-24u²v^4-v^6 is therefore +1 or -1 mod3 respectively. For positive odd N prime to 3, (-3/N)=+1 if N=1 mod3, -1 if N=2 mod3. Apply to |F|. In particular for all-odd valuations (including squarefree F), the normalized twist ratio needs no factorization at all. This only determines parity of ALL inert discriminant primes, not parity of eligible inert primes. The difference is essential. No claim for the translated branch's 3-adic factor in this formula.

The relative Hecke logarithmic derivative of PR93 notes/conjugated_arithmetic_zeta_relative_hecke_spectrum.md uses psi(1-chi) with finite accessibility masks. It is identically zero at unramified split primes with chi=+1 (also all powers); thus that conjugation does not directly measure S_+, and even its inert signed coefficient is not the distinct eligible count in a single orbit value. Inert eligible and split eligible channels can each be nonconstant, so neither can be assumed neutral just because the controls are constant.

### 8.2 Executed channel replay

Fetched main:data/factorizations.json, reconstructed t_n by exact BigInt recurrence, divided out every multiplicity and verified each complete nP factorization product, then evaluated Euler eligibility and p mod 3. No new primality tests; archived certified factors used. Counts of eligible split and inert primes (including 23 if eligible), the signs of S_+,S_-, and normalized twist ratio:

    n   split eligible  inert eligible   S_+ S_-  U_tw/U
    2          0              1           +   -      +
    3          1              0           -   +      -
    4          0              1           +   -      +
    5          0              1           +   -      +
    6          2              0           +   +      -
    7          1              1           -   -      -
    8          0              1           +   -      +
    9          0              0           +   +      -
    12         1              2           -   +      -

All nine rows had odd multiplicities and all nine twist-ratio comparisons with the factorization-free formula passed. At 2P the inert eligible prime is 4241, while at 3P the split eligible prime is 307. At 7P both channels are negative and cancel collectively. At 12P the split eligible prime is 18397; inert eligible primes are 83 and 3022285517285783321. These examples demonstrate both channels' actual variation, not their asymptotic distribution.

### 8.3 Scope

The controls isolate a structural distinction (fixed vs variable norm squareclass and additive vs multiplicative reduction). The new twist diagnostic removes one normalized relative parity from factorization on all-odd-valuation indices, but cannot recover U itself: the original and twisted factors agree at split primes, and the ratio at inert primes is independent of eligibility. In particular no new small rational recurrence for the original sign alone, nor a proof of neutrality for either channel, follows. A useful additional computational target is to extract or certify the split and inert eligible radicals separately using the existing reciprocity filtration, retaining the even-valuation correction. The two controls are not independent probes of those radicals. No changes to main or PR83.
