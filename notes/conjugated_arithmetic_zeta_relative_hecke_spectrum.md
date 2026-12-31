# Conjugated arithmetic zeta: exact relative Hecke quotient and infinite spectral noncancellation

13 December 2026. Derived with ChatGPT, independent human review pending. This note returns to the constant-root-number controls and the arithmetic field conjugation, not the geometric unit-circle transform. The constant controls' norm bridge and its limitations are recorded in PR #92, notes/ROOT_PARITY_CONSTANT_CONTROL_NORM_TRANSLATION_2026-12-08.md. No root-number parity theorem is claimed here.

## 1. Fields and nontriviality

Let f(t)=t^6-30t^4-24t^2-1, t an algebraic root, y^2=(1-t)(1+t^2), F=H_0=Q(t,y), and gamma=2t(1-t^2). The irreducible degree-12 point field is established in the canonical paper F.57 and earlier notes. Put H_+=F(sqrt(gamma)), H_-=F(sqrt(-3gamma)), M=F(sqrt(-3)), B=F(sqrt(gamma),sqrt(-3)). Write chi and psi for the quadratic Hecke characters of -3 and gamma respectively. The following exact modular tests prove independence of the two square classes. At p=307 the root t=39 has y^2=187 a nonzero square, gamma=249 a nonsquare, and f'(39)=220 mod p; -3 is a square. Hensel therefore embeds F into Q_307, proving gamma is not a square in F. The field F has exactly two real embeddings: Descartes' rule applied to f(t)=g(t^2), g(s)=s^3-30s^2-24s-1, gives one positive root, greater than 1 since g(1)=-54; f has two real roots, and y^2 is positive only at the negative root. At both real embeddings gamma>0, whereas -3 and -3gamma are negative. Thus all three square classes are nontrivial, B/F is biquadratic, and F has signature (2,5), H_+ signature (4,10), H_- signature (0,12). The modular checks used exact integer modular evaluation and enumeration of squares. No primality assumption beyond the small prime 307.

## 2. Exact factorization

For U_H(s)=zeta_H(s)^2/zeta_{H(sqrt(-3))}(s), Artin formalism for quadratic and biquadratic extensions gives

    zeta_M = zeta_F L(chi)
    zeta_H+ = zeta_F L(psi)
    zeta_H- = zeta_F L(psi chi)
    zeta_B = zeta_F L(chi) L(psi) L(psi chi).

All Hecke L-functions here are over F; the primitive character corresponding to the product is understood, including correct ramified Euler factors. Hence U_H+ U_H- = U_F^2 and the independent relative quotient is exactly

    R(s)=U_H+(s)/U_F(s)=U_F(s)/U_H-(s)
        =L_F(s,psi)/L_F(s,psi chi).

The nontrivial quadratic Hecke L-functions are entire of order one after completion, nonzero at 1, with root number +1 for their completed functional equations (take ratios of completed Dedekind zeta functional equations). R is meromorphic on C, holomorphic and nonzero in a neighborhood of 1. This proves cancellation of the simple poles of the fixed-field U functions in their relative quotient, not regularity at 1 of an orbit-index series or an infinite cyclic-level product.

At an unramified prime ideal q of F, with x=(Nq)^(-s), R_q=(1-psi(q)chi(q)x)/(1-psi(q)x). If chi(q)=+1 this is 1. If chi(q)=-1 it equals (1+psi(q)x)/(1-psi(q)x). Thus, outside the finite ramified set S,

    log R^(S)(s)=2 sum_{q notin S, chi(q)=-1} sum_{j>=0}
           psi(q) (Nq)^(-(2j+1)s)/(2j+1)   (Re s>1),

where R^(S) omits the ramified local factors and log is the Euler-product branch. The relative logarithm detects exactly inert prime ideals, with opposite signs for the two eligibility characters. The odd-power terms with j>=1 converge absolutely for Re s>1/3. At s=1 the prime-ideal part converges in norm order by the fixed-field prime ideal theorem for the two nontrivial Hecke characters (subtract the two weighted prime sums, then partial summation; possible fixed exceptional real zeros below 1 cause no convergence obstruction). This is not a uniform estimate in growing cyclic/Kummer levels.

## 3. Exact reflection, including conductor

Let A_1=|disc(F)| N(f_psi), A_2=|disc(F)| N(f_psi chi) be the positive Hecke conductor parameters and A=A_1/A_2. Use Gamma_R(s)=pi^(-s/2)Gamma(s/2) and Gamma_C(s)=2(2pi)^(-s)Gamma(s). Since psi is even at the two real places and psi chi is odd at both, the completed quotient is

    Rhat(s)=A^(s/2) [Gamma_R(s)/Gamma_R(s+1)]^2 R(s).

The complex gamma factors cancel. Both completed quadratic L-functions have sign +1, so Rhat(s)=Rhat(1-s). The gamma reflection identity gives

    R(s)=A^(1/2-s) tan(pi s/2)^2 R(1-s).

The conductor factor must be included for the uncompleted quotient unless A=1 is proved; no equality of conductor norms is assumed. Since R(1) is finite and nonzero, R(s) has a zero of exact order two at 0, with R(s)/s^2 tending to A^(1/2)*(pi^2/4)*R(1).

## 4. Infinite unmatched nontrivial zeros/poles (Proved)

The two completed Hecke L-functions cannot have the same nontrivial zeros up to finitely many differences in multiplicity. Suppose otherwise. Their entire completed functions have order one; Hadamard factorization then makes their quotient Rhat(s)=exp(a+b s) r(s) for a nonzero rational function r. The exact symmetry s->1-s implies

    exp(b(2s-1)) = r(1-s)/r(s).

The right side is rational, so b=0. Thus Rhat is rational and invariant under s->1-s. Every such rational function is a rational function of (s-1/2)^2, hence its order of growth as s tends to positive real infinity is an even integer (difference of degrees even). On the other hand R(s)->1 exponentially as s->+infinity by the absolutely convergent Euler products, and Stirling's formula gives

    [Gamma_R(s)/Gamma_R(s+1)]^2 ~ 2 pi/s.

Hence Rhat(s)~A^(s/2)*2 pi/s. Rationality first forces A=1, then forces degree difference -1, an odd integer, contradicting the reflection symmetry. This proves infinitely many unmatched zeros and/or poles of the completed relative quotient. Completed nontrivial quadratic Hecke functions have no zeros outside the critical strip (Euler product and reflection), and are nonzero on its real boundary endpoints 0,1. Thus the assertion concerns their nontrivial zero spectra, not trivial gamma zeros. No claim that both signs of unmatched multiplicity separately occur infinitely often. Under GRH these unmatched zeros/poles are on Re s=1/2. No GRH is needed for their infinitude.

This result uses the specific signature (2,5); a gamma quotient with an even power of s at infinity would not give the same parity contradiction. The fact that the elliptic control families have constant global root signs does not eliminate this relative spectrum. Those elliptic signs must not be confused with the +1 signs of the quadratic Hecke functional equations.

## 5. Remaining cyclic projection

The earlier finite-level cyclic projections and the Smith invariant decomposition involve fields of growing degree/conductor. Fixed-field factorization and spectral noncancellation do not justify interchange of the cyclic-level product with continuation, nor prove any residue gap for the orbit-index root-number series. The relative logarithmic derivative is a difference of two Hecke logarithmic derivatives, hence the explicit formula uses the signed difference of their zero multisets. Controlling the cyclic primitive coefficients requires a summable bound for these signed contributions uniformly in the level and appropriate normalization. That is the precise next issue; no convergence at the cyclic boundary z=1 or regularity at z=0 is claimed.

References: standard Hecke theory and quadratic functional equations, M. Emerton, Reciprocity and L-functions, https://math.uchicago.edu/~emerton/pdffiles/reciprocity.pdf; gamma conventions and Hecke completion also in https://academic.oup.com/qjmath/article/73/2/539/6378791 section 5.3. The above infinite noncancellation argument is a deduction from standard Hadamard factorization, reflection and Stirling, not a claim of novel general theory. No full CI, no zero computations and no human independent review. No changes to main or PR #83.


## 6. Exact smoothed relative explicit formula (13 December 2026)

Status: Proved at fixed field; conditional GRH oscillation in section 7; no cyclic-level transfer claimed. Consulted PR #92's notes/KUMMER_ONE_SIDED_SMOOTH_EXPLICIT_FORMULA_2026-12-02.md and notes/KUMMER_ANALYTIC_ZETA_AND_LARGE_SIEVE_2026-11-30.md; the present formula is for the signed relative Hecke quotient of section 2, not the affine augmentation L-functions of those notes. Standard framework: Weil's explicit formula (e.g. J.-F. Burnol, Sur les formules explicites I: analyse invariante, DOI 10.1016/S0764444200016876). The cancellation and oscillation deductions below are specialized to this quotient.

Let chi_1=psi, chi_2=psi chi denote the primitive characters individually, and for every finite prime ideal q of F let alpha_i(q) be the local character value, extended by 0 when its character is ramified at q. In particular at ramified primes evaluate the product character independently, rather than multiplying values already extended by zero. Define

    Delta(q,k)=alpha_1(q)^k-alpha_2(q)^k,  k>=1.

Then -R'/R(s)=sum_{q,k} Delta(q,k) log Nq (Nq)^(-ks), Re s>1. Choose a real w in C_c^infinity((1,2)), with Mellin transform M_w(s)=integral w(t)t^(s-1)dt. For X>1 put

    S_w(X)=sum_{q,k>=1} Delta(q,k) log Nq w((Nq)^k/X).

All finite Euler factors, including ramification, are included. Let delta_m(rho) be the multiplicity of rho in completed L_1 minus its multiplicity in completed L_2, i.e. the signed nontrivial zero multiplicity. Then the exact smoothed explicit formula is

    S_w(X) = -sum_rho delta_m(rho) X^rho M_w(rho)
             -2 integral_1^2 w(t)/(t+1/X) dt.                    (EF)

The zero sum is absolutely convergent for each X by the usual fixed-field zero counting O(T log(2+T)) and rapid Mellin decay on bounded vertical strips. No RH is assumed for (EF).

Proof: Mellin inversion gives the integral of -R'/R(s) X^s M_w(s) on Re s=2. Shift left through the nontrivial zeros and poles; a signed multiplicity contributes its negative times X^rho M_w(rho). By section 3 and nonvanishing of completed functions at real s<=0, the uncompleted quotient has signed trivial multiplicity 2(-1)^j at s=-j, j=0,1,2,... . (Common complex-place gamma factors cancel.) Shift to Re s=-J-1/2 along horizontal contours avoiding zeros, first for each J. The standard fixed-field log derivative bounds along such contours and rapid Mellin decay justify dropping the horizontal pieces. On the left line the reflected Euler logarithmic derivatives are bounded; the conductor term and gamma logarithmic derivatives are O_F(log(2+J+|Im s|)), using gamma reflection on half-integer lines. Integration by parts in log t bounds M_w(-J-1/2+iu) by C_{w,N}(1+J)^N(1+|u|)^(-N), since the support lies above 1. Hence the left integral tends to zero as J increases, for X>1. The sum of trivial contributions is exactly

    -2 sum_{j>=0} (-1)^j X^(-j) M_w(-j)
       = -2 integral_1^2 w(t)/(t+1/X) dt

by the uniformly convergent geometric series. The conductor ratio is not assumed to be 1: it enters the completed reflection and the nontrivial zero spectrum. Its constant logarithmic derivative has no separate term in (EF), because the test function on prime-power norms is supported away from 1 (w(1/X)=0). No missing pole at 1, because both characters are nontrivial. The sign convention follows directly from the residue of -R'/R.

### 6.1 Reduction to rational primes, with a cube-root error

Discard a fixed finite set S of rational primes including 2,3,23, those ramified in the fields and characters, and any primes of bad reduction of the point divisor. Outside S, a prime ideal of residue degree f_q over p satisfies

    chi(q)=(-3/p)^(f_q).

If chi(q)=+1 its relative Euler factor is identically 1; if chi(q)=-1 its logarithmic derivative coefficient is zero for even k and is 2 psi(q) log Nq for odd k. Thus every surviving term outside S has p inert in Q(sqrt(-3)), and BOTH f_q and k odd. In particular every term other than f_q=k=1 has f_q k>=3. For f_q=k=1 the coefficient at p is

    B(p)=2 * 1_{(-3/p)=-1} sum_{q|p, f_q=1} psi(q)
        =4 * 1_{(-3/p)=-1} sum_{t in F_p: f(t)=0, (delta(t)/p)=+1} (gamma(t)/p),

where delta(t)=(1-t)(1+t^2). The second equality counts the two choices of y for every qualifying rational x-coordinate in the *geometric* divisor (here qualifying means y exists, and the gamma signs are both retained). The coordinate algebra is etale outside the excluded primes, so the degree-one prime ideals correspond to these points. No subgroup accessibility is assumed. At p=83 the rational divisor roots are 18,33,51,65, with gamma characters +,+,+,-, and (-3/83)=-1, giving B(83)=8. At p=47 the two rational divisor roots 9,38 have opposite gamma characters, giving B(47)=0. At p=307 the -3 character is +1, so B(307)=0 irrespective of gamma. These examples were independently checked by modular evaluation and square enumeration. They are illustrations, not a cyclic projection.

Put P_w(X)=sum_{p notin S} B(p) log p w(p/X). For fixed w, the contribution of all other unramified prime powers is O_F,w(X^(1/3) log(2X)): p <= (2X)^(1/3), at most [F:Q] ideals over each p, at most O(log(2X)/log p) powers per ideal, and each coefficient is O_F(log p). The fixed ramified primes contribute O_F,w(1) since for each prime ideal the number of powers in (X,2X) is bounded by 1+log 2/log Nq. Consequently (EF) gives

    P_w(X) = -sum_rho delta_m(rho) X^rho M_w(rho)
             -2 integral_1^2 w(t)/(t+1/X) dt
             + O_F,w(X^(1/3) log(2X)).                         (Rational EF)

Unlike the usual prime-power removal cost, there is no X^(1/2) contribution from squares. This is a direct effect of conjugation by the -3 character.

## 7. Relative zero waves and genuine prime-side oscillation

### 7.1 Conditional GRH formula

Assume GRH for the two fixed quadratic Hecke L-functions. Write rho=1/2+i gamma, d_gamma=delta_m(rho), and u=log X. Reality gives d_-gamma=d_gamma and M_w(conjugate s)=conjugate M_w(s). Thus

    e^(-u/2) P_w(e^u)
       = -d_0 M_w(1/2)
         -2 sum_{gamma>0} d_gamma |M_w(1/2+i gamma)|
               cos(gamma u+arg M_w(1/2+i gamma))
         + O_F,w((1+u)e^(-u/6)).

All sums absolutely and uniformly convergent in real u. This is the precise cosine-wave analogue of the classical Riemann explicit formula. The coefficient d_gamma is a *difference* of multiplicities, so common zeros cancel, excess numerator zeros and denominator zeros enter with opposite sign. No actual ordinate has been computed. A finite plot with invented ordinates would not represent this arithmetic object.

### 7.2 Remove central bias by a test function

The infinite spectral noncancellation theorem of section 4, together with GRH, implies at least one gamma_*>0 has d_gamma_* !=0. Choose a real nonnegative smooth bump phi supported in a sufficiently narrow interval inside (1,2); by restricting the phase variation gamma_* log t to less than pi, its Mellin transform at 1/2+i gamma_* is nonzero. Set

    w(t)=-t phi'(t)-(1/2)phi(t).

Integration by parts gives M_w(s)=(s-1/2)M_phi(s). Hence M_w(1/2)=0 while M_w(1/2+i gamma_*)!=0. This test function is signed, not a nonnegative sieve majorant.

Let G(u) denote the resulting cosine sum (without error). It is a real, bounded, uniformly almost periodic function with mean zero. Orthogonality of distinct real frequencies under Cesaro averaging, first for finite sums and then using absolute uniform convergence, gives

    V=lim_{U->infty} (1/U) integral_0^U |G(u)|^2 du
      =2 sum_{gamma>0} |d_gamma M_w(1/2+i gamma)|^2 >0.

No linear independence of ordinates or pair correlation is needed. The error above tends to zero, so the same mean and variance hold for e^(-u/2)P_w(e^u). If B is a positive uniform bound for |G|, then mean |G| >= V/B and the means of its positive and negative parts are each >= V/(2B). For any epsilon<V/(4B), both sets G>epsilon and G<-epsilon have positive lower Cesaro density, by bounding each positive/negative part by epsilon+B times the respective indicator. Decrease epsilon if needed to absorb the error. Hence under GRH there exists a fixed signed w and c>0 such that P_w(X)>c sqrt(X) and P_w(X)<-c sqrt(X) each occur on sets of positive lower logarithmic density in continuous X (measure dX/X divided by log X). This is a genuine fixed-field signed-prime oscillation theorem, not a result about W(E_{t_n}), unsigned counts, or a one-sided sieve.

### 7.3 Unconditional absolute oscillation

Without GRH, reflection and the infinite unmatched spectrum guarantee an unmatched nonreal rho with Re rho>=1/2. Indeed symmetry pairs rho with 1-rho; real nontrivial zeros are finite on the compact interval [0,1] for either nonzero entire completed function. Choose a real smooth bump w with M_w(rho)!=0 by the same narrow phase argument. Then P_w(X)=o(sqrt(X)) is impossible.

Proof: define S_w(X) for all X>0 by the prime-power sum, which vanishes for X sufficiently small. For Re s>1, Mellin integration gives

    integral_0^infty S_w(X) X^(-s-1) dX = M_w(s) (-R'/R)(s).

If P_w(X)=o(sqrt(X)), the cube-root error implies the same for S_w. The integral would then define a holomorphic function for Re s>1/2, contradicting the nonzero pole at rho if Re rho>1/2. If Re rho=1/2, take s=rho+h with h>0: multiplying the integral by h gives a limit zero as h->0+, since S_w(X)/sqrt(X)->0, whereas the meromorphic right side has residue -delta_m(rho)M_w(rho)!=0. This contradiction proves limsup_{X->infty}|P_w(X)|/sqrt(X)>0 for a suitable fixed test, unconditionally. It does not assert both signs unconditionally.

## 8. Exact remaining cyclic issue

The rational-prime coefficient B(p) counts all rational points on D with signed gamma weights, not just points accessible from P. Inserting the accessibility mask changes the prime coefficients and in general does not preserve a single fixed-field Hecke quotient. PR #92's finite-level affine and cyclic formulas have their own conductor and degree costs; one needs a justified level-dependent character expansion and a uniform bound on its signed spectral sum to transfer (EF). Neither the fixed-field GRH oscillation nor the unconditional absolute oscillation proves the orbit root-number sign variation or the earlier cyclic tail estimate. No numerical zero positions, no conductor-ratio evaluation, no full CI or independent human review. The fixed-field explicit formula and cube-root prime-power removal are complete; growing-level transfer remains open.


## 9. Exact finite-level accessibility projection and its relative spectrum (13 December 2026)

Status: finite-level identities, explicit formula and infinite spectral noncancellation Proved. Uniform infinite-level transfer Open. Derived with ChatGPT, no independent human review. Consulted PR92 notes/KUMMER_WEIGHTED_ACCESSIBILITY_2026-12-01.md, PROBLEM_H_GRH_WEIGHTED_ACCESSIBLE_QUOTIENT_SIEVE_2026-12-07.md and KUMMER_SMITH_ROUGH_AND_SPARSE_SIEVE_2026-12-02.md. Their quotient-character estimates are upper bounds on weighted accessible primes; the mask below is an exact (not majorizing) finite-level signed class function. No claim of improved uniform conductor bound.

### 9.1 The exact mask

Fix m>=1, F=H_0 as above, Q=(1-t,y) in J(F), and the fixed rational P. Let K_m/F be the finite Galois extension obtained by adjoining J[m], all m-division points of P,Q, and sqrt(gamma),sqrt(-3). Let G_m=Gal(K_m/F). Choose division points V_P,V_Q and for g in G_m put T=J[m], g linear action L_g on T, and c_P(g)=g V_P-V_P, c_Q(g)=g V_Q-V_Q. In the finite cokernel C_g=T/(L_g-1)T put

    a_m(g)=1 if [c_Q(g)] is in the cyclic subgroup generated by [c_P(g)], and 0 otherwise.

Changing division-point choices changes the cocycles by (L_g-1)T, and conjugation transports the cokernel and its marked elements, so this is a well-defined class function. At a good prime ideal q of F outside m and the ramified set, with finite residue field k, the connecting homomorphism J(k)/m J(k) -> T/(Frob-1)T is an isomorphism: injectivity follows from the division sequence, and finite kernel and cokernel of Frob-1 on T have equal size. Thus

    a_m(Frob_q)=1 iff Qbar is in <Pbar>+m J(k).

Equivalently all homomorphisms J(k)/<Pbar> -> Z/m kill the class of Qbar. To justify separation, use the invariant factor decomposition of the finite abelian group modulo its m-multiples; each nonzero element of this group is detected by a map into Z/m. The exact accessibility condition is recovered whenever the exponent of J(k)/<Pbar> divides m. The mask is not the weaker condition that Q and P have the same order or that their cyclic subgroups have the same cardinality.

For rational primes p of good reduction with p>=7, the p-primary part of J(F_p)/<Pbar> is trivial: by Hasse #J(F_p)<2p, so if p divides #J(F_p) then #J(F_p)=p and the nonidentity reduction of P generates the whole group. Thus for m_L=lcm(1,...,L), the arithmetic mask using the prime-to-p part of m_L decreases pointwise to the true accessibility indicator on degree-one primes (all fixed bad primes may be omitted). The Galois description at a level excludes p|m_L; one must not claim a direct fixed-prime pointwise limit of its unramified Euler product since every fixed p eventually divides m_L. For p>L the masks coincide with the unramified formula. The finitely many level-dependent excluded primes require separate handling in any uniform transfer.

### 9.2 Rational permutation expansion; no Artin holomorphy assumption

The mask is invariant under replacing g by any generator g^h of <g>. Indeed the fixed-point group on each of the division torsors is unchanged, and the condition is equivalent to g fixing some m-division point of Q-kP for some k mod m. More explicitly c_Q(g)-k c_P(g) belongs to (L_g-1)T iff some point in the m-division torsor of Q-kP is fixed. This is invariant under powers h coprime to ord(g). The two quadratic characters chi and psi have the same generator invariance. Therefore

    v_m(g)=a_m(g) psi(g)(1-chi(g))

is a rational-valued class function constant on generators of conjugate cyclic subgroups. (Its values are 0,+2,-2.) Such functions are the Q-linear span of the cyclic permutation characters pi_C=Ind_C^G 1. An elementary proof: choose one representative C from each conjugacy class of cyclic subgroups, evaluate pi_C on a generator of each representative, order by subgroup size, and obtain a triangular matrix with diagonal [N_G(C):C]>0. Consequently solve the finite rational system for coefficients b_C in

    v_m=sum_C b_C pi_C.

Choose D_m>0 an integer clearing all denominators. The exact meromorphic function

    Z_m(s)=prod_C zeta_(K_m^C)(s)^(D_m b_C)

has, at every unramified prime ideal q of F,

    -(1/D_m) Z_m'/Z_m(s) = sum_{q,k>=1} v_m(Frob_q^k) log Nq (Nq)^(-ks)

with the displayed Euler expansion interpreted outside ramification; at ramified primes take inertia averages of the virtual permutation representation. It is the normalized logarithmic derivative, rather than an asserted globally single-valued D_m-th root, that is canonical. The finite-level zeta quotient includes the actual restriction, not an assumed independent thinning. See Roberts, Artin L-functions of small conductor, DOI 10.1007/s40993-017-0079-5, for the rational-character zeta formalism; the triangular proof above does not require a character table or Artin holomorphy.

The normalized pole order at s=1 is

    mu_m=sum_C b_C=(1/|G_m|) sum_g a_m(g) psi(g)(1-chi(g)).

This follows by averaging each transitive permutation character, or from the simple poles of the individual Dedekind zetas. At m=1 it is zero by independence of the two quadratic characters over F. In general the mask may be entangled with the characters; no vanishing is assumed. If a group element fixes the Kummer data and chi while flipping psi, translation by it pairs opposite summands and mu_m=0; that is a sufficient independence test, not yet certified for arbitrary m. Alternatively mu_m is directly computable from the finite group. The finite-level normalized derivative is regular at 1 iff mu_m=0. A nonzero bias cannot be silently removed when interpreting the prime coefficients.

### 9.3 Exact finite-level explicit formula

At identity v_m(1)=0, so the normalized virtual dimension over F vanishes. At each of the two real embeddings of F, complex conjugation c satisfies a_m(c)=1: J(R) is connected (the cubic has one real root), so multiplication by m is surjective on J(R) and both P,Q have real m-division points. Also psi(c)=+1 and chi(c)=-1 by section 1. Hence v_m(c)=2. At each real place the virtual even and odd dimensions are respectively +1 and -1, and the normalized real gamma factor is Gamma_R(s)/Gamma_R(s+1); complex gamma factors have dimension zero. The normalized global gamma factor is exactly the same square ratio as in section 3. The completed meromorphic Z_m (integer powers) has reflection sign +1 as a product of completed Dedekind zetas and has normalized conductor ratio A_m>0 (a positive rational-power product of absolute discriminants). Its completed logarithmic derivative is single-valued. Its normalized signed divisor at 0 and 1 is -mu_m at each; other zeros/poles of the completion are in the critical strip, with normalized signed multiplicities d_m(rho). At the uncompleted s=0 the signed order is 2-mu_m; at negative integers -j, j>=1, it is 2(-1)^j. These identities use only the Dedekind zeta functional equations and their nonvanishing on Re s=1 except for the pole.

With w in C_c^infinity((1,2)), define S_m,w(X) by the normalized virtual prime-power logarithmic derivative including ramified local factors. The same Mellin contour proof as section 6, applied to the finite product of Dedekind zetas, gives exactly

    S_m,w(X)=mu_m[X M_w(1)+M_w(0)]
             -sum_rho d_m(rho) X^rho M_w(rho)
             -2 integral_1^2 w(t)/(t+1/X) dt.

The zero sum absolutely converges at each fixed m and X. The conductor is included in the completed spectrum, with no separate delta term for support away from 1. The new term mu_m X M_w(1) is the accessibility-induced bias.

For every unramified prime ideal, v_m(g^k)=0 for even k or chi(g)=+1, regardless of a_m(g^k). For degree f over an unramified rational p, chi(g)=(-3/p)^f, so even f also cancels. Therefore the corresponding rational degree-one coefficient is

    B_m(p)=4*1_{(-3/p)=-1} sum_{t mod p: f(t)=0, delta(t) square nonzero}
                  (gamma(t)/p) * 1_{Qbar in <Pbar>+m J(F_p)}.

Both signs of y give the same mask. For fixed m the rational-prime sum P_m,w(X) differs from S_m,w(X) by O_F,w(X^(1/3) log(2X))+O_m,w(1): odd f k>=3 for all remaining unramified terms, and finitely many ramified primes for the second term. The first implied constant is independent of m since |v_m|<=2 at unramified powers; the second need not be uniform. No zero count or contour estimate uniform in m is claimed. Under Dedekind zeta GRH for the finite fields in the product one obtains the corresponding signed cosine waves after subtracting mu_m X M_w(1), with the cube-root correction as before.

### 9.4 Infinite relative nontrivial spectrum at EVERY fixed level

There is a uniform-in-choice-of-level qualitative assertion (not a quantitative bound): for each fixed m the normalized signed nontrivial spectrum d_m(rho) has infinitely many nonzero entries. Proof: if finite, the exact explicit formula in 9.3, tested against arbitrary w in C_c^infinity((1,2)) and X>1, would identify a locally finite atomic measure of prime-power coefficients on (1,infinity) with a smooth density there:

    mu_m(1+1/x)-sum_rho d_m(rho) x^(rho-1)-2/(x+1).

Indeed the substitution x=Xt gives precisely these integrals, and the intervals (X,2X) cover (1,infinity). This density must vanish on every open interval disjoint from prime-power norms and hence identically by continuity. But the atomic measure is not zero. To see this without assuming character independence, use a real-place complex conjugation c in G_m, for which v_m(c)=2. Chebotarev over F gives prime ideals of this class. More strongly, take a normal closure over Q of K_m and a complex conjugation there. Its conjugacy class has positive rational-prime density; the degree-one primes of F over such rational primes correspond to the fixed real embeddings of F, exactly two. At both the reduction mask equals 1 by its class-function identification with c, and psi=+1,chi=-1. Thus B_m(p)=4 at those unramified rational primes. At a prime norm p there are no higher powers or higher residue degrees, so the atom is 4 log p, nonzero. Contradiction. This proof is valid even when mu_m is nonzero or D_m is even, and avoids needing a parity argument on the degree of a rational function. It does not assert an effective common density across levels.

As in section 7, reflection pairs unmatched zeros and guarantees a nonreal unmatched zero on or to the right of the critical line. The same Mellin argument gives unconditional absolute square-root oscillation of P_m,w(X)-mu_m X M_w(1) for a suitable fixed w at every fixed m. In the Mellin transform subtract the main term only for X>=1, giving a meromorphic term with a pole at 1 and no pole at the nonreal rho; bounded O_m(1) terms do not affect the argument. Under GRH for these finite zetas, choose a signed w with M_w(1/2)=0 and nonzero Mellin coefficient at an unmatched ordinate, exactly as section 7.2, to get both signs at square-root scale for the centered prime sum on sets of positive lower logarithmic density. The test and constants can depend on m. This is an exact transfer of spectral oscillation to each finite accessibility mask, not to the full orbit.

### 9.5 Remaining transfer

To replace B_m by the truly accessible coefficient B_acc, choose m=m_L and bound the discrepancy. For unramified p>L it is supported on roots whose class in Q_p=J(F_p)/<Pbar> is nonzero but belongs to m_L Q_p. In particular it can only occur when exp(Q_p) does not divide m_L (and it is not necessarily itself an accessible prime). The PR92 weighted accessible quotient sieve bounds certain populations of already-accessible primes, not these false-positive roots, so it does not directly bound this discrepancy. A sufficient fixed-scale oscillation transfer would require a bound on the signed difference sum at scale o(sqrt(X)), together with control of the finite-level spectral sum and bias when m grows. Density-level o(X/log X) false-positive counts are not enough for this square-root goal. Neither a uniform bound nor vanishing of mu_m for all m is proved. The infinite-level parity of W_n is a further separate issue even if the fully accessible signed prime oscillation is obtained. No numerical G_m enumeration, no actual zeros, no full CI or independent human review.


## 10. Exact zero-residue certificates at levels 8 and 4 times arbitrary powers of 3 (13 December 2026)

Status: unconditional finite-level certificates and extension outside a fixed finite exceptional set Proved; all-level cancellation Open. Derived with ChatGPT; independent human review pending. Consulted the PR92 KUMMER_TORSION_AND_P_DISJOINTNESS, KUMMER_TWO_PRIMARY_LAW_CLOSURE, KUMMER_INFINITE_HAAR_CANCELLATION, KUMMER_ADELIC_ODD and KUMMER_GLOBAL_ODD_SATURATION notes. Those include independence of the P-only tower and weighted Haar statements; neither by itself proves independence of the unweighted joint P,Q mask used here. We do not rely on the provisional full odd-image or two-primary joint translation claims.

### 10.1 Sufficient involution

Put E_m=F(J[m],[m]^{-1}P,[m]^{-1}Q), with all division points included, and C_m=E_m(sqrt(-3)). If gamma is not a square in C_m, the nontrivial automorphism of C_m(sqrt(gamma))/C_m fixes all accessibility data and chi while flipping psi. Left multiplication by it is a bijection on G_m, and pairs v_m(g) with -v_m(g). Hence mu_m=0 exactly. This is sufficient, not necessary. The same witness works for all divisors of m since their division fields are subfields.

### 10.2 Explicit level-eight witness

The following finite-field data use J:y²=x³-2x²+2x, P=(1,1). At p=976177, prime, t=235175 is a simple root of f, f'(t)=629206 mod p. Q=(741003,195074) satisfies the curve equation with x=1-t. The square root i of -1 is 197418 mod p, so T0=(0,0) and T1=(1+i,0) are independent 2-torsion points. The values -3 and gamma=14996 have quadratic characters +1 and -1 respectively. Exact modular multiplication gives

    [8](43393,555355) = P
    [8](193722,607395) = Q
    [4](210727,93841) = T0
    [4](5416,386678) = T1.

The last two points generate the full J[8] in J(F_p): their order-eight generators reduce under [4] to independent 2-torsion, hence form a basis by the elementary criterion modulo 2 in (Z/8)^2. The two division witnesses, together with full rational torsion, imply that the full P and Q division fibres are rational modulo p. The prime is good, away from the ramification of the point field, and odd. Hensel for the simple t root and nonzero y gives a degree-one prime of F, and finite etale good reduction for the torsion and division schemes ensures that its Frobenius fixes E_8. It fixes sqrt(-3) and negates sqrt(gamma). Thus gamma is nonsquare in C_8, and mu_1=mu_2=mu_4=mu_8=0.

### 10.3 A simultaneous dyadic/3-primary witness

At p=753937, prime, t=302941 is a simple root of f with derivative 321224. Q=(450997,282856), i=164055, gamma=120042 mod p. Again -3 is a nonzero square and gamma a nonsquare. Exact modular multiplication verifies

    [4](129878,17628) = P
    [4](293785,718814) = Q
    [2](294493,104897) = T0
    [2](386598,279237) = T1

where T0=(0,0), T1=(1+i,0). In addition the four points

    (198978,235110), (438244,181163),
    (459578,19623), (662389,225305)

have distinct x coordinates, nonzero y, and are killed by [3]. Together with their negatives and O they give all nine points of J[3]. Thus gamma is not square in B=E_4(sqrt(-3),J[3]). For any b>=1, adjoining J[3^b] to B is an extension of 3-power degree (principal congruence kernel), and adjoining the two 3^b-division fibres after torsion is rational is a Galois extension with group a subgroup of J[3^b]^2, also of 3-power order. Neither extension, nor their composite of odd degree, can make a nonsquare in B square: otherwise the quadratic field would be an intermediate field of odd degree. For coprime n1,n2, the joint torsion and division field E_(n1 n2) is the compositum E_n1 E_n2 (Bezout on division points and on torsion). Therefore gamma remains nonsquare in C_(4*3^b), for every b>=0, giving

    mu_(2^a 3^b)=0  for 0<=a<=2 and all b>=0.

No assertion is made for 8*3^b with b>=1, or for m divisible by 16.

Computational verification: Python SymPy factor/root search with elementary finite-field halving formulas produced these witnesses. Independently replayed the listed certificates using only isprime, modular Euler criterion, curve equation, modular derivative and ordinary chord/tangent scalar multiplication, with assertions for each of the displayed relations. All passed. The data are directly reproducible without running the search. An attempted stronger search for full rational 3-division fibres was unnecessary and is not used; full rational 3-torsion plus the odd-degree argument suffices. No full CI or human independent review.

### 10.4 Infinitely many composite levels, unconditionally

Use Serre's adelic open image theorem (J is non-CM as independently checked in notes/elliptic_circle_zeta_literature.md section 12.3; equivalently j=128 is not a rational CM j-invariant). For any fixed number field B in which gamma is nonsquare, let B'=B(sqrt(gamma)). By the theorem the torsion image over B' contains the principal kernel modulo some integer N. Consequently, for every n coprime to N its projection modulo n is the full GL2(Z/n), even for composite n and arbitrary prime powers. The torsion image over B is then also full, so

    [B'(J[n]):B']=[B(J[n]):B]=|GL2(Z/n)|.

It follows that B' intersects B(J[n]) exactly in B. When n is odd, adjoining the n-division fibres of the two fixed B-points P,Q after adjoining torsion has odd degree, by the translation embedding into J[n]^2. Hence gamma remains nonsquare through this entire extension. This argument uses only torsion openness, not Kummer openness or a conjectural arithmetic tail.

Apply first to B=C_8, using the certificate in 10.2, and second to B=C_4(J[3]), using 10.3. Choose a fixed finite set S containing 2,3 and the prime divisors of the two integers N supplied by Serre for the respective B'. Then for every n with no prime factor in S,

    mu_(2^a n)=0                 (0<=a<=3),
    mu_(2^a 3^b n)=0             (0<=a<=2, b>=0).

For the second statement adjoin J[n] first, preserving nonsquareness, then J[3^b] (3-power relative degree), then the odd 3^b n-division fibres (odd degree). All extensions are over the fixed field B or its stated composita; E_m for the indicated m is contained therein. No effective or explicit list of S is obtained in this argument. It gives exact vanishing for infinitely many composite levels but not for every m. In particular it would be invalid to infer a cofinal sequence of levels from these results. Source for Serre's theorem and explicit open image context: D. Zywina, Explicit open images for elliptic curves over Q, arXiv:2206.14959. The archived odd adelic note discusses stronger explicit local image claims, but its classification input was not reverified here and is not needed.

### 10.5 Consequence and remaining item

At every certified level the main term in section 9.3 vanishes exactly. Under GRH for the finite permutation-field zetas, its signed relative prime spectrum therefore oscillates around zero after the stated removal of central bias by a signed test function. This says nothing yet about uniformity of the estimates as m grows. The sufficient full-level target is nonsquareness of gamma in the joint dyadic division tower after adjoining the relevant odd torsion fields and sqrt(-3). In particular the next finite test is C_16 (or E_8 with J[3] and higher exceptional torsion), not the already-certified P-only tower. Even if that sufficient field criterion fails, direct averaging of the mask may still give mu_m=0. No proof or counterexample for all m, no full accessibility transfer and no Problem H proof.


## 11. All-depth dyadic cancellation by quadratic subfield separation (13 December 2026)

Status: Proved, relative to the signed Galois certificate of section 12.1 in elliptic_circle_zeta_literature.md (also independently archived in PR92); finite arithmetic replay PASS. All-level including odd exceptional primes remains Open. Derived with ChatGPT; no independent human review. This is a direct deduction from the ingredients in PR92 KUMMER_TORSION_AND_P_DISJOINTNESS_2026-11-27.md and KUMMER_TWO_PRIMARY_WEIGHTED_CONSTANT_2026-11-28.md; the new application concerns the unweighted signed residue and adjoining sqrt(-3), not the weighted Haar constant. We give an independent proof of the single-target full translation image, so the asserted exact simultaneous index 65536 is not an input.

### 11.1 Field setup and independence

Let K be the splitting field of all twelve signed points above the sextic, F=Q(Q) the single-point field of this note, Q=(x,y), x=1-t, c=x-1-i and gamma=2t(1-t^2). Let T_infty be the full 2-power torsion field over Q and L_infty=T_infty(2^(-infty)P) the full rational P-affine tower. It contains i and sqrt(2) by the Weil pairing. The notation L_infty here is the P-only tower, not the joint E_m of section 10.

The extension L_infty/Q is Galois pro-2 (the mod-2 linear image has order 2 and every higher layer is a 2-group) and unramified outside 2 by good reduction and the finite etale division schemes. K and L_infty are linearly disjoint: a nontrivial Galois intersection would contain a quadratic subfield unramified outside 2, among Q(sqrt(-1)), Q(sqrt(2)), Q(sqrt(-2)). The completely split primes 2621 and 93491 in K have respective character vectors (+,-,-) and (-,-,+) on these three constants; they exclude every possibility. Independent finite replay below verifies these splitting and character data. This is the previous disjointness theorem, not an assumption of independence of the joint P,Q division tower.

If alpha in K(i)^* becomes square in K L_infty, its square class in K(i) is invariant under the lifts of Gal(K/Q) fixing L_infty. Indeed Gal(K L_infty/K(i)) identifies with Gal(L_infty/Q(i)); by disjointness, lifts of Gal(K/Q) fixing L_infty commute with this group. The quadratic extension K(i)(sqrt(alpha)) then corresponds to a character unchanged by these lifts, proving square-class invariance. Nonconstant quadratic symbols of the conjugate alpha at one completely split prime of K(i), with i fixed, refute such invariance. All finite radicands tested below are nonzero units at the places in question.

### 11.2 Exact descent classes over the P-only tower

Write Q' for the marked point above -t, with ordinate y', so y'^2=(1+t)(1+t^2). Put u=t^4-29t^2-26. The sextic relation gives t^2 u^2=27(t^4-1), hence

    2x=-6*(t u/(9 y'))^2.

Also the product of the six chosen signed ordinates has square
    prod_i ((1-t_i)(1+t_i^2)) = f(1) f(i) f(-i) = -3456 = -6*24^2.
Thus sqrt(-6) belongs to K and sqrt(-3) belongs to K L_infty, since sqrt(2) belongs to L_infty. In particular x becomes square in K L_infty.

Nevertheless x is nonsquare in F L_infty. By the signed Galois kernel (six independent point sign flips), choose a sign flip of a point other than Q and Q'. It fixes F, y' and t, and negates the product of the six ordinates. By disjointness it lifts fixing L_infty. Applied to the explicit square root sqrt(-6/2)*t u/(9 y') of x, this automorphism negates it, proving it does not belong to F L_infty. This distinguishes the single-point field from the full signed splitting field.

At p=125329, a completely split prime of K(i), the quadratic symbols of c at the six x-coordinates are (-,+,+,+,+,-) with i=32773 fixed. Noninvariance as in 11.1 shows c is nonsquare in K L_infty. Thus x and c are independent square classes over F L_infty: x is nonsquare there, and neither c nor xc can be square there since x becomes square and c does not over K L_infty.

The field F L_infty contains full 2-torsion. The usual full 2-descent on the curve with roots 0,1+i,1-i identifies the halving extension of Q with adjoining sqrt(x),sqrt(c) (the third class is their product because y^2=x c (x-1+i)). The extension degree is 4 by the preceding independence. Now let A=F L_infty and U=A(2^(-infty)Q). Since A contains all 2-power torsion, Gal(U/A) is a closed additive subgroup of T_2 J = Z_2^2 via the compatible division cocycles. Its reduction modulo 2 is the entire (Z/2)^2 by the halving computation. Nakayama (or iterative lifting of the two independent generators) gives Gal(U/A)=Z_2^2. In particular EVERY quadratic subextension of U/A is already in the halving extension, since every homomorphism Z_2^2 -> C2 kills 2Z_2^2. No stabilization-level search and no simultaneous seven-point index assumption are needed.

### 11.3 Exclude the eligibility class at all dyadic depths, including the -3 conjugation

At the completely split prime p=136057, i=8190, the six symbols of gamma are (-,+,-,-,+,-), and all six symbols of c are negative. Hence gamma and gamma*c are both noninvariant over K(i) and are nonsquares in K L_infty by 11.1.

All quadratic subfields of U(sqrt(-3))/A have square classes in span{x,c,-3}; this follows from the previous description of the quadratic subfields of U and the elementary character theory of a compositum with a quadratic extension (including the case where that extension is already in U). If gamma were in this span, extending scalars to K L_infty would make x and -3 squares and force gamma or gamma*c to become square there, contradiction.

Therefore gamma remains nonsquare in the full joint 2-primary division tower after adjoining sqrt(-3):

    gamma notin (F L_infty(2^(-infty)Q,sqrt(-3))^*)^2.

By the involution of section 10.1 this proves

    mu_(2^a)=0 for every a>=0.

This closes all dyadic depths at once, including level 16 and every higher level, without a new level-16 Frobenius search.

### 11.4 Extension to all dyadic depths times nonexceptional odd levels

There exists a fixed finite set S of rational primes containing 2,3,23 such that the result also holds at every level 2^a n with n supported outside S. Proof: by Serre open image for this non-CM J over F, choose N such that all levels n coprime to N have image GL2(Z/n), and enlarge S by its prime divisors, the ramified primes of F, and the finite support of gamma and -3. Let B be the infinite joint dyadic tower over F with sqrt(-3) and sqrt(gamma) both adjoined. It is Galois pro-2 over F and unramified away from the fixed S: the dyadic division schemes of the integral points at all good odd primes are finite etale, and the two quadratic extensions have fixed finite ramification. For each n supported outside S, the intersection B intersect F(J[n]) is a finite Galois 2-extension of F, and its Galois group is a quotient of GL2(Z/n) of 2-power order. Every such quotient for odd n prime to 3 factors through determinant: SL2(Z/l^e) for l>=5 is perfect, as follows by generation by elementary matrices over the local ring and writing each elementary matrix as a commutator with diag(2,1/2) (3 is a unit). CRT handles composite n. Hence the intersection is contained in F(zeta_n). At each l|n, F is unramified there, and cyclotomic inertia at l gives the full factor (Z/l^e)^*, acting trivially on the prime-to-l cyclotomic part. Because F(zeta_n)/F has full cyclotomic group by the determinant image and these inertia factors generate it, no nontrivial subextension can be unramified at every l|n. B is unramified at all such l, so B intersect F(J[n])=F.

In particular adjoining F(J[n]) to the joint dyadic tower with sqrt(-3) does not absorb sqrt(gamma): the degree-two extension remains degree two by disjointness. After adjoining n-torsion, the n-division fibres of P and Q generate a Galois extension of odd degree (translation subgroup of J[n]^2), so cannot absorb the quadratic extension either. This proves gamma remains nonsquare in C_(2^a n), uniformly for all a and all n supported outside S. Consequently mu_(2^a n)=0 in this entire range. No effective list of S is claimed. The argument does not prove compatibility of the new all-depth dyadic statement with 3-primary torsion or other exceptional odd torsion. The earlier section 10.3 remains valid in its own range.

### 11.5 Reproducible finite arithmetic checks

Independently enumerated the roots of f(1-x) at the following four primes by direct integer JavaScript arithmetic (trial division primality, modular Euler criterion, sextic derivative, and enumerating a square root of -1 where applicable). Each prime has six distinct simple roots with nonzero square ordinate-square x(x^2-2x+2). At the first two primes the constant characters (-1,2,-2) are as given above. At the last two the smaller square root i and the rootwise symbols are:

    p=125329, i=32773
    x:      10263 37280 45627 79704 88051 115068
    c:       -     +     +     +     +      -
    gamma:   +     -     -     -     -      +

    p=136057, i=8190
    x:      10781 49139 53012 83047 86920 125278
    c:       -     -     -     -     -      -
    gamma:   -     +     -     -     +      -

The first two split-root lists are (65,271,1072,1551,2352,2558) and (6819,14743,42222,51271,78750,86674). All checks passed. The symbolic identity in 11.2 follows by reducing t^2*(t^4-29t^2-26)^2-27*(t^4-1) modulo the monic sextic (or polynomial division); it is the corrected partner-ordinate identity of the prior weighted constant note. This argument is independent of the numerical rank or degree of the higher simultaneous candidate field. No full CI or independent human review.

### 11.6 Scope

All-depth dyadic vanishing is now proved, and the odd-prime extension outside a fixed finite exceptional set is proved. The complete all-m statement still requires exceptional odd torsion compatibility, particularly 3. Even after all finite residues vanish, no uniform zero-spectrum bound, infinite-level analytic continuation or arithmetic parity transfer follows automatically. No change to main or PR83.


## 12. Explicit exceptional support and all-finite-level cancellation via inertia at 23 (13 December 2026)

Status: proof given using the published adelic image of the exact curve and the previously replayed finite Galois/square-class certificates. Independent human review pending. No infinite-level analytic transfer claimed.

### 12.1 Exact identification of the curve and support

The substitution x=X+1 identifies J with y^2=X^3+X^2+X+1, integral Weierstrass coefficients [0,1,0,1,1], and P with (0,1) in the new coordinates. This is LMFDB 128.a2, Cremona 128a1, not the quadratic-twist comparison curve used in the older PR92 odd adelic note. Verified directly against https://www.lmfdb.org/EllipticCurve/Q/128/a/2 and its underlying data https://www.lmfdb.org/EllipticCurve/Q/data/128.a2 : adelic level 32, index 96, adelic image 32.96.0-32.a.1.2, nonmax_primes [2]. In particular the odd torsion image over Q is the full product of GL2(Z_l) for odd l, not just full individual projections. This uses the published adelic classification data (see Zywina, Explicit open images for elliptic curves, arXiv:2206.14959), not a new independent classification computation.

Exact SymPy integer polynomial computations, executed locally, give

    disc(f)=2^6*3^18*23^2,
    disc(g)=3^9*23, g(s)=s^3-30s^2-24s-1,
    Res(f,2t(1-t^2))=-186624=-2^8*3^6,
    Res(f,(1-t)(1+t^2))=-3456=-2^7*3^3,
    rem(t^2*(t^4-29t^2-26)^2-27*(t^4-1),f)=0.

The norm identities are norms from the sextic field Q(t), not the degree-12 field F. The signed splitting field K is unramified outside 2,3,23 by the sextic discriminant and ordinate resultant, and the quadratic extensions by sqrt(gamma),sqrt(-3) are also unramified outside this support. The dyadic division tower of the two marked points introduces no other ramification (good reduction and finite etale multiplication). Thus {2,3,23} is an explicit sufficient exceptional list in section 11.4: at levels n prime to 2,3,23 the odd torsion field is disjoint from K by the following argument. Its intersection with K is solvable; each supported SL2(Z_l) for l>=5 is perfect and killed in that quotient. The intersection therefore lies in Q(zeta_n). The cyclotomic extension is generated by inertia groups at l|n, while K is unramified there. The intersection is Q. The same argument applies to the normal closure over Q of the joint dyadic and character fields, which is solvable (K followed by a pro-2 extension) and has the same fixed ramification support. This establishes the explicit list without unknown Serre constants.

The list is sufficient for the old disjointness proof, not a list of primes at which mu_m is nonzero. In fact the following different argument handles all levels, including 3 and 23.

### 12.2 Retain transitivity after adjoining all odd torsion

Let K, F, and L_infty be as in section 11. Put O_odd=Q(J[l^infty]:l odd), L=L_infty O_odd. All fields are inside a common algebraic closure. L is Galois over Q, contains all torsion and all dyadic divisions of P. Its intersection with K may be nontrivial, and disjointness of K and L is NOT asserted. Put I=K intersect L and H=Gal(K/I), a normal subgroup of G=Gal(K/Q). By the signed-point certificate, G maps onto S4 acting transitively on the six roots with kernel V=(C2)^6 of independent ordinate sign changes; hence G is solvable.

By the exact adelic image over Q, Gal(O_odd/Q) is the direct product of GL2(Z_l) over odd l. Its supported SL2(Z_23) is perfect: elementary matrices generate SL2 over Z/23^a, and each upper (respectively lower) elementary matrix is a commutator with diag(2,1/2), since 2^2-1 and 2^(-2)-1 are units; pass to inverse limits. The intersection L_infty intersect O_odd has pro-2 Galois group as a quotient of the dyadic P tower. The supported SL2(Z_23) acts trivially on it: every continuous map from this perfect group to a pro-2 group is trivial, since finite 2-groups are solvable. It therefore lifts to a supported subgroup of Gal(L/Q) fixing L_infty and the other odd torsion components. Its image in Gal(I/Q) is trivial, because that finite group is solvable.

At the rational prime 23, L_infty and all prime-to-23 odd torsion fields are unramified (J has good reduction at 23 and prime-to-23 multiplication is finite etale). Thus inertia in Gal(L/Q) is supported on the GL2(Z_23) factor and acts trivially on L_infty. For any element of Gal(L/Q), its commutator with such an inertia element belongs to the supported SL2(Z_23) (the determinant of a commutator is 1). Therefore inertia at 23 has CENTRAL image in Gal(I/Q).

Choose an inertia element tau in G=Gal(K/Q) whose image in S4 is odd. Such an element exists because the quadratic discriminant subfield Q(sqrt(69)) of the cubic splitting field (disc g=3^9*23) ramifies at 23; the sign of the S3 action on the three squared roots is exactly the sign of the S4 action in V4 semidirect S3. Inertia of K surjects onto the inertia of this quadratic subfield. Since the image of tau in G/H=Gal(I/Q) is central, [tau,g] belongs to H for every g in G. Modulo the normal V4 of S4 the image of tau is a transposition in S3. Its commutators with S3 generate A3. The image of H in S4 is normal and has nontrivial image containing A3 in S3. From the elementary normal subgroup list of S4 (1,V4,A4,S4), it must contain A4.

The A4 subgroup acts transitively on all six roots: in the explicit signed-permutation model on the roots +/-a_i it contains the even pair sign changes V4 and cyclic permutations of the three pairs. Consequently H acts transitively on the six x-coordinates. Furthermore H contains the full even-weight subspace of the ordinate-sign kernel V. Indeed for any two distinct indices i,j choose h in H sending i to j. For the sign flip e_i in V, [h,e_i]=e_j e_i lies in H by its normality in G. These double sign flips generate the even-weight subspace. No claim that individual sign flips lie in H.

### 12.3 Quadratic separation over the enlarged torsion field

Set A=FL. Repeat the invariance argument of 11.1 with H instead of G: any h in H lifts to KL fixing L. Such lifts commute with Gal(KL/K(i)) because the latter fixes K, while the former fixes L. If a square class alpha of K(i) becomes square in KL, the character of Gal(KL/K(i)) defined by sqrt(alpha) is consequently invariant under H; hence its square class in K(i) is H-invariant. H fixes i through these lifts and acts transitively on the six x-coordinates.

The same exact split-prime tables in 11.5 now show that c=x-1-i, gamma=2t(1-t^2), and gamma*c are nonsquares in KL, since their six symbols with i fixed are nonconstant (c at 125329, gamma and gamma*c at 136057). No new prime search is required. Transitivity of H is enough; full disjointness is unnecessary.

Also x becomes square in KL by the explicit partner formula in 11.2. However it does NOT become square in A=FL. Indeed choose an even sign flip negating the ordinate y' of the partner point over -t and the ordinate of any third point other than Q and Q'. This automorphism belongs to H, fixes F, and lifts fixing L. In the formula

    sqrt(x)=sqrt(-3) * t*(t^4-29t^2-26)/(9 y')

(up to a sign), it fixes sqrt(-3) because L contains the 3-torsion cyclotomic field, and negates y'. Hence it negates sqrt(x), which therefore is not in FL. This replaces the single-sign-flip argument of 11.2, which would not be valid over the full torsion field. In fact sqrt(-3) is already in L by the Weil pairing on J[3].

As before x and c are independent over A, since x is nonsquare there, but square over KL where c is nonsquare. The full halving extension of Q over A has degree four by full 2-descent. With all dyadic torsion already present, Nakayama gives the full Q-translation group Gal(A(2^(-infty)Q)/A)=Z_2^2. Thus its quadratic subextensions correspond exactly to span{x,c}. Extending to KL, x vanishes as a square class, while gamma and gamma*c remain nonsquares. So gamma is nonsquare even in A(2^(-infty)Q). The -3 conjugation is already included in A. Finally adjoin the n-division fibres of P and Q for any odd n: the base contains J[n], so the new Galois extension embeds in J[n]^2 and has odd degree, incapable of making gamma square. By Bezout the joint finite division field at m=2^a n, together with sqrt(-3), is contained in this enlarged field.

We have therefore proved, using the exact published adelic level and the earlier algebraic certificates,

    sqrt(gamma) notin F(J[m],[m]^{-1}P,[m]^{-1}Q,sqrt(-3))
    mu_m=0 for EVERY positive integer m.

The involution of 10.1 applies at each finite level. The proof does not require the maximal odd Kummer translation image, simultaneous seven-point Kummer index, or any infinite-prime support estimate. The new ingredient is centrality of the image of inertia at 23 and the resulting transitive A4 subgroup plus even ordinate flips. It resolves the exceptional odd-prime compatibility of section 11.6. All square-class tests used here were independently replayed in the previous turn; the explicit discriminants, norms and partner polynomial identity above were recomputed in this turn. The proof relies on the verified LMFDB adelic classification and is not claimed as an independent proof of that classification. No full CI or independent human review.

### 12.4 Scope for the conjugated zeta function

At every finite level the normalized logarithmic derivative in section 9 is regular at s=1, and the linear main term of the relative explicit formula vanishes exactly. The corrected conclusion is that the sufficient ramification list {2,3,23} leaves NO exceptional modulus for this finite-level zero-residue criterion. It does not say that the ramified Euler factors disappear or that local torsion is maximal at 2. In particular, all-level vanishing does not imply normal convergence of the relative functions or their logarithmic derivatives in a neighborhood of 1, and does not justify transfer to arithmetic prime averages for full accessibility. The next analytic issue is uniform control of the false-positive mask tail and the signed zero spectrum. No H proof and no change to main or PR83.


## 13. Uniform truncated-prime accessibility and conditional analytic continuation (13 December 2026)

Status: conditional theorem under Dedekind zeta GRH for the finite joint division fields, and all-level cancellation of section 12; full large-prime support tail Open. Derived with ChatGPT, no independent human review. Consulted PR92 PROBLEM_H_GRH_WEIGHTED_ACCESSIBLE_QUOTIENT_SIEVE_2026-12-07.md (adelic Kummer openness) and KUMMER_ODD_SUPPORT_AVERAGE_CHEBOTAREV_2026-11-28.md (the cyclic support obstruction). This is a signed small-support estimate, not an unsigned density theorem.

### 13.1 Quantitative ingredients

Write F=H_0. At a degree-one good prime ideal q over p write C_p=J(F_p)/<Pbar> and u=Qbar mod <Pbar>. Omit the fixed bad set including 2,3,23 and p<7 throughout. For each prime l and k>=0 set a_(l^k)=1[u in l^k C_p], a_1=1. This definition is meaningful also for l=p; the p-primary part of C_p is trivial at the retained rational primes by Hasse and Pbar != O (section 9.1). Define Delta_(l^k)=a_(l^(k-1))-a_(l^k), k>=1. This is 0 or 1; at most one k per l gives 1. If Delta_(l^k)=1 then l|#C_p and l^k divides #J(F_p). Indeed the l-primary quotient has exponent >=l^k, else the two consecutive subgroups are equal. All these tests at primes not dividing their levels are finite Frobenius tests.

The adelic affine image for P over F has finite index in GL2(Zhat) semidirect Zhat^2. This needs only the rank-one case of the Kummer openness proof archived in PR92's PROBLEM_H_GRH_WEIGHTED_ACCESSIBLE_QUOTIENT_SIEVE_2026-12-07.md: over full torsion the translation subgroup is a closed Zhat-submodule; Serre openness gives the supported central scalar at each l and supported -I for almost all odd l. Sah's lemma and the Kummer injection show the l-adic translation is of finite index at each l and full mod l for almost all l (P non-torsion and nondivisible by l for almost all l in the finitely generated group J(F)). Nakayama then gives full translations at those l. CRT gives finite index globally. Only the rank-one statement for P is used in the probability estimates, so no assumption about a maximal joint image or conditional independence of Q translations. Write C_0 for a fixed bound on the index. Haar probability on the image of any event pulled back from the unrestricted affine group is at most C_0 times unrestricted Haar probability.

For unrestricted local affine Haar at l, let g be the linear action and v the P-translation. The event l|#C_p is tested by v failing to generate coker(g-I) mod l. Its probability is O(l^-2): rank one of g-I occurs with probability O(1/l), conditional failure probability 1/l; rank zero occurs with probability O(l^-4); rank two has no failures. The event l^k|#J(F_p) has probability O(l^-k), uniformly in l,k: for a random 2x2 matrix over Z/l^k, stratify the first row by its minimum valuation j<k. Probability of divisibility by l^j of both coordinates is l^(-2j); given exact j the determinant equation on the second row has probability l^(-(k-j)). Sum the geometric series and add the zero row probability l^(-2k). Conditioning g=(g-I)+I invertible loses only a bounded factor. Consequently for distinct l and any k_l>=1, the joint probability of the events Delta_(l^k_l)=1 is at most

    C_0 prod_l [C_1 min(l^(-2),l^(-k_l))].                       (13.1)

This uses the CRT product Haar of the unrestricted affine group for the upper bounds, not independence of actual arithmetic primes or Q translations. It applies to the finite Galois group carrying the joint mask by projection onto the P-affine data.

For d>=1 let K_d be the joint field over F of section 9 including the two quadratic characters. Its relative degree is <=4 d^8 (linear action <=d^4, two translations <=d^4, characters <=4). It is unramified outside the fixed set and primes dividing d. The standard local different bound v_p(Disc L)<= [L:Q](1+v_p([L:Q])) gives log|disc K_d| <<_F d^8 log^2(2d), by summing over O(log(2d)) ramified primes. Assume GRH for the Dedekind zetas of all K_d. The effective Chebotarev theorem of Lagarias-Odlyzko/Serre, in the form stated in equation (2) of "Distribution of Frobenius elements in families of Galois extensions" (J. Inst. Math. Jussieu, https://www.cambridge.org/core/journals/journal-of-the-institute-of-mathematics-of-jussieu/article/distribution-of-frobenius-elements-in-families-of-galois-extensions/5DEB85B5D91B31200AE600ECEFC8F10E), gives for a conjugacy class C the error O((|C|/|G|) sqrt(X) log(|disc K_d| X^[K_d:Q])). Summing with bounded class weights and partial summation gives the deliberately coarse uniform estimate for any class function h of absolute value <=2,

    sum_(degree-one q, Nq<=X) h(Frob_q) log Nq
       = E_Haar(h) X + O_F(sqrt(X) d^8 log^C(2dX)).              (13.2)

Here and below C is an absolute fixed exponent which may be enlarged. Higher-degree ideals cost at most O_F(sqrt(X) log^2(2X)); omitted primes dividing d cost O_F(log(2d)) in the degree-one weighted sum. Thus (13.2) also holds if the arithmetic masks are evaluated there by the group definition (and the fixed bad primes still omitted). No Artin holomorphy or zero correlation hypothesis.

### 13.2 Signed sieve with a polynomial cutoff

For X large put T=X^(1/100), D=T. Let S be ANY subset of the primes <=T, possibly depending on X, and let e_l be any positive integer or infinity for l in S. Let a_S be the corresponding product of local accessibility tests a_(l^e_l), where infinity means exact accessibility in that primary component. First truncate each e_l at floor(log T/log l). A discrepancy can only occur if l^(floor(log T/log l)+1) divides #J(F_p) for some l<=T. Each such prime power lies in (T,T^2] and has exponent >=2. The determinant probability bound and (13.2), applied at that prime power, give an aggregate weighted error

    << X sum_(l<=T, j=floor(log T/log l)+1) l^-j
         + sqrt(X) T^17 log^C(2X)
    << X T^(-1/4) + sqrt(X) T^17 log^C(2X).

For the second inequality use Rankin: the first sum is <=T^(-1/4) sum_(l prime,j>=2) l^(-3j/4), a finite absolute constant. The error bound uses at most T moduli, each <=T^2.

Now each truncated factor is 1-sum_(k<=e'_l) Delta_(l^k), a 0/1 number. Expand their product in increasing order of l, stopping a branch immediately after its selected modulus d=prod_l l^k exceeds D. The exact main terms are (-1)^omega(d) prod Delta_(l^k), for d<=D supported on the selected powers; each d occurs once. The stopped remainder has absolute value bounded pointwise by the sum of prod Delta_(l^k) over D<d<=DT, with distinct prime bases (the unexpanded later factors are 0/1). This follows by induction on the ordered factor list; it is a finite inclusion-exclusion identity with a remainder, not an independence approximation.

For the signed weight v=psi(1-chi), each main term v prod Delta has Haar mean zero: expand the differences into products of a_(l^k) for distinct primes, and use CRT to turn each such product into a_m for a divisor m of d. Each signed mean mu_m is zero by section 12. Alternatively the character-flipping involution fixes all local masks in the product. The signed main terms therefore cost only O(sqrt(X) D^9 log^C(2X)) by (13.2) and their number <=D.

For the absolute remainder use (13.1), (13.2) and Rankin with exponent theta=1/4. The total normalized mean for d>D is

    <= C_0 D^(-1/4) prod_l (1+C_1 sum_(k>=1) l^(k/4) min(l^-2,l^-k))
    << D^(-1/4).

The Euler product converges: the k=1 term is l^-7/4, the k=2 term l^-3/2, and the k>=3 terms sum to O(l^-9/4), uniformly. The sum of Chebotarev errors over d<=DT is O(sqrt(X)(DT)^9 log^C(2X)). The weight v has magnitude <=2, so the same estimate applies to the signed remainder. At p dividing d use the earlier p-primary triviality and the O(log d) allowance in (13.2).

Combining, for all such S and depths, uniformly,

    |sum_(degree-one q, Nq<=X) v(q) a_S(q) log Nq|
       << X T^(-1/4)+sqrt(X) T^18 log^C(2X)
       << X^(1-1/400).                                          (13.3)

Indeed 1/2+18/100=0.68<399/400, absorbing fixed logarithms. The constant is independent of S and depths, though depends on the fixed curve, fields and affine index. This is conditional on GRH and on the exact algebraic cancellation proved in section 12. No GRH for an infinite field is required. The choice of exponent 1/100 is conservative, not optimized. The signed estimate includes all l<=X^(1/100) and arbitrary powers, whereas applying Chebotarev directly to their least common multiple incurs exponentially larger degree.

### 13.3 Actual infinite-depth analytic continuation at fixed prime support

Fix a finite set S, use exact primary restrictions a_S, and group degree-one prime ideals over each rational p into B_S(p), as in section 9. For X sufficiently large S is contained in primes<=T. Hence (13.3) gives Theta_S(X)=sum_(p<=X) B_S(p)log p << X^(399/400), uniformly also over finite approximating depths supported on S. By partial summation,

    D_S(s)=sum_p B_S(p)log p p^-s
          = s integral_1^infty Theta_S(x) x^(-s-1) dx

extends holomorphically to Re s>399/400. Finite-depth prime Dirichlet sums converge locally uniformly there to D_S: pointwise convergence of the coefficients (primary exponent finite at each prime), uniform bound on cumulative sums, dominated convergence in this integral on compact subsets. For the uniform bound at X below the fixed threshold max(S)^100 use the trivial bound independently of the depths. Ramified primes are omitted consistently from all series; other excluded primes are fixed because S is fixed. The full unramified relative Euler logarithmic derivative, using the same primary mask over the residue field of each prime ideal and its finite extensions, differs from D_S by a series absolutely and locally uniformly convergent on Re s>1/3: only odd residue degrees f and odd powers k survive, with f k>=3 outside degree-one prime terms, and all coefficients bounded by 2. The same dominated convergence applies to higher-power coefficients. Therefore the full infinite-depth, fixed-support normalized logarithmic derivative has holomorphic continuation through s=1 under GRH. On this simply connected half-plane it may be integrated and exponentiated with a fixed normalization at a real s>1 to give a nonvanishing holomorphic relative zeta function (not an assertion about a single-valued root globally). This is a genuine analytic limit, but not yet unrestricted accessibility.

### 13.4 Remaining large cyclic quotient obstruction, precisely separated

Let B_acc(p) be the full degree-one signed coefficient with exact accessibility, and define Theta_acc(X)=sum_(p<=X) B_acc(p) log p. Use all primes l<=X^(1/100) in (13.3). The discrepancy is supported on false-positive roots with nonzero class u in C_p whose primary components at every l<=X^(1/100) are zero. In particular some l>X^(1/100) divides the order of u (and the index I_p=#C_p). Let E(X) be the sum of log p over these false-positive degree-one roots (each signed point/prime ideal counted separately). Then

    |Theta_acc(X)| << X^(399/400)+2 E(X).

The constant 2 is for weight v per degree-one ideal; if counting x-coordinates instead it is 4. For a signed refinement the exact error is -sum v log p on those roots; no unsigned estimate is necessary if its signed version is controlled.

A power saving E(X)<<X^(1-delta) for some delta>0 would prove holomorphic continuation of D_acc and the full unramified relative logarithmic derivative to Re s>max(1/3,1-min(delta,1/400)). The higher prime-power part is harmless as above. The weaker E(X)<<X/log^(1+eta)(2X) for eta>0 proves convergence of the logarithmic derivative at s=1 and a finite continuous right boundary value on Re s>=1 by the partial summation integral, not holomorphic continuation across it. E(X)=o(X) suffices for zero Abel residue at s=1, not convergence. These distinctions matter. All finite residues zero without an arithmetic tail estimate cannot justify interchange of limits: even finite Dirichlet polynomials have no poles, yet their limit on Re s>1 can be zeta with its pole at 1.

This unresolved large-prime sector is a variant of the Lang-Trotter primitive-point/support problem, not merely the convergence of a series of Haar probabilities. For comparison, Akbary-Ghioca-Murty, Reductions of points on elliptic curves (https://personal.math.ubc.ca/~dghioca/papers/lt_revision.pdf), discuss high-rank hypotheses for GRH density results; Campagna-Stevenhagen, Cyclic reduction densities for elliptic curves (https://doi.org/10.1007/s40993-023-00463-9), handle the different cyclic-group condition via full torsion, not the single-generator index. See also Stevenhagen's Primitive points on elliptic curves (FoCM 2023, https://focm2023.pages.math.cnrs.fr/files/confirmed/I2-05503-Stevenhagen.pdf) for the general primitive-point density problem unresolved even under GRH. The support estimates in PR92 do not already give the required tail for the false-positive (not necessarily accessible) roots. The new small-support sieve uses absolute remainders and zero signed means for every composite modulus; it does not solve that large-prime issue or claim a new unconditional primitive-point theorem. No numerical computation needed for the derivations; no full CI or independent human review. No change to main or PR83.


## 14. Power-saving reductions for the large-primary false-positive tail (13 December 2026)

Status: conditional on Dedekind zeta GRH and the preceding finite-level cancellation / small-support theorem; height and Hasse counting arguments unconditional. Full signed cyclic tail Open. Derived with ChatGPT; independent human review pending. Reopened PR92 notes/KUMMER_ODD_SUPPORT_AVERAGE_CHEBOTAREV_2026-11-28.md, KUMMER_JOINT_SUPPORT_BOUNDED_COFACTOR_REDUCTION_2026-12-02.md, KUMMER_JOINT_SUPPORT_FROBENIUS_CYCLE_RANK_2026-12-02.md and KUMMER_PROJECTIVE_OCCUPANCY_AND_CYCLIC_OBSTRUCTION_2026-12-02.md. The previous joint-index support bounds must not be substituted for the P-only index on false-positive roots. Here the old small-prime support estimate is transferred to the signed relative zeta sum, full-torsion events are discarded with a power saving rather than just a density-zero assertion, and the remaining signed tail is written using both indices and at most two rough factors.

### 14.1 Move the lower boundary to the quarter-power cutoff

For p in the good set let G_p=J(F_p), H_p=<Pbar>, I_p=[G_p:H_p]. Work over F=H_0 and count degree-one primes of F (at most 12 over each rational p); sums over these primes of log p are used throughout. The bound below also holds for rational primes by using the corresponding affine tower over Q. For prime l consider the finite Galois set over F of pairs (f,[V_P]_f), where f:J[l]->Z/l is a nonzero linear functional with trivial target action and [V_P]_f is a coset in the l-division fibre of P modulo ker f. Its degree is l(l^2-1). The affine image has bounded index by section 13.1, and the full affine action is transitive, so the number of Galois orbits is O_F(1). Each orbit gives a point field inside the finite Galois field K_l of section 13.1. If l divides I_p there are at least l-1 nonzero functionals factoring through G_p/H_p, each giving l fixed cosets, by the finite-field Kummer isomorphism. Thus the number of fixed pairs is at least l(l-1). These fixed pairs correspond to degree-one primes in the point fields relative to F. The sum of the point-field degrees is O_F(l^3), their ramification support is contained in {2,3,23,l}, and the usual discriminant bound gives total logarithmic discriminant O_F(l^3 log(2l)). GRH for these Dedekind zetas gives by the weighted prime ideal theorem, after dividing by l(l-1),

    sum_(p<=X, l|I_p) log p << X/l^2 + sqrt(X) l log^C(2lX).       (14.1)

Here p represents a degree-one prime ideal of F. The estimate is uniform; GRH for the Galois K_l also implies GRH for its intermediate point fields by Aramata-Brauer since K_l is Galois over them. One can simply assume GRH for all indicated finite fields. Fixed bad primes and p=l are omitted; p-primary quotient is trivial for retained p. This is the known PR92 odd-support estimate rederived using point fields rather than a Hecke character conductor calculation.

Taking the union over T<l<=Y gives weighted count O(X/T + sqrt(X) Y^2 log^C(2X)), using integer sums (no PNT saving needed). Therefore using T=X^(1/100), Y=X^(1/4-eps), fixed 0<eps<1/100, the difference between the exact all-depth primary masks up to T and up to Y has signed weighted sum of this size. A failure requires l|I_p regardless of which l-power test first fails. Combined with 13.3, this proves

    Theta_(<=Y)(X) <<_eps X^(1-delta_eps),

for example delta_eps=min(1/400,eps) (absorbing logarithms). This strengthens the lower boundary of the residual for the actual signed relative series; it does not claim Chebotarev for a single enormous lcm.

### 14.2 Eliminate all rough full-torsion events with a power saving

Suppose l>Y and J(F_p)[l] has dimension 2 over F_l. Then p splits completely relative to F in F(J[l])/F, p=1 mod l by the Weil pairing, and l^2 divides N_p=#J(F_p). For l<=X^(1/3), count degree-one primes of F splitting completely in that torsion field by the prime ideal theorem there, divided by the relative degree. By torsion openness [F(J[l]):F] >>_F l^4; the root discriminant has logarithm O_F(log(2l)) from the fixed ramification support and elementary different bound. Under GRH for these fields, the weighted count is

    << X/l^4 + sqrt(X) log^C(2lX).

Sum over Y<l<=X^(1/3), giving O(X/Y^3+X^(5/6) log^C X).

For l>X^(1/3), necessarily l<<sqrt(X). Write N_p=j l^2 with 1<=j<<X/l^2. Hasse gives |p+1-j l^2|<=2sqrt(X), and p=1 mod l. For each j the number of integers p in this interval and progression is O(sqrt(X)/l+1). Since l<<sqrt(X), the total number of (p,l) pairs is bounded by

    sum_(l>X^(1/3), l<<sqrt X) O(X^(3/2)/l^3)
       = O(X^(5/6)),

even summing over all integers l and counting composite p. Multiply by O_F(log X) for the desired log weight. Thus the full rough dimension-two stratum contributes

    << X/Y^3+X^(5/6) log^C X

with a power saving. This is a GRH refinement of the Hasse/noncyclic estimates in the archived notes; it does not imply a saving for the case dim J(F_p)[l]=1, where p need not be 1 mod l.

### 14.3 Remove extremely large indices, and distinguish P-only and joint indices

Let d_p=ord(Pbar). For I_p>X^(2/3+eps) Hasse gives d_p<<X^(1/3-eps). Since P is fixed nontorsion, every such good prime divides the denominator of x([j]P) for some j<=C X^(1/3-eps). The logarithm of the product of these denominators is O(sum j^2)=O(X^(1-3eps)), by canonical height. Thus these primes have power-saving total logarithmic weight, without using accessibility. This discards ALL extremely large I_p, not only those with an extremely large prime factor. In particular, since 3(1/4-eps)>2/3+eps for eps<1/48, for our choice eps<1/100 there are at most two prime factors of I_p greater than Y, counted with multiplicity, on the retained population.

For a rational discriminant point Qbar let

    R_(p,Q)=[G_p:<Pbar,Qbar>],
    h_(p,Q)=ord(Qbar+H_p)=I_p/R_(p,Q).

Then exact accessibility is h=1, not the condition that R has no rough prime factors. In fact a false positive can have R=1 and very large I. For each l, the primary failure is precisely v_l(I)>v_l(R). This distinction is essential.

By the rank-two relation-lattice argument of sections 10-11 of elliptic_circle_zeta_literature.md, if R_(p,Q)>X^(1/2+eps) then the generated subgroup has size <<X^(1/2-eps). The independent characteristic-zero points P,Q give a nonzero relation with both coordinates O(X^(1/4-eps/2)) reducing to O. There are O(X^(1/2-eps)) such vectors; each logarithmic denominator norm is O(X^(1/2-eps)). Therefore the total log weight of these candidate incidences is O(X^(1-2eps)). This uses fixed F and the finite target pool and is valid whether or not Q is accessible. The result applies to the joint index R, not I. For fully accessible Q, R=I, so their total weight at I>X^(1/2+eps) is O(X^(1-2eps)).

In particular a rough prime l>X^(1/2+eps) dividing I must fail accessibility for every candidate outside this negligible joint-index stratum. Its signed contribution is therefore the negative of the small-support masked sum on the P-only large-index primes, rather than an accessible rank-two population. More generally for I>X^(1/2+eps), the fully accessible coefficient has power-saving total weight, but the small-support masked coefficient on the same primes need not. One cannot delete that masked coefficient in the signed subtraction without an independent estimate.

### 14.4 Exact two-factor residual and analytic criterion

Let T_p=a_(<=Y)(p,Q), retain p with I<=X^(2/3+eps) and no full rational l-torsion at l>Y dividing I. Omit from all sums the exceptional candidate incidences above (including R>X^(1/2+eps)); their weighted cost is a power saving. Define

    b_l(p,Q)=1[v_l(I)>v_l(R)] = 1[l|h].

Outside the discarded population there are at most two rough prime factors in I and h counted with multiplicity, so exact primary inclusion-exclusion gives

    a_acc = T_p*(1 - sum_(l>Y) b_l + sum_(Y<l<r) b_l b_r).

The squares of a rough prime require only one factor b_l but it tests the entire l-primary component. The possible rough parts of I are 1, l, l^2, l r with distinct l,r>Y. In the two-factor cases each factor is <=X^(5/12+2eps) since I<=X^(2/3+eps) and the other exceeds Y. In the single-factor case l<=X^(2/3+eps). For every such l the rational l-torsion dimension is one, so the l-primary part of G_p and of its quotient C_p is cyclic (finite abelian l-group of generator rank one). Neither l|p-1 nor l^2|N_p is automatic in the single-factor case.

Use the signed weight v=psi(1-chi) on each degree-one ideal. Set

    L_1(X)=sum_retained v T_p log p sum_(l>Y) b_l,
    L_2(X)=sum_retained v T_p log p sum_(Y<l<r) b_l b_r.

Then

    Theta_acc(X) = Theta_(<=Y)(X) - L_1(X)+L_2(X)
                    + O_eps(X^(1-delta'_eps)),

where delta'_eps>0 (one may decrease min(1/400,eps) to absorb all logarithms). This is an exact reduction up to the explicitly estimated tails. To continue holomorphically across s=1, it suffices to show L_1(X)-L_2(X)=O(X^(1-delta)) for some fixed delta>0. For boundary convergence of the logarithmic derivative it suffices to show O(X/log^(1+eta) X), eta>0. The high-I sector of this signed difference can alternatively be written as the small-support coefficient sum restricted to I>X^(1/2+eps), up to power-saving errors by 14.3. For the remaining I<=X^(1/2+eps) sector the same two-factor formula holds with the upper prime bound X^(1/2+eps) (and two rough factors bounded by X^(1/4+2eps)). These are two different remaining analytic tasks: a signed rank-one order distribution term and the near-critical cyclic accessibility difference.

For each fixed tuple of rough primes and depth the signed class averages vanish by the character flip of section 12. But the varying moduli can be as large as X^(2/3+eps); the finite-level symmetry is not a pairing of actual rational primes. The effective estimates of 14.1 have aggregate errors at and beyond the quarter-power boundary, and the rank-two estimate cannot be applied to I for false positives. No uniform signed estimate found here for L_1-L_2. This is the remaining gap, not a claimed theorem of analytic continuation.

Literature crosscheck: Akbary-Ghioca-Murty, Reductions of points on elliptic curves, https://personal.math.ubc.ca/~dghioca/papers/lt_revision.pdf (high-rank subgroup hypotheses); Campagna-Stevenhagen, Cyclic reduction densities for elliptic curves, https://link.springer.com/article/10.1007/s40993-023-00463-9 (cyclicity of the full group, not the index of a marked generator); Benoist-Perucca, Two natural variants of the Lang-Trotter conjecture on primitive points for elliptic curves, https://orbilu.uni.lu/bitstream/10993/64259/1/LangTrotter.pdf (distinct order/exponent condition); Jones-Pappalardi-Stevenhagen, Locally imprimitive points on elliptic curves, Cambridge 2026, DOI source https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/locally-imprimitive-points-on-elliptic-curves/FBEB9EA77B0CBC3EF462666C911C7E8E. None supplies the required signed growing-modulus estimate for our non-CM rank-one P. No new numerical experiment or full CI, no independent human review. No change to main or PR83. Full continuation of the unrestricted relative zeta, and the separate orbit parity transfer, remain open.


## 15. Finite algebraic closure of the cyclic one- and two-factor configurations (13 December 2026)

Status: exact local algebra and fixed-tuple identities Proved; explicit finite lift replay PASS; local probabilities under full affine Haar Proved; growing-modulus signed estimate Open. Derived with ChatGPT, no independent human review. Reopened PR92 KUMMER_RELATIVE_CHARACTER_COST_2026-11-29.md, KUMMER_REPEATED_ROUGH_LINEAR_STRATUM_2026-12-02.md and KUMMER_REPEATED_ROUGH_HASSE_CONGRUENCE_SIEVE_2026-12-02.md. The new calculation includes the mixed P-depth-two/Q-depth-one term and describes the precise difference between finite local closure and the remaining analytic estimate.

### 15.1 Complete valuation classification

Use section 14's retained cyclic rough-primary population. At a rough prime l set e=v_l(I), f=v_l(R), where I=[G:<P>], R=[G:<P,Q>]. Thus 0<=f<=e<=2, and the l-part of the order of Q+<P> is l^(e-f). Let A_j=1[e>=j], B_j=1[f>=j]. For a cyclic primary quotient, the l^j accessibility mask is 1[f>=min(e,j)]; this follows immediately from writing Q+<P> in Z/l^e. The complete table of states (e,f,a_1st,a_exact) is

    (0,0,1,1)
    (1,0,0,0)
    (1,1,1,1)
    (2,0,0,0)
    (2,1,1,0)
    (2,2,1,1).

Hence on e<=2 the exact local success and failure identities are

    a_l=1-A_1+B_1-A_2 B_1+B_2,
    b_l=A_1-B_1+A_2 B_1-B_2.

In particular the first failure at depth two is precisely A_2 B_1-B_2, a nonnegative 0/1 indicator on this stratum, not A_2-B_2. For two DISTINCT rough primes l,r, both have e<=1, so b_l=A_l-B_l and b_r=A_r-B_r, with A,B denoting first-level index indicators. The full two-prime success is (1-A_l+B_l)(1-A_r+B_r); its cross correction is
    b_l b_r=A_l A_r-A_l B_r-B_l A_r+B_l B_r.
Together with the no-rough-factor case and the one-prime table, these identities exhaust section 14's finite algebraic cases, without silently treating a cyclic group of order l^2 as an elementary abelian group. They remain identities after multiplying by the small-support mask and the signed quadratic weight. The sign-flip involution makes each fixed finite-level signed polynomial term have Haar mean zero, including the mixed term.

### 15.2 Exact fixed-tuple realization and degree costs

For a modulus n=l^j and a primitive functional lambda:J[n]->Z/n (surjective; target trivial), take the quotient coset of a division point V_P modulo ker lambda. A fixed pair under Frobenius is equivalent to a fixed primitive functional killing the P division cocycle, with n possible fixed cosets. Including the analogous Q coset imposes that the same functional kills Q's cocycle, with n^2 fixed pairs of cosets. This is the quotient-fibre construction of PR92; no assertion that a single division point torsor alone tests accessibility. The total geometric cardinalities are n*J_2(n) and n^2*J_2(n), where J_2(l^j)=l^(2j)-l^(2j-2).

In the cyclic rational l-primary stratum the number of such primitive functionals on G/<P> is phi(n) if n|I and zero otherwise; on G/<P,Q> it is phi(n) if n|R and zero otherwise. Thus divide the corresponding fixed-tuple counts by n phi(n), respectively n^2 phi(n), to obtain A_j and B_j exactly there. Their normalized permutation-character degree is in each case

    J_2(n)/phi(n)=l^(j-1)(l+1).

For the mixed term A_2 B_1 use primitive lambda at n=l^2, the coset of V_P at l^2, and the coset of a level-l division point of Q for the reduction of lambda modulo l. The reduction is the induced primitive functional on J[l] under multiplication by l, not restriction of lambda to the subgroup J[l] followed by reduction of its values (which would be zero). All l^2*l coset choices are fixed when the corresponding translations vanish. The mixed Galois set therefore has geometric degree J_2(l^2) l^3 and fixed multiplicity phi(l^2) l^3 in the cyclic stratum precisely when e>=2 and f>=1. Divide to realize A_2 B_1, with normalized degree l(l+1). This avoids erroneously requiring Q divisible at level l^2 in the mixed term.

For distinct l,r the product of two such normalized permutation functions is the normalized fixed count of the product Galois set; degrees multiply, giving cost (l+1)(r+1) for first-level terms. These constructions realize all local finite terms with explicit rational permutation characters on the cyclic stratum. Off that stratum the normalized fixed counts can exceed one; one must either insert the appropriate rank mask in the class function or bound those weighted exceptional contributions separately. The unweighted noncyclic estimate of section 14 is not by itself an estimate of every normalized fixed-count correction.

Twisting any of these permutation characters by psi or psi*chi gives an induced degree-one character of the stabilizer of a tuple, hence its Hecke L-function over the point field (or a Dedekind zeta quotient for the quadratic character). The all-level separation theorem of section 12 implies that the character flip fixes the tuple and chi while changing psi; both twists are therefore nontrivial on every stabilizer, giving no pole at 1. With GRH for the relevant finite fields, a termwise prime ideal theorem for such twisted normalized permutation functions has the natural absolute degree cost O(sqrt(X) l^j polylog(lX)), or O(sqrt(X) l r polylog(lrX)) for first-level products. This refers to the raw normalized functions, not a new uniform estimate after inserting all rank and small-support masks. In particular the mixed term's finite algebra does not make its cost independent of l, and summing over the remaining moving moduli is still beyond the available error budget.

### 15.3 Exact Haar probabilities and sign balance

Assume unrestricted full affine Haar for the two marked translations at l. This holds in the local finite model for all sufficiently large l under the joint finite-index adelic openness discussed in section 13 and PR92 PROBLEM_H_GRH_WEIGHTED_ACCESSIBLE_QUOTIENT_SIEVE; for finitely many exceptional l no unrestricted probability assertion is needed. Condition on g-I of rank one mod l. The probability of this rank is r_l=(l^3-2l-1)/|GL2(F_l)|, by counting nonidentity unipotents and matrices with eigenvalues 1 and d!=1. A primitive pivot column of g-I reduces the cokernel to one cyclic coordinate. Each additional determinant digit is a nonzero linear equation, so Pr(v_l(det(g-I))>=k | rank one)=l^(-(k-1)). Given the linear action, the translations of P and Q project independently uniformly onto the cyclic coordinate. Consequently
    Pr(e>=k | rank one)=l^(1-2k), k>=1,
    Pr(e=k | rank one)=(1-l^-2) l^(1-2k), k>=1,
    Pr(f=j | e=k, rank one)=(1-l^-1)l^-j, 0<=j<k,
    Pr(f=k | e=k, rank one)=l^-k.
The determinant-zero set has Haar measure zero. The rank-one conditional probability of failure at some depth is thus
    sum_(k>=1) (1-l^-2) l^(1-2k)(1-l^-k)
       = l/(l^2+l+1).
After multiplying by r_l this is O(l^-2). Failure first at depth two has conditional probability (1-l^-2)^0 * l^-3 * (l^-1-l^-2) = l^-4(1-l^-1) if e>=2 is allowed (indeed f=1 regardless of whether e>2); for e exactly two multiply by 1-l^-2. Thus the mixed correction has unconditional Haar probability O(l^-5). Repeated rough factors e>=2 have probability O(l^-4), independent of Q.

For distinct sufficiently large l,r, the unrestricted joint product model gives probability O(l^-2 r^-2) for both failures, and the finite-index adelic comparison also gives that upper bound without assuming exact independence. Summing over l>Y gives O(1/Y) for the one-factor Haar tail, O(1/Y^2) for the double-failure Haar tail, and O(1/Y^3) for a repeated rough factor. The signed average of each event is exactly zero (not just bounded by these probabilities) by the involution of section 12. These are probability statements in the finite/infinite Galois Haar model, not arithmetic estimates for a cutoff growing with X.

In particular there is no local algebraic contradiction in any of the failure states. For sufficiently large fixed l,r the full joint affine image over a fixed finite extension containing the character fields and small-support division data contains every local configuration at l,r (adelic openness contains a principal congruence kernel). All displayed states with e<=2 have positive finite Haar mass in rank-one configurations. Taking the complex-conjugation class at the fixed small-support data ensures a_small=1 and chi=-1; the character-flip involution supplies both signs of psi. This gives positive Chebotarev densities of prime IDEALS for each such fixed local pattern, not a uniform growing-prime statement. These patterns cannot be discarded just from their finite algebra.

### 15.4 Independent finite replay

Executed Python 3 exhaustive lift enumeration in the container for l=3,5, with g0=diag(1,2) or nonidentity upper unipotent, and P,Q translations initially in the image of g0-I. For all l^8 lift digits of the four linear and four translation coordinates, selected a primitive pivot column, evaluated all determinant conditions modulo l^2, and independently checked 1-A1+B1-A2*B1+B2=1[e=f]. Here e,f denote their truncated values at level two. The exact counts for (e,f)=(1,1),(2,1),(2,2) are respectively l^8-l^6, l^6-l^5, l^5, the latter agreeing with the earlier archived joint lift count. Both linear types gave:

    l=3: 5832,486,243 PASS (6561 lifts per type)
    l=5: 375000,12500,3125 PASS (390625 lifts per type).

All six valuation states also passed the direct boolean identity check. No prime-distribution experiment or full CI. No independent human review.

### 15.5 Exact boundary of the finite analysis

All local cyclic one-prime, repeated-prime and two-distinct-prime configurations are now classified, with exact mixed-level terms and their signed Haar cancellation. The new algebra does not imply a power saving for the signed arithmetic sum L1-L2. The termwise degree costs above do not cross the quarter-power range even in the first-level single-prime case. Moreover a finite group character involution is not an involution pairing the actual rational primes p<=X. The remaining task is a uniform prime-distribution estimate for these explicitly described finite masks, not another local square-class or Smith invariant identity. The full infinite-level analytic continuation and orbit parity remain open. No main or PR83 change.


## 16. Norm-circle conjugation and an all-prime Abel-regularized analytic family (13 December 2026)

Status: geometric identities Proved; uniform sieve refinement and analytic wedge Conditional under the same finite-field Dedekind GRH and finite residue cancellation as sections 12–14. Removal of the regularization remains Open. No numerical zero positions or independent human review. Derived with ChatGPT. Consulted notes/elliptic_circle_zeta_transform.md (PR93), PR92 KUMMER_RELATIVE_CHARACTER_COST and KUMMER_ODD_SUPPORT_AVERAGE_CHEBOTAREV, and the literature below. This section gives an actual infinite-support analytic family, not another finite-level local identity or a proof of unregularized continuation.

### 16.1 Side inquiry: circle conjugation

The recurrence t_(n+1)=(2t_n-4)/t_n^2-t_(n-1) on the orbit admits the scaled conjugate v_n=sqrt(3)t_n, with v_(n+1)=6/v_n-12sqrt(3)/v_n^2-v_(n-1). The Cayley map V_n=(1+iv_n)/(1-iv_n)=(1+sqrt(-3)t_n)/(1-sqrt(-3)t_n) has absolute value one for real t_n and norm one from Q(sqrt(-3)) for rational t_n. Exceptional affine coordinates use the original projective elliptic orbit. The constant negative control norm from PR92's ROOT_PARITY_CONSTANT_CONTROL_NORM_TRANSLATION_2026-12-08 has G(t)=1323t^6+38416=49(28^2+27t^6) for v=1 in its homogeneous formula. This supplies another circle coordinate C_n=(28+3sqrt(-3)t_n^3)/(28-3sqrt(-3)t_n^3). The real cube root recovers t from the inverse Cayley coordinate, giving an exact conjugate algebraic second-order recurrence on its image. These are geometric norm-compatible changes of observable, not a proof that the relative Hecke quotient is the dynamical zeta of this recurrence. In particular no conclusion about orbit parity or the arithmetic tail follows from them.

### 16.2 Improve the uniform small-support constants

In section 13.2 the Rankin exponent 1/4 can be replaced by any fixed theta<1/2, theta>0. Indeed the high-power bound uses the convergent sum over prime powers l^j with j>=2 of l^(-j(1-theta)), and the inclusion-exclusion tail uses the convergent product with local sum sum_(k>=1) l^(k theta) min(l^-2,l^-k): the k=1 term is O(l^(-2+theta)), k=2 is O(l^(-2+2theta)), and k>=3 is O(l^(-3+3theta)). All are summable over l for theta<1/2. The same finite-index comparison and Chebotarev estimates apply with constants depending on theta.

Take T=D=X^(1/40), theta=2/5. The high-power and stopped-product errors of section 13.2 are respectively bounded by

    X T^(-theta) + sqrt(X) T^17 log^C X,
    X D^(-theta) + sqrt(X) (DT)^9 log^C X.

The powers in the GRH errors are 37/40 and 19/20, both below 99/100. Consequently section 13.3 holds with 99/100 in place of 399/400 uniformly over any set of primes <=T and arbitrary primary depths. Section 14.1 then bounds the absolute difference from adding any set of primes in (T,Y], with Y=X^(6/25), by

    X/T + sqrt(X) Y^2 log^C X = O(X^(99/100)),

since the exponents are 39/40 and 49/50. Thus for all real y with 1<=y<=X^beta, beta=6/25, the all-depth small-support prime sum satisfies

    Theta_y(X)=sum_(degree-one q,Nq<=X) v(q) a_(<=y)(q) log Nq
       << X^(1-delta),  delta=1/100,                            (16.1)

with a constant independent of y (and also for arbitrary subsets and depths at primes <=y). Here v(q)=psi(q)(1-chi(q)) and the fixed bad rational primes are omitted consistently. For y<T apply the refined section 13 directly to the smaller set. For all y, |Theta_y(X)|<< X by bounded coefficients and the elementary prime upper bound. These are conservative exponents, not an optimized boundary. No new arithmetic distribution input beyond sections 13–14 is used. In particular this does not treat the unregularized large-prime tail.

### 16.3 Exact first-failure Abel regularization

For each good degree-one prime ideal q, let lambda(q) be the least prime dividing the order of the class of Qbar in J(F_p)/<Pbar> if this class is nonzero, and infinity if it is zero. Then a_(<=y)(q)=1[lambda(q)>y]. For complex z with Re z>0 define

    a_z(q)=1-lambda(q)^(-z), with infinity^(-z)=0.

It equals 1 at every fully accessible point, and tends to 0 on each inaccessible point as positive real z tends down to zero. It involves all possible prime obstructions; there is no finite modulus cutoff in the definition. The exact Laplace/Mellin identity is

    a_z(q)=z integral_1^infty a_(<=y)(q) y^(-1-z) dy.             (16.2)

For lambda finite, integrate up to lambda; for infinity integrate to infinity. Complex powers use real logarithms. No statistical independence of primes or of failure events is assumed. For Re z>0 put

    Theta_z(X)=sum_(degree-one q,Nq<=X) v(q) a_z(q) log Nq.

There are only finitely many terms for each X, so 16.2 gives Theta_z(X)=z integral_1^infty Theta_y(X)y^(-1-z)dy. Splitting the integral at Y=X^beta and using 16.1 below Y and the elementary bound above Y proves

    |Theta_z(X)| << (|z|/Re z) [X^(1-delta)+X^(1-beta Re z)].    (16.3)

This bound is uniform on compact subsets of Re z>0. For real positive z the prefactor is exactly one. In particular every positive regularization parameter gives a power-saving signed arithmetic estimate involving the FULL infinite set of local tests. Unlike applying Chebotarev to an enormous lcm, the tail is suppressed by a built-in analytic weight. The estimate is conditional under the same GRH assumptions as 16.1.

Define the all-prime degree-one logarithmic derivative D(s,z)=sum_q v(q)a_z(q) log(Nq)(Nq)^(-s) for Re s>1 and Re z>0. Partial summation and 16.3 give the holomorphic integral

    D(s,z)=s integral_1^infty Theta_z(x) x^(-s-1) dx

on the joint open region

    Re z>0,  Re s>1-delta,  Re s>1-beta Re z.                  (16.4)

Joint holomorphy follows from dominated convergence on compact subsets (finite prime sums are entire in z on Re z>0, and the integral converges uniformly). The underlying Dirichlet series converges locally uniformly in this region via the same partial summation bound on its tails. Equivalently, the Abel integral of the fixed-cutoff derivatives D_y(s) converges there, with the interchange justified first on Re s>1 and then by uniform estimates, not by an unproved analytic limit at z=0.

For the full relative Euler logarithmic derivative apply the same definition of lambda to the class over each finite residue extension at a prime ideal and its Frobenius power. Outside the fixed ramified set chi(q)^k=1 cancels the even powers, and even residue degrees also cancel. The additional series beyond degree-one first powers is absolutely and locally uniformly convergent on Re s>1/3 and Re z>0, since |a_z|<=2 there. This gives the same region (16.4) for the full unramified normalized logarithmic derivative. Integrate in s and exponentiate, with the normalization obtained from the absolutely convergent Euler logarithm at Re s>1, to construct a nonvanishing holomorphic regularized relative zeta R(s,z) on this region. Each s-slice is a simply connected half-plane, and joint holomorphy follows by locally uniform integration (one can use the straight segment to a fixed real s0>1 within the convex slice). The fixed omitted factors are not claimed to satisfy a new global reflection equation.

### 16.4 Quantify the removal problem instead of assuming normality

For real z>0, the full prime series D(s,z) tends to D_acc(s) for Re s>1 by dominated convergence, including the absolutely convergent higher-power part. For any complex z with Re z>=0 on the initial half-plane the difference in the degree-one terms satisfies

    |D(s,z)-D_acc(s)| << |z| sum_p (log p)^2 p^(-Re s)
                     << |z|/(Re s-1)^2

for 1<Re s<=2. Here |1-exp(-z log lambda)|<=|z| log lambda when Re z>=0, and lambda<=#J(F_p)<<p by Hasse. Chebyshev and partial summation give the last inequality. The higher powers have a locally bounded difference O(|z|) near s=1 since the logarithm of the group order over the extended field is O(log of its norm).

For real 0<z<=1, (16.3) implies |D(1,z)|<<1+1/z, and the integral in s from 1 to a fixed s0>1 yields log R(1,z)=O(1+log(1/z)) in the real Euler normalization. Thus R(1,z) has at most polynomial growth or decay as z decreases, but need not have a finite nonzero limit. At s=1+h, h>0, the regularized bound and the comparison give schematically

    h|D_acc(1+h)| << h + h/(h+beta z) + z/h.

The last two quantities cannot both tend to zero by this estimate alone: the first would require z/h->infinity, the second z/h->0. This demonstrates exactly why the proven analytic wedge does not by itself establish even zero Abel residue of the unrestricted derivative. Holomorphy at all z>0 is not holomorphy at (s,z)=(1,0); no Hartogs or normal-family principle applies across that missing boundary without further bounds.

The precise next problem is to improve the signed first-failure tail in (16.2) beyond the trivial O(X) bound for y>X^beta, or equivalently control the family uniformly as z tends to zero on a fixed s-neighborhood of 1. For example a uniform power-saving estimate for Theta_y(X) for all y would give full continuation, while a uniform logarithmic saving O(X/log^(1+eta) X) in the large-y sector would give boundary convergence. This is weaker than asserting an unsigned Lang–Trotter density for every local condition, but no such signed estimate is proved here.

Literature checked: Jones–Pappalardi–Stevenhagen, Locally imprimitive points on elliptic curves, https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/locally-imprimitive-points-on-elliptic-curves/FBEB9EA77B0CBC3EF462666C911C7E8E, explicitly distinguishes the still largely open infinite splitting-condition problem for a marked elliptic generator from the multiplicative and cyclicity cases under GRH. Benoist–Perucca, Two variants of the Lang–Trotter conjecture on primitive points for elliptic curves, https://orbilu.uni.lu/handle/10993/64259 (published April 2026), also treats the distinct generator-order/exponent formulations. Neither gives the requisite uniform signed first-failure bound. The Abel family above exploits the specific all-level cancellation already proved and does not claim to resolve those conjectures. No numerical experiment, full CI, or independent human review; no main or PR83 change.


## 17. Diagonal boundary-layer reconstruction at z=0 (13 December 2026)

Status: new boundary reconstruction theorem and countermodel Proved, using the conditional signed small-support estimate of section 16 and the unconditional height bound of section 14. The actual diagonal vanishing is Open. No repeat of finite group calculations. Derived with ChatGPT; independent human review pending.

### 17.1 Signed scaling measures

Work with degree-one primes of F, fixed exceptional primes omitted. For h>0 write w(q)=psi(q)(1-chi(q)), p=Nq, and lambda(q) the least failed prime (infinity for accessible points). Define a finite signed measure on [0,infinity)^2 by

    nu_h = h sum_(lambda(q)<infinity) w(q) log p / p^(1+h)
                     delta_(h log p,h log lambda(q)).

Use coordinates u=h log p and v=h log lambda. Its total variation is bounded uniformly as h decreases, by the rational prime number theorem and the at most 12 degree-one ideals with |w|<=2. In fact every weak subsequential limit nu has total variation marginal in u bounded by 24 exp(-u) du: for each nonnegative continuous compactly supported test of u apply partial summation and the rational PNT to the positive majorant. This also gives tightness in u; since lambda<=#J(F_p)<<p, the support satisfies v<=u+O(h), giving tightness in v. No positivity of the signed measure is assumed. Standard weak compactness for bounded tight finite signed measures gives subsequences.

Assume the conditional estimate (16.1), with beta=6/25 and delta=1/100. Any weak limit nu is supported in

    beta u <= v <= (2/3)u.

For the lower bound, take a closed rectangle a<=u<=b, c<=v<=d with a>0, d<beta a. For p in [exp(a/h),exp(b/h)], the signed mass of points with lambda<=exp(d/h) has cumulative sum given by the difference of the unrestricted degree-one signed prime sum and the cutoff sum Theta_y, with y=exp(d/h). Both satisfy O(X^(1-delta)) uniformly for X in this interval, by (16.1), since y<=X^beta. Subtract the analogous lower cutoff at exp(c/h); partial summation against h p^(-1-h) shows that the weighted rectangle sum tends to zero exponentially in 1/h. The same bound applies with strict or nonstrict cutoffs (take a limit in the cutoff); the proof also handles c=0. Finite rectangle approximations to continuous functions supported strictly below beta u, with the uniformly bounded total variation, imply that nu vanishes there. At u=0 there is no limiting mass by the marginal bound. This excludes signed mass, not absolute mass of small failures.

For the upper bound, for every fixed eps>0, lambda>p^(2/3+eps) implies I_p>p^(2/3+eps), so section 14.3's height estimate gives O(X^(1-3eps)) log-weight in each dyadic range (X,2X]. After multiplication by h p^(-1-h) and summation it is O_eps(h), tending to zero even in absolute variation. The same proof with an additional factor exp(C v) works for any fixed C as h->0 because lambda<=Cp and the fixed power saving absorbs p^(Ch). Therefore every limit vanishes strictly above v=(2/3)u. The endpoints are not excluded.

### 17.2 Diagonal analytic normality

Define for c>=0

    F_h(c)=h D(1+h,ch),

where D is the degree-one regularized derivative of section 16, and at c=0 use the full-accessibility series on Re s>1. Let W_h=h sum_q w(q) log p/p^(1+h). The fixed-field relative prime sum has zero residue (or (16.1) with y=1), so W_h->0. The exact identity

    F_h(c)=W_h-integral exp(-c v) d nu_h(u,v)

also defines F_h for complex c wherever the series converges; for Re c>-1 it converges absolutely for every h>0. It extends, for any fixed compact subset of Re c>-3/2 and sufficiently small h, by the same absolutely convergent series split at lambda>p^(2/3+eps), choosing eps small enough that (2/3+eps) max(0,-Re c)<1 throughout the compact set. On the complementary primes exponential moments are bounded uniformly by the PNT; the high-lambda exceptional tail tends to zero uniformly by the weighted height estimate above. These estimates show that every weakly convergent nu_h subsequence yields locally uniform convergence of F_h on Re c>-3/2 to the holomorphic function

    F(c)=-integral exp(-c v) d nu(u,v).

Use truncation to compact u,v and uniform exponential tails to justify convergence, including complex parameters. Thus the rescaled boundary layer is a normal family on every compact subdomain as h tends to zero, unlike the original s,z family at (1,0). Higher prime powers contribute o(1) to these diagonal limits, by absolute convergence with a small negative Re z allowed for sufficiently small h, since lambda is bounded by a constant times the residue-field norm.

In particular a sufficient condition for zero Abel residue of the full unregularized derivative is that F_h(c)->0 at every c in any fixed set with an accumulation point in Re c>-3/2. Indeed every subsequential analytic limit then vanishes by the identity theorem, including at c=0. The condition is NOT implied by the bound O(1/(1+beta c)) from section 16.

### 17.3 Finite diagonal reconstruction with quantitative remainder

A second useful criterion requires only positive integer rays. For N>=1 define

    P_N(v)=1-(1-exp(-v))^N
          =sum_(j=1)^N (-1)^(j+1) binom(N,j) exp(-j v).

The exact diagonal identity gives

    F_h(0)-sum_(j=1)^N (-1)^(j+1) binom(N,j) F_h(j)
       = -integral (1-exp(-v))^N d nu_h,

because the binomial coefficients sum to 1 in this expression and W_h cancels. Along any subsequential limit the marginal bound and v<=2u/3 give

    |integral (1-exp(-v))^N d nu|
       <= 24 integral_0^infinity exp(-u)(1-exp(-2u/3))^N du
       = 36 B(3/2,N+1)
       = O(N^(-3/2)).

Here B is the beta function and the constants are uniform over subsequences. By tightness this bounds the limsup of the exact reconstruction error as h->0. Consequently

    limsup_(h->0) |F_h(0)|
      <= sum_(j=1)^N binom(N,j) limsup_(h->0)|F_h(j)| + O(N^(-3/2)).

In particular, if the signed analytic estimates can be improved to h D(1+h,jh)->0 separately for every positive integer j, zero Abel residue follows without a uniform bound in j or a power-saving bound on the entire rough prime sum. More precisely one can use the absolute value of the signed binomial combination rather than the sum of absolute values. This is a new finite-diagonal criterion for the boundary. It proves neither these diagonal limits nor analytic continuation across s=1; residue cancellation alone is weaker.

### 17.4 Sharpness obstruction: explicit prime-series countermodel

To test whether the existing small-support bounds, fixed-level cancellation and analytic wedge can force the missing diagonal estimate, construct an abstract example on actual rational primes (not the elliptic orbit). Enumerate primes p_1<p_2<... and assign coefficient +1 to even-indexed primes, -1 to odd-indexed primes. Declare the positive primes accessible, and at each negative prime set lambda to the largest prime <=p^(1/2), ignoring finitely many small primes. Bertrand's postulate ensures lambda is between constant multiples of p^(1/2). The total unmasked signed weighted sum is O(log X) by monotonicity of the logarithms in consecutive pairs (the sum of the disjoint pair gaps of log p is bounded by log X). The sum of positive prime log weights is asymptotic to X/2 by PNT.

For any cutoff y, the signed masked sum differs from the unmasked one only by removal of negative primes with lambda<=y; these satisfy p<<y^2. Hence uniformly for y<=X^(6/25), its magnitude is O(log X+y^2)=O(X^(12/25)+log X), stronger than (16.1). Every fixed finite set of primary masks removes only finitely many negative primes, so all finite-level signed residues vanish. The first-failure scale is <=p^(2/3), and higher prime powers can simply be absent. The regularized derivative is the unmasked signed series plus sum over negative primes of lambda^(-z) log p/p^s, and hence is holomorphic for Re s>max(0,1-Re z/2) for Re z>0 (the unmasked signed partial sums are O(log X)). Nevertheless its fully accessible derivative has Abel residue 1/2 by PNT. Its diagonal limits are explicitly F_h(c)->1/[2(1+c/2)] for fixed c>=0: lambda/p^(1/2) is bounded between positive constants, so lambda^(-ch) differs from p^(-ch/2) by a relative O_c(h), and the negative-prime log sum is X/2+o(X). The resulting boundary-layer function is nonzero at 0, although it decays to zero as c increases and every fixed positive z gives zero residue.

This is a logical counterexample to deducing the desired boundary result from the ESTIMATES alone, not to the elliptic arithmetic cancellation conjecture, and does not simulate the detailed finite Galois distributions. It explains why neither the analytic wedge nor diagonal normality by itself is a proof. Additional arithmetic information distinguishing the signed measure nu from this nonzero type is necessary.

### 17.5 Remaining target

The original uniform power-saving estimate would be sufficient for full holomorphic continuation. For the weaker intermediate target of zero Abel residue, the new exact reconstruction allows focusing on the signed binomial combinations of diagonal values h D(1+h,jh), then taking N large. No existing finite-level calculation needs repeating. A proof of their limiting vanishing (or of the vanishing of the limiting signed measure's total mass) remains missing. No numerical experiment or independent review; no change to main or PR83.


## 18. First-failure exponent: negligible smooth cofactor and fixed-observable angular reduction (13 December 2026)

Status: conditional power-saving reductions under the same finite-field Dedekind GRH as sections 13–17, unconditional group identities and height estimates. No full signed angular cancellation, zero Abel residue, or continuation at z=0. Derived with ChatGPT; independent human review pending. This section does not redo finite affine lift enumeration or assert a new primitive-point distribution theorem. The P-only quotient must be used for false positives, as distinguished in section 14.3. The previous bounded-cofactor result in PR92 KUMMER_JOINT_SUPPORT_BOUNDED_COFACTOR_REDUCTION_2026-12-02.md concerns the JOINT index; the following power-scale argument is for the P-only index.

### 18.1 Composite quotient-divisor bound for the P-only index

At a retained degree-one prime of F write C=J(F_p)/<Pbar> = Z/a x Z/b with a|b, I=ab and d=ord(Pbar). For any m>=2, use the P-only quotient tuple (f,[V_P]_f) of section 14.1, now with f:J[m]->Z/m surjective. There are m J_2(m) geometric tuples, J_2(m)=m^2 prod_(l|m)(1-l^-2). The full affine group acts transitively; the actual image has fixed finite index by section 13.1, hence the number of orbits is uniformly bounded. If m|b, there are at least phi(m) surjective homomorphisms C->Z/m, each giving m fixed tuples. This is true even if C is not cyclic. The converse is not needed for the bound.

The point fields have sum of relative degrees m J_2(m) and ramification in the fixed set and primes dividing m. The ordinary GRH weighted prime ideal theorem in these fields, divided by m phi(m), gives

    sum_(p<=X, m|b) log p
      <<_F X/[m phi(m)]
           + sqrt(X) [J_2(m)/phi(m)] log^C(2mX)
      <<_(F,xi) X m^(-2+xi)+sqrt(X) m^(1+xi) log^C(2mX)       (18.1)

for each fixed xi>0. Here p indexes degree-one ideals of F and primes dividing m are excluded. For the application m is a small power of the dyadic scale X, so those exclusions do not occur at p in (X,2X]. The final inequality uses J_2(m)/phi(m)=m prod_(l|m)(1+1/l) and elementary m/phi(m)<<_xi m^xi. GRH for the point fields follows from GRH for the enclosing Galois division field by Aramata-Brauer, or can be assumed directly. No signed estimate for composite moduli is claimed in (18.1).

### 18.2 Small invariant and the smooth cofactor are negligible on the power scale

Fix 0<epsilon<1/100 and work on X<p<=2X. Choose Y=X^(1/4-epsilon) (replacing X by p changes only bounded factors). We prove that, after discarding a set of total log-prime weight O_epsilon(X^(1-c_epsilon)) for some c_epsilon>0, the P-only index can be written

    I=c t, c<=X^epsilon, every prime factor of t>Y,
    Omega(t)<=2.                                              (18.2)

All constants may depend on the fixed field and epsilon; the assertion is for each fixed epsilon, not uniform as epsilon tends to zero.

First discard a>X^(epsilon/2). Since C is a quotient of a group of rank at most two, its smaller invariant a divides the smaller invariant of J(F_p) (e.g. compare the dimensions of every l-primary filtration), so J[a] is rational, p=1 mod a, and a^2|N_p. The rational a-torsion assertion is used only for p coprime to a, automatic since a<=sqrt(N_p)<<sqrt X. For X^(epsilon/2)<a<=X^(1/3), use complete splitting in F(J[a]) and the prime ideal theorem divided by its degree. Torsion openness gives degree >>_xi a^(4-xi); the root log-discriminant is O(log^C(2a)) from the fixed ramification support and the elementary different bound. Summing over all INTEGER moduli a in the displayed interval gives log-prime weight

    << X^(1-(3-xi)epsilon/2)+X^(5/6) log^C X.

For a>X^(1/3), a<<sqrt X, use the Hasse argument of section 14.2 for all integer a: N_p=j a^2, at most O(X/a^2) possible j, and at most O(sqrt X/a) candidate integers p in each Hasse interval satisfying p=1 mod a. Summing gives O(X^(5/6) log X) weighted cost. Thus a<=X^(epsilon/2) outside a power-saving exception. This argument handles the whole smaller invariant, including composite smooth a, not merely full rational torsion at a single prime.

Next discard primes p with a prime l|I in X^(epsilon/4)<l<=Y. Section 14.1 gives weighted cost

    << X^(1-epsilon/4)+X^(1-2epsilon) log^C X.

Let s be the part of b supported on primes <=Y. On the retained set it is supported entirely on primes <=X^(epsilon/4). If s>X^(epsilon/2), greedily multiply its prime factors with multiplicity until the product first exceeds X^(epsilon/2). This produces m|b in

    X^(epsilon/2)<m<=X^(3epsilon/4).

By (18.1), summing over every such integer m gives cost

    <<_xi X^(1-(1-xi)epsilon/2)
          + X^(1/2+(2+xi)3epsilon/4) log^C X.

Choose xi small fixed, e.g. 1/10. All exponents are below 1. Therefore s<=X^(epsilon/2). Since a<=X^(epsilon/2)<Y, a divides s; taking c=a s and t=b/s proves the cofactor statement. Finally discard I>X^(2/3+epsilon) by section 14.3's rank-one height bound O(X^(1-3epsilon)). Because Y^3>X^(2/3+epsilon) for epsilon<1/48, t has at most two prime factors with multiplicity. This proves (18.2). Replacing X by p in the cofactor and rough-threshold exponents is harmless with an arbitrarily small fixed slack; one may run the proof with slightly smaller epsilon for the cofactor and slightly larger margin for the threshold, or keep the exact dyadic convention.

In particular the exponent log c/log p is at most epsilon+o(1) off a power-saving set. This is a power-scale cofactor result, not tightness at a fixed bounded cofactor. Since epsilon is arbitrary, c has no positive limiting logarithmic exponent in the scaled boundary-layer measure of section 17.

### 18.3 Improve the limiting angular interval and separate its upper sector

Use alpha=log lambda/log p for inaccessible points. The lower support boundary of section 17.1 can be improved from 6/25 to 1/4 by applying section 14.1 with any fixed beta<1/4 in place of 6/25; it gives a power-saving signed cutoff sum uniformly for y<=X^beta (combine with 13.3 or 16.1). The same rectangle argument then excludes every v<u/4. The rank-one height bound still gives v<=2u/3. Thus every signed subsequential limit has angular support in [1/4,2/3], with endpoints not excluded.

On the retained set (18.2), if t=l^2 then the only possible rough first failure is l and its exponent is <=1/3+epsilon/2+o(1). If t=l r with distinct primes and BOTH primary tests fail, the first failure is min(l,r), again with exponent <=1/3+epsilon/2+o(1). If exactly one fails, its exponent can be larger, but is <=5/12+2epsilon+o(1), since the other prime exceeds Y and I<=X^(2/3+epsilon). Consequently above any fixed angular threshold alpha>5/12+margin, for epsilon small enough only a single rough factor t=l to the first power remains. On that stratum, if all small tests pass and the rough test fails,

    alpha = log l/log p
          = log I/log p + O(epsilon)
          = 1-log d/log p + O(epsilon)                         (18.3)

by Hasse. The distinction between I and R matters for whether the test fails.

Above 1/2 with any fixed positive margin, the failure is automatic if the unique rough prime is that large: if the test passed then l|R, where R=[J(F_p):<Pbar,Qbar>]. The rank-two height bound discards R>X^(1/2+eta) with weighted cost O(X^(1-2eta)) for any fixed eta>0. Choose eta smaller than the margin. Hence on this upper angular sector the only surviving Q-dependent condition is that all smaller primary tests pass; the large-prime statistic is a function of P alone. This is stronger than the earlier statement about high-I subtraction because we now also have (18.3) and a way to freeze the small mask.

### 18.4 Freeze the small-primary observable at fixed level, uniformly for the angular limit

Fix beta<1/4 (e.g. beta=1/4-epsilon) and L>=2. Compare the all-depth mask a_(<=X^beta) with a_(<=L) on X<p<=2X, using X^beta as the small/rough threshold. A discrepancy requires a prime l|I with L<l<=X^beta. By 14.1 its log-weight is

    << X/L + X^(1/2+2beta) log^C X.                             (18.4)

This upper bound is unsigned, independent of Q, and holds after multiplying by any other bounded function, including a normalized first-failure exponent test. If the moving threshold is p^beta rather than X^beta use (2X)^beta in the upper bound. For the Abel-scaled signed measure, multiply each dyadic bound by O(h X^(-1-h)) and sum dyadically. The first term is O(1/L) uniformly as h decreases; the second is O_beta(h) for fixed beta<1/4. Initial bounded p ranges contribute O(h). This proves that the growing small-primary mask can be replaced by a fixed finite set of primes at error O(1/L) in every bounded angular statistic. Crucially this does NOT assert a small probability of primes exceeding X^beta: that tail is retained in the observable.

For any fixed L, truncate primary depths at k_l for each l<=L and let m=prod_(l<=L) l^k_l. A difference between a_(<=L) and a_m requires l^(k_l+1)|N_p for some l<=L. The determinant divisibility probability estimate of section 13.1 and fixed-level Chebotarev give upper limiting weighted density O(sum_(l<=L) l^(-k_l-1)), with fixed degree and modulus at each step. Partial summation gives the same bound for the limsup Abel-scaled absolute mass. Thus one may first choose L large and then k_l sufficiently large to make this error as small as desired. All moduli used for the remaining finite observable are now FIXED, independent of p and h.

### 18.5 Exact high-angular target in terms of a fixed-level observable and a P-only statistic

For a continuous test phi compactly supported in (1/2,infinity), put alpha_P(p)=log P^+(I_p)/log p, where P^+(1)=1 and P^+ denotes the largest prime factor. Let

    U_h(phi)= integral phi(v/u) d nu_h(u,v),

with the sum interpretation from section 17, so no ambiguity at u=0. Choose a positive margin eta with supp(phi) contained in [1/2+2eta,infinity), and beta sufficiently close to 1/4 from below. If alpha_P lies in the support, then outside the power-saving exceptional sets of section 14 there is a unique rough prime and it occurs once: any second rough prime would force I>p^(1/2+2eta+beta)>p^(2/3+epsilon) with epsilon sufficiently small. The rough prime necessarily fails by the rank-two height argument above. The first failure is this prime iff all small primary tests pass. Conversely, a first failure in supp(phi) is necessarily this largest prime, since two rough factors cannot include any prime >p^(1/2+2eta). Thus on this retained set the angular statistic is exactly the product of the small-primary mask and phi(alpha_P), including when phi is zero. All discarded power-saving sets give o(1) in the Abel normalization by dyadic summation. Using 18.4 and the fixed-depth truncation,

    limsup_(h->0) | U_h(phi)
       - h sum_q w(q) a_m(q) phi(alpha_P(p)) log p / p^(1+h) |
        << ||phi||_infty [1/L + sum_(l<=L) l^(-k_l-1)].         (18.5)

Here w=psi(1-chi), p=Nq, and the degree-one prime sum uses the usual fixed bad-prime omission. The finite mask a_m is evaluated arithmetically, with finitely many primes dividing m irrelevant to the limit. By (18.3) one can equivalently use the exponent 1-log d/log p in place of alpha_P on the unique-rough-prime population, with error controlled by the modulus of continuity of phi at O(epsilon), letting epsilon decrease after the prime limit. Do not replace alpha_P by the order exponent on arbitrary two-factor indices: a two-factor index can have large total exponent but no prime factor exceeding 1/2.

Equation (18.5) is a reduction to a fixed finite Galois observable of mean zero times a P-only large-index-prime statistic. It no longer requires estimating a product of arbitrarily many growing-modulus masks. If one proves asymptotic signed decorrelation of that fixed observable from alpha_P on this upper sector, its entire angular measure vanishes. Such decorrelation is NOT implied by finite-level independence of psi from the P division fields: alpha_P depends on a moving prime divisor of the index, not a fixed finite quotient. At lower angles the two-factor configurations and genuine joint-index tests remain.

Literature check this turn: Gupta and Murty, Primitive points on elliptic curves (https://mast.queensu.ca/~murty/Gupta-Murty2.pdf), treats the rank-one CM case under GRH and uses higher-rank hypotheses for non-CM results; Akbary-Ghioca-Murty, Reductions of points on elliptic curves (https://personal.math.ubc.ca/~dghioca/papers/lt_revision.pdf), gives subgroup-size results under rank hypotheses. The exponent of the full finite group is not the order of the marked P (Duke, Almost all reductions modulo p of an elliptic curve have a large exponent, https://www.numdam.org/articles/10.1016/j.crma.2003.10.006/). No theorem found in these sources that proves the new signed rank-one target. The prior finite-level calculations have not been repeated; no numerical experiment or full CI. No changes to main or PR83.

### 18.6 Scope and next step

The lower angular boundary is 1/4 in the limiting measure, the smooth cofactor is negligible on the power scale, and all angles above 1/2 reduce to the finite-observable P-only statistic (18.5). The exact target is a signed distribution theorem for log P^+(I_p)/log p with a fixed finite Galois weight; below 1/2 the joint index remains necessary. Neither the high-angle signed distribution nor its lower-angle counterpart is proved here. This is new arithmetic reduction, not a proof of the diagonal limits or the unregularized Abel residue.


## 19. Complementary split-prime conjugation and exact parity-count target (15 December 2026)

Status: algebraic identities and finite-level mean cancellation Proved using section 12; unrestricted arithmetic transfer and efficient extraction of orbit prime-count parities Open. Derived with ChatGPT, independent review pending. Continues the control comparison in notes/elliptic_circle_zeta_transform.md sections 7–8. No repeated finite-prime or lift calculation.

### 19.1 The complementary product, with its necessary even-power correction

Keep the degree-12 point field F, quadratic characters psi for gamma and chi for -3. All Euler products in this section omit the fixed bad primes and, for finite division levels, primes dividing the modulus. Put

    R_- = L_F(s,psi)/L_F(s,psi chi),
    R_+ = L_F(s,psi)L_F(s,psi chi)/zeta_F(2s).

For an unramified prime ideal and x=Nq^(-s), direct multiplication gives
    R_- local = (1+psi*x)/(1-psi*x) if chi=-1, otherwise 1;
    R_+ local = (1+psi*x)/(1-psi*x) if chi=+1, otherwise 1.
Indeed the product of the two Hecke factors has even-power terms, including at inert primes, which are exactly removed by multiplication by 1-x^2. Equivalently, for M=F(sqrt(-3)), Artin induction gives L_M(s,psi restricted to M)=L_F(s,psi)L_F(s,psi chi); the split-prime conjugation is a quadratic base change followed by the even-power correction. This is not a second arbitrary quadratic twist. The two channels have disjoint prime-ideal support in their Euler logarithms and R_+ R_-=L_F(s,psi)^2/zeta_F(2s). Both are regular and nonzero at s=1 for this fixed field. No reflection equation asserted for the corrected product.

At finite joint division level m, set v_+(g)=a_m(g) psi(g)(1+chi(g)). The character-flipping automorphism in section 12 fixes a_m and chi and negates psi, so its Haar average is zero exactly at every m, just as for v_-. The finite rational class-function realization in section 9.2 applies. To remove the even powers from the v_+ logarithmic derivative D_v(s)=sum_(q,k>=1) v(Frob_q^k) log Nq (Nq)^(-ks), use
    D_(+,odd)(s)=D_(v_+)(s)-D_(v_+ composed with square)(2s).
The second class function is 2 a_m(g^2). It is again rational and constant on generators of cyclic subgroups. It is NOT in general the unmasked zeta correction at 2s. For m=1 it gives precisely the logarithmic derivative of the denominator zeta_F(2s). At the Euler-logarithm level the second log series is subtracted with coefficient 1/2. This gives exact complementary support on prime ideals and odd powers. Degree-one rational-prime coefficients are
    B_(m,+)(p)=4*1[p=1 mod3] sum_(t: D(t)=0, delta(t) nonzero square) (gamma(t)/p)*a_m(p,Q).
Unlike the inert channel, higher residue degrees f even can survive in this split channel, and the error beyond degree-one first powers is only guaranteed absolutely convergent for Re s>1/2, not 1/3. This does not affect continuation near 1. The small-support sieve of sections 13 and 16 uses only a bounded class weight with zero mean after every finite mask and therefore applies unchanged to v_+. Its fixed-support infinite-depth continuation and all-prime Abel regularization also follow under the same GRH assumptions, with the higher-degree correction just stated. No new bound on the moving cyclic tail, and no claim that the two arithmetic tails cancel.

### 19.2 What must be counted to recover the actual orbit sign

At a good discriminant hit on the nP branch, let chi=(-3/p), psi=(gamma/p)=(-6t/p). For each channel sign c in {+1,-1}, let T_c count ALL distinct discriminant primes with chi=c and A_c be the sum of psi over those distinct primes. Then the number of eligible primes in that channel is (T_c+A_c)/2. In particular its sign is determined by T_c+A_c modulo FOUR, not just the sign of an ordinary quadratic character product. The Hecke weight psi(1+c chi) measures signed prime incidence, not the individual orbit's count by itself. The exact eligible channel indicator is (1+psi)(1+c chi)/4. The unsigned channel cannot be discarded without justification. This distinguishes the user's sign-only computational objective from spectral cancellation.

Here is an exact algebraic ideal-count realization on the pencil, without keeping the large sextic as the only representation. To avoid the two ordinate signs, use the sextic root field K=Q(theta), D(theta)=0, rather than F. Omit S={2,3,23}. Let a be the radical of the principal ideal (u-v theta) outside S (equivalently its finite prime support). At every good rational discriminant prime there is exactly one prime of K dividing this ideal, of residue degree one, by monogenic reduction away from the discriminant of D, with v a unit. The quadratic characters of the ideal are chi and psi. Put K_psi=K(sqrt(gamma)), K_chi=K(sqrt(-3)), B=K(sqrt(gamma),sqrt(-3)); both squareclasses independent since they are already independent in F by section 2 (or the finite witnesses of the relative construction). The extensions are unramified outside S by the resultant and discriminant bounds. For a field L above K let r_L be the number of DISTINCT prime ideals dividing a O_L, outside S, with r=r_K.

Each prime of a with both characters positive contributes 4 to r_B, every other prime contributes 2 (nonidentity Frobenius in a biquadratic group has order 2). Each prime with psi=+1 contributes 2 to r_(K_psi), otherwise 1. Consequently the exact channel counts are

    c_+ = (r_B-2r)/2,
    c_- = r_(K_psi)-r-c_+.

Thus the split channel's sign is (-1)^((r_B-2r)/2), and the inert channel's sign is (-1)^(r_(K_psi)-r-(r_B-2r)/2). These identities use radicals, not valuation parities; arbitrary positive multiplicities are allowed. The local factor at 23, omitted from the ideal formula, is handled separately by F.28, together with f_n. The ideal-count representation does not prove an efficient way to obtain the counts modulo 4 without factoring or equivalent arithmetic information. It gives a precise target for a compressed recurrence or a parity oracle, rather than asserting a new small rational representative or a factorization-free algorithm. In particular fixed norm membership alone cannot distinguish the completely split primes, by the earlier principal-ideal perturbation obstruction in PR92 JOINT_BRIDGE_RAY_CLASS_NORM_OBSTRUCTION.

### 19.3 Next computational objective

The control-inspired decomposition now has both exact analytic channels and their exact orbit-level count targets. An efficient sign-only algorithm must obtain the three ideal counts r_K, r_(K_psi), r_B to the required modular precision, or equivalent separate eligible parity certificates, without reconstructing every prime divisor of the sextic. No such algorithm is proved here. The new identities do not remove the existing infinite-level arithmetic transfer gap. No new numerical experiment or full CI; no main or PR83 change.


## 20. Semiprime channel certificates without splitting the cofactor (15 December 2026)

Status: exact certificate theorem and executed factorization-free two-channel replays for 4P and 4P+T; no new complete large orbit root number. General efficient extraction Open. Independent human review pending. Derived with ChatGPT. Continues section 19 and notes/elliptic_circle_zeta_transform.md section 7. Consulted PR92 specialized genus-rank, independent-K genus, and cell-cofactor notes: these retain prime-support input and are not independently factorization-free algorithms.

### 20.1 One quadratic-residuosity query after two Jacobi symbols

Suppose C is a certified squarefree product of exactly two primes, coprime to 6K_n, and K_n is the shared eligibility numerator of the half-height recurrence. Put J_chi=Jacobi(-3,C), J_psi=Jacobi(K_n,C). Let c_plus,c_minus count the eligible primes (psi=+1) with chi=+1 and -1, respectively. The exact parities are as follows:
    J_chi J_psi   query: square mod C?   yes       no
       +     +        none               00        00
       -     +        K_n                11        00
       +     -        -3                 10        01
       -     -        -3 K_n             10        01
Proof: in the first case both factors have identical signatures, so every channel count is even. In the second they have opposite chi but identical psi; both are eligible iff K_n is square modulo C. In the third their psi are opposite but chi identical; the eligible prime has the common chi, identified by squareness of -3. In the fourth both signs are opposite; chi*psi is constant, positive precisely when the eligible prime is in the split channel. The CRT equates global squareness to local squareness at both factors. Python exhaustive enumeration of all ten unordered pairs from the four signatures passed. Thus a certified semiprime requires at most one additional decision, not three independent ideal counts. The total sign is simply J_psi, as in the earlier cofactor lemma. This is not a general polynomial-time algorithm for quadratic residuosity of composites.

To certify the semiprime hypothesis without splitting C, completely rule out primes <=floor(cuberoot(C)), show compositeness (e.g. a Fermat witness coprime to C), and verify C is not an integer square. Then C has exactly two distinct prime factors counting multiplicity. The lower-bound sieve can be expensive; no claim it scales to the 90-digit unresolved cofactor.

### 20.2 Small-multiplier norm witness

For a nonzero query d, an integer congruence a²=d b² mod C with gcd(b,C)=1 proves the positive answer without revealing factors. For negative squarefree d and squarefree C coprime to 2d, such witnesses can be sought via small-multiplier norm equations. If d is square at every prime of C, choose one degree-one prime ideal above each divisor of C in Q(sqrt(d)), and multiply them to obtain an integral ideal of norm C. By the imaginary-quadratic Minkowski bound its inverse class contains an integral ideal of norm k <= (2/pi)*sqrt(|Delta|). If the least prime factor of C exceeds that bound, gcd(k,C)=1. Their product is principal, generated by an algebraic integer of norm kC. Writing it in the integral basis gives A²-d B²=4kC (or a²-d b²=kC when the ring of integers is Z[sqrt(d)]). No p|C can divide the coefficient B (or b), since then it also divides A and would force p²|4kC. Conversely, any such integral norm witness with invertible B directly certifies squareness mod C. The proof is an existence bound for a certificate, not a fast search theorem. For d=-3, the field has class number one and k=1 suffices without any additional restriction. An exhaustive absence test for A²+3B²=4C with A,B of the same parity then certifies nonresiduosity. For positive d one may still verify a modular square-root witness, but the finite imaginary-quadratic norm-search bound just stated does not apply.

### 20.3 Independently executed two-channel replay without supplying the archived factors

Using Python Fraction, reconstruct r_4=31/20 and the two t parameters, compute the prime-to-6 absolute sextics C and K_n=180642. Sieve all primes up to floor(cuberoot(C))+1 using sympy.primerange, verify NONE divides C. Base 2 is coprime and a Fermat witness in both cases. Neither C is a square.

    branch  C                    sieve bound   2^(C-1) mod C       J_chi J_psi
    nP      641724362823772639    862548        196826669664127731     +     -
    nP+T    8252146034155787      202080        5267374884936700       -     -

For nP the single required test is -3. Exhaustively exclude A²+3B²=4C, 0<=B<=925004045, using the CRT of moduli 64,5,7,11,13,17,19. At each modulus retain all B residues for which 4C-3B² is a square residue (including zero). The combined modulus is 103463360, with 1632960 admissible residues, and 14599341 actual B values in range tested. Integer square roots were obtained from a floating estimate corrected by integer inequalities; all relevant products fit uint64. No witness. Since the Eisenstein ring is norm-Euclidean and all split primes have degree-one principal ideals, this certifies that -3 is not square modulo C. Therefore channel parities are (0,1).

For nP+T the query -3K_n=-541926=-9*60214 has a positive witness, discovered by searching k=1..313 in a²+60214 b²=kC with modular-square sieving. The exact result is

    411066415²+60214*4419548²=163*8252146034155787,
    gcd(4419548,C)=gcd(163,C)=1,
    z=3*411066415/4419548 mod C=705292683626666,
    z² mod C=8252146033613861=-3K_n mod C.

The squarefree negative radicand -60214 has discriminant -240856; the imaginary Minkowski bound is <313. The norm search output was independently checked by integer arithmetic in Python. Thus channel parities are (1,0). Both normalized higher-prime products equal -1, with opposite contributing channels. No input of either actual prime factor was used for the certificate; the results agree with the previously archived full-factor signs. This is independent verification on two known indices, NOT two newly determined orbit root numbers. The translated branch's f factor is separate.

Actual executed C++17 algorithms: for the absence test start with residues {0}, modulus M=1; for each q in (64,5,7,11,13,17,19), expand each r to r+j*M for 0<=j<q and keep exactly those where 4C-3(r+j*M)^2 is a square residue mod q, then replace M by M*q. Iterate b=r+i*M within the nonnegative bound, test exact squarehood and matching parity. For the positive search reject k if at any q in (64,63,65,11,17,23) no b residue makes kC-60214b² a square; loop through b<=floor(sqrt(kC/60214)), filter square residues mod 64,63,65, test exact squarehood and gcd. Positive witness independently verified, so floating-point search bounds are not a proof dependency there. The certificate for the negative case used corrected exact integer bounds and square tests. Code logic and all numeric values archived here.

### 20.4 Bounded attempt at new orbit values

Ran SymPy factorint(limit=10000) plus ECM B1=1000, B2=10000, max_curve=30, seed=67, on the unresolved archived 10P, 11P, 12P+T and new indices through 16 on both branches (excluding complete archive entries); no new complete signs. No split found in the 10P and 11P residuals. At 12P+T obtained factor 811 with exponent one and characters (chi,psi)=(+,+), leaving a 159-digit composite residual. At later indices extracted 2131 at 13P (ineligible), 23 at 13P+T (ineligible), 11660263 at 14P+T (split eligible), 92009 at 15P (ineligible), 1289 at 15P+T (inert eligible), 83 and 149 at 16P (inert eligible), 34589 at 16P (ineligible), 1811 at 16P+T (ineligible), 7590733 at 16P+T (split eligible), all exponent one. Recomputed divisibility, valuations and characters directly from exact Fraction orbit values, with all listed small primes below 2^64. The residuals are composite and no semiprime certificates have been established for them. Do not infer full root signs from these extracted factors. No assertion that each small factor is new to every branch of the repository. No full CI or independent human review. No main or PR83 change.

### 20.5 Next objective

Obtain scalable certificates of residual prime-count parity and, where needed, a single norm/residuosity bit. The two-channel table eliminates repeated ideal-count computations in the semiprime case, but certifying the factor count and finding or excluding a modular norm witness remain costly for hundreds of digits. The proof neither resolves general quadratic residuosity nor guarantees a new exact orbit value at every step. No analytic transfer conclusion.


## 21. Recursive extraction of forced squares and low-discriminant norm witnesses (15 December 2026)

Status: exact two-branch square-class reduction, conditional-on-a-root lattice certificate algorithm, and bounded-formula obstruction Proved; exact finite replay PASS. Discovery of the remaining unknown modular root and scalable cofactor parity certification Open. Derived with ChatGPT; independent human review pending. Continues section 20 and the half-height recurrence in notes/elliptic_circle_zeta_transform.md. Consulted PR92 SECOND_REVERSE_NORM_CONGRUENT_TWIST_2026-12-06.md, ROOT_PARITY_RING_NORM_LIFTING_2026-12-06.md and ROOT_PARITY_NORM_TRANSLATION_RECURRENCE_SIEVE_2026-12-08.md. No repeated factorization experiment.

### 21.1 Universal removal of a known square factor, at every power of every good hit

Let r=a/b be the signed half-height coordinate, s the next coordinate, u=b²-a², w=2b²-a², K_n=2uw. Here a,b are primitive integers. Put x=r² and obtain the actual ordinate directly from consecutive coordinates:
    y=[x(x²-2x+2)+1-(x-1)²(s²+x-1)]/2.
This is the rearranged chord addition formula for Q+P, including n=1 by direct substitution. On the translated branch the coordinates are z=2/x, Y=-2y/x²; on the original they are z=x,Y=y. Set t=1-z. The archived reverse discriminant identity, independently checked in section 21.4, is
    -3z D(t)=(9tY)²-3(z-2)[z²(z-2)]².
For C any positive divisor of the prime-to-6 part of the corresponding homogeneous sextic (one may also omit 23), all denominators in these expressions are units modulo C. Indeed a,b,u,w are units at every good hit: the possible exceptional x coordinates 0,1,2, or poles give D(1),D(0),D(-1) or the nonzero leading coefficient, and these are units at p>=5. The same applies to the translated branch. Define q=9tY/[z²(z-2)] mod C. The identity implies q²=3(z-2) mod C, including arbitrary positive valuations, because it is an exact rational identity with unit denominators at the hits.

On nP set k=b q. Then k²=-3w mod C and
    K_n = (-6u)(k/3)² mod C,
    -3K_n = (2u) k² mod C.
On nP+T set k=a q. Then k²=6u mod C and
    K_n = (3w)(k/3)² mod C,
    -3K_n = (-w) k² mod C.
All displayed square factors are invertible. Hence for the three semiprime queries of section 20, the exact replacement radicands are
    query       original    translated
    chi         -3          -3
    psi         -6u         3w
    chi*psi     2u          -w.
This supplies the known square root recursively from two consecutive half-height coordinates and elementary modular operations, without any factorization or unknown residuosity test. The unknown square root is that of the REPLACEMENT radicand. Its existence is exactly equivalent to that of the former query. It is not proved by the forced square identity itself.

If H=max(|a|,b), the replacement variable radicands are O(H²), whereas K_n=O(H⁴); the bound for the discriminant of the corresponding quadratic field improves from O(H⁴) to O(H²) (after squarefree reduction it may be smaller still). For the positive-discriminant real cases use a real quadratic lattice norm, not the imaginary-only exhaustive Minkowski search of section 20.2. No assumption about the sign of t is needed for the modular identities.

### 21.2 Construct a small multiplier directly from a modular root, without searching multipliers

Let d be a nonsquare nonzero integer, C>1 coprime to d, and suppose s0²=d mod C. Form the rank-two lattice
    L={(A,B) in Z²:A=s0 B mod C}.
Its determinant is C. In the weighted positive metric A²+|d|B² the determinant of the rescaled lattice is C sqrt(|d|). Exact Gauss reduction in this metric produces a shortest nonzero vector with
    A²+|d|B² <= (2/sqrt(3)) C sqrt(|d|).
Its signed norm is A²-d B²=kC, with
    0<|k| <= (2/sqrt(3)) sqrt(|d|).
Nonzero follows from nonsquare d. This bound holds for positive and negative d and does not require constructing the quadratic maximal order, class group, fundamental unit, or enumerating multipliers. If gcd(B,C)=1, the resulting identity is a complete compact norm certificate. If gcd(B,C) is proper and >1 it instead yields a nontrivial factor (useful partial-factor progress). If gcd(B,C)=C then both coordinates are multiples of C; the lower bound C² min(1,|d|)=C² contradicts the displayed short-vector bound when C>(2/sqrt(3))sqrt(|d|). Thus for large C compared to sqrt(|d|), the algorithm always supplies either a compact certificate or a proper divisor. This is polynomial-time lattice reduction given the root, not a method for finding a root of an arbitrary composite. Norm coordinates have upper bounds |A| << sqrt(C)|d|^(1/4), |B| << sqrt(C)|d|^(-1/4).

At 4P+T, r=31/20, u=-561,w=-161, K_n=180642, C=8252146034155787. The chi*psi query becomes d=161 rather than -541926. The recursively obtained forced root k=7275842966226869 modulo C has k²=6u mod C. Transport the independently archived section 20 root 705292683626666 for -3K_n by division by k, giving s0=2294859731102645, s0²=161 mod C. Exact weighted Gauss reduction from basis (C,0),(s0,1) yields the compact norm identity
    290690805² - 161*10714817² = 8*8252146034155787.
gcd(10714817,C)=1. The certificate uses multiplier 8 rather than the previous 163 in the -60214 field. This is a new certificate derived from the OLD positive modular root; it is not an independent discovery of that unknown root. No factor of C supplied. The improvement is radicand reduction and direct lattice construction of a small multiplier.

### 21.3 Why no fixed rational-expression witness generator can solve the remaining bit

This is a bounded-complexity limitation, not a general impossibility of a new recursive arithmetic state.

Write R for the indeterminate half-height coordinate, c²=R^4-2R²+2, which is the function field of the signed consecutive-coordinate invariant (c=(R²-1)s+R). The two discriminant polynomials, before harmless powers of 2 are stripped, are
    H_+(R)=h(R²),
    H_-(R)=R^12 h(2/R²),
    h(X)=X^6-6X^5-15X^4+100X³-189X²+162X-54.
Both degree-12 polynomials are irreducible over Q by exact SymPy factorization. H_-=-54R^12+324R^10-756R^8+800R^6-240R^4-192R²+64. At a simple root R=2 mod7 of EACH H, the quartic value is 3 mod7, a nonsquare. Hence the quartic is nonsquare in Q[R]/(H) for either branch, by Hensel and the degree-one completion. The corresponding residue fields after adjoining c have degree 24.

The three reduced query radicands as functions of R are -3, -6(1-R²), 2(1-R²) on the original and -3, 3(2-R²), R²-2 on the translated branch. The following exact modular witnesses prove that each is nonsquare in its degree-24 residue field. In each row R is a simple root of the appropriate H, the quartic value q is a nonzero square, and d is a nonsquare (all mod p):
    branch    query       p    R     q     d
    original  chi        83   36    11    80
    original  psi        113  34    61    37
    original  chi*psi    83   36    11    66
    translated chi       83   24    37    80
    translated psi       83   30    31    45
    translated chi*psi   83   24    37    76
Thus none of these missing roots is an algebraic rational function of the existing two-dimensional recurrence state on the discriminant divisor. This extends the earlier function-field norm obstruction to the signed half-height orbit cover and all three queries.

More quantitatively take polynomial expressions A(R,c),B(R,c) of any FIXED bounded degrees with integer coefficient absolute values <=M (M>=1), reducing powers of c by its quartic. Suppose their evaluation gives A²=d(R)B² mod C and B is a unit mod C, for C>1 a divisor of the good discriminant integer, with all evaluation denominators units. Multiplying by the rational denominator b as necessary converts an integer-radicand witness into the corresponding d(R) witness; the bound here concerns coefficients of these rational-function expressions, not their evaluated rational heights.

Put G=A²-d(R)B², and take its quadratic norm G(R,c)G(R,-c)=N(R) in Z[R]. The norm vanishes mod C at r. Since d is nonsquare in the degree-24 residue field, G cannot vanish there unless A and B both vanish there. In the latter case the two coefficients of B in the basis 1,c are divisible over Q[R] by H, so B evaluates to zero mod C (clear only powers of the leading coefficient of H, a unit at all retained primes). This contradicts B being a unit. Therefore Res(H,N) is a NONZERO integer. The resultant Bezout identity and H(r)=N(r)=0 mod C imply
    C | Res(H,N).
The degree of N is bounded, and its coefficients are O(M^4) with constant depending only on the fixed degree bounds and query. The resultant is homogeneous of degree deg H=12 in the coefficients of N. Consequently
    C <= const * M^48.
For expressions involving R alone, take G directly, obtaining C <= const * M^24. The statements include varying coefficient choices and a finite library of fixed rational expressions after clearing denominators, provided the denominators used in the certificate are units. In particular a fixed finite library has a uniform bound on the cofactors on which it can certify a missing root. Even variable bounded-degree expressions must have log M >= (log C)/48-O(1). For C comparable on a logarithmic scale to the full discriminant H(a,b)^12, this means coefficient height of order at least a quarter of the half-height coordinate's log size (half for one-variable expressions). This does not rule out a genuine additional arithmetic recurrence with growing coefficients or unbounded complexity, selective cofactor extraction, or other algorithms. Nor does it forbid generating witnesses on bounded support or propagating known roots. It shows why the existing two rational coordinates cannot simply be substituted into a fixed rational formula to obtain the missing norm certificate on arbitrarily large new cofactors.

### 21.4 Executed checks

Python 3 Fraction and SymPy: both H irreducibility tests; exact modular search for the quartic and six query witnesses with nonzero derivatives and Euler tests; reconstruct r,s and ordinates through n=20 on both branches, verify forced-root square congruences and all radicand transport identities modulo the entire prime-to-{2,3,23} discriminant value, without factoring it; transport and exact weighted lattice reduction of the section 20 witness at 4P+T. All checks passed. For n=1 no certificate is needed when the good part equals 1. Actual outputs:
    H irreducible [True, True]
    Hminus -54*X**12 + 324*X**10 - 756*X**8 + 800*X**6 - 240*X**4 - 192*X**2 + 64
    original quartic (7,2,3); chi (83,36,11,80); chi*psi (83,36,11,66); psi (113,34,61,37)
    translated quartic (7,2,3); chi (83,24,37,80); chi*psi (83,24,37,76); psi (83,30,31,45)
    n4 translated 8252146034155787 K 180642 d 161 forcedroot 7275842966226869 newroot 2294859731102645
    reduced norm -290690805 10714817 8 gcd 1
    20 both branch checks PASS

The next target is the additional arithmetic state that finds or certifies the unknown root of the smaller radicand, or computes its requisite parity without this root. No new complete orbit root number, no full CI or independent human review. No main or PR83 change.


## 22. Integer bilinear norm state, exact multiplicative differences, and divisor-index blocks (15 December 2026)

Status: exact integer recurrences, endpoint identities, divisibility and primitive-block decomposition Proved; Python replay through 121 PASS. This constructs a factorization-free multiplicative state for the radicands, NOT the missing independent modular-residuosity bit. Generically finite translation-invariant radical cover obstruction Proved. No new complete root numbers or claim of efficient general quadratic residuosity. Derived with ChatGPT; independent human review pending. Consulted PR92 ROOT_PARITY_ADDITION_NORM_SEPARATION_2026-12-06, ELLIPTIC_INVARIANT_SQUARECLASS_NO_GO_2026-12-06, SECOND_REVERSE_NORM_CONGRUENT_TWIST_2026-12-06. The new positive identity concerns the smaller radicands on BOTH branches and a reusable integer factorization by index, not the earlier no-go for products of discriminant sextics.

### 22.1 An exact coupled integer recurrence

Use signed integers A_n,B_n with r_n=A_n/B_n, seeds (A_1,B_1)=(1,1), (A_2,B_2)=(-1,2). These signs are a different convention from the preceding sections' a/b with b>0; the squared quantities and radicands agree. For every n>=2,
    B_(n+1) B_(n-1)=B_n²-A_n²,
    A_(n+1) A_(n-1)=A_n²-2B_n².
In particular the divisions are exact in Z, and gcd(A_n,B_n)=1.

Proof: the signed-r invariant of elliptic_circle_zeta_transform.md section 7 gives
    r_(n+1)r_(n-1)=(r_n²-2)/(1-r_n²)
                  = -(2B_n²-A_n²)/(B_n²-A_n²).
The final fraction is primitive because gcd(A_n,B_n)=1. There can be no cross cancellation between the numerator of r_(n-1) and denominator of r_(n+1), or conversely. At any odd prime p (good reduction of J), such cancellation would imply one of (n-1)P,(n+1)P reduces to T and the other to O. Hence 2P reduces to T, which is impossible since x(2P)=1/4. At 2 the given integral model is minimal (v_2 Delta=8), P reduces to the nonidentity smooth point of the special fiber, and the smooth F_2 group has order two. Its multiples therefore reduce either to O (even n, negative x-valuation) or to (1,1) (odd n, x a unit), so every numerator A_n is odd. This excludes cross cancellation at 2 too. Thus the absolute numerator and denominator products of the neighbors equal the absolute primitive numerator and denominator of the displayed fraction. Choose B_(n+1)=(B_n²-A_n²)/B_(n-1) with its indicated sign. It is an integer of the required absolute size. Then set A_(n+1)=r_(n+1)B_(n+1), also an integer; the product identity gives the second recurrence. Induction proves all assertions. None of these terms vanish, as nP is never O or T and x(nP) !=1 for n>=2. The r-sum identity gives in addition
    A_(n+1) B_(n-1)+A_(n-1) B_(n+1)=2 A_n B_n.
B agrees with the usual signed division-polynomial sequence with B_1=1,B_2=2 (standard identity x(P)-x(nP)=psi_(n+1)(P)psi_(n-1)(P)/psi_n(P)^2), but the elementary proof above does not need that identification.

The exact two orbit parameters are now
    t_n=B_(n-1) B_(n+1)/B_n²,
    t'_n=A_(n-1) A_(n+1)/A_n².
In particular the section 21 reduced radicands are already products of two neighboring HALF-HEIGHT integers, with constant factors:
    query         original                         translated
    chi          -3                               -3
    psi          -6 B_(n-1) B_(n+1)                -3 A_(n-1) A_(n+1)
    chi*psi       2 B_(n-1) B_(n+1)                   A_(n-1) A_(n+1).
This factors the radicands, not the discriminant integer C; no prime-factor extraction is asserted.

### 22.2 A multiplicative arithmetic state and the endpoint norm identity

Put xi_n=(B_(n+1)/B_n,A_(n+1)/A_n), seed xi_1=(2,-1). Then xi_n=(t_n,t'_n) xi_(n-1) componentwise for n>=2. More generally for either sequence Z=A or B and 2<=m<=n,
    prod_(j=m)^n (Z_(j-1) Z_(j+1)/Z_j²)
       = Z_(m-1) Z_(n+1)/(Z_m Z_n).
This is a literal rational identity, not just a squareclass identity. In particular the variable radicand d_n=c Z_(n-1)Z_(n+1) (constant c given above) equals
    d_n=Z_n² * eta_n/eta_(n-1),  eta_n=c^n Z_(n+1)/Z_n.
Thus its squareclass is the multiplicative difference of successive endpoint states. A block product's squareclass is just the corresponding constant power times the four endpoint factors. One may reduce the factors modulo a fixed C wherever the relevant denominators are units, or use the rational identity before clearing denominators. Given modular lifts of the two endpoint states to the same squareclass representative, their quotient gives the required modular root: if eta_n=e*s_n² and eta_(n-1)=e*s_(n-1)² modulo C, with all quantities units, then Z_n s_n/s_(n-1) is a root of d_n. This is the precise norm-witness transport identity.

Important: the rational xi_n is determined by the integer recurrence and is not itself an independent solution of the unknown modular bit. Equality of two endpoint squareclasses modulo the NEW discriminant integer is still unknown. In particular, a witness at C_n cannot simply be transported to C_(n+1) when the moduli differ. The actual new arithmetic content is the multiplicative difference structure and the exact factorization of the variable radicands into reusable integer blocks below; this does not yet generate all required modular lifts.

### 22.3 Strong divisibility, odd divisibility, and exact primitive blocks

For positive m,n let g=gcd(m,n). Then
    gcd(B_m,B_n)=|B_g|,
    gcd(A_m,A_n)=|A_g| if m/g and n/g are both odd, otherwise 1.
Proof prime by prime using the formal-group filtration J_j at p (points reducing to O with local parameter valuation >=j). The condition v_p(B_n)>=j means nP lies in J_j, so the set of such indices consists of multiples of an integer m_(p,j). This holds at 2 as well for the nonsingular-reduction group. The condition v_p(A_n)>=j at an odd good prime means nP+T lies in J_j: x has a double zero at T and after translating to O its inverse x-coordinate is proportional to the square of the formal parameter with unit coefficient (the exact formula x(nP+T)=2/x(nP) also proves it). In the cyclic group generated by P in J(Q_p)/J_j, the nonzero class of T, if present, is its unique order-two element. Thus the index condition is n=e_(p,j) times an odd integer; if T is absent there are no such indices. Intersecting these divisibility conditions gives the two gcd laws at every valuation threshold. At 2 all A_n are odd. In particular gcd(B_(n-1),B_(n+1))=2 for odd n, 1 for even n, and gcd(A_(n-1),A_(n+1))=1 always. Therefore a known square factor 4 can be removed from the original radicand whenever n is odd.

Define positive integer divisor-index blocks by Möbius inversion,
    Bprim_n=prod_(d|n) |B_d|^mu(n/d),
    Aprim_n=prod_(d|n,n/d odd) |A_d|^mu(n/d).
Equivalently compute each by exact division by all already constructed proper blocks of the indicated divisor type. They are integers: for each prime p, write the valuation of B_n as the sum over thresholds j of 1[m_(p,j)|n]. Möbius inversion places each such unit contribution in exactly one block Bprim_(m_(p,j)). The A argument is the same with odd-multiple divisibility; each threshold appears in Aprim_(e_(p,j)). Thus
    |B_n|=prod_(d|n) Bprim_d,
    |A_n|=prod_(d|n,n/d odd) Aprim_d.
The blocks may still contain composite factors and need not be pairwise coprime or squarefree. Only repeated whole blocks with even exponent are canceled automatically in the radicand squareclass. This is an exact factorization into reusable index blocks WITHOUT prime factorization. It uses only factoring the small index n (or listing its divisors) and integer divisions of the recurrence values.

As an example at 4P+T the reduced query d=161 is A_3 A_5=(-7)(-23): it is generated directly by the integer recurrence, without factoring the earlier quartic eligibility numerator. This does not reproduce the unknown modular root of 161 at the section 21 cofactor. The factorization instead enables separate smaller-factor arithmetic and cached certificates when available.

### 22.4 Executed exact replay

Python 3 standard library, /tmp/third_state.py, executed in the container; archived source code/verify/pr93_integer_norm_state.py (only explanatory header/comment added, commit 5ba79be2f95326793a2162b5e174c59144a7026f). Generated all signed A_n,B_n through n=121 by exact integer divisions, checked primitivity, bilinear sum and rational invariant, all 7,381 unordered pair gcd cases including equal pairs for both sequences, both primitive block product identities at every index, and telescoping products on five intervals up to n=120. All passed. No prime factorization or modular-root oracle was called. Actual sample digit counts (absolute integer d=2B_(n-1)B_(n+1) or A_(n-1)A_(n+1), largest retained block after repeated-block square cancellation including constant 2):

    n      P radicand    P largest    T radicand    T largest
    4          4             3             3            2
    10        20            12            19           12
    16        48            27            48           28
    20        76            37            75           36
    30       170            90           169           91
    50       470           222           469          220
    60       676           349           676          350
    90      1521           758          1521          757
    100     1878           958          1878          958
    120     2704          1364          2704         1364

At n=50 the original query uses Bprim blocks with indices 7,49,3,17,51 plus constant 2, and the translated query uses the corresponding Aprim indices. At n=100 the indices are 3,9,11,33,99,101. This reduces the size of the largest arithmetic block, not the total bit length of the product, and does not guarantee a smaller residual discriminant or a faster general norm solver. No comparison of run times against factoring arbitrary C is asserted.

### 22.5 Limit on a fixed algebraic radical state, stronger than bounded rational expressions

A natural attempt is to adjoin one extra algebraic coordinate carrying a variable radicand root, with a generically finite cover of the original elliptic invariant on which translation by P lifts to a self-map. There is a geometric obstruction for the literal root identities on a fixed finite-degree cover.

Work over Qbar on J. The functions t(Q)=1-x(Q), t'(Q)=1-2/x(Q) have divisors modulo two supported respectively on {P,-P} and {P+T,-P+T}; their poles are of even order at O and T. Translation shifts of the first pair lie on the free integer orbit of P, and shifts of the second on the disjoint T+Z P orbit (P is nontorsion, T is nonzero torsion). For any finite nonempty combination of distinct shifts in either family, the extreme occupied point of that orbit has odd valuation: in Laurent-polynomial notation the support is the product of the nonzero two-term polynomial with the nonzero finite shift polynomial over F2. These products cannot vanish. The two supports cannot cancel each other. Thus the 2m squareclasses t(Q+jP), t'(Q+jP), 0<=j<m, are independent over Qbar(J). Constants and squared denominators do not change this result. Pullback to the half-height cover preserves independence: r²=x defines an unramified quadratic cover in characteristic zero, since div(x)=2T-2O; odd valuations remain odd at every point above. The same conclusion follows using the dual-isogenous curve.

Consequently adjoining the literal variable square roots for m successive indices on both branches has degree 2^(2m) over the geometric function field; for one branch the degree is 2^m. If a fixed finite extension of that function field carries a lift of translation and a rational-function square root of one variable radicand, iterating the lift supplies roots at all shifts, contradicting the degree bound. This applies also to a dominant rational self-map on a generically finite curve cover (the induced field embedding suffices). It strengthens section 21.3's fixed bounded-degree formula obstruction to finite algebraic translation-invariant radical covers. It does NOT rule out modular witnesses on particular arithmetic specializations, a growing or nonalgebraic extra state, or an algorithm computing the sign without finding roots. The constant -3 query alone is not subject to this variable-radical obstruction.

### 22.6 Precise next target

The genuine positive advance is the exact bilinear recurrence and its factorization-free reusable divisor-index blocks, which provide a concrete multiplicative norm state. The unresolved independent arithmetic state would have to track the relative squareclass of successive endpoints modulo the changing C_n, or compute its parity by a different mechanism. It cannot be assumed to come from adjoining one fixed algebraic radical and iterating the original translation. The new identity removes large products from that task but does not yet generate their requisite modular roots or establish their existence. No new complete root signs, no full CI, independent review pending. No main or PR83 modification.


## 23. Constant-control triad identity and modular witness transport (15 December 2026)

Status: exact identity on any good shared composite modulus, squareclass and witness transport Proved; executed finite replay PASS. This is a new positive arithmetic identity for the conjugated eligibility state, not a claim of a complete sign recurrence. Derived with ChatGPT; independent human review pending. Continues sections 19–22. Consulted PR92 JOINT_BRIDGE_SECOND_CHARACTER, ROOT_PARITY_THREE_COMPONENTS and ROOT_PARITY_ADDITION_NORM_SEPARATION (the squared roots' cubic relation is prior input); the new step is the norm identity for the three eligibility radicands and explicit transport of even mixed squareclasses on a shared composite modulus.

### 23.1 Exact three-root identity

Let D(t)=g(t²), g(s)=s³-30s²-24s-1, gamma(t)=2t(1-t²), and define the conjugated radicand d(t)=-3 gamma(t). Use gamma itself on BOTH branches. The simplification gamma ~ -6t is only valid on nP; on nP+T the extra class of 2 must be included. In what follows the symbol d(t) denotes the new conjugated radicand, not the integer orbit order of section 14.

In the ring R=Z/CZ with gcd(C,2*3*23)=1, suppose a,b are roots of D and a²-b² is a unit. They are units. Divide the monic cubic g(s) first by s-a² and then by s-b² (the second division is exact since the difference is a unit). The third linear factor has root (ab)^(-2) by the constant coefficient -1. Thus c=(ab)^(-1) is a third root of D, with abc=1. The three squared roots are pairwise distinct modulo every p|C, since the cubic discriminant 3^9*23 is a unit. The six signed roots are likewise pairwise distinct. All gamma values are units (D(0)=-1 and D(±1)=-54).

Since g(1)=-54, exactly in R,
    gamma(a) gamma(b) gamma(c)=8 abc g(1)=-432=-3*12²,
    d(a) d(b) d(c)=108².
For the opposite representative -c the product is instead -108². These identities also hold in characteristic zero in the splitting field with the same choice of signs.

In the squareclass group R*/R*² we have [d(c)]=[d(a)][d(b)], and [d(-t)]=[-1][d(t)]. Hence two seed classes and the constant -1 class determine all six classes. No prime factors or quadratic extension construction is required for the identities. At a prime p|C write chi=(-3/p) and psi(t)=(gamma(t)/p); then
    psi(c)=chi psi(a) psi(b),
    (-psi(a))(-psi(b))(-psi(c))=-chi.
The analogous product for the conjugated multiplicative local factors -chi psi is exactly -1. Thus the common control field governs a CONSTANT triple relation across the three oriented roots, even though the individual local factors vary. This is a statement about three roots at the SAME prime, not three complete global root numbers or necessarily three consecutive orbit indices.

### 23.2 Actual witness generation, including nonsquare state transport

If s_a²=d(a) and s_b²=d(b) mod C are known, then
    s_c=108/(s_a s_b) mod C
is a root of d(c), with no further square-root decision. More generally a SINGLE square-root witness s_a suffices to transport the entire squareclass of d(b), even if d(b) is not a square:
    d(c)=d(b) * [108/(s_a d(b))]² mod C.
Thus d(b) and d(c) have exactly the same local Legendre values at EVERY prime dividing C, not just the same aggregate Jacobi symbol. This gives a new witness for equality of squareclasses rather than requiring a square root of each nonsquare state. Both formulas use invertible denominators. They are directly useful for the prior smaller radicands: on nP, with integer recurrence A=a0,B=b0, u=b0²-a0², the relation gamma(t)=K_n*(a0/b0³)² holds; on nP+T it is gamma(t)=K_n*(2b0/a0³)². Combining with section 21's explicit forced root k gives
    d(t)=d_reduced*(k*a0/b0³)² on nP,
    d(t)=d_reduced*(k*2b0/a0³)² on nP+T,
where d_reduced=2u or A_(n-1) A_(n+1), respectively. Thus an existing reduced norm witness transports to the conjugated d state and back with known unit factors. The new identity acts on the actual reduced query, not on an unrelated squareclass.

### 23.3 Changing moduli: exact shared-support decomposition

Given two orbit parameters u/v and u'/v' with good discriminant parts C_n,C_m, put G=gcd(C_n,C_m). Set
    G_same=gcd(G,u v'-u' v),
    G_opp=gcd(G,u v'+u' v),
    G_other=G/(G_same G_opp).
For p|G, the two D-roots modulo p either agree, are opposite, or have distinct squares. Since the D-roots are simple away from 2,3,23, Hensel uniqueness gives agreement (or opposition) to the whole power of p in G whenever it holds modulo p. Consequently the three blocks are pairwise coprime and contain the entire corresponding prime-power portions of G. On the first block reuse the same d state, on the second multiply by -1, and on the third apply the triad completion of 23.1. After two different squared roots are cached on a common block, every further D-root on that block lies among the six known signed roots prime by prime; for a new root t, gcd(C,t-t_i) for the six signed candidates partitions C into pairwise coprime blocks with the corresponding states. Fractions are cleared by their unit denominators.

One can extend a shared block G to the full portion supported on its primes in a NEW modulus C_n by gcd(C_n,G^k) with k>=ceil(log_2 C_n). Compute the power modulo C_n if needed. The result H contains all powers of those primes in C_n and is coprime to C_n/H. This requires no factoring. If an old D-root or square-root witness is known mod G, Newton iteration in Z/HZ (invert D'(t) or 2s) doubles the valuation of the error at each p|H and eventually lifts it to H. A witness of equality of d squareclasses can be lifted in the same way; use the actual new D-root in its target ratio. The initial root need only agree modulo each p, not have the full valuation. The algebraic transport works on prime powers, and repeated-state cache entries can therefore be reused at larger valuations. This is partial transport across changing moduli, not across coprime, genuinely new support. The new gcd decomposition is distinct from the earlier denominator-gcd encoding of reflected repeats in elliptic_circle_zeta_literature.md section 9: it specifically handles DIFFERENT squared roots at shared primes and produces modular witness identities.

### 23.4 Executed exact replay

Python 3 standard library /tmp/pr93_triad_state.py, archived as code/verify/pr93_triad_state.py with only explanatory comments adjusted (commit 742c6d7a671d5a0ef1bd32d707cbb5d550104270). Generated 118 orbit values n=2..60 on both branches using section 22's integer recurrence, stripped 2,3,23, compared all unordered pairs by gcd and classified every shared block. The replay used no factorization of the orbit sextics. Output:
    rows,shared,same,opposite,other,distinct blocks 118 91 16 18 57 13
The counts refer to pairs with nontrivial blocks of each type (a pair can in principle have multiple types). All 57 different-squared-root cases passed the exact triad completion identity. In this small scan all observed individual shared blocks happened to be small primes; a constructed composite modulus test below verifies that the algebra is not restricted to prime blocks.

At p=83 the actual parameters at 3P+T, 12P, 16P reduce to 65,33,51 respectively. All three have product 1 mod 83. Their d values are 59,39,45, with local classes (+,-,-). A seed witness 15²=59 mod83 produces the squareclass transport factor 27, and indeed
    45 = 39*27² mod83.
The new state at 16P is certified to have the same local squareclass as that at 12P without computing a new modular square root of either nonsquare. Their original eligibility values are gamma=8,70,68 with Legendre signs (-,+,+); using -6t alone on the translated first parameter would give the wrong sign. The earlier n=12P+T hit p=811 remains eligible (gamma and K_n agree there), despite -6t being nonsquare on that branch. No new full sign at an unresolved index is claimed.

At p=307 the two actual root parameters 132 (3P) and 268 (37P) complete to 160. Their conjugated d values are 287,133,304; root witnesses 139,146 generate the third witness 272. At p=823 the roots 816 (2P+T),459 (22P) complete to 698; d values 453,189,697; witnesses 251,59 generate 143. The third synthetic roots need not occur in the sampled orbit and are not claimed as new specializations. For a constructed CRT test on C=83*307*823=20970863, used two seed roots assembled from the preceding examples (known primes used only for constructing test inputs). Without referring to the factors in the transport formula, obtained:
    composite 20970863 roots 15341536 314022 1608840 seed 4585184 ratio root 18642989 PASS
The second and third d classes are mixed across this composite, and equality of their squareclasses is certified by the ratio witness. Newton lifts of the same three examples modulo p² also passed. No full CI, independent human review or new primality certificate.

An independent elementary reciprocal endpoint check performed this turn as well: for either branch take its own integer sequence Z, z=Z_(n±1), raw signed sextic F, C a positive divisor of |F| prime to 6, R0=|F|/C, z=sign(z)*2^e q with q positive odd. Since F=-v^6 mod q and gcd(q,v)=1,
    Jacobi(z,C)=Jacobi(-1,C)^[z<0] Jacobi(2,C)^e
                Jacobi(-sign(F),q) Jacobi(R0,q)
                (-1)^(((q-1)/2)*((C-1)/2)).
This follows from quadratic reciprocity and evaluates the endpoint Jacobi using sign, powers of 2, small residues and removed part. Checked 480 cases for n=2..121 on both branches after stripping 2,3,23. It provides aggregate endpoint information, NOT their independent local classes at new primes. The triad identity above is stronger on overlapping support because it transports the entire squareclass, not just its Jacobi product.

### 23.5 Remaining target

This is a genuine constant-control identity and a reusable arithmetic state on shared support. It supplies the third root state exactly after two seed classes, or transfers a second class to the third using one square witness. It does not yet determine the initial classes on primes appearing for the first time, and does not evaluate distinct-prime counts for arbitrary unfactored composite blocks. The first-apparition component remains the central obstacle to a full sign recurrence; the existing asymptotic tail gap is unchanged. No main or PR83 changes.


## 24. Scalar quartic seed state, exact relative rank two, and block criterion for infinitude (15 December 2026)

Status: algebraic resolvent and transport identities Proved; exact rank-two certificate and finite tests PASS; existence of infinitely many global positive certificates Open. Derived with ChatGPT; independent human review pending. Owner explicitly emphasizes the target: an infinite subsequence with certified positive global root number suffices; a universal state is NOT necessary. An infinite subsequence of computable signs alone does not suffice if all are negative. An infinite sequence of disjoint finite index blocks whose root-number product differs from (-1)^(block size) would also suffice for H on the original branch. Consulted the preceding sections and PR92 JOINT_BRIDGE_SECOND_CHARACTER, ROOT_PARITY_EVEN_MULTIPLE_MULTINORM, ROOT_PARITY_PROJECTIVE_SPHERE_DOUBLING_LAW, PROBLEM_H_FIXED_DEPTH_DYADIC_AUXILIARY_SIEVE. No repeat of those sieves, no new full orbit factorization.

### 24.1 Scalar quartic for the conjugated triad

Use section 23's oriented roots a,b,c with abc=1 and d_i=-3 gamma(t_i)=6(t_i^3-t_i), product d_1 d_2 d_3=108^2. In an algebraic closure choose u^2=d_1,v^2=d_2,w^2=d_3, uvw=108. Write S=d_1+d_2+d_3,T=d_1 d_2+d_1 d_3+d_2 d_3. The four even-sign sums
    u+v+w, u-v-w, -u+v-w, -u-v+w
are the roots of
    Q(X)=X^4-2 S X^2-864 X+S^2-4 T.
This follows by multiplying the two quadratic factors associated to u:
    Q(X)=(X^2-2u X+d_1-d_2-d_3-216/u)
         (X^2+2u X+d_1-d_2-d_3+216/u).
The identity xi^2+d_1-d_2-d_3=2u xi+216/u gives
    u=(2d_1 xi+216)/(xi^2+2d_1-S)
and the analogous formulas for v,w, whenever xi is one of the even-sign sums (choose the signs accordingly). This produces all three witnesses from ONE scalar root. It does not assert a faster way of finding the root.

Use the good prime exclusions {2,3,23,257,347} for this section. Besides the old exclusions, these ensure that d_i and even d_i² are pairwise distinct. Indeed if s_i=t_i² then
    d_i²=36 s_i(1-s_i)²=36(28s_i²+25s_i+1),
    d_i²-d_j²=36(s_i-s_j)(865-28s_k).
The product of the last three factors 865-28s_k is
    28³ g(865/28)=2407833=3³*257*347.
The formula is interpreted as a polynomial identity even when 28 is not a unit. Thus all indicated differences are units in any modulus coprime to these primes. If the recovery denominator were zero at a retained prime, the numerator would also vanish, giving xi=-108/d_i. Substitution into the zero denominator gives (d_i-d_j)(d_i-d_k)/d_i=0, impossible. The quartic has distinct roots since equality of two even-sign sums forces equality of two d_i. These facts justify recovery over arbitrary good composite moduli by reduction prime by prime, and also over prime powers by Hensel.

### 24.2 A quartic quadratic factor always gives one square seed when the triad is available

Over F_p where the oriented triad is rational, Frobenius acts by even sign flips of (u,v,w). On the four sums it acts as a translation in C2². If all d_i square, the quartic splits completely. Otherwise exactly two d_i are nonsquares, and the Frobenius permutation is two disjoint transpositions. The quartic then factors into two irreducible quadratics. The linear coefficient L of either monic quadratic factor satisfies L²/4=d_i for the unique square d_i. In the completely split case, ANY monic degree-two divisor also has L²/4 equal to one of the d_i. This is because any two distinct even-sign sums have exactly one common signed radical. Thus for a good composite C with the oriented triad already available, there always exists a monic quadratic factor of Q over Z/CZ, including if the square seed lies in different slots at different primes. Prove prime-power existence by Hensel factor lifting from the separable polynomial and combine by CRT. Given any such factor, compute G_i=gcd(C,L²-4d_i) to partition the modulus; to recover the full support of G_i use saturation as in 23.3 if necessary. In fact the congruence holds to full prime powers: by lifting the roots to an unramified splitting algebra over each Z/p^e, monic degree-two factors correspond to two-root subsets and their traces give the exact squares. Thus the G_i are already whole prime-power blocks and their product is C. The residue -L/2 is a certified square seed on each block. This uses no integer factorization AFTER the factor is supplied. Finding a degree-two factor over an unfactored composite is itself an open computational task here; this is not an unconditional algorithm that does so efficiently.

The quartic can even be DEFINED from a single current root a of D modulo C, without earlier orbit roots. Set z=b+c formally. Then bc=1/a, z²=30-a²+2/a, and
    d_b+d_c=6z(29-a²-1/a)=U,
    d_b d_c=108²/d_a.
Use S=d_a+U,T=d_a U+108²/d_a in Q over the explicit quadratic algebra (Z/CZ)[z]/(z²-30+a²-2/a). This provides a fixed-degree algebraic description from the first-appearance state. It does not imply z has a scalar root mod C, or that a root found only in an extension algebra certifies squareness in the base. In particular non-split complementary roots cannot be treated as already rational. The scalar seed extraction of 24.1-2 applies when the oriented triad is defined over the base ring. A useful next computational goal is finding a quadratic factor of this quartic with linear coefficient in the base ring, selecting the current radicand d_a. Such a factor with coefficient squared equal to 4d_a is equivalent to a square witness for that radicand, by the explicit quadratic product identity. No claim of solving that equivalence in general.

### 24.3 Exactly two independent seed bits remain even over the full candidate field

Let L be the normal number field generated by all six roots t of D, all their sqrt(1-t) and sqrt((1-t)(1+t²)), and i,sqrt(2),sqrt(-3). This includes the full signed target-point field and the half-height candidate radicals and constant control fields. By the triad identity [L(sqrt(d_a),sqrt(d_b)):L]<=4, and all six signed d radicals belong to this extension since i is in L. The degree is exactly four. Here is a small exact certificate.

p=125329 is prime (trial division through its integer square root), p=1 mod24. The oriented triad is (10262,37279,45626) with product 1 mod p, six roots including their negatives are simple. The data for all six:
    t       1-t       (1-t)(1+t²)    d(t) mod p
    10262   115068    93491          10936
    37279   88051     24097          114068
    45626   79704     26678          22187
    115067  10263     96408          114393
    88050   37280     2354           11261
    79703   45627     7696           103142
The first two residue columns after t are nonzero squares at all six roots, and the constant radicals split. Thus the entire L embeds into Q_p by Hensel: it is the splitting field generated by these simple roots and their square roots, all of which can be chosen in Q_p. The oriented d signs are (+,-,-) by Euler criterion. In particular one d is nonsquare in L. The normal extension L/Q acts transitively on the six roots by irreducibility of D; with i in L this shows every d_i nonsquare in L. The product relation shows that the product of any two has the class of the third, also nonsquare. Hence the two seed classes are independent. The resulting normal extension over Q has relative group C2² over L. By Chebotarev, among rational primes splitting completely in L, the all-square quartic state has relative density 1/4, and the nontrivial states together relative density 3/4. This is a rigorous fixed-field density, NOT the density of accessible primes, nor a density of orbit indices at which every prime of C_n has that state. In particular geometric candidate rationality and the two constant controls do not alone force the missing state.

A direct affine walk at p=125329 found order(P)=31309 and original-branch discriminant hits n=238,787,5216,9934 and their negatives modulo the order. The corresponding t=45626,88050,79703,37279 all have nonsquare d; chi=+1, so that prime is ineligible at every original-branch hit. This finite local conclusion does not fix the other prime factors of those orbit values.

### 24.4 Global block certificates, weaker than determining every root number

Let I be a finite set of distinct original orbit indices n>=2. Retain the exact local factors f_n (equal +1 here) and handle 2,3,23 separately as appropriate. At a good p dividing at least one F_n, count one hit per n regardless of valuation. If two distinct squared roots occur then all three signed pairs are available by section 23. Choose their oriented representatives a,b,c with product one. Let m_i be the hit counts in pair +/-t_i, N_p=sum m_i, o_p the number of hits at the negative representatives, and e_i=(d_i/p), chi=(-3/p), j=(-1/p). Then exactly
    product_(n in I,p|F_n) w_p(E_tn) = (-chi)^N_p * j^o_p * product_i e_i^m_i.
Since e_1 e_2 e_3=1, the unknown seed factor cancels whenever the three m_i have the same parity. When all are even the product is j^o_p, with no prime-count bit. When all are odd it is -chi*j^o_p; the remaining sign across such primes includes their DISTINCT prime-count parity and must not be dropped. If only one squared root occurs, even count within that pair suffices for the even-profile cancellation (the same formula on that pair, with arbitrary choice of orientation). If every signed root occurs an even number of times, the whole good-prime product is +1, independent of all valuations, seeds and prime counts. More generally an even profile with odd opposite-count requires only the local -1 squareclass; it can be certified by an explicit square root on the relevant entire composite block, or its distinct-prime Jacobi contribution by a separately certified odd-valuation representation. Ordinary Jacobi on an arbitrary squareful block is not automatically the required radical symbol.

Thus there is a concrete sufficient block-certificate route: obtain infinitely many finite disjoint blocks I_j (or simply with min I_j->infinity) for which the seeded contributions, the exceptional local factors, and seed-free even or odd profiles above give product W != (-1)^|I_j|. In particular an odd-size block with product +1 contains a positive sign, or an even-size block with product -1 does. No need to identify which n in the block is positive; this proves H if repeated infinitely often. For odd-profile blocks a separate count-parity certificate remains necessary. This route is weaker than a universal seed generator. It is NOT established that such blocks exist infinitely often.

The overlap structure cannot simply be assumed to provide these blocks. New exact audit of all 118 orbit values (n=2..60 on both branches, strip 2,3,23): for each row, remove full powers of all primes shared with another row by repeated gcd/division. 117 of 118 retain a nontrivial private cofactor; the only exception is 2P+T. In particular every original-branch row in this sample has at least one prime that occurs in no other sampled row, without factoring any of the sextics. No nonempty block within those original-branch rows has all unseeded hit profiles balanced merely by overlap. An unknown singleton can of course be settled by a seed or other independent sign certificate. The audit is finite and cannot disprove existence of moving blocks with the needed property. It identifies why a genuine new-support step, rather than a repeat-only recurrence, is still needed.

### 24.5 Exact computation this turn

Executed /tmp/pr93_seed_resolvent.py in Python/SymPy, using trial division to check the four sample primes, polynomial factorization over the SAMPLE PRIME fields only, exact scalar reconstruction and gcd-based private-support audit. All passed. Data (p; triad; d values; quartic factors mod p):
    83; (65,33,51); (59,39,45); (X²+30X+6)(X²-30X+27)
    307; (132,268,160); (287,133,304); (X+13)(X+57)(X-42)(X-28)
    823; (816,459,698); (453,189,697); (X+167)(X+335)(X+370)(X-49)
    125329; (10262,37279,45626); (10936,114068,22187); (X²+15786X-33573)(X²-15786X+33593).
At 307 the scalar root xi=250 reconstructs the witnesses (139,146,272), whose product is 108 mod307. At 83 the quadratic factor X²-30X+27 gives seed 15. A constructed CRT example, with the two unique square seeds in DIFFERENT slots, uses C=83*125329=10402307, triad=(3797149,2516842,1048258), d=(6380518,3018832,8043243). The quartic factors as
    (X²-2uX+4294779)(X²+2uX+4478271), u=9532897 mod C.
Then gcd(C,u²-d_i)=(83,125329,1). The factors of the test C were used to CONSTRUCT the example, not discovered by a general quartic factoring algorithm. This confirms that the one quadratic-factor certificate can allocate different seed slots across a composite. It is not a new full orbit root-number computation.

Next target: use the explicit single-root quadratic algebra and quartic to construct seed certificates on genuinely new support, or prove infinitely many global block certificates as above. The scalar state and its exact degree-four obstruction sharpen the problem; no proof of the required infinitude, no complete new root number, no full CI or human review. No main or PR83 change.


## 25. Infinite-intersection companions: full-support witness obstruction and moving-block collision bound (16 December 2026)

Status: new deductions from the archived all-level squareclass theorem (section 12), rank-seven certificate (elliptic_circle_zeta_literature.md section 12.1), and Faltings. Proved relative to those inputs; independent review pending. No infinitude of positive signs established. Owner asks for ANY companion recurrence with infinite intersection and certified positive global sign, not necessarily a universal recurrence. Consulted PR92 ROOT_PARITY_FULL_CIRCLE_INTERSECTION_CLASSIFICATION, ROOT_PARITY_AFFINE_PATTERN_GENUS_DISJOINTNESS, ROOT_PARITY_CENTRE_NORM_INTERSECTION, ROOT_PARITY_PROJECTIVE_SPHERE_DOUBLING_LAW and the canonical paper. The genus classification itself is prior work. The new conclusions concern fixed modular witness formulae on *all* infinite-intersection curve companions, and rational-prime (not merely prime-ideal) overlap of fixed affine blocks, including different sextic roots.

### 25.1 All fixed curve companions with infinitely many common parameters

Let C/Q be a fixed smooth projective curve with nonconstant rational parameter map t_C. An infinite set of common parameters with t(nP) gives infinitely many rational points on a component X of the normalization of C x_(P1) J, excluding the finitely many exceptional/singular parameters. By Faltings and the nonconstant map to J, X has genus one. Riemann-Hurwitz forces its map to J to be unramified. Choose a rational point R0 over n0 P as origin. Then the map has form
    pi(R)=phi(R)+n0 P
where phi:X->J is an isogeny over Q. Conversely whenever such an X has the indicated origin, it contains rational lifts of every n=(n0+m k) with m=deg phi, via R_k=[k]hat_phi(P), where hat_phi is the dual isogeny. Thus the existence of infinite common rational parameters has a concrete elliptic mechanism, but does not itself provide a sign certificate.

### 25.2 Fixed rational-function certificates cannot yield the missing current-root witness at infinitely many full supports, on ANY such companion

Let Q=(1-theta,y) be a point over the sextic root, F=Q(theta,y) as in section 12. A geometric point R of X above Q belongs to
    F(J[m],[m]^(-1)Q,[m]^(-1)P).
Indeed choose V with [m]V=Q-n0 P by subtracting n0 times an m-division point of P from an m-division point of Q. Then hat_phi(V) is one preimage under phi. Varying V by J[m] supplies the whole kernel of phi under hat_phi, so all preimages occur. This proof uses the rational origin and does not assume a particular isogeny degree or a fixed cover map t_C of degree two.

By section 12, sqrt(gamma(theta)) is not in this joint field even after adjoining sqrt(-3). Therefore neither gamma nor -3 gamma is square in the residue field of ANY point over the bad divisor on X. The same holds for the reduced query representing -3 gamma, since the forced-square transport in section 21 only multiplies by a known square unit on the bad divisor wherever the half-height coordinate is available. Work directly with gamma and -3 gamma to avoid needing that additional coordinate. This uses the all-level result's hypotheses, including the published adelic image classification and its archived squareclass certificates; no new independent proof of that result.

Now consider a fixed rational function R(X) on a companion (or pulled back from C), as a proposed modular square root of d(t)=-3 gamma(t) at the orbit specializations. This is a weaker demand than a rational-function identity R^2=d everywhere. At every closed point of the pullback bad divisor in characteristic zero, the condition R^2=d fails, because d is nonzero and nonsquare in the residue field (if R has a pole, the projective equality fails as well). The two morphisms to P1, R and t, extend over smooth projective integral models after inverting finitely many rational primes. The closed locus defined by D(t)=0 and R^2=d(t) has empty generic fiber, with the latter equality interpreted projectively and d finite nonzero at a D-root. Its image in Spec Z[1/S] is closed by properness, hence empty outside finitely many primes. Consequently, for every rational companion point and every good rational prime p dividing its primitive sextic, R evaluated there CANNOT give a modular root of d, except for primes in a fixed finite set depending on the companion and the formula. The statement includes formulas A/B with evaluation in lowest terms: where a modular unit witness exists the projective equality holds on reduction. It also applies to any finite library of fixed rational functions, enlarging the fixed exceptional set. A finite set of companion curves causes no change to this conclusion.

If such a library certified a square root on the full good discriminant support (or its entire odd-valuation support) at infinitely many common original indices, those supports would be confined to one fixed finite set. The squareclass of D(t_n) would then lie in the finite group generated by -1 and that set, contradicting F.18 / Faltings on D(t)=c w^2. Thus even the MUCH weaker infinite-intersection goal cannot be achieved by a fixed rational current-root witness on a fixed algebraic curve companion in this manner. This is not a finiteness theorem for the actual modular square-root condition when the witnesses are freely chosen integers at each index; nor for arbitrary arithmetic sign certificates, companion recurrences with additional free dimensions, or a rank-two section construction. In particular it does not rule out W=+1 on an isogeny suborbit.

### 25.3 Rational-prime overlap bound, including distinct squared roots

Use the fixed normal field K containing all six marked points Q_i=(1-t_i,y_i). The rank-seven theorem in elliptic_circle_zeta_literature.md section 12.1 proves P,Q_1,...,Q_6 independent modulo torsion. Consider two indices k=a n+b and l=c n+d, on branches j,j' in {0,1}, with a,c positive integers and fixed offsets b,d. Let g=gcd(a,c), A=a/g, C=c/g. Suppose p outside the fixed ramification/bad set divides both primitive sextic values to exponent at least e. At a common prime of K over p the two points reduce modulo p^e to signed targets epsilon Q_i and epsilon' Q_h. This holds at all powers because D has simple roots and y_i is a unit, and the x and y lifts are unique after choosing the ordinate sign. The marked points and the rational points have integral good reduction there. Multiplying the congruences by C,A and subtracting gives the fixed algebraic point
    R=(C b-A d)P+(C j-A j')T-C epsilon Q_i+A epsilon' Q_h
in the formal kernel modulo p^e. For distinct positive-index affine forms/branch triples, R is nonzero: if i!=h, rank-seven independence applies; if i=h it applies unless C epsilon=A epsilon', forcing A=C=1 and equal signs. In the remaining case distinctness of the triples gives a nonzero point (nonzero P multiple or T). All finitely many R are therefore nonzero, including when the targets have different squared roots. This strengthens the earlier PR92 affine pattern theorem, which restricted to a common prime ideal of the pencil and hence to the same target root.

For fixed a,b,c,d,j,j', all rational common primes and their common exponents are bounded by the product of x-denominator ideals of these finitely many R. At a good prime the formal parameter valuation is at least e, so the x-denominator valuation is at least 2e; taking norms down to Q gives a bound even without knowing which marked points occur. More generally allow the integer coefficients to vary. By canonical-height quadratic growth in the fixed rank-seven group and the bounded difference between canonical and naive heights, obtain the uniform inequality (omit fixed bad primes):
    log gcd(|F_(a n+b,j)|, |F_(c n+d,j')|)
        <= K0 [1+A²+C²+(C b-A d)²].
Here the gcd notation denotes the good part, and K0 depends only on the original curve and fixed target field, NOT the index or affine coefficients. The constant absorbs finitely many target choices and torsion, including their denominator ideal norms. Distinct triples and positive indices are assumed. In particular for ordinary translated pairs,
    log gcd_good(|F_(n+b,j)|, |F_(n+d,j')|) << 1+(b-d)².
For same-slope distinct offsets this controls even triad transports with different squared roots. The result does not require GRH.

For any FIXED finite collection of distinct affine forms and branches, the union of their pairwise common rational-prime supports is therefore a fixed finite set. F.18 ensures that each sufficiently late individual orbit value has an odd-valuation prime outside this set (and any additional fixed finite seed set). Such a prime occurs only once in that block. Its triad incidence cannot cancel within the block. Thus the purely shared-support cancellation criterion of section 24 cannot certify an infinite family of blocks of any fixed affine pattern without an independent new-prime certificate. This does not exclude a fixed affine pattern whose private primes can be seeded by a DIFFERENT arithmetic identity. It does not establish statistical independence of the signs. For homogeneous patterns j,j' arbitrary and offsets zero, the fixed collision primes may be excluded simultaneously by choosing n a multiple of the relevant reduction orders, giving an actual progression with pairwise coprime good sextic parts even for different roots.

### 25.4 Concrete direction beyond the fixed-curve/affine-block class

The two obstructions are complementary: an ordinary fixed algebraic companion can give infinite intersection by isogeny but not a full-support current-radical witness from fixed rational functions; fixed affine collections cannot eliminate their private primes by triad transport alone. To pursue the owner's weaker objective, allow genuinely arithmetic witnesses in the varying finite rings Z/C_nZ (not rational functions on a fixed algebraic curve), or blocks with moving index relations. The uniform collision bound supplies a test for the latter: the log mass of shared support of a finite block is bounded by the sum of its pairwise coefficient bounds. For an ordinary block of r distinct indices of span L, that sum is O(r^2(1+L^2)); this controls shared valuations, not the parity of the remaining radical. There is no claimed uniform lower bound for the radical's size at growing L. A sign-only certificate need not cover the entire support by explicit roots, and could instead use independent global parity information. The desired infinitely many positive global certificates remain Open. No numerical experiment in this section: both deductions are exact, using earlier certified results; no independent human review or full CI. No main or PR83 modification.


## 26. Weaker objective: independently certified simplification, then variation (16 December 2026)

Status: exact combined-defect identities and balanced control-label criterion Proved; finite archive replay PASS. Infinitely many independently certified neutral defects Open. Derived with ChatGPT; independent human review pending. Owner explicitly weakens objective: first obtain an infinite intersection on which the full root number is easily determined, with no prescribed sign; then prove variation. Distinguish infinitely many occurrences of a guessed equality from independently certifiable membership in its solution set. No claim that the new sign label already equals W on an infinite certifiable suborbit.

### 26.1 A single combined defect, allowing all valuations and arbitrary prime counts

Original branch n>=2, F_n the signed primitive sextic, C_n=|F_n| prime to 6 by F.20. Include 23 using the actual root-number character (it is ineligible here). Set e_p=v_p(C_n), psi_p=(gamma(t_n)/p). For a fixed nonzero integer d coprime to C_n let chi_d(p)=(d/p). Define
    D_d(n) = sum_(p|C_n, e_p odd) 1[chi_d(p)*psi_p=+1]
           + sum_(p|C_n, e_p even) 1[psi_p=+1]   mod 2.
Then the exact root-number identity is
    W_n = Jacobi(d,C_n) * (-1)^D_d(n).
Proof: compare at each distinct prime the factor -psi_p with chi_d(p)^e_p. For odd e_p their ratio is -chi_d(p)*psi_p; for even e_p the ratio is -psi_p. Multiply. This unifies the twisted-support parity and the even-valuation correction (section 8 of elliptic_circle_zeta_transform.md) into ONE bit. It does not require C_n squarefree, separate neutrality of the two summands, absence of eligible primes, an explicit modular root, or bounded omega(C_n). The identity itself is unconditional; neutral-defect certification is not. A useful companion state is now ANY independently computable predicate/certificate T(n) which implies D_d(n)=0, with infinitely many n satisfying T. This weaker goal has not been proved. In particular defining T by W_n=Jacobi(d,C_n) is tautological and not a computational simplification.

For d=-1,-3,3 the labels are especially simple. Write the signed half-height coordinate A_n/B_n. The previously proved v2(B_n)=v2(n) and A_n odd imply F_n=+1 mod4 for even n, -1 mod4 for odd n. Indeed if B is even then u=B²-A² is odd and v=B² divisible by 4; if B is odd then u divisible by 8 and v odd. The corresponding congruences mod8 are also +1,-1, so Jacobi(2,C_n)=1. The order-three reduction at 3 gives F_n=+1 mod3 for 3|n, -1 otherwise (section 8). Hence
    J_(-1)(n)=sgn(F_n)*(-1)^n,
    J_(-3)(n)=sgn(F_n)*(+1 if 3|n else -1),
    J_3(n)=(-1)^n*(+1 if 3|n else -1).
The last is the already known period-six epsilon_n, not a new reciprocity result. Their product is 1. The defects satisfy D_d + D_e = the bit of J_(de), since the full root number cancels; this supplies an exact relation but does not determine either defect.

### 26.2 Balanced known labels make the variation step precise

The real elliptic group J(R) is connected; P has infinite order, so nP along every fixed nonzero-step progression is equidistributed for Haar measure. The boundary D(t)=0 is finite on J(R), hence sign(F_n)=sign(D(t_n)) has the same limiting distribution on even and odd indices. The label J_(-1) therefore has EXACT natural densities 1/2 for each sign over the full original orbit, regardless of the real-arc proportions. J_3 has the same balanced densities directly from the period-six formula. No random-prime assumption is needed.

Consequently if an independently certifiable T implying D_(-1)=0 (or D_3=0) has lower natural density delta>1/2, then
    liminf # {n<=N:T(n), W_n=+1}/N >= delta-1/2,
and the same bound holds for W_n=-1. This is only a sufficient criterion. Much weaker is to show infinitely many T-indices in each of the two known label classes; even infinitely many in the positive label class alone would prove H. The step-one objective merely requires T infinite, not positive density or either sign specifically. Infinitude alone does not imply variation: T may be contained in one label class. Even a single instance of each sign is insufficient to prove infinitely many of both.

For a paired-reversal alternative use any fixed even step L with L=2 or 4 mod6: the periodic label J_3(n) reverses on two thirds of the residue classes modulo6. This follows by directly comparing (+,+,-,-,-,+) with its 2- or 4-shift (four out of six). If there are infinitely many disjoint such reversal pairs n,n+L with D_3=0 certified at BOTH endpoints, they give H. This is a criterion for certificates, not an assertion that they propagate. For J_(-1), choose an odd step whose real translation is sufficiently close to identity, available by density of odd multiples of P. Outside arbitrarily small neighborhoods of the finite sign boundaries the real signs agree and the parity factor reverses. This gives a label reversal on an arbitrarily large fraction of indices for a suitable FIXED odd step; no assertion of defect persistence.

There is an instructive logical trap: whenever two labels are opposite, exactly one of their neutral-defect identities holds. Thus by pigeonhole it is easy to prove that some simple equality with W holds infinitely often. This gives no independent way of recognizing those indices and is not the owner's computational objective. Require an arithmetic condition not defined by W itself.

### 26.3 Exact finite replay

Reconstructed the integer recurrence and signed sextic through 12, then independently divided out archived prime lists for the nine complete nP rows of main:data/factorizations.json. Verified products, Euler character evaluations, all three label identities and exact defect formula for d=-1,2,-2,3,-3,6,-6. Used archived factors, no new factorization or primality proof. For the two balanced labels:
    n  W  J_(-1) D_(-1)  J_3 D_3
    2  -     -     0      -   0
    3  -     +     1      -   0
    4  -     -     0      -   0
    5  -     +     1      +   1
    6  +     -     1      +   0
    7  +     -     1      +   0
    8  -     -     0      -   0
    9  +     +     0      -   1
    12 -     -     0      +   1
D_3 neutral in 6 of 9, D_(-1) neutral in 5 of 9. Both signs occur among neutral examples. The count uses selected complete rows and supplies no density evidence or independent test for new unknown rows. In particular D_3=0 is another form of the original Liouville/even-valuation defect, not a solution.

### 26.4 A short cofactor certificate, secondary to the infinite-intersection goal

An alternative to the exhaustive cube-root sieve of section 20 is a uniform modular order certificate. If q is a proven prime, z^q=1 mod C and gcd(z-1,C)=1, then for EVERY p|C the image of z has exact order q, hence p=1 mod q and p>=q+1. If C<(q+1)^3, then Omega(C)<=2. If in addition compositeness is certified and C is nonsquare, C is a squarefree semiprime, so the earlier Jacobi sign-only certificate applies. Verification needs only primality of q, modular powers, gcd and integer comparisons, not factoring C. More generally a certified point of prime order q on an elliptic curve with good reduction at every p|C, nonidentity at every reduction, gives p>=(sqrt(q)-1)^2 by Hasse and the analogous lower-bound certificate. The conditions must be verified uniformly (e.g. appropriate projective coordinates and denominators); the torus case above is directly executable. No cheap construction of such a large order witness for arbitrary C is asserted.

Executed synthetic test (known factors used only to construct the input):
    q=100811, C=121955099141, z=64,
    z^q mod C=1, gcd(z-1,C)=1,
    q^3=1024527849711731>C,
    2^(C-1) mod C=80058041365 !=1, C nonsquare.
The exact lower-bound certificate succeeds. It is not an orbit result. For archived 4P and 4P+T semiprimes, the maximum gcd of p±1 and r±1 over the four choices is respectively 6 and 12, much smaller than the required cube-root bound, so a large common-order certificate in a split or nonsplit quadratic torus cannot work for those full cofactors. No useful such witness found for the unresolved 10P,11P,12P+T. This is a computational shortcut, not a plausible fixed almost-prime infinitude route by itself. Standard random-integer heuristics for fixed Omega on values of log height ~n² predict summable probabilities (for fixed k, about (log n)^(k-1)/n²), but are not a theorem for this orbit. Thus do NOT restrict the main goal to fixed prime counts or rare semiprimes.

### 26.5 Next target

Find a genuine independently verifiable identity implying neutrality of the SINGLE combined defect on infinitely many original indices, preferably without restricting the number of residual primes. Either balanced label then supplies a concrete second-stage variation problem. The prior companion-curve obstructions rule out some fixed modular-root formulae, not these general parity-only identities. Neither infinitude of certified simplification nor variation of its certified values has been established here. No new complete orbit sign, full CI or independent human review. No main or PR83 modification.


## 27. Unconditional infinitude of neutral defects with both signs on the unrestricted rational unit circle (16 December 2026)

Status: Proof given, using Greaves's squarefree binary-form theorem and the canonical F.28 local root formula. Independent review pending. This is an unrestricted rational-circle result with an exact PAIR certificate, not an independently identifiable single-member certificate or an infinitude theorem on the elliptic orbit. Derived with ChatGPT. Owner asks to establish infinitude first on the unit circle. Consulted canonical paper section 4, F.28, Appendix B and the previous reflection identity in section 9; PR92 ROOT_PARITY_FULL_CIRCLE_INTERSECTION_CLASSIFICATION and ROOT_PARITY_RATIONAL_CONIC_COMPATIBLE_NORM_LAW; section 26 above. The reflection identity itself is prior work. New step is an unconditional infinite-squarefree-family proof in two explicit congruence classes with opposite J_3 labels, giving infinitely many neutral defects of EACH sign.

Let t=u/v, with u,v positive coprime integers and 0<u<v, and let
    F=u^6-30u^4 v^2-24u^2 v^4-v^6.
In this real region F<0. Take u odd, 4|v and 3 dividing exactly one of u,v. Then F is prime to 6 and F=1 mod4, so |F|=3 mod4. The primitive Pythagorean triple has a=v²-u²,b=2uv,c=u²+v²; c=1 mod8. On both t and -t the normalized pair (A,B)=(a/c, +/-b/c) is (15,0) or (15,8) mod16; by the canonical 2-adic table w_2=-1. Since 3|b, w_3=+1. Thus f(t)=f(-t)=1. At each discriminant prime p>=5, eligibility characters for t and -t differ by (-1/p). In particular 23 is NOT excluded here: the polynomial discriminant being divisible by 23 does not make the local F.28 multiplicative-reduction argument fail. For primitive (u,v) with p|F, c0=u²+v² and v²-u² are units, since F modulo c0 is -8v^6 and F modulo (v²-u²) is -54v^6; also v is a unit. Hence at p=23 the model has unit c4 and positive discriminant valuation, just as at every other p>=5. For an independent explicit check, the only roots of D in F_23 are t=5,18. At them (A,B)=(15,11),(15,12), respectively, and both (AB/23) and (-6912 B/23) are respectively +1,-1. Thus the split character agrees with F.28 even at 23, at every positive valuation; reflection exchanges the two roots. This closes the review's p=23 concern, including the seed (3,4), without narrowing either congruence class. The exact F.28 formula, valid at every valuation, yields
    W(t) W(-t) = product_(p|F) (-1/p).
If F is squarefree this equals Jacobi(-1,|F|)=-1. Therefore the unordered pair of signs is exactly {+1,-1}. In particular there is no Liouville unknown in the pair product.

Take two fixed classes modulo 12:
    C_-: u=3 mod12, v=4 mod12,
    C_+: u=5 mod12, v=0 mod12.
They satisfy the preceding local hypotheses whenever primitive. In C_- the signed F=-1 mod3, whereas in C_+ it is +1 mod3. Because F<0 and |F|=3 mod4, this gives |F|=7 mod12 in C_-, 11 mod12 in C_+. Thus J_3(t)=Jacobi(3,|F|) is -1 throughout C_-, +1 throughout C_+. Since F is even in u, J_3(-t)=J_3(t). Define Delta_3 as in section 26 for these circle points (f=1). For every squarefree value in either class, exactly one member of {t,-t} has Delta_3=0; equivalently Delta_3(t)+Delta_3(-t)=1 mod2. The successful member in C_- has W=-1; the successful member in C_+ has W=+1. Both claims are exact, not random-prime heuristics.

Infinitude: use Greaves, Power-free values of binary forms, Q. J. Math. 43 (1992), 45–65, in its fixed-congruence and positive-area form as stated in Lemma 6.2 of Rank Growth of Elliptic Curves in Non-Abelian Extensions, IMRN 2021, https://academic.oup.com/imrn/article/2021/24/18411/5673238 . For an integral squarefree binary form with each irreducible factor of degree <=6, no fixed square divisor in the chosen congruence class, it supplies a positive density of squarefree values in dilates of a fixed smooth positive-area domain. Our form is separable (disc D=2^6*3^18*23²), degree six. The exact witnesses (u,v)=(3,4) and (5,12) show respectively that neither class has a fixed square divisor:
    F(3,4)=-97543=-23*4241,
    F(5,12)=-18111959=-19*953261.
All four factors are distinct within their respective values and prime by complete trial division up to their integer square roots (also checked by the earlier SymPy run). The finite replay is Observed, while the no-fixed-square-divisor assertion follows from the exact factorizations and elementary primality certificates. A prime square dividing all values in one fixed congruence class would divide its exhibited squarefree seed, which is impossible. Choose any smooth positive-area domain inside 0<u<v<1 before dilation. Squarefree homogeneous F forces gcd(u,v)=1, since a common prime would contribute its sixth power. Distinct primitive positive pairs give distinct rational t. Hence there are >>H² distinct such t pairs of height <=H in each class (for sufficiently large H), with precisely one neutral defect in each pair and the specified global sign. This proves unconditional infinitude of neutral defects of both signs on the full rational unit circle. It also proves infinitely many pair certificates independently of W, using congruence and squarefreeness; it does not give a cheap general procedure to certify squarefreeness or select the successful member without additional information. No density estimate along nP is implied.

Finite check: exact Python/SymPy evaluation of F, factorization and isprime for the two seed pairs plus (1,24), and local residues mod16,9, and Euler/Jacobi eligibility. Outputs:
    t=3/4: A,B mod16=(15,8), mod9=(1,6), W=-1; t=-3/4: (15,8),(1,3), W=+1;
    t=5/12: (15,8),(8,3), W=-1; t=-5/12: (15,8),(8,6), W=+1;
    F(1,24)=-199082879=-1747*113957, J_3=+1; t=1/24: (15,0),(8,3), W=-1; t=-1/24: (15,0),(8,6), W=+1.
No new orbit factorization.

Restriction to original orbit: Greaves counts unrestricted two-dimensional primitive integer pairs, not the thin orbit t_n. Furthermore the reflection partner cannot generally be taken as a second original orbit index. For both t and -t to lie on J's rational parameter set would require the fiber product of y²=(1-t)(1+t²) and z²=(1+t)(1+t²), with geometric branch union {1,-1,i,-i,infty}; the independent quadratic covers have connected normalization of genus 5-3=2, so only finitely many common rational t by Faltings. The reflection pair argument therefore cannot be transferred unchanged to nP. In particular it does not prove H or even infinitely many independently recognizable neutral single indices there. The intermediate Pythagorean conic 1+t²=h² contains the original orbit and is reflection-invariant, but its rational parametrization pulls F back to an irreducible degree-12 binary form as documented in PR92 ROOT_PARITY_RATIONAL_CONIC_COMPATIBLE_NORM_LAW; Greaves's degree-six theorem does not directly apply there. Next target: an asymmetric, single-member certificate compatible with the elliptic condition, or an independent arithmetic argument transferring neutral-defect occurrences to the thin orbit. No main or PR83 changes.


## 28. Moving reflection translation and its constant quadratic-algebra realization (16 December 2026)

Status: exact rational nonintersection and modular translation identities Proved; finite exact replay PASS. No infinitude of neutral defects on the original orbit or new full sign. Derived with ChatGPT; independent human review pending. Owner asks whether reflection on the rational circle can be expressed as a more complicated translation compatible with the elliptic recurrence. Consulted canonical paper F.2, F.28, F.50, reflection-pair paragraph, PR92 LOCAL_REFLECTION_BALANCE_2026-12-05 and ROOT_PARITY_FULL_CIRCLE_INTERSECTION_CLASSIFICATION_2026-12-08. The known modular split-prime reflection criterion is not new; the stronger global exclusion and explicit moving translation on the entire composite discriminant algebra are the deductions here.

### 28.1 No nontrivial rational reflection partner on J for the original branch

Let Q=nP, t=1-x(Q), x=r² with r rational nonzero, y²=(1-t)(1+t²). Then h²=1+t² with h=y/r rational. Suppose a rational point Q* on J has parameter -t. Its ordinate satisfies y*²=(1+t)h², hence 1+t is a rational square, regardless of the branch of Q*. Also 1-t=r². Thus k²=1-t² for a rational k. For t nonzero, take nonnegative h,k. The rational right triangle with legs h+k,h-k and hypotenuse 2 has area (h²-k²)/2=t², a nonzero rational square. This contradicts Fermat's square-area right-triangle theorem (equivalently 1 is not a congruent number). The endpoint t=-1 would require 1+t²=2 square and does not occur on the original branch; t=1 does not occur. Therefore no nonzero parameter on nP has its exact negative on J(Q), including the translated branch. The point t=0 is the trivial exception. This strengthens the previous genus-two finiteness argument for the original branch specifically. It rules out any rational moving translation, not only a fixed step, if the destination must have exactly the reflected parameter.

### 28.2 Exact moving translation over a quadratic field

For t !=0,±1, define y*²=(1+t)(1+t²) and Q*=(1+t,y*). Its field of definition over the rational original point is Q(sqrt(1-t²)), since y*=y sqrt(1-t²)/(1-t). Set R=Q*-Q. The chord slope from -Q to Q* is lambda=(y+y*)/(2t). Since the x-coordinates of -Q and Q* sum to 2, the group law on J gives
    x(R)=lambda²,
    y(R)=y+lambda(1-t-lambda²).
The two choices of reflected ordinate give R_+,R_-. They satisfy
    R_++R_-=-2Q, R_+-R_-=2Q*,
    x(R_+)+x(R_-)=(1+t²)/t²,
    x(R_+)x(R_-)=(1+t²)²/(4t²).
Here the sign of Q* is chosen for R_+. The coordinate identities follow by expanding the two squares; they also hold when reducing modulo a good discriminant divisor. The trace translation by R_++R_- sends Q to -Q and preserves t rather than reflecting it. Thus merely taking the rational trace cannot produce a rational reflection.

### 28.3 Constant algebra realizes the reflection at ALL good discriminant prime powers

Let C be any divisor of the prime-to-6 part of the original homogeneous sextic. Work in the finite algebra A_C=(Z/CZ)[w]/(w²+3). No factorization or choice of a scalar root of -3 is needed. All of t,1-t,1+t,1+t²,r and the rational evaluation denominators are units modulo C, by evaluation of D at 0,±1,±i and at infinity. Use the archived polynomial
    L(t)=t(t^4-29t²-26)/3.
An exact division independently checked here gives
    L(t)²+3(1-t^4)=D(t)(t^4-28t²-27)/9.
Since x=r²=1-t, define
    Z=-L(t)/(3r), y*=w Z.
Then
    -3 Z²=(1+t)(1+t²) mod C.
Hence Q*=(1+t,w Z) is a point on J(A_C), and equivalently (1+t,Z) is a point of the fixed quadratic twist in the convention -3 Z²=x(x²-2x+2) over Z/CZ. Inserting this Q* into the explicit slope formulas of 28.2 gives the moving shift R in J(A_C), with Q+R=Q* exactly. All formulas use only the current orbit coordinates, fixed quadratic-algebra operations, and inverses of known units; no unknown radical or discrete logarithm is required. One may verify the addition by the line through -Q,Q*,-R, whose slope denominator 2t is a unit. No assumption of squarefree C or simple D roots is needed; even p=23 can be retained, since p>=5 and the relevant denominator values are units. The construction is modular, NOT a rational point on the constant twist over Q at the original t: the displayed polynomial error off the discriminant does not vanish.

For every p|C, A_C modulo p splits as F_p x F_p iff (-3/p)=+1; otherwise it is F_(p²). In the split case both shifts and the reflected Q* are rational modulo p, with x(R) a square if nonzero (if zero the shift is T, which cannot occur here: x(Q+T)=2/(1-t) equals 1+t only if t²=-1, excluded at good hits). Thus R and Q* lie in the squareclass kernel of J(F_p). If <P> equals this kernel (index 2), R=[k_p]P for some moving local step and Q* is accessible; this recovers the prior local reflection theorem and supplies explicit coordinates without finding k_p. At inert primes the conjugation sends Q* to -Q* and exchanges R_+,R_-, so the reflection lives only over F_(p²), not on the rational reduction of J. No global common index k is asserted. At split primes with larger index, accessibility is still a separate condition. The equality of the two original local factors' product to (-1/p) is valid irrespective of this accessibility, as in the earlier reflection-pair formula.

Consequently the modular reflection step itself has a uniform fixed-degree state, using exactly the same constant quadratic algebra as the earlier controls, even across genuinely new prime support. This differs from the missing eligibility square-root state: it does not generate a root of gamma or certify its parity. Taking its norm/trace loses the reflection; using the other component in the inert case is not an original rational-orbit index. To transfer a sign certificate still requires a new relation between the reflected companion's global sign and the original sign, or an arithmetic parity-only replacement for reflection. No such relation is established here.

### 28.4 Exact replay

Python Fraction and standard integer arithmetic: generate A_n,B_n through 41 by section 22; reconstruct x and ordinate via section 21; for each n=2..40 form the full prime-to-6 discriminant modulus C, implement A_C by ordered pairs (a,b) representing a+bw, multiplication (ac-3bd,ad+bc) mod C; verify -3Z²=(1+t)(1+t²), both point equations, x(R)=lambda², line relation y(R)+y*=-lambda(x(R)-(1+t)), and both sum/product identities for conjugate x(R). All 39 moduli PASS. No factorization used. SymPy exact polynomial division gives quotient (t^4-28t²-27)/9 and remainder zero. No new root numbers, no full CI or human review, no main or PR83 change.


## 29. Arithmetic reflection floor: selective local targets, exact orbit projection, and height barrier (16 December 2026)

Status: exact partial projection and height inequalities Proved, finite-field/CRT scan executed PASS. No new full root number or infinite neutral-defect certificate. Derived with ChatGPT; independent human review pending. Owner proposes allowing irrational reflection followed by a sensible floor returning to a corresponding rational point. Consulted section 28 and PR92 LOCAL_REFLECTION_BALANCE, ARITHMETIC_TRANSLATION_MONOID and ARITHMETIC_TRANSLATION_SYMMETRY_CLASSIFICATION. The new construction uses a moving set of discriminant hits and CRT compatibility rather than a fixed local-label translation.

For a fixed finite set of good primes dividing F_n choose a target t_m=-t_n mod p at p=7 mod12, and t_m=t_n mod p at all others. At reflected primes (-3/p)=1 and (-1/p)=-1, so the reflected ordinate is rational mod p and the local eligibility reverses. At primes with larger cyclic index than 2 this rational point need not be in <P>. At retained primes the local factor is unchanged. Prime 23 is allowed in the retained part with its known ineligible factor. The reflection is deliberately selective; p=11 mod12 also reverses eligibility under reflection, but is inert in -3 and cannot realize the reflected coordinate on J(F_p) at original hits.

For each prime let m_p=ord(P mod p) and R_p(n) be the set of residues of m mod m_p attaining the selected target coordinate. Each R is empty or a pair +/-r (possibly one when signs coincide). There is an exact partial arithmetic floor: combine the finite residue sets by generalized CRT, obtaining a union of classes modulo M=lcm m_p. If the union is nonempty take the least m>n in it. This gives a genuine original rational point mP and preserves exactly the prescribed local information. If empty, the floor is undefined for that set of constraints. For each fixed choice of signs of residues, compatibility is equivalent to agreement modulo gcd(m_p,m_q) for all pairs; combine all choices, not just individually least residues. The construction requires access to the selected primes or equivalent certified residue data and discrete logs/finite walks; no efficient general algorithm for the full composite modulus is claimed.

If the real reflected coordinate -t_n lies strictly below 1, it also has rational-orbit approximations of arbitrary precision in each nonempty CRT progression: J(R) connected, P nontorsion, so (m0+k M)P dense in J(R); the parameter map has range (-infty,1] at finite points. In particular for -1<t_n<1 the arithmetic floor may be chosen as the least m>n satisfying the CRT conditions AND |t_m+t_n|<epsilon for any epsilon>0. This does not improve the discriminant control at unselected primes. For t_n<-1 the reflected coordinate is >1 and cannot even be approached arbitrarily closely within the real parameter range. This real rounding issue is separate from local arithmetic.

Executed Python/SymPy scan: all primes 5<=p<=5000, direct affine walk of P to O, compute D(t)=0 and local eligibility at each index residue. For each n=2..5000 take every hit prime in the cutoff, reflect exactly p=7 mod12 and retain the rest. Generalized CRT joins residue lists using gcd compatibility; no full orbit integer factorization. Counts: 3788 hit incidences, 809 requested reflection incidences, 581 accessible. 756 indices have at least one requested reflection; 226 fail local accessibility, 51 have all individual targets accessible but fail CRT, 479 pass CRT. Small independent prefix n<=120: 91 hits, 20 requested flips, 14 accessible and CRT-compatible, 6 inaccessible. These are finite-cutoff conditional frequencies, not full-support or asymptotic probabilities.

Examples: n=3, p=307, m_p=163, t_n=132, reflected residues m=23 or140 mod163. At n=22 the source support <=5000 is {23,823}; retain m=2 or8 mod10, reflect m=126 or300 mod426; minimum positive solution 552, four classes mod2130. At n=332 the source support <=5000 is {23,631}; retain m=2 or8 mod10, reflect m=67 or271 mod338. The first forces m even and second odd, so no compatible floor despite individual accessibility. At n=222 the selected hits {23,83,4003} give least positive solution 37062 and eight classes mod781170. A further search through m<=5000 checked equal truncated prime support (not merely retaining old primes): n=3 has first later matching m=186, then 303,349; n=22 has m=552,1578,2682. At (3,186) and (22,552) exactly one local factor flips and no new hit occurs below cutoff, so their truncated W_B products equal -1. These statements concern truncated signs only: e.g. n=3 has the additional archived prime 7743563 outside the cutoff, not included in the floor conditions. Exact full signs of these pairs are not asserted.

Reproduction algorithm: for each prime use affine chord/tangent addition mod p with P=(1,1), x' = slope²+2-x-xP, y'=slope(x-x')-y; handle inverse points and O. Record (index mod order, t, Euler eligibility) for D hits. For each source index, collect lists of residue classes with matching t or -t. Start CRT residues {0}, modulus 1; for each next (B,m), g=gcd(M,m), for each a,b with g|(b-a), insert a+M*((b-a)/g)*(M/g)^(-1) mod m/g (the term in parentheses reduced mod m/g; zero if m/g=1), reduce final residue mod lcm. Empty lists are local failures; empty combined list with all local lists nonempty is CRT failure. To check equal support compare the stored hit prime sets at both indices. Actual script ran in container, no external tools or prime factors of F_n used.

Exact full-sign transport condition: if the selected set is the ENTIRE distinct good support of F_n and the floor preserves all those hits, let k count reflected primes, and let E be the product of local root factors at additional primes of F_m. Original f_n=f_m=1, so W_n W_m=(-1)^k E. An odd k and independently certified E=1 would give opposite FULL signs. For a truncated selection there are also unselected factors at both endpoints. The calculation does not determine E, even if m is the least admissible index. An infinite collection of such full certificates, with both indices escaping to infinity, would suffice for H.

Height barrier for full-power floor: let t_n=u/v and t_m=u'/v' primitive, H_n=max(|u|,v), H_m similarly. If a modulus C divides u'v+uv' and t_m != -t_n, then C<=2H_n H_m. If C divides (u'v)^2-(uv')^2 and t_m²!=t_n² then C<=2H_n² H_m² (even the constant 1 suffices for a difference of nonnegative squares). Thus for a mixed floor preserving all prime powers of |F_n|, H_m >= sqrt(|F_n|/2)/H_n. For a pure reflection on C, H_m>=C/(2H_n). On a fixed compact real t-interval avoiding real sextic zeros, |F_n| is comparable to H_n^6; since log H_n=2 n² hat h(P)+O(1), a distinct mixed full-power floor must have m²>=2n²-O(1), and pure reflection on full |F_n| would require m²>=5n²-O(1) if it existed (inert obstruction may prevent it). These are lower bounds, not constructions; they do not apply to radical-only floors without control of the radical size. They explain why a small step or rounding to the nearest index cannot in general retain the full discriminant congruence information. No squarefree or height lower bound for radical assumed. Next task: optimize a partial reflection floor for neutral residual sign E rather than exact real distance; no proof E=1 infinitely often. No main or PR83 change.


## 30. Full-source reflection floor, x-only composite verifier, and neutral-old-support progressions (16 December 2026)

Status: exact modular ladder and finite full-source certificates Proved/Certified; all checks below executed in Python/SymPy. Infinite progressions with neutral known support and no additional primes up to a fixed cutoff Proved; residual global parity Open. Derived with ChatGPT, independent human review pending. Continues sections 28–29 in response to the owner's suggestion of rational rounding of a quadratically conjugated reflection. Consulted PR92 LOCAL_REFLECTION_BALANCE, PROBLEM_H_FIXED_DEPTH_DYADIC_AUXILIARY_SIEVE, PROBLEM_H_ONE_ROUGH_BASE_PARITY_CRT_EXTENSION and ROOT_PARITY_ORBIT_CONDITIONAL_CRT_SIEVE; the new computation is an actual complete-source floor, not a new hybrid sign density theorem.

### 30.1 Factorization-free verifier for a proposed floor

For modulus C prime to 6 use projective x-coordinates (X:Z). Doubling and differential addition for J with x(P)=1 give
    dbl(X,Z)=((X²-2Z²)²,4XZ(X²-2XZ+2Z²)),
    adddiff((X,Z),(Y,W))=((XY-2ZW)²,(XW-YZ)²).
The second formula represents x(U+V) when U-V=+/-P, by the usual identity x(U+V)x(U-V)=(x(U)x(V)-2)²/(x(U)-x(V))²; includes the projective exceptional values by extension. Start A=(1,0), B=(1,1), and for each binary digit of m, form S=adddiff(A,B), then set (A,B)=(dbl(A),S) for digit 0 or (S,dbl(B)) for digit 1. Inductively A,B are x(kP),x((k+1)P) and the difference remains P. The homogeneous pairs never simultaneously vanish modulo p>=5: doubling is the degree-four morphism on the Kummer line of good reduction; in adddiff simultaneous zero requires equal finite x with x²=2, hence the two points are opposite with double T, contradicting difference P (which is not T). Equal points would have zero difference; both at O impossible. This also proves primitive coordinates modulo arbitrary prime powers and their product, without needing a scalar modular inverse until the final t is needed.

Compute U=Z-X and homogeneous F(U,Z) modulo C. A gcd with C detects all chosen divisor support, even if the target index is enormous. For a given source t_n=u/v primitive with v unit mod C=|F_n|, check
    G_same=gcd(C,vU-uZ), G_opp=gcd(C,vU+uZ).
If G_same*G_opp=C, all source prime powers are preserved with equal/opposite coordinates (blocks coprime because source t and denominators are units at good hits). For squarefree source C, the exact product of local root factors from all shared primes at the two endpoints is Jacobi(-1,G_opp). Same holds if every exponent in C is odd; otherwise the radical symbol or correction is needed. This verifier requires no factoring of C, provided the stated squarefree/odd-exponent certificate is independently available. It is O(log m) modular ladder steps, not a general method of finding the destination m. In particular one can also sieve ANY proposed destination for new primes by computing gcd(F(U,Z), product of primes <=B outside the known set), using a separate ladder modulo that product. No enormous rational orbit coordinates are constructed.

### 30.2 Full source 3P and exact arithmetic progressions

Source t_3=-40/9, F_3=-2377273841=-307*7743563. Both primes verified by SymPy isprime (small deterministic range); archived W_3=-1. Compute exact point orders using BSGS to find an annihilating multiple in Hasse interval, then strip prime factors of that multiple. Orders:
    p=307 r=163; p=7743563 r=3872025=3²*5²*17209.
Original reductions (x,y)=(176,285),(3441589,286788). At 307 reflected t=175 attained at residues 23,140 mod163, with points (133,17),(133,290). At 7743563 retain residues +/-3 mod3872025. Exact CRT classes modulo L=631140075:
    286529853,313634028,317506047,344610222.
The least positive is 286529853. At every such index both original primes are ineligible, as the 307 eligibility flips and the other remains nonsplit. The original source has t<-1, so this example is arithmetic-only, not a real approximation of the reflected parameter outside J(R)'s range.

For all four representatives the composite-ladder value t_m mod C is 321788058, compared with t_3 mod C=1320707685. G_same=7743563, G_opp=307. Thus the full-source reflection is checked directly modulo the composite. The residues D(t_m) mod p² (in order 307,7743563) are respectively
    (42980,39259260412086)
    (2149,16557193483844)
    (31314,56922784485303)
    (13815,19662083478576).
Nonzero multiples of p certify both source prime valuations exactly one at these destinations. At the source the corresponding residues are (69382,22269248217920). By the formal kernel exponent p modulo p², replacing m by m+k*L*C preserves all these certificates, L*C=1500392790304278075. Each such progression contains infinitely many distinct rational orbit parameters.

The floor can also be optimized for eligibility rather than literal reflection. Exact modular factorization of D and BSGS at the same two primes give the complete accessible t classes:
    p307: t268 eligible at +/-37, t175 ineligible at +/-23, t132 eligible at +/-3, t39 ineligible at +/-53 (all mod163);
    p7743563: t4301975 ineligible at +/-3 only (mod3872025).
Thus allow the second nonsplit root t39 at307, reducing the least positive destination to 131648853. The eight classes modulo L are 131648853,162625047,286529853,313634028,317506047,344610222,468515028,499491222. Both smallest new representatives have valuations exactly one at both old primes, verified mod p². This is a genuine extra degree of freedom for parity-only rounding.

### 30.3 New-support screen without constructing destination sextic

Executed binary ladder modulo the product of ALL primes 5<=p<=10000 except 307, then a gcd with the evaluated homogeneous F. Tested candidates m=m0+kL for 0<=k<30 for each listed m0, requiring both old prime valuations exactly one. First passing examples with no additional prime <=10000:
    m0=131648853, k=8, m=5180769453;
    m0=286529853, k=2, m=1548810003;
    m0=313634028, k=1, m=944774103.
All have m=3 mod6. These are new full-source certificates with a finite new-support screen, not complete root numbers. For even m on the literal-reflection progressions, the retained residue +/-3 mod3872025 forces m=2 or8 mod10, so 23 occurs, but is ineligible on the original orbit. Include it as a third known neutral prime. Screening with the prime product also excluding 23 shows m=313634028 itself (m=0 mod6) has no other prime <=10000, and D(t_m) mod529=253 certifies v23(F_m)=1 (t_m=18 mod23). Thus both period-six control labels can be realized on infinite arithmetic progressions while the old support is neutral and the new support below 10000 is absent or known neutral: simply refine the step by the lcm of the finite reduction orders in the screen, and by the old-prime-square periods and 6. This proof of infinite progressions is only for FIXED cutoff, no assertion for all cutoffs simultaneously.

For the odd representative 1548810003, let R_m=|F_m|/(307*7743563) on the valuation-one progression. Then R_m is coprime to the removed source, has no prime <=10000, and W_m=(-1)^number of eligible primes in R_m. More explicitly Jacobi(2uv(v²-u²),R_m)=J_3(m) since both removed eligibility symbols are -1 and their product +1. Hence W_m=J_3(m)*(-1)^(Omega(R_m)+even-valuation-eligible-count(R_m)). For the even representative 313634028 remove 23 as well, changing this Jacobi factor to -J_3(m) because the three removed primes are ineligible and have valuation one. Thus the two simple control labels must be distinguished from the residual labels after removing known primes. The unknown cofactor can be enormous and no claim is made that its parity is now easy. The correct residual neutral condition is simply that the number of eligible primes outside the known neutral support is even. No independent certificate of that condition for any of these new destinations was obtained.

Replay details: /tmp/floor_full.py, Python 3 standard arithmetic with SymPy factorint for the small annihilating multiples, factor_list of D over the two prime fields and sqrt_mod; x-only ladder checked against affine scalar multiplication at indices 1..299 at both primes, including O. All assertions passed. This section records the actual algorithm and outputs; no standalone script committed, no full CI or human review. No main or PR83 change.

Next target: exploit the much cheaper composite-modulus verifier to choose moving destinations based on independent residual parity certificates rather than real distance, and prove infinitely many such certificates. The current construction gives infinitely many exact old-support-neutral destinations but does NOT establish the sign of any one full new specialization. The earlier global tail obstacle remains.


## 31. Primary-only reflection floor and fixed algebraic collision envelopes (16 December 2026)

Status: exact envelope and its nesting/size bounds Proved (using archived rank-seven independence); one depth-one envelope computed and two destination gcd certificates PASS. Full sign and infinite neutral-defect intersection Open. Derived with ChatGPT; independent human review pending. Continues 28–30: restrict the arithmetic floor to one auxiliary prime-adic component instead of expanding the numerical small-prime cutoff. Consulted PR92 LOCAL_REFLECTION_BALANCE, PROBLEM_H_FIXED_DEPTH_DYADIC_AUXILIARY_SIEVE, PROBLEM_H_ONE_ROUGH_BASE_PARITY_CRT_EXTENSION and ROOT_PARITY_ORBIT_CONDITIONAL_CRT_SIEVE. Unlike a primary sieve by order size, the present finite envelope is an actual integer computed from a fixed source and the marked sextic divisor.

### 31.1 Primary floor and exact bounded-depth envelope

Fix source n>=2, auxiliary prime q, and a>=0. A rational floor destination m is primary-compatible at p to depth a if
    r_p/gcd(r_p,m-n) divides q^a,
or, for unoriented x-coordinates, the same condition with m+n. Here r_p is ord(P mod p). For a fixed finite set of primes this condition can be realized by CRT whenever local target residues are compatible: preserve the prime-to-q part of the source index, and alter its q-primary component. For the source n=3 and q=163 the old prime orders are 163 and 3872025, coprime, so reflecting at307 and retaining the original x at7743563 is possible. A finite ordinary integer destination need NOT preserve the prime-to-q part at all other primes. A formal profinite index can be defined by keeping every component other than q equal to n and choosing the q-adic component in 23 mod163 (or the other reflected residue), but this is not an integer orbit point. No global finite-CRT-to-full-support transfer is asserted.

Let h(x)=D(1-x)=x^6-6x^5-15x^4+100x^3-189x^2+162x-54, theta a root and K=Q(theta). Choose the marked point A with x=theta; its y-coordinate need not be in K. For j=q^a, multiplication by j on J descends to a Kummer-line morphism. Write x([j]A)=X_j/Z_j in projective coordinates in K, and x([jn]P)=U_j/V_j in primitive integer coordinates. Define
    E_(q,a;n)=abs Norm_(K/Q)(V_j X_j-U_j Z_j),
with integral Kummer coordinates obtained by the ladder below. It is a nonzero integer: a vanishing cross determinant at an embedding would give [j]A=+/-[jn]P, contradicting the archived independence of P and the marked points modulo torsion (elliptic_circle_zeta_literature.md section12). At any good p|F_m with either primary compatibility condition, reduction of mP is a signed marked point, so after multiplying by j its x-coordinate is x([jn]P). The corresponding prime of K divides the cross determinant. Thus p|E. This proof uses only the local order relation, not accessibility heuristics or the size of p. Exclude 2,3,23 for convenience in comparing root fields and good support. Projective equality includes the case where both multiples reduce to O. With the good-prime primitive projective coordinates below, the same argument bounds common valuations if congruences are imposed modulo prime powers with the actual lifted point orders. No such strengthened valuation requirement is needed here.

The good-prime radical supports of these envelopes are nested in a: equality of Kummer coordinates is preserved by the multiplication-by-q morphism. Conversely a prime of K where the depth-a cross determinant vanishes records a reduction where [q^a]A=+/-[q^a n]P, i.e. one of A-nP or A+nP is killed by q^a. This is a finite algebraic collision list, not necessarily an accessible hit at the chosen destination. By canonical-height quadratic growth over the fixed field, primitive ideal/projective representations give log of the good-prime support (and bounded-height cross determinants) O(q^(2a)*(1+n^2)). For the explicitly normalized integral ladder the same bound follows directly from its degree-four recurrences: logarithms of coefficient heights at each binary step are at most four times the maximum previous height plus a constant depending only on h and x(A), giving O(j^2); the rational source ladder gives O((jn)^2). Norm has fixed degree six. Thus the envelope size is independent of destination m. No claim that these integer envelopes are easily factored, or that the parity of their complete prime support follows from a Jacobi symbol.

### 31.2 Exact integral and modular computation

In R=Z[x]/h(x), with z=x(A)=x, the general fixed-difference Kummer ladder is
    dbl(X,Z)=((X^2-2Z^2)^2,4XZ(X^2-2XZ+2Z^2)),
    diffadd((X,Z),(Y,W))=((XY-2ZW)^2,z(XW-YZ)^2).
Use start (1,0),(z,1), binary ladder as in 30.1. Divide each pair by the common integer gcd of its twelve coefficients (never introduce rational denominators). At a good prime dividing F_m the base z is nonzero and z is not the 2-torsion x-coordinate; the doubling and fixed-difference addition cannot have simultaneous zero coordinates at any root of h, by the same argument as 30.1, with the fixed difference A rather than P. In particular no good prime is lost by this integer gcd normalization. For the rational source use z=1. Exact ring products are reduced by monic h; calculate the norm of the cross determinant via the determinant of its six-by-six multiplication matrix in the basis 1,x,...,x^5, using fraction-free Bareiss elimination.

Executed Python /tmp/primary_envelope.py for n=3,q=163,a=1. Full E has 1193270 bits. Removed valuations:
    2:55011, 3:45477, 23:0, 307:8, 7743563:1.
The remaining integer E' has 1066090 bits; SHA256 of its lowercase hexadecimal ASCII representation without prefix or newline:
    2e815536670607d38f1f07026c9b5ef28bbed274da405788a23070a1f3b3ebf7
Two independent executions of the exact norm produced identical bit counts, valuations and digest. Pure-Python huge-modulus destination checks timed out; switched to compiled C++ using GMP (g++ -O2 ... -lgmpxx -lgmp). The complete exact gcd checks actually returned
    gcd(E', F_286529853)=1
    gcd(E', F_313634028)=1
using the homogeneous binary sextic evaluated at the projective ladder coordinates modulo E'. The coordinates are primitive modulo every retained prime so this detects the true divisibility support; no rational coordinates of either giant destination were constructed. The subsequent candidate checks did not complete before the command timeout and are not reported as PASS.

Therefore at each of these two destinations EVERY new good discriminant prime outside {307,7743563} fails both depth-one primary relation tests:
    r_p/gcd(r_p,m-3) does not divide 163,
    r_p/gcd(r_p,m+3) does not divide 163.
This is not merely absence of primes below a cutoff: it excludes a complete class of collision primes even of enormous size, at these fixed destinations. It does not mean that all other primes have reduction order divisible by 163^2: a prime can instead have a prime-to-163 factor in the quotient of orders. The full floor is not globally primary-compatible; consequently gcd=1 cannot be interpreted as absence of all new hits of 163-adic depth <=1. A fixed finite set of excluded primes can be frozen along infinite progressions by lcm of their orders, even without computing that lcm (existence only). The two destinations themselves retain the certified old neutral support of section30.

### 31.3 Remaining objective and limits

For a truly primary-only profinite floor, every new hit at depth <=a belongs to this finite envelope. For finite integer floors we must separately control (i) genuinely deeper primary hits and (ii) hits at primes where the prime-to-q index has not been preserved. The family of envelopes gives a precise algebraic replacement for a crude prime cutoff and a factorization-free gcd verifier of a candidate's overlap with each finite-depth collision population. It does not yet give the parity of the unbounded residual support, certify any new complete W, or show that a primary-only profinite floor admits a rational representative with the same full sign. A useful next step would be a uniform estimate or an exact parity relation for the newly entering primary-depth blocks, together with a legitimate finite-to-infinite approximation argument. No new H claim, no full CI or human review; main and PR83 untouched.


## 32. Elliptic-divisibility norm recurrence and eventually periodic primitive-block characters (16 December 2026)

Status: exact recurrence and eventual periodicity of weighted quadratic characters Proved; independent finite norm replay and local channel audit PASS. Unweighted eligible-support parity, accessibility projection, and integer-floor transfer Open. Derived with ChatGPT; independent human review pending. Continues section 31 in response to the owner's request for a recurrence of the nested envelopes. Consulted PR92 KUMMER_DIVISION_POLYNOMIAL_BENCHMARK, PROBLEM_H_DECOUPLED_PRIMARY_AUXILIARY_POWER_SIEVE (filename discovery), ROOT_PARITY_RING_INVOLUTION_DEFECT, ROOT_PARITY_ARITHMETIC_SUPPORT_RANK, and ROOT_PARITY_RING_GENUS_RATIONAL_FUNCTION_RIGIDITY (last three read). The novelty here is the exact identification of the moving collision envelope with the denominator norm of ONE fixed algebraic difference point, and its primitive-block weighted character periodicity. No new complete orbit factorization.

### 32.1 Signed-point field and denominator-norm identification

Fix source B=[n]P, a marked point A=(theta,y_A) with h(theta)=0, K=Q(theta), L=K(y_A), y_A²=theta(theta²-2theta+2). The signed field is degree 12 by the existing signed-point certificate. Set R=A-B, R_a=[q^a]R, for an odd prime q outside S={2,3,23}. At every prime ideal w of L above a rational prime outside S, define b_a(w) as the valuation of the formal parameter z=-x/y at R_a if R_a reduces to O, and zero otherwise. This defines an integral ideal b_a supported away from S. It is the square root of the good x-denominator ideal, not the denominator of an arbitrary evaluation of z at affine points. All R_a are nonzero and nontorsion by the earlier independence theorem.

At a good place the pullback of the diagonal on P1 x P1 under x x x is the sum of the diagonal and antidiagonal on J x J. Indeed generically x(U)=x(V) iff U=V or U=-V, each with multiplicity one; the equality of Cartier divisors extends also at O and 2-torsion (both branches contribute at their intersection). Equivalently the local intersection valuation of the cross determinant of primitive x-coordinate pairs equals the sum of formal-parameter valuations at U-V and U+V. This is valid on the smooth elliptic model with good reduction and p!=2. Apply to U=[q^a]A,V=[q^a]B. The quadratic conjugation over K sends A-B to -(A+B), swapping the two denominator valuations. Since L/K is unramified outside S, summing with residue degrees over all primes above a prime of K shows that the two signs together give exactly ONE denominator ideal norm in L, not its square. In precise notation, let E_a^g be the positive integer E_(q,a;n) from section 31 stripped of 2,3,23, using its primitive ladder coordinates. Then
    E_a^g = N_(L/Q)(b_a).
To see the residue-degree factor explicitly: for each p, the sum of f(w/p)*(b_a^-(w)+b_a^+(w)) over w|p equals twice the corresponding sum for b_a^- by conjugation. The same sum equals twice the sum of f(v/p)*v(det) over v|p in K. Cancel the factor two. There is no assumption that the rational p splits completely or is accessible. The primitive ladder coordinates of section 31 are primitive at all places outside S, since x(A) and its ordinate are nonzero modulo those primes (resultants in section 12).

### 32.2 Exact quotient recurrence by one division polynomial

Write psi_q for the standard q-division polynomial and phi_q=x psi_q²-psi_(q-1) psi_(q+1) for the x-multiplication numerator. Since q is odd, psi_q is a polynomial in x of degree (q²-1)/2 with leading coefficient q. The homogeneous pair (phi_q,psi_q²) of degree q² represents [q] on the Kummer line. At good primes, including characteristic q, it is a morphism without common zeros (multiplication on the smooth elliptic curve descends to the Kummer quotient with degree q²).

For every good w,
    v_w(psi_q(R_a)) = b_(a+1)(w) - q² b_a(w).
For integral x(R_a) this follows from primitive homogeneous coordinates and the denominator formula. If R_a reduces to O, x has valuation -2 b_a(w) and the monic leading term of phi_q gives valuation -2q² b_a(w), which yields the same equality. In particular, as ideals away from S,
    b_(a+1) = (psi_q(R_a)) b_a^(q²),
    B_(a+1) := b_(a+1)/b_a = (psi_q(R_a)) b_a^(q²-1).
Consequently
    E_(a+1)^g = |N_(L/Q)(psi_q(R_a))|_g (E_a^g)^(q²),
where |_g means positive absolute rational value with all rational S-valuations removed (it may be a fraction). The formula gives exact quotient, not just support. In the squareclass group of ideals away from S, B_(a+1) and (psi_q(R_a)) coincide since q²-1 is even. Similarly E_(a+1)^g/E_a^g has the rational squareclass of the stripped norm of psi_q(R_a).

At w outside S above p!=q, let d be the first depth at which the reduced R is killed by q^d, if such a depth exists. Equivalently its reduction order is exactly q^d (d=0 allowed). The formal group [q] is an isometry on its maximal ideal, so b_a(w)=0 for a<d and is one fixed positive e_w for a>=d. Otherwise all b_a(w)=0. Thus B_a for a>=1 is integral and consists of newly entering prime ideals, each with its first collision valuation, outside q. Different depth blocks are pairwise coprime as IDEALS away from q; E_0's support there is disjoint from all B_a as ideals in L. They need not have coprime rational norms because distinct w over one p can enter at different depths. At primes above q, after entering the formal group and reaching the logarithm convergence radius, the valuation grows exactly by v_w(q) per step, a fixed exceptional contribution. For q=163 the field is unramified there and this increment holds from the first positive valuation by the good formal group. These conclusions are independent of any conjecture about squarefree denominator values. Siegel on J minus O over L implies infinitely many distinct good prime ideals enter across the depth blocks: otherwise all infinitely many [q^a]R would be integral outside one finite set. In fact any rational prime outside S union {q} contributes to at most [L:Q]=12 distinct primitive depth blocks. Therefore the rational primitive support also grows without bound. This does NOT imply that the new primes are accessible on the P-orbit.

### 32.3 Eventual periodicity of the exact weighted quadratic character of the new blocks

Let beta be a fixed totally positive element of L* that is a unit outside S (e.g. gamma=2t(1-t²), with t=1-theta, or beta=3, or 3 gamma). Gamma is totally positive in L: the cubic g(s) has precisely one positive real root (Descartes' rule; g(0)<0 and positive leading coefficient), giving two real sextic roots +/-sqrt(s), with sqrt(s)>1. At the positive root the signed ordinate radicand is negative, so there are no real places of L over that root; at the negative root gamma>0. Its S-unit property follows from the norm resultants already archived. Define
    C_a(beta) = product_(w outside S union {q}) (beta/w)^(v_w(B_a))
for a>=1, using the quadratic residue symbol in the residue field of L. This weights each prime ideal by its primitive collision valuation, NOT by one per rational prime. By 32.2, for w outside S union {q}, the exponent may be replaced by v_w(psi_q(R_(a-1))) modulo 2. Since beta is a local unit and the residue characteristic is odd there, the quadratic Hilbert symbol with psi_q(R_(a-1)) equals this weighted residue symbol. Global quadratic Hilbert reciprocity thus gives the exact identity
    C_a(beta) = product_(w above S union {q}) (beta,psi_q(R_(a-1)))_w.
All infinite-place contributions are trivial by total positivity. No prime factorization of B_a is required to compute the right side, only fixed local fields. One should evaluate a suitable squareclass using local arithmetic, not the enormous global division-polynomial value if unnecessary.

Furthermore C_a(beta) is EVENTUALLY PERIODIC in a. Proof: at each w|S the compact group J(L_w) has an open formal subgroup U which is pro-p (and may be chosen torsion-free). Since q!=p, [q] is an automorphism of U. The preimage H of the prime-to-q subgroup of the finite quotient J(L_w)/U is a compact subgroup on which [q] is an automorphism and which contains no nonzero q-torsion. All R_a eventually belong to H. The only zeros of psi_q on J in characteristic zero are the nonzero q-torsion points. Its pole at O has even order q²-1 and leading coefficient q in the formal parameter, so the map
    T -> (beta,psi_q(T))_w
extends continuously to H by assigning (beta,q)_w at O. A finite-valued continuous function on a compact p-adic group is constant on cosets of some open subgroup U' contained in U (compactness and a finite subcover; choose a sufficiently deep formal subgroup). Multiplication by q acts bijectively on H/U', a finite group. Hence this local sequence is periodic from some depth onward. At w|q, after killing the finite q-primary component of the reduction of R, either the reductions remain nonidentity of order prime to q, in which case psi_q is a unit, or all R_a lie in the formal kernel. In the latter case v_w(psi_q(R_a))=v_w(q)-(q²-1)b_a(w) eventually, by the formal group logarithm and 32.2. Its parity is constant. Since beta is a unit at w|q, the Hilbert symbol is eventually constant. Taking an LCM of the finitely many local periods proves the assertion. No uniform bound or explicit period for q=163 computed here.

The theorem permits any finite list of totally positive S-unit labels simultaneously, giving a finite periodic vector of weighted quadratic characters. It is a genuine recurrence of part of the primitive-envelope arithmetic, including genuinely new prime ideals, and not a recurrence for their number. In particular it does NOT imply that the distinct eligible-prime parity of the primitive blocks is periodic. For sign purposes there is also the projection from prime ideals of L (potential target/sign channels) to the single actual degree-one accessible hit at an integer destination. A primitive block can contain multiple channels at one p, and can contain higher-degree prime ideals that do not give rational hits. Neither issue may be dropped.

### 32.4 Executed exact checks, distinct from section 31

1. Exact norm recurrence independently checked for the same source n=3 but auxiliary q=5 (small enough for separate direct number-field calculation). In K=Q[x]/h, L=K[y]/(y²-x(x²-2x+2)), form x(R)=((y-287/27)/(x-49/9))²+2-x-49/9. Use
    psi_3(X)=3X^4-8X^3+12X²-4,
    psi_5(X)=16 (X³-2X²+2X)^2 (2X^6-8X^5+20X^4-40X²+32X-16)-psi_3(X)^3.
Compute N_(L/K)(psi_5(R)) by conjugation and N_(K/Q) by exact 6x6 Bareiss determinant after clearing denominators. Separately compute E_0,E_1 with the Kummer ladders. Python Fraction/SymPy output:
    norm psi5 numerator bits, denominator bits 998 748
    E0 2377273841 E1 bits 993 good quotient bits 962
    E1/E0^25 = good norm psi5 PASS
This is an independent numerical-algebraic check of 32.2, not a recomputation of the earlier giant q=163 envelope.

2. At p=307 and 7743563, factor h modulo p, lift each linear root to p^4 by Newton, and compute the cross determinant at depths zero and one for q=163. Both primes are prime by deterministic small-range isprime. At 307 h splits into six linear factors; exact table (t mod p, ordinate splitting, gamma character, v0, v1, increment):
    39     +  -  0  2  2
    132    +  +  1  2  1
    147    +  -  0  0  0
    160    -  +  0  0  0
    175    +  -  0  2  2
    268    +  +  0  2  2
At 7743563 factor degrees are 1,1,2,2. The two linear channels give:
    3441588  -  +  0  0  0
    4301975  +  -  1  1  0
The archived total envelope valuation one confirms the nonlinear channels at the latter prime contribute zero. At 307 all four entering or persisting root channels have both ordinates rational and both multiplied x-coordinates at O, since P has order163 and these four x are in <P>. Their new cross-determinant valuations 2 are sums of two positive formal valuations, hence one each. Of these eight signed degree-one places of L, one had already entered at depth zero (t132, ordinate equal to source). Thus exactly SEVEN new signed prime ideals enter at depth one over p307, three eligible (one at t132 and two at t268), four ineligible. The combined weighted gamma character is +1, while the product of -gamma-character over the seven newly entering ideals is -1. The actual reflected floor at residue23 selects ONLY t175 with ineligible sign, not the whole signed primitive block. This explicitly displays both missing distinctions: unweighted count and selection of accessible hit. At the source p7743563 there is no new primitive contribution.

3. Reuse the already verified hex file from section 31 (no rerun of its norm). For q=163,n=3, the good rational primitive quotient E_1^g/E_0^g is E' times 307^7 (the 7743563 valuation cancels). Exact modular calculation: E' mod24=19; primitive quotient mod24=1. Jacobi symbols for d=-1,2,3,-3,6,-6 are all +1. These are rational constant-character checks, not the full beta=gamma ideal-symbol computation; no assertion that the depth-one result is constant at every depth. The q=5 norm identity and all local checks were actually executed in /tmp/check_primitive_norm.py and /tmp/primitive_depth_parity.py; no standalone script archived this turn. No new large prime factorizations or primality claims.

### 32.5 Next target

The weighted norm-character half of the primitive-depth recurrence is now rigorous. The outstanding arithmetic step is to recover or bypass the unweighted number of eligible accessible hits, and to transfer a primary-only profinite state to an actual integer destination without unbounded non-primary interference. A periodic weighted character does not imply periodic global root numbers, even if all primitive valuations happen to be one. The finite p307 computation illustrates why. No proof of an infinite independently certified neutral-defect suborbit, no new complete W, full CI or independent review. No main or PR83 change.


## 33. Compatible reflection as an exact local analytic involution and all-precision rational floor (16 December 2026)

Status: local analytic involution, valuation preservation and finite-prime simultaneous lifting Proved; explicit 307-adic lift and 27 inverse checks PASS. Global neutral residual parity remains Open. Derived with ChatGPT; independent human review pending. Continues sections 28–32, returning to the owner's central goal of a compatible reflection. Consulted PR92 LOCAL_REFLECTION_BALANCE (which proves mod-p balance and mentions nondegenerate valuation distributions, but does not construct the analytic reflection), PROFINITE_599_FROBENIUS_RESTRICTIONS and PROBLEM_H_DECOUPLED_PRIMARY_AUXILIARY_POWER_SIEVE. The new step is an exact all-prime-power involution of local index discs, and an independently reproducible rational approximation of that map, not a further finite-prime screen.

### 33.1 Analytic reflection between local index discs

Take p outside {2,3,23}, r=ord_p(P), H=[r]P. Suppose H has formal-parameter valuation exactly one. The formal logarithm of J identifies the good first formal kernel with p Z_p (p odd, good reduction); log(H) has valuation one. Thus u -> [u]H for u in Z_p, defined by continuity of integer multiplication, is an analytic isomorphism onto the first formal kernel.

Suppose a,b are residue classes modulo r such that t(aP)=t_0 mod p is a sextic root and t(bP)=-t_0 mod p. Their ordinates are nonzero because the resultant with (1-t)(1+t²) is supported at 2,3. The coordinate t=1-x is etale on both reduction discs: its differential is -2y times the invariant differential. Each map T_a(u)=t(aP+[u]H), T_b(v)=t(bP+[v]H) is an analytic bijection from Z_p to its t-coordinate ball of radius p^(-1); this follows also by lifting the chosen nonzero ordinate by Hensel for every t in the ball. The normalized derivatives T'_a/p and T'_b/p are units. Consequently
    R_ab(u)=T_b^(-1)(-T_a(u))
is a well-defined analytic isometry from Z_p to Z_p; the reverse R_ba is its inverse. Its derivative is -y(aP+[u]H)/y(bP+[R_ab(u)]H), a p-adic unit. The two possible b classes (opposite ordinates) give equivalent reflected parameters; choose one orientation consistently.

The evenness of D now proves the exact local identity D(T_b(R_ab(u)))=D(T_a(u)), including all valuations, not only mod-p hits. At p=7 mod12 the local root factor flips because gamma(-t)=-gamma(t) and (-1/p)=-1. This all-precision identity is independent of whether the discriminant valuation is odd or even. It transports the actual local factor and reverses the corresponding local combined defect from section 26, as long as the same comparison character is used. It does not require the squarefree assumption of the circle-level pair proof. At p=7 mod12 of cyclic index 2 the existence of b follows from the previously proved finite-field reflection theorem; nondegenerate formal depth is the additional hypothesis here. If depth is s>1, the two coordinate balls have radius p^(-s) and need not be reflected balls of one another; equality mod p^s is then required, not just mod p.

### 33.2 Explicit 307-adic involution and digit-lifting algorithm

At p=307, r=163, a=3, b=23, the known finite-field reductions are (176,285) and (133,17). Use section 30's x-only ladder modulo p². The measured normalized finite differences
    (T_a(1)-T_a(0))/p =194 mod307,
    (T_b(1)-T_b(0))/p =185 mod307
are both units. The first one certifies formal valuation exactly one: if H lay in the second formal kernel then the t-coordinate difference would vanish mod p². They agree with the invariant-differential ratio -285/17=218 mod307 for the reflection derivative in the u,v coordinates. To lift m_k=23 mod163 with t(m_k P)+t(nP)=0 mod p^k to precision k+1, change m_k by j*163*p^(k-1), j mod p. Compute the slope from the two ladder values mod p^(k+1) and divide the difference by p^k. It is a unit (the normalized derivative). The unique j is obtained by one linear congruence; no search of 307 candidates or new discrete logarithm required. The opposite disc 3 mod163 is handled by the identical algorithm. The executed Python script code/verify/pr93_padic_reflection_floor.py (commit 9457d963e23b93b714f2e25ad4a17d0763dd0df8) tests the inverse composition for nine source local parameters 0,1,2,7,43,307,308,1638,94248 at precisions 2,3,5: all 27 exact round trips PASS.

### 33.3 Simultaneous all-precision rational projection with the entire source support at 3P

The other source prime is ell=7743563 with reduction order s=3872025, as verified in section 30. Exact gcd(163*307,3872025*7743563)=1. At precision k retain the source ordinate at ell by imposing m=n mod s*ell^(k-1), which suffices to retain the entire point mod ell^k because the formal kernel modulo ell^k is killed by ell^(k-1). The reflected target at 307 is one unique index class mod 163*307^(k-1) in the b disc. These moduli are coprime at every k, so CRT gives a unique joint index class modulo M_k=163*s*(307*ell)^(k-1). This is a simultaneous arithmetic floor for arbitrary precision, not just one-digit compatibility. It works for every source n in the a disc satisfying the chosen source congruence at ell, and the construction with opposite local reflection at 307 and unchanged ell component is involutive on the product of the local index discs. There is no requirement that the smallest positive CRT representatives form a literal integer involution across precision levels.

Actual exact output for source n=3, b=23, retaining the oriented n=3 residue at ell:
    k | 307-adic lifted index a_k | least positive joint CRT destination
    1 | 23 | 313634028
    2 | 1490 | 1190395766684527653
    3 | 13212314 | 1567985495700238310788946103
    4 | 4237923739 | 3378050471242697063674169713321775478
    5 | 244769948398 | 1048665072649236177084189433794661318191996753
    6 | 3140586872724 | 15220453846200945947570272470741301642232250229056521778
    7 | 18672472298002446 | 107128924608807475455667249804470840585021908461591934420186831403
    8 | 22944611813565301062 | 95440822537919085390782017100348523509427434323230654345904647833002212378
All eight modular reflection and retention congruences checked. At k>=2 both original primes' valuations are exactly one, since both D-values agree with the source mod the corresponding prime squares. Their local factor products at the destination are +1; the source has product -1. No giant rational coordinates constructed, no new full factorization or global W computed. These destinations escape every finite set as k grows: otherwise some fixed rational orbit point would satisfy t_m=-t_3 in Q_307, hence as rationals, impossible (already -t_3>1; more generally section 28's Fermat obstruction). Every k also gives infinitely many rational destinations in the resulting progression. A finite family of such local transformations at primes with pairwise coprime lifted periods can be combined in the same way. General shared periods require CRT compatibility; no assumption of universal simultaneous solvability.

### 33.4 Add real compatibility without changing any finite precision

Although the fixed source 3P cannot be reflected in J(R), choose instead source indices in the progression n=3 mod M_2. The original source reductions and exact valuations at the two selected primes remain unchanged. The real group is connected and the fixed-step orbit dense; infinitely many of these sources satisfy -1<t_n<1, e.g. in an arbitrarily small open interval about 1/2. For each such n and each k>=2, the preceding local lift produces a nonempty destination progression, dense again in J(R). The reflected real parameter -t_n belongs to the interior of the parameter range, so for every positive epsilon there are infinitely many integer destinations with |t_m+t_n|<epsilon, together with BOTH p-adic congruences to precision k. In particular one may construct sequences of disjoint source/destination index pairs, both tending to infinity, with arbitrarily improving real and selected p-adic reflection accuracy. This is an existence theorem by density; no numerical real logarithm or effective small-index bound asserted. The selected prime valuations remain one, and the selected local-factor products differ by -1. Unlike 3P, the variable sources may have other discriminant primes, so the selected support need not be their entire support.

### 33.5 What this solves and what it does not

The owner's proposed floor is now an exact analytic reflection locally, with arbitrarily precise rational projections and real compatibility for infinitely many variable sources. It eliminates the earlier issue that a one-digit floor might corrupt the valuation-dependent Jacobi corrections at the selected primes. It does not eliminate the residual primes: by the canonical F.18 squarefree-kernel theorem (Faltings), all sufficiently large destinations of the fixed-source 3P lift have an odd-valuation prime outside the two selected primes and any other fixed finite set. Thus even improving local precision indefinitely cannot by itself remove new support. Exact full rational reflection is excluded by section 28. For the actual full signs we still need a parity-only argument on the extra support (at the destination, and at both endpoints for variable sources). This distinction is essential; there is no inference from convergence in selected local fields to global root-number convergence. No proof of H, no new complete root number, full CI or independent human review. Main and PR83 unchanged.


## 34. Reflection collision square norm and unique residual target over the entire first-layer composite (16 December 2026)

Status: reflection norm identity and unique-target criterion Proved; full 163-layer residual gcd, derivative, scalar-root and character certificates executed PASS. Extension to full parity involution Open. Derived with ChatGPT; independent human review pending. Continues sections 31–33, focusing on whether new residual channels can be paired by the same primary reflection. Consulted PR92 LOCAL_REFLECTION_BALANCE, PROFINITE_599_TORSION_LAYER_RESULTANT and ROOT_PARITY_COMPONENT_PAIRING_BALANCE. No old envelope regeneration required; reused its exact residual hex integer. No new complete root number.

### 34.1 Reflection collision envelope independent of the source index

Write h(x)=D(1-x), K=Q(theta) with h(theta)=0, t=1-theta, s=t², K0=Q(s). The involution sigma:theta->2-theta (t->-t) fixes K0. Let (X_a,Z_a) be the integral projective Kummer coordinates of [q^a]A from section31, with A a marked point. Set H_a=X_a sigma(Z_a)-sigma(X_a) Z_a. Independence of the marked points modulo torsion ensures H_a!=0 in characteristic zero, since equality of multiplied x coordinates would force the reflected distinct targets to agree up to sign and torsion. The anti-invariance sigma(H_a)=-H_a implies H_a=t G_a(s) with G_a a polynomial of degree<=2 in s, over Q (for the integral ladder used here it is integral, by polynomial division by x-1 and expansion in x-1). Since Norm_K0/Q(s)=1,
    Norm_K/Q(H_a) = -Norm_K0/Q(G_a)^2.
Thus the reflection-collision support is captured by the absolute cubic norm R_a=|Norm_K0/Q(G_a)|, exactly the square root of the absolute sextic norm. At a good rational prime p, if two orbit hits t_n and t_m are reflected modulo p and r_p/gcd(r_p,m-n) divides q^a, their [q^a] images agree. The same conclusion holds with m+n for the x projection. Therefore p divides R_a (t is a unit at all good sextic roots). The bound and identity are independent of the source n. This is a square norm from the two opposite algebraic roots, NOT a proof of even unweighted eligible-prime count.

Executed exact Python calculation /tmp/reflection_collision.py using the Kummer ring ladder from section31 at q=163,a=1, substitution x->2-x and a cubic norm via a 3x3 Bareiss determinant. R_1 has 298403 bits. Its valuations:
    2:55014,3:45477,23:0,307:4,7743563:0,163:0.
After removing these primes, R'_1 has 171277 bits, lowercase hexadecimal ASCII (no newline) SHA256 93ce6f4bde9017c27f79480dd57fd99af79b519ec7de0b9a094b6292faa0c1a7.
For the previously computed 1066090-bit E' = first source-collision envelope at n=3, q=163 stripped of 2,3,23,307,7743563, the exact result is
    gcd(E',R'_1)=1.
Hence not one genuinely new depth-one residual prime permits opposite target roots within the same primary fiber. A separate batched prime-product gcd through 2,000,000 found no factor of E' in that interval (all prime products generated by SymPy, exact gcd); not a claim about larger factors.

### 34.2 Stronger full-fiber uniqueness, not restricted to opposite roots

Use a=1,n=3,q=163, (X,Z)=(X_1,Z_1) in K, (U,V) primitive integer Kummer coordinates for [489]P. For variable z let
    P(z)=Norm_K/Q(V X-z Z).
Thus P(U) is the signed source envelope. All p|E' satisfy p outside {2,3,23,163}, h separable, and the ladder coordinates primitive at every root. If two geometric roots of h have V X-U Z zero, then both P(U) and P'(U) vanish modulo p, since the norm over the six geometric roots is a product and every derivative term retains at least one vanishing factor. Moreover V is a unit modulo E' by the computed gcd below. Therefore P(U)=0 mod p and P'(U)!=0 mod p ensure exactly ONE geometric sextic root matches the primary fiber over each p, and the corresponding Z is a unit. Frobenius fixes that unique root, so it is rational mod p. The point [489]P is finite and not 2-torsion at all p|E', certified by gcd(E',V)=gcd(E',U(U²-2UV+2V²))=1. If a chosen ordinate over that unique root were nonrational, Frobenius would negate A, and [163]A=+/-[489]P would be both rational and negated by Frobenius, forcing 2-torsion, contradiction. Thus the target ordinate splits as well. Exactly one of its two orientations satisfies [163]A=[489]P. This does not imply the target belongs to <P mod p>.

Exact composite computation: direct integer dual-Bareiss derivative calculation timed out and is NOT a PASS. Replaced with modular Newton identities in (Z/E'Z)[x]/h using GMP C++. Let H=VX-UZ, J=-Z. For i=1..6 set s_i=Tr(H^i), d_i=i Tr(H^(i-1)J) mod E'. Newton recursion for elementary symmetric coefficients e_k, derivative f_k:
    k e_k = sum_(i=1..k) (-1)^(i-1) e_(k-i)s_i,
    k f_k = sum_(i=1..k) (-1)^(i-1)(f_(k-i)s_i+e_(k-i)d_i),
with e_0=1,f_0=0; k invertible mod E'. Trace of basis 1,x,...,x^5 = (6,6,66,186,2262,10086), computed directly by multiplication matrices. e_6=P(U), f_6=P'(U). Executed results:
    e_6=0 mod E', gcd(f_6,E')=1,
    gcd(V,E')=gcd(U(U²-2UV+2V²),E')=gcd(163,E')=1.
So every residual rational prime, including the unknown large primes, has one and only one candidate x channel. No multiple-target or higher-degree contribution to the source envelope at such a prime. In the signed field there is exactly one degree-one prime above p at which [163](A-3P)=O. Its formal collision valuation is v_p(E') by section32. This removes the channel-multiplicity ambiguity of the p307 example, for the entire residual E' specifically.

### 34.3 A factorization-free global scalar target in the composite modulus

Repeat the same derivative recursion in direction xJ instead of J, giving f'_6. At each prime p|E', the unique root lifts to Z/p^eZ with e=v_p(E') by Hensel for h. Since all other norm factors are units, H vanishes at that lift mod p^e. The differentiated norm product then gives f'_6/f_6 equal to that root mod p^e. Hence the single residue
    xi=f'_6/f_6 mod E'
is a certified scalar representative of the unique target, simultaneously at all prime powers, without factoring E'. Executed C++ with modular trace recursion above and direction xJ: exact h(xi)=0 and H(xi)=0 mod E'. xi saved locally as /tmp/unique_root.hex (lowercase hex plus literal backslash-n from the test output stream; SHA256 of that exact file 20b925c76486ff4ef31f91124794622357b7714d9564640c20f8250c28f8b987). No assertion that the full large integer was committed. Compute t*=1-xi mod E'. GMP Jacobi values on the actual composite:
    (gamma(t*)/E')=+1,
    (3 gamma(t*)/E')=-1,
    (-3 gamma(t*)/E')=+1,
    (69/E')=+1,
    (t*(-t²*t+30t+2)/E')=-1.
These are multiplicity-weighted characters of the unique residual candidate at each prime, not distinct-prime parity and not necessarily accessible. They differ from the constant rational-character vector for the full primitive quotient E'*307^7 in section32; do not conflate the moduli.

### 34.4 Consequence for extending the involution

On the depth-one primary index fiber with all prime-to-163 components kept at 3, a new p with v_163(r_p)=1 and an accessible target in this residual envelope can be hit by AT MOST ONE residue alpha mod163. Indeed the oriented solution [163]A=[489]P is unique since [489]P is not 2-torsion, and CRT gives a unique residue alpha if A belongs to the appropriate cyclic fiber. For v_163(r_p)=0, the original source is unchanged, so no new hit. For higher primary exponent the layer-one construction does not control hits in a changed first digit. Thus the residual first-layer primes with exact primary order depth one partition into disjoint buckets indexed by alpha, with each p assigned once or inaccessible. Literal reflection or any alternative choice of a different local root cannot pair them at the same prime: there is no second root in that fiber. An involution on q-digits would instead need equality of the *aggregate residual parity* of its two buckets. Source alpha=3 has empty new depth-one bucket. A desired target alpha=23 (or 140 or another ineligible p307 residue) would need an independently certified even eligible-prime count in its bucket. The scalar root xi and gcd verifier simplify the arithmetic of this classification; no such bucket parity certificate is yet established. In particular the equality of weighted Jacobi characters of two buckets would not suffice without additional valuation and prime-count information.

This analysis concerns the mod-p single-163-primary projection, not the all-precision reflection at 307 which also changes a 307-adic component. Ordinary integer approximants can introduce non-primary interference and higher depth hits. The actual compatible global reflection remains Open; this result rules out a specific same-prime residual pairing mechanism and produces a constructive composite representation of all potential first-depth targets. It does not prove H or any new global W. Reproduction uses /tmp/reflection_collision.py, /tmp/unique_coeffs.py, /tmp/unique_fiber.cpp, /tmp/unique_root.cpp and /tmp/root_chars.cpp (not archived standalone on this turn; precise formulas and output above). No main or PR83 modifications; no full CI or human review.


## 35. Signed composite torsion point and primary-bucket assignment by divisibility (16 December 2026)

Status: exact signed reconstruction and order-filter criteria Proved; full composite signed-point verification PASS; small-prime bucket audit Certified; large small-envelope cofactor example Conditional on primality. Actual first-layer parity and global rational reflection Open. Derived with ChatGPT; independent human review pending. Continues section34. Consulted PR92 PROFINITE_599_FROBENIUS_RESTRICTIONS and PROFINITE_599_TORSION_LAYER_RESULTANT (previous sections) and current PR93 head. Do not identify the depth of a difference point with the q-primary depth of the order of P. No old giant norm regeneration.

### 35.1 Recover the signed target without a square-root algorithm

Let C=E' of section34 and xi be its unique scalar x-target. Define f_k as the Kummer rational map x([k]A)=f_k(x(A)). Since [k] pulls back the invariant differential dx/(2y) to k times itself, at finite points with unit ordinate and k invertible modulo C,
    y([k]A)=f_k'(x(A))*y(A)/k.
This identity over the rational function field extends modulo every good prime power wherever the denominators are units. The derivative can be calculated by running the exact Kummer ladder over dual numbers (v,d), product (v1*v2,d1*v2+v1*d2), starting base x with derivative one. It is important to differentiate the actual multiplication map, NOT a polynomial reduced modulo h before differentiation.

Compute x([qn]P),y([qn]P) from f_(qn)(1),f'_(qn)(1)/(qn). Since f_q(xi)=x([qn]P) and this target is finite non-2-torsion at every p|C, the derivative is a unit (multiplication by q etale at p!=q and both x-coordinates etale at non-2-torsion points). Set
    A=(xi, q*y([qn]P)/f_q'(xi)).
Then [q]A=[qn]P in the entire ring of section34, with the chosen orientation. This signed reconstruction avoids extraction of a square root modulo a large composite. In particular R=A-nP is killed by q; because xi differs from x(nP) modulo every p|C (all original source primes were removed), R is not O at any such p. Its reduction has exact order q. This is a uniform algebraic q-torsion certificate, not a claim that R lies in the reduction of <P>.

Executed GMP C++17 code/verify/pr93_signed_target.cpp (commit ab816c3b632aee7f0ae0fec1f4a6104a4281abc7) on the actual 1066090-bit residual C and xi files from sections31,34. Output:
    oriented 489P PASS
    signed target PASS
    exact order 163 at every prime PASS
Checked the elliptic equations, equality of multiplied x and signed derivative identity, the units required for chord subtraction from 3P, and [163]R=O projectively with unit numerator. Output coordinates retained locally /tmp/pr93_signed_target.hex; the program, not the huge input/output files, is committed. It expects the earlier /tmp hex files; no claim of a self-contained regeneration script or full CI.

### 35.2 Exact bucket tests; primary depth of P versus depth of the collision

At a known good prime p let ord(P)=q^b s, gcd(s,q)=1. Let A=nP+R with R of exact order q. For an oriented profinite index with prime-to-q components n, the accessible hits in this first collision layer have the following necessary and sufficient characterization. If b=0 then R cannot belong to <P>. If b>=1, write P_q for the q-primary projection of P, of order q^b. There is a hit precisely when R is in <P_q> and
    (alpha-n)P_q=R,
where alpha is the q-adic index component. If this holds, v_q(alpha-n)=b-1 and the required residue alpha modulo q^b is unique. In particular changing the FIRST q-adic digit only selects b=1 primes of the first collision layer; first-layer primes with b>1 belong instead to changes of higher digits. This is an exact consequence of the order of R and the CRT decomposition, not an estimate for the number of primes.

A finite-field alternative to computing the whole reduction order: let q^d kill the q-primary subgroup of J(F_p). For any point T, T lies in [q^d]J(F_p) iff its q-primary projection is zero, because multiplication by q^d is an automorphism on the prime-to-q subgroup and zero on the primary subgroup. Hence for the oriented candidate A, membership in the bucket alpha is equivalent to
    A-[alpha]P in [q^d]J(F_p).
The prime-to-q components already agree because [q](A-nP)=O. This test does not need the full group cardinality or the full discrete logarithm, if a certified primary exponent is available. It can be implemented at known p by rational preimage tests under the appropriate isogenies or multiplication maps. For q=3, p=2 mod3, the primary subgroup is cyclic: otherwise the full rational 3-torsion would give a primitive third root of unity by the Weil pairing. If R has order3 and has no rational preimage under [3], the primary exponent is exactly3. In that case three degree-nine preimage tests classify the candidate exactly. For q=163, p unknown, do NOT claim that rational preimages can be tested by X^C-X in place of X^p-X; such an operation does not implement componentwise Frobenius in a general composite ring.

There is a factorization-free verifier for an order-bounded part of C: choose a positive S with q not dividing S, and compute the primitive Kummer denominator Z([qS]P) modulo C. The gcd G=gcd(C,Z([qS]P)) contains exactly the primes where ord(P) divides qS (up to their retained prime powers). For those primes [S]P is either O (inaccessible) or has exact order q. In the latter case compare R to [jS]P for j=0,...,q-1, using signed point equality or its projective cross determinants. The matching bucket is alpha=n+jS mod q. A signed equality comparison rather than x alone is necessary to distinguish j from -j. If a complete prime-to-q annihilator S for all b<=1 components were available, these gcds would give the entire b=1 bucket partition without factoring C. Finding such a manageable exponent is still a separate problem; an enormous factorial Hasse bound is only a theoretical verifier, not an efficient procedure. Even an exact bucket modulus would still leave the unweighted distinct-eligible-prime parity.

Executed /tmp/pr93_order_filter.cpp with the actual C and S=lcm(3872025,1,2,...,64)=20345630808525468401603021774400, qS of bit length112. Exact output gcd(C,Z([qS]P))=1. Thus none of the residual primes has a reduction order dividing this particular q-smooth/order modulus. No conclusion for other prime-to-q orders, which need not be small or smooth. This is an exact order filter, not a sieve by rational prime size.

### 35.3 Small auxiliary-prime experiment exposes the depth distinction

Independent exact integer norm computation for source n=2 and q=3 (the auxiliary prime 3 is already exceptional for h but all tested residue primes are good), after removing 2,3,23 and all original source support:
    residual envelope = 11093 * 60209480449036912135582732680180908092521816707.
Bit length169; both factors occur with exponent1. SymPy isprime proves the small prime (deterministic range) and returns probable-prime status for the 156-bit cofactor. No rigorous certificate for the latter obtained: its p-1 has an unfactored 129-bit composite part. Do not claim a certified complete prime factorization. Exact product division was checked.

At the proven prime p=11093, direct affine walk and point count give:
    #J(F_p)=11016, ord(P)=5508=68*3^4;
    unique oriented candidate A=(9416,4710)=[3674]P;
    R=A-2P nonzero of order3, gamma(t(A)) square.
Here 3674-2=3672=136*27, with v3=3. The candidate is accessible but belongs to alpha=29 mod81, not a changed first digit (source alpha=2 mod81). The exact difference order3 is consistent with the fourth primary digit. Rational preimage test under [3] confirms R is divisible by3 and P is not. Thus simply assigning every prime of a depth-one envelope to a first-digit bucket is demonstrably wrong. The previous section34 restricted its claim to v_q(ord P)=1, so this example clarifies why the restriction is essential.

For the 156-bit probable prime p=60209480449036912135582732680180908092521816707, finite-field calculations are CONDITIONAL on primality. p=2 mod3. Unique signed candidate
    A=(15619302796706960030344365962106748004750798425,
       14540162290332545375192428377647622398257943154).
Here [3]R=O, R nonzero, no rational [3]-preimage of R and no rational [3]-preimage of P. Conditional on primality, q-primary exponent exactly3, and only alpha=0 mod3 gives A-[alpha]P in [3]J(F_p). Candidate ineligible. So the small envelope has no eligible first-digit residual hit IF the large factor is prime. This is not a proved complete first-layer parity certificate, and no full root-number inference is made. At p11093 the proven exclusion from first-digit buckets stands independently.

Reproduction: /tmp/pr93_small_bucket.py (integer norms using earlier ladder), /tmp/pr93_q3_bucket_test.py (exact polynomial arithmetic and affine point checks). For the degree-nine preimage calculation use
    f=x³-2x²+2x, psi3=3x^4-8x³+12x²-4,
    G=2x^6-8x^5+20x^4-40x²+32x-16,
    phi3=x psi3²-4 f G.
For finite target T find the linear factors of gcd(phi3-x(T)psi3², X^p-X) over F_p; lift ordinates and verify [3] of each point equals T. Handle T=O separately. The rational root gcd uses modular polynomial powering. The small prime point count was direct Euler-character summation. The initial implementation had an erroneous factor 8 rather than 4 in phi3; corrected and reran both cases, and independently checked the small case by full walk. Only corrected output is reported.

### 35.4 Remaining reflection objective

The full residual composite now has an oriented exact torsion displacement; the next useful algebraic target is to obtain a compact primary projection or annihilator certificate at its unknown primes, then neutralize the eligible parity of a chosen bucket. The small example is evidence of why depth classification matters, not a density argument. Neither the full 163-bucket partition nor unweighted parity is certified; no rational integer global reflection, infinite neutral-defect suborbit or new complete W established. No main or PR83 changes; full CI and independent review pending.


## 36. Uniqueness of reflection among fixed rational circle operations, even for infinite squareclass coincidences (16 December 2026)

Status: Proved; independent human review pending. Owner pauses the primary-bucket work to ask whether reflection is the only possible circle operation giving the earlier infinitude mechanism. This theorem classifies FIXED nonconstant rational self-maps of the circle for exact or infinitely recurring discriminant squareclass transport. It does not classify all correspondences, parameter-dependent maps, parity-only identities or proofs of infinitude. Consulted canonical paper section on (t,-t), F.18, F.19, F.34 and PR92 note filenames for symmetry and full-circle intersection. Derived with ChatGPT.

### 36.1 Arithmetic rigidity of the branch set

The circle has rational parameter t in P1. Let D(t)=g(t²), g(s)=s³-30s²-24s-1, and let S be the six geometric roots of D. The polynomial g is irreducible over Q by the rational-root test (only +/-1 possible, neither a root). It has three distinct real roots, two negative and one positive: use g(-1)=-8, g(-1/2)=27/8, g(0)=-1 and g(31)=216. Thus Q(s) is totally real, and s has negative conjugates, so s cannot be a square in Q(s). Consequently D is irreducible of degree six. It has exactly two real roots, +/-alpha.

If a rational Möbius transformation M permutes S, it maps the real root alpha to alpha or -alpha. The numerator of M(t)-t or M(t)+t has degree at most two and vanishes at the degree-six number alpha, hence is identically zero. Therefore M(t)=t or -t. No computation of a Galois group is needed. More generally if f in Q(t) of degree d<=4 maps any root of D to another root of D, Galois transitivity ensures it maps alpha to a root too. As f is defined over Q this must be alpha or -alpha, and the numerator of f(t) minus the corresponding +/-t has degree at most d+1<=5. Irreducibility again forces f=+/-t. The poles of f cause no problem: if one member of S is a pole then all are, and none maps to a root. A nontrivial f of degree<=4 therefore has S disjoint from f^{-1}(S).

### 36.2 General degree bound for the odd branch locus

Let f in Q(t) be any nonconstant rational map of degree d. Let S_f consist of the points in f^{-1}(S) with odd local degree (ramification index); these are exactly the geometric places where D(f(t)) has odd valuation, since the pole order of D at infinity is six. This includes a point at infinity if it maps to S with odd local degree. Counting each of the six fibers with multiplicity gives 6d. In such a fiber, a point of local degree e contributes e to the multiplicity and 1_(e odd) to |S_f|; their difference is <=2(e-1) for every e>=1. Summing and applying Riemann-Hurwitz to f:P1->P1 gives
    |S_f| >= 6d-2(2d-2)=2d+4.
The odd branch locus of D(f(t))/D(t) is the symmetric difference S_f triangle S. If f!=+/-t and d<=4, the two sets are disjoint by 36.1, so its cardinality is >=2d+10 (>=12). If d>=5, its cardinality is >=|S_f|-6>=2d-2>=8. Thus every nontrivial nonconstant fixed rational transformation other than reflection gives at least eight odd branch points. For a Möbius map other than +/-t there are exactly twelve, genus five. This simultaneously proves that a global squareclass identity D(f(t))/D(t)=c G(t)^2, c constant nonzero rational, is impossible for all such maps.

### 36.3 Stronger infinitude obstruction, allowing a fixed finite set of exceptional primes

For any c in Q* consider the smooth projective normalization of
    Y²=c D(f(t))/D(t).
For f!=+/-t, it is geometrically connected because its odd branch set is nonempty, and its genus is (|S_f triangle S|-2)/2. It is at least 3 for d>=5 and at least d+4>=5 for d<=4. Faltings implies finitely many rational t with D(f(t))/D(t) in c Q*² (excluding poles; finitely many exceptional t do not affect the assertion). For any FIXED finite prime set T, rational numbers with even valuations outside T have squareclasses represented by the finite list of signed squarefree products of primes in T. Therefore for every nonconstant fixed rational map f!=+/-t, only finitely many rational t have matching discriminant valuation parities at ALL primes outside T. In primitive integer coordinates t=u/v, F(u,v)=v^6 D(t), the denominator contributes a square and the result is identical for primitive F at both endpoints. In particular, if both prime-to-T discriminant values are squarefree and their prime supports outside T are identical, only finitely many such pairs are possible for each nontrivial map other than reflection. No effective bound is claimed. This strengthens the earlier exact identity obstruction to an infinite-specialization obstruction on the FULL rational circle, not merely on the thin elliptic orbit.

### 36.4 Meaning for the owner's question

The identity map transports no opposite sign. Reflection t->-t is therefore the unique nontrivial fixed rational self-map capable of preserving the entire discriminant squareclass outside a fixed finite prime set infinitely often. The earlier circle squarefree reflection pair proof (section27) falls exactly into this class; rational rotations, other rational-axis reflections, and all higher-degree rational self-maps fail its shared-squarefree-support mechanism. This does NOT prove reflection is the only way of obtaining infinitely many W=J_3 or W=+1 values: unweighted eligible-prime parity may agree/cancel even with different discriminant squareclasses, and squareful values may share radical but differ in valuation parity. Multiple varying rational maps, multivalued algebraic correspondences with auxiliary rational parameters, and direct analytic or parity-only identities are not excluded. No claim that arbitrary operations on rational points admit a rational function description. Thus the result explains why exact support-preserving circle operations are uniquely rigid while leaving open a weaker compatible reflection or parity-only construction. No new computation needed for proof; an independent SymPy factorization over Q(alpha) and Galois-group check returned linear factors x-alpha,x+alpha and an irreducible quartic, consistent with the elementary argument, but not required. No H proof, no main or PR83 change.


## 37. Deforming the circle reflection through elliptic surfaces with an exact addition involution (16 December 2026)

Status: explicit deformation identities, generic rank >=2 of the auxiliary surface, specialization degeneration, and nearby squarefree reflection-pair infinitude Proved using Silverman specialization and Greaves. Exact rational and local rotation checks PASS. Transfer to original cyclic orbit Open. Derived with ChatGPT; independent human review pending. Owner requests intermediate objects and continuous deformation between the rational circle and original orbit. Read PR92 ROOT_PARITY_FULL_CIRCLE_NORM_TRANSLATION_FAMILY, ROOT_PARITY_RATIONAL_CONIC_COMPATIBLE_NORM_LAW, ROOT_PARITY_FULL_CIRCLE_INTERSECTION_CLASSIFICATION and current PR93 head 3e7ba6a. The Pythagorean conic is prior work; the moving base-elliptic family, exact sum of reflected sections, its rank degeneration and two-parameter deformation below are new deductions. No original E_t rank claim.

### 37.1 The deformation and exact affine elliptic involution

For lambda in Q*, define J_lambda: Y²=X³-2X²+(1+lambda²)X, P_lambda=(1,lambda), T=(0,0). Discriminant is -64 lambda²(1+lambda²)²; j is nonconstant. In the coordinate t=(1-X)/lambda, y=Y/lambda, the equation becomes y²=(1-lambda t)(1+t²). At lambda=1 this is the original J with P and t projection. At lambda=0 the rescaled affine equation specializes to the known rational conic y²=1+t²; the Weierstrass cubic itself degenerates to Y²=X(X-1)² and is NOT an elliptic curve. The full rational circle is the t-line before the auxiliary square restriction. The map t->-t sends the rescaled fiber lambda to -lambda with y unchanged, but does not usually preserve a single fiber.

There is an exact rational family that does preserve a fiber. Put lambda(t)=2/(1+t²) and
    Q_+(t)=(1-lambda t,lambda(1-t)),
    Q_-(t)=(1+lambda t,lambda(1+t)).
The two identities (1-lambda t)(1+t²)=(1-t)² and (1+lambda t)(1+t²)=(1+t)² prove both are points of the same J_lambda. Their circle parameters are t and -t. The line Y=X+lambda-1 contains Q_+,Q_-,P_lambda. For nondegenerate t these are the three intersections with the cubic, so
    Q_+ + Q_- = -P_lambda.
Equivalently reflection on these sections is exactly the affine elliptic involution Q -> -P_lambda-Q. For general Q in this fiber the involution need not act by t->-t; only the specified pair is asserted. The identity extends by specialization at t=0 and +/-1, including tangencies. This is stronger than a congruence construction: every rational circle parameter has an exact reflected partner on an explicitly given moving smooth rational elliptic curve.

### 37.2 Infinitude survives arbitrarily close to the original curve

Restrict 0<t<1, and t=u/v primitive in either of the two classes mod12 of section27. By Greaves's squarefree binary form theorem in fixed congruence classes and positive-area regions (Lemma 6.2 in Rank Growth of Elliptic Curves in Non-Abelian Extensions, https://academic.oup.com/imrn/article/2021/24/18411/5673238, rechecked), there are infinitely many squarefree F(u,v) in every fixed nonempty open subinterval of (0,1), in each class. No fixed square divisor: the two exact seeds F(3,4)=-23*4241 and F(5,12)=-19*953261 were independently rechecked by SymPy. Therefore W(E_t)W(E_-t)=-1 and exactly one endpoint satisfies W=J_3, of the prescribed sign in each class. Taking t arbitrarily close to 1 from below, lambda(t)->1 from above. For every epsilon>0 there are infinitely many distinct rational lambda in (1,1+epsilon) carrying such exact reflected pairs on J_lambda, with both neutral-defect signs realized. Choosing a diagonal sequence gives lambda->1. W here denotes the original family E_t, NOT the auxiliary base J_lambda. The existence of Q_+,Q_- on the deformed base does NOT give the original constant-x section on E_t.

The first deformation curve also has a transparent group-theoretic limit. Over Q(t), P_lambda and Q_+ are independent modulo torsion: specialize at t=1 (lambda=1), where P becomes the known infinite-order P and Q_+ becomes T. Any relation aP+bQ_+ torsion thus has a=0. Q_+ cannot be torsion generically because at the two smooth characteristic-zero specializations t=0,1 it has different exact orders: at t=0, lambda=2, Q_+=P_2=(1,2) of order 3 (doubling gives -P_2), while at t=1, Q_+=T has order 2. A torsion section specializes injectively at smooth characteristic-zero fibers (formal kernel has no torsion). Thus the auxiliary elliptic surface over the t-line has generic rank at least two. By Silverman's specialization theorem (Heights and the specialization map for families of abelian varieties, J. reine angew. Math. 342 (1983), 197-211), these two sections remain independent at all but finitely many rational t; alternatively apply the canonical-height pairing limit divided by h(t) to the two-by-two pairing matrix, which has positive-definite limit since j is nonconstant. Consequently the reflected sections are NOT in <P_lambda,T> for all but finitely many rational t. This is a precise limitation of this explicit curve, not of all variable-parameter deformations. At t=1 the reflected pair tends to T and -P-T (coordinates (0,0),(2,2)); their t parameters +/-1 are the translated-branch seed points, not a nontrivial pair in the original nP branch. The new independent section collapses to torsion at the endpoint. This explains the loss of the exact reflection in the rank-one original orbit.

### 37.3 Two rational parameters permit an interior deformation and local approximation

For any fixed rational t!=0, let a=1-t,b=1+t and choose a rational rotation parameter z with
    c=(1-z²)/(1+z²), s=2z/(1+z²),
    y_+=c a-s b, y_-=s a+c b.
Then y_+²+y_-²=2(1+t²). Set
    lambda(t,z)=(y_-²-y_+²)/(2t(1+t²)).
Whenever lambda!=0, the points (1-lambda t,lambda y_+) and (1+lambda t,lambda y_-) are exact reflected rational points on the same smooth J_lambda. This rational surface parametrizes the reflection pair with moving auxiliary elliptic curve (on the usual dense charts). z=0 recovers 37.1. Their sum is a rational point S whose x-coordinate is ((y_--y_+)/(2t))² by the chord formula; Q->S-Q is the corresponding affine involution for this pair. In contrast to the z=0 section, S need not equal -P_lambda. This gives the extra freedom necessary for approximation at an interior t rather than only t->1.

For any real t0 in (-1,1) excluding 0, the target vector (sqrt((1-t0)(1+t0²)),sqrt((1+t0)(1+t0²))) has the same nonzero squared length as (1-t0,1+t0). A real rotation takes one to the other, yielding lambda=1. Rational rotations are dense, so lambda approaches 1 while t=t0 remains fixed if t0 rational; for t0 an original nonzero orbit parameter this is an explicit rational family on moving base curves, not an exact rational reflected pair on the original curve. For any epsilon>0 choose a rational z sufficiently close to the target rotation, then keep it fixed and vary t over a sufficiently small real interval about t0; |lambda(t,z)-1|<epsilon. Greaves's theorem then gives infinitely many distinct rational t in that interval in both squarefree classes of section27, so the same exact reflection-sign infinitude persists in arbitrary interior real neighborhoods of lambda=1. The rational function lambda(t,z) is nonconstant for fixed rational rotation: explicitly lambda=[2(c²-s²)t+2cs(1-t²)]/[t(1+t²)], and no constant nonzero value is possible by comparing degree three; in the c²-s²=0 case the formula is still nonconstant (in fact impossible for rational c,s with c²+s²=1). Thus the deformation fibers vary genuinely. This proves nearby infinitude on varying auxiliary curves, not on the fixed lambda=1 fiber.

If an original orbit t0 also satisfies the Pythagorean conic, then the intermediate t constraint can be kept exactly while rotating the ordinates and approaching lambda=1. At lambda=0 there is a rational equal-ordinate point y_+=y_-=h with h²=1+t0². At lambda=1 a rational reflected pair would require also 1+t0 square, contradicting Fermat's square-area theorem for nonzero original nP parameters (section28). Thus the limiting rotation generally becomes irrational; continuous real convergence is not rational specialization or continuity of the global root number. The t-line remains the full circle, the conic is the reflection-invariant rational intermediate, and the two-parameter pair surface is a second intermediate carrying exact reflection on variable elliptic fibers.

### 37.4 Exact local deformation criterion and replay

At an odd good discriminant prime p of an original nP member, the quantities t,1+/-t,1+t² are units and 1-t,1+t² are squares. The sextic identity in section28 implies (1+t/p)=(-3/p). Hence a reflected rational pair with lambda=1 exists locally over Q_p precisely when (-3/p)=+1, by Hensel. In the split case a p-adic rotation carries (1-t0,1+t0) to the original and reflected ordinate vector, since both have the same unit squared norm. A rotation with c!=-1 can be chosen by changing the sign of one target ordinate if necessary; the rational parameter chart z=s/(1+c) then gives a local solution, and rational z approximate it to arbitrary accuracy. In the inert case no lambda=1 mod p with t=t0 mod p can have both ordinates rational (one unit square becomes a nonsquare). This recovers exactly the earlier constant Q(sqrt(-3)) obstruction in the deformation geometry, not just a numerical observation. Weak approximation for rational z on P1 allows simultaneous approximation at the real place and any finite collection of such split local rotations. One may also vary t in prescribed finite congruence neighborhoods, retaining exact reflection on the moving fibers. If the local t constraints enforce squarefree-compatible valuations (e.g. source t3 at307 has v307(D)=1), refine the two mod12 classes by these congruences and use Greaves again: outside the fixed congruence modulus no fixed square divisor since u=0,v=1 mod p² is available by CRT. This gives infinitely many exact sign-reversal pairs on moving fibers arbitrarily close to J_1 in the real topology AND the chosen split p-adic topologies, not at incompatible inert hits. No claim of an adelic limit controlling all primes at once.

Executed standard-library Fraction arithmetic and SymPy modular square-root checks. At the real original source t=3/4 (2P), target y_+=5/8, y_-=5 sqrt(7)/8, rotation parameter approx -0.11017763495. Exact rational z and lambda:
    z=-1/10: lambda=263872/255025=1.0346907165964
    z=-11/100: lambda=2562450912/2560866025=1.0006188871204
    z=-551/5000: lambda=16005557795670432/16006805589180025=0.9999220460633
Both elliptic ordinate identities checked exactly for every row. The deformation keeps t and -t exact throughout, so F and their original family W are unchanged along this fixed-t path. At source t=-40/9 (3P), local checks:
    p307: (1+t²,1-t,1+t) characters (+,+,+)
    p7743563: (+,+,-)
Using original ordinate -287/27 and a compatible choice of reflected ordinate, the computed rotation z residues for p=307 at k=1,2,3,4 are 75,78360,5450553,743124821 modulo 307^k, respectively. Exact substitution into the lambda formula gives lambda=1 mod 307^k in each case; ordinates at k=1 are 285,17. This independently confirms the local deformation chart connects to the earlier reflected discs. No calculation of the giant residual envelope or its bucket parity in this turn.

Next target: use the extra moving ordinate/translation parameter to seek a parity-only transport law as lambda specializes to 1, or a family of rational projections that replaces the independent reflected section with an original-orbit point. Neither the infinite squarefree pairs on varying fibers nor real/local approximation implies infinitely many W=J_3 on the fixed original orbit. In particular the rank-two auxiliary base surface is not a rank-two theorem for E_t. No main or PR83 modifications; full CI and human review pending.


## 38. Reversible cyclic deformation via the dual isogeny and the moving twist resolution (16 December 2026)

Status: explicit rational maps, involutions, height comparison, and local specialization obstruction Proved; exact seven-row replay and polynomial checks PASS. Full parity transfer Open. Derived with ChatGPT; independent review pending. Owner suggests reverse continuous deformation and a change of resolution from orbit to circle. Consulted section37, PR92 conic and full-circle notes, canonical paper's square-x/dual-isogeny proof. The dual isogeny and Pythagorean conic are established prior work. New is their identification with the second cyclic multiple on the moving J_lambda, the reciprocal reflection on the deformation coordinate, and its exact reversible rational lift on a moving twist surface.

### 38.1 Every original parameter is a cyclic point of a moving elliptic curve

For lambda!=0, retain J_lambda and P_lambda of section37. Doubling gives
    2P_lambda=(lambda²/4, -lambda/2-lambda³/8).
Consequently the normalized projection of 2P_lambda is
    t(lambda)=1/lambda-lambda/4,
    h(lambda)=1/lambda+lambda/4, h²-t²=1.
The rational inverse on the conic is lambda=2(h-t), since (h-t)(h+t)=1. For positive real lambda, lambda=2 exp(r) gives t=-sinh(r),h=cosh(r); lambda->4/lambda is exactly r->-r and t->-t, with h unchanged. The positive parameter line gives all real t; rational lambda gives precisely the rational Pythagorean conic parameters. The second-multiple formula thus parametrizes this entire intermediate conic by cyclic points of the moving J_lambda, not by independent sections on a single curve. Reflection sends the point 2P_lambda to the point 2P_(4/lambda) on another moving fiber. It is an exact involution, including rational points, not an assertion of a group homomorphism between these two fibers.

The familiar dual isogeny from J': Y²=G(L)=L³+4L²-4L to J is
    x=(L+4-4/L)/4, y=Y(1+4/L²)/8.
It sends R=(2,4) to P=(1,1), so at (L_n,Y_n)=nR,
    t_n=1-x(nP)=1/L_n-L_n/4=t(L_n).
All L_n are positive: nR lies on the real identity component (R has positive x), whose finite coordinates satisfy L>=-2+2sqrt(2). Hence EVERY original nP parameter is exactly the projected parameter of 2P_(L_n), while -t_n is that of 2P_(4/L_n). No extra generator is needed on those moving fibers. This is an index compression, not a height compression: h(t_n)=2h(L_n)+O(1), by the degree-two morphism on P1, and h(4/L_n)=h(L_n)+O(1). The arithmetic complexity of n is carried by L_n. The torsion translation on J' has L->-4/L, which preserves t and negates h, whereas the reflection L->4/L preserves h and negates t. The two operations must not be confused.

One can connect nP on J_1 to either orientation of 2P_(L_n) on J_(L_n), keeping t=t_n exactly, through the rational conic in the moving ordinates: y²=(1-lambda*t)(1+t²). For t!=0 solve lambda=(1-y²/(1+t²))/t. Linearly interpolate y between the normalized ordinates at the endpoints, choosing equal signs (replace the second multiple by its negative if necessary). On the real interval lambda stays positive between the endpoints and every rational interpolation parameter gives a rational point. This is a real continuous rationally parametrized path; its interior points need not be cyclic multiples of P_lambda. The endpoints have the required cyclic property. t=0 is trivial. Thus the reverse operation and the reflection are exact at the intermediate resolution without implying that cyclic membership is continuous.

### 38.2 Reversible lift to a moving twist resolution

Consider the surface with coordinates (L,Y,delta), delta Y²=G(L), restricting to L,delta,Y nonzero and t!=+/-1. Define
    L'=4/L,
    Y'=4Y/L²,
    delta'=delta*(1+t(L))/(1-t(L)).
Using G(L)=4L²(1-t(L)), one obtains delta' Y'²=G(L'). The transformation is rational and its square is exactly the identity, since t(L')=-t(L) and the factors for Y and delta are reciprocal. It preserves the reduced square-root coordinate Y/(2L); the condition in this resolution is delta*(Y/(2L))²=1-t. Thus on this surface reflection merely changes the twist, with all coordinates recoverable. This is an exact rational lift, not a limiting approximation. It starts at delta=1 on the original isogenous curve and ends at delta'=(1+t_n)/(1-t_n). The squareclass of this delta' is precisely the arithmetic obstruction to returning the reflected point to the original delta=1 curve. At t_n!=0 it is nonsquare: a square would give 1+t_n and 1-t_n both squares on h²=1+t_n², contradicting the square-area right-triangle argument of section28. No choice of rescaling the reflected ordinate can eliminate this twist rationally. At good discriminant primes, delta' has character (-3/p) by section28 (1-t_n square and 1+t_n² square). Therefore the resolution can be returned locally to delta=1 at split primes, but not at inert hits. This is the exact previously observed local obstruction expressed as a moving twist involution. Real reversibility in the auxiliary family is not rational reversibility in the fixed untwisted orbit.

### 38.3 Discriminant transport is exact in the reciprocal deformation

For primitive lambda=a/b, b>0, t=(4b²-a²)/(4ab). The common divisor of this numerator and denominator is a power of 2, since an odd prime dividing a or b cannot divide the other or the numerator. The homogeneous degree-twelve form H(a,b)=F(4b²-a²,4ab) has the explicit polynomial at b=1
    H(L,1)=L^12-504 L^10+1776 L^8-2304 L^6+28416 L^4-129024 L²+4096.
The identity H(4b,a)=4^6 H(a,b) follows directly from the reflection t->-t (the numerator changes by -4 and denominator by +4). Therefore after primitive normalization no odd prime factors or valuations are introduced by reciprocal deformation. This is true even for squareful discriminants. The original root-number pair law from F.28 applies unchanged to t(L),t(4/L); the even-valuation correction is still necessary. The irreducible degree-twelve form is the old conic pullback in a rescaled parameter; Greaves degree-six squarefree theorem is not directly applicable. Do NOT infer squarefree infinitude or neutral residual parity on the conic from reciprocal symmetry. Reversibility here preserves the whole sextic discriminant; it does not alter the arithmetic parity state, and it transports to a different twist rather than solving the original orbit problem.

### 38.4 Exact verification and next target

Executed Python Fraction affine additions on J' and J for n=1..7, checking the signed dual isogeny, both second-multiple parameters, the twist surface equation, and exact inverse reflection. All assertions PASS. First six rows (n,t,L,4/L,delta'):
    1,0,2,2,1
    2,3/4,1,4,7
    3,-40/9,18,2/9,-31/49
    4,-561/400,25/4,16/25,-161/961
    5,34440/34969,242/289,578/121,69409/529
    6,-2047837/2965284,1681/441,1764/1681,917447/5013121
At the two source primes for n=3, exact modular reduction of L=18, L'=2/9 and G(L'):
    p307: L'=239, Legendre G(L')=+1
    p7743563: L'=1720792, Legendre G(L')=-1.
SymPy expanded H and verified L^12 H(4/L,1)=4^6 H(L,1) and the dual isogeny ordinate identity. No new factorization, root number, or full CI. Next target: understand whether the varying twist delta' can be removed at the level of residual parity rather than rational coordinates. This exact twist resolution identifies where the original reflection obstruction resides; it does not prove a parity descent from moving twists to the fixed original cyclic orbit. Main and PR83 unchanged.


## 39. Global root-number descent of the moving reflection twist to a fixed twist (16 December 2026)

Status: exact global root-number replacement on n=1,5 mod6 and reflected rank-bearing comparison Proved; finite arithmetic replay PASS. Infinitude on original positive-root-number orbit Open. Derived with ChatGPT; independent human review pending. Continues section38, owner requests removing the moving twist at the parity level. Consulted canonical paper sections3,4,F.28,F.53 and PR92 PERIOD_SIX_AND_APERIODIC_TWIST_CONTROLS, ROOT_PARITY_RESIDUAL_NORM_FILTRATION, TWISTED_L_FUNCTION_INVESTIGATION. This is a statement about quadratic twists of the ORIGINAL family E_t, not the auxiliary base J or J'. It strengthens the earlier local squareclass equivalence at discriminant primes to an exact equality of global signs, including the additional ramification primes, on two full index classes.

### 39.1 Local conditions and the fixed-twist replacement

Write t=t_n, d=(1+t)/(1-t), F=F(u,v) for primitive u/v, c the primitive hypotenuse, and E=E_t. Restrict n=1 or5 mod6. At 2, an odd multiple of P has integral odd x: P reduces to the nonidentity element of the nonsingular reduction group of order two on the given good-nonsingular chart of the bad fiber; equivalently use the known denominator valuation and square-x formula in F.20. Since x(nP) is a rational square, t is in 8 Z_2. At 3, J has good reduction and P has order3, so t=0 mod3 for 3 not dividing n. Hence d is a unit square at 2 and3, since d=1 mod8 at2 and 1 mod3 at3. The original E has A=1 mod16, B=0 mod16 and good reduction at3; its conductor exponent at2 is 5 by canonical section3. These assertions also hold for E_-t=E_t^(-1). Neither 1+t nor 1-t vanishes for these orbit members: t=1 would be T, t=-1 would violate 1+t² square. t=0 is allowed, d=1.

For p>=5 dividing F, d is a unit and (d/p)=(-3/p) by section38; in fact the two twist characters agree locally at those p since their ratio is a square unit. Thus E^d and E^(-3) have identical local root factors at all multiplicative primes, with no assumption on v_p(F). At p>=5 dividing c, d is a unit since t²=-1 mod p, and both twists are unramified. The conductor exponent is 0 or2, so both leave the local root number unchanged by the unramified-twist formula. If p>=5 has odd v_p(d), then p divides u+v or u-v, and p cannot divide c or F (coprime numerator and denominator and F evaluated at t=+/-1). The original E has good reduction there; the ramified quadratic twist contributes (-1/p) by the standard local root formula for a quadratic twist of good reduction in odd residue characteristic. At remaining p>=5 outside cF and odd twist support, both curves have good reduction. Therefore the entire ratio at p>=5 is the product of (-1/p) over the odd valuations of d. This equals sign(d), by Hilbert reciprocity for (-1,d) since d is square at 2,3. Equivalently write d=a/b in lowest terms, b>0; both a,b are prime to6 and a/b=1 mod4. Then the product equals the Jacobi symbol (-1/|ab|)=sign(d). No factorization of d is required.

At 2, E^d is locally E, while -3 defines the unramified quadratic extension of Q_2; thus w2(E^(-3))/w2(E)=(-1)^5=-1. At3, E^d is locally E with good reduction, while -3 is ramified, giving w3(E^(-3))=(-1/3)=-1. These two ratios cancel. At infinity all elliptic root numbers are -1. Consequently the exact global identity is
    W(E_t^d) = sign(d) W(E_t^(-3)).
The same argument with E_-t in place of E_t gives
    W(E_-t^d) = sign(d) W(E_t^3).
This is a genuinely fixed-twist descent, valid at squareful F as well. In particular on -1<t<1 the signs coincide exactly, and on t<-1 they are opposite. Each real arc occurs infinitely often on both congruence classes by density of the fixed-step real elliptic orbit. No claim of rational isomorphism or equality of Mordell-Weil ranks for the moving and fixed twist. The theorem does not assert that W(E_t^3) or W(E_t^(-3)) is independently known.

### 39.2 Compare two actual rank-bearing families using only an even-valuation correction

The original curve E_t has the rational point with x=2 and y=4r/h, where r²=1-t, h²=1+t². The reflected curve E_-t has x=2 right-hand side 16(1+t)/(1+t²). In the moving-twist convention d y²=x³+4A x+8B the same rational coordinates (2,4r/h) therefore give a point on E_-t^d. This is a new reflected rank-bearing family on the original base, not a point on the untwisted E_-t. Its point is generically nontorsion: at n=2, t=3/4,d=7, the integral short model after twisting and scaling is y²=x³+34300x+41160000 with point (350,9800). Exact doubling gives (-1119/4,24879/8), so the point is nontorsion by Nagell-Lutz. Over the original J the section is consequently nontorsion. For each possible rational torsion order (bounded by Mazur), the zeros of its corresponding nonzero multiple section are finite, hence all but finitely many original parameters carry a nontorsion reflected-twist point. The same nontorsion property for the original E_t is already in the canonical paper.

For n=1,5 mod6 the four constant twists k=1,-1,3,-3 all have the same combined local factor from 2,3,infinity and c as E_t. For -1 this follows from the explicit local table at (A,B)=(1,0) mod16 and good reduction at3; for +/-3 it follows from the preceding two sign flips at 2,3. At p|c all are unramified and conductor exponent even. Consequently
    W(E_t^k)/W(E_t)=prod_(p>=5,p|F) (k/p).
In particular the pair of rank-bearing curves has exact sign product
    W(E_t) W(E_-t^d)=sign(d) prod_(p|F) (3/p).
By the established original-branch period-six law (3/|F|)=+1 on n=1,5 mod6 (F prime to6), this becomes
    W(E_t) W(E_-t^d)=sign(d) (-1)^e3(n),
where e3(n) counts the distinct primes p|F with even positive valuation and (3/p)=-1. Thus when t<-1 and this even-valuation correction is neutral, the two rank-bearing specializations have opposite signs. No squarefree hypothesis is needed for the exact identity, but neutrality of e3 is a sufficient condition, not established infinitely often. This avoids the ordinary unweighted eligibility count in the PAIR product, replacing it by a squareful-prime correction. If that correction can be controlled infinitely often on the indicated arc, at least one of the two rank-bearing families has infinitely many positive signs; this does not identify the original family. The 2-parity theorem/finite-Sha qualification is still required to turn positive sign into rank >=2. The product of the four constant twist signs is +1, so knowing just their ratios does not resolve the common unknown sign. In particular the residual all-characters-split population cannot be removed by taking further products of these four relative identities.

### 39.3 Executed arithmetic verification

Python Fraction and SymPy script code/verify/pr93_twist_descent.py (commit 9524fc36a9fc0512099f0787f1ef97d7f7f060a2; local arithmetic portion executed before commit, appended nonintegral doubling check independently executed). For n<=60, 20 indices n=1,5 mod6: checked u=0 mod8 and mod3, v prime to6, d=a/b=1 mod8 and mod3 with gcd(ab,6)=1, gcd(ab,Fc)=1, and Jacobi(-1,|ab|)=sign(d). All PASS, with 12 positive and8 negative d. For two complete factorizations inherited from main:data/factorizations.json, checked exact product F, the twist character equality at every listed p, and independently factored the small rational d to compute its ramification sign. Output (signs in order k=1,-1,3,-3; moving signs W(E_t^d),W(E_-t^d)):
    n=5, t=34440/34969, d=69409/529:
       (-1,-1,-1,-1); (-1,-1)
    n=7, t=-1471207920/119924401, d=-1351283519/1591132321:
       (+1,-1,+1,-1); (+1,-1).
These are consequences of the proven local formula and archived prime lists, NOT independent Tate-algorithm/global-root-number engine evaluations or new primality proofs. No full CI executed. 

Next meaningful target: analyze the squareful-prime correction e3 on the negative-d real arc, or seek an independent arithmetic relation between the original and fixed 3-twist signs beyond their relative character product. The first direction gives an infinitude theorem only for the enlarged rank-bearing pair; the second is needed to return to the fixed original orbit. Do not conflate elimination of the moving twist with elimination of the absolute root-number bit. Main and PR83 unchanged.


## 40. Explicit positive-density neutral rare correction on the negative reflection arc (16 December 2026)

Status: explicit total rare-mask mass <0.273, and lower density >2% for simultaneous neutral rare masks in a growing hybrid, Proved/Certified. Full e3 neutrality Open. Derived with ChatGPT; independent human review pending. Continues section39, owner requests the even-valuation correction first. Read PR92 TORUS_EXCEPTIONAL_MASK_AND_RARE_ORDER_TAIL, TORUS_EXCEPTIONAL_LIFTING_SIMULTANEOUS_DEPTH and KUMMER_JOINT_SUPPORT_VALUATION_ENDPOINT_SIEVE. The regular/exceptional decomposition and qualitative summability are prior work; the new contribution is an explicit numerical upper bound small enough to guarantee a positive-density neutral region for the section39 residue classes and real arc, with a growing integer-index transfer. No new complete factorization.

### 40.1 Adapt the exact lifting decomposition to e3

Restrict to p>=5 with (3/p)=-1, equivalently p=5 or7 mod12. In particular 23 does not contribute. Put r_p=ord(P mod p), s_p=v_p(formal parameter([r_p]P)). For a sextic hit h mod r_p, the p-adic function D(t_(h+kr_p)) is an isometry up to scale p^s_p onto the corresponding ball, since the root and ordinate are nonzero and simple. Use the exact decomposition from the archived exceptional lifting note, replacing its character by the constant (3/p)=-1: let B_p=-1 on even positive valuation, +1 otherwise. Then B_p=C_p R_p with C_p depending only on the hit class mod r_p. For a disk with e0=v_p(D(t_h))<s_p, C_p=B_p and R_p=1. Otherwise C_p=(-1)^(1_(s_p even)), R_p=-1 iff v_p(k-k_*) is odd. Off hit disks both +1. At a regular p (s_p=1) C_p=1. There are at most twelve hit classes. If h_p counts them, each rare mask satisfies
    mu(R_p=-1)<=h_p/(r_p(p+1)),
    #{n<=N:R_p(n)=-1}<=h_p(N/(p*r_p)+1).
Here mu is normalized Haar measure on profinite index space. Infinite valuation events have measure zero. This does not bound the deterministic masks C_p at exceptional simultaneous square hits.

### 40.2 Explicit mass bound for the infinite rare tail

An elementary height bound suffices, without GRH or an effective Chebotarev estimate. Let H_m=max(|X_m|,Z_m) for primitive projective x-coordinates of mP. They can be chosen nonnegative because J(R) has x>=0. The binary x-ladder of section30 has first nontrivial pair x(P)=(1:1), x(2P)=(1:4); subsequent homogeneous doubling/differential-addition operations on a pair of maximum height H have height <=8H^4. Indeed (X²-2Z²)²<=4H^4, 4XZ(X²-2XZ+2Z²)<=8H^4 on the nonnegative square, and differential addition has numerator <=4H^4 and denominator <=H^4. Primitive normalization does not increase height. For m of binary length k+1 this gives log H_m <=4^k log4 +(4^k-1) log8/3 <=m² log8. The denominator Z_m is nonzero for positive m and contains every good prime with r_p=m.

For integer X>=100000 let T=floor(X^(1/3)). Split primes X<p<=2X at r_p=T. The number in the low-order group with exact order r is at most log H_r/log X. For high orders r>T, use the elementary central-binomial-coefficient bound #{X<p<=2X}<=2X log2/log X (their product divides binomial(2X,X)<=4^X). Thus
    sum_(X<p<=2X) 1/(p*r_p)
    <= log8*T(T+1)/(2X log X) + 2 log2/((T+1)log X)
    <= [log8/2*(1+X^(-1/3))+2 log2]/(X^(1/3) log X).
This bounds ALL good primes, not just the character subset. Sum over dyadic X=100000*2^j, using log X>=log(100000) and the geometric series. The contribution to sum_p mu(R_p=-1) from p>100000 is at most
    12*[log8/2*(1+B^(-1/3))+2log2]/
       [B^(1/3)*log B*(1-2^(-1/3))] < 0.267, B=100000.
For conservative arithmetic use log8<2.08, log2<0.6932, B^(1/3)>46.4, log B>11.51, 1-2^(-1/3)>0.2062; substitution gives a rational upper bound 0.266843. These elementary constants can be checked without relying on the numerical quadrature of an elliptic integral.

### 40.3 Executed finite mass certificate

Compiled and executed /tmp/e3_bound.cpp using g++ -O3 -std=c++17, then archived as code/verify/pr93_e3_mass.cpp (commit d7e9f2ed59a94ed6043bbc7791bf0f64ddc8b233, only added input-range assertion). Integer Eratosthenes sieve, all 4819 primes p<=100000 in classes 5,7 mod12. Compute exact r via baby-step giant-step in Hasse interval and strip all factors of annihilator. Detect exceptional s>=2 by projective x([r]P) modulo p^3 (denominator has valuation 2s, primitive numerator unit). For p<=2000 and every exceptional prime, walk the complete finite orbit to count actual hit classes; for other primes use h_p<=12. Two exceptional primes 29 (r=12) and 797 (r=136), both zero sextic hits, independently reproducing the archived finite exceptional scan for the relevant subset. Thus no nontrivial C_p at any tested p. Sum upper bounds h_p/(r_p(p+1)) with exact upward rounding to denominator 10^12. Actual output:
    exception 29 12 hits 0
    exception 797 136 hits 0
    count 4819 exceptions 2 smallhitpr 16
    smallnumerator 585401025 totalnumerator 5688664888 scale 1000000000000
Hence the finite mass is <=0.005688664888, and the total infinite mass of ALL rare masks (including those at exceptional primes above the cutoff) is <0.273. No independence assumptions; no claim of absence of exceptional masks beyond the cutoff.

### 40.4 Positive-density theorem on the required negative arc

Let A be the real arc t=1-x<-1, equivalently x>2. Let alpha denote its normalized real Haar measure. Since the cubic f(x)=x((x-1)²+1), the measure of x in (0,2) is proportional to integral <=2 sqrt2, while the integral over (2,infty) is >sqrt2 by f(x)<x³ there. Thus alpha>1/3 rigorously (numerical quadrature alpha≈0.40864025, not needed). The residue classes n=1,5 mod6 have measure 1/3. By the union bound, the measure of profinite indices in these classes at which EVERY R_p=+1 is at least 1/3-0.273. The real rotation is equidistributed independently of any finite congruence conditions (on each nonzero-step arithmetic progression). Consequently every finite subset of the rare masks admits joint avoidance on this arc with lower density >=alpha(1/3-0.273)>0.02. The finite p-adic masks can be approximated by finite congruences with arbitrarily small error; infinite valuation sets are null.

We can transfer this to a growing hybrid on actual positive integer indices, not just a Haar statement. Put Y(N)=N sqrt(log N), T(N)=sqrt(N)(log N)^(1/4), and include all rare masks with p<=Y(N) OR r_p<=T(N). For fixed B', the number of n<=N hit by any R_p=-1 with B'<p<=Y(N) is at most
    12N sum_(p>B')1/(p r_p) +12 pi(Y(N))=O(N*tail(B'))+o(N),
using summability and elementary prime bounds. For p>Y(N), r_p<=T(N), use the archived rank-two accessibility height bound sum_(p accessible:r_p<=T) log p << T² (proof in TORUS_EXCEPTIONAL_MASK_AND_RARE_ORDER_TAIL, via a short lattice relation between the independent points P,A and bounded denominator norms). Number of such primes is O(T²/log Y)=o(N), each has at most twelve rare-hit indices because p r_p>N. Take N->infty then B'->infty. Therefore
    liminf_(N->infty) (1/N) #{n<=N:n=1,5 mod6,t_n<-1,
           R_p(n)=+1 for every p<=Y(N) or r_p<=T(N)} >0.02.
This is stronger than even parity for the controlled rare product: every included individual mask is neutral. All deterministic masks up to p=100000 are trivial by the executed scan. It is NOT a lower density bound for e3(n) even, because higher exceptional baseline masks and high-order very-large-prime rare masks can change the sign.

### 40.5 Precise remaining obstacle, and a conditional route to opposite-sign infinitude

Let U(N) be the indices n<=N in the two residue classes and negative real arc having either some nontrivial C_p(n) (necessarily p>100000), or some R_p(n)=-1 with p>Y(N) AND r_p>T(N). If liminf #U(N)/N <0.02, the theorem gives infinitely many indices with e3(n)=0 mod2, and section39 yields infinitely many opposite-sign rank-bearing pairs. In particular this follows from the two sufficient estimates that the exceptional-baseline incidence is o(N) and the remaining rare-tail incidence is o(N). Conversely if full e3 is eventually odd on the specified arc/classes, these two omitted populations together must affect at least 2% of all indices asymptotically. This is a quantified obstruction, not a proof that either estimate holds. The height bound alone does not count square divisors at p>Y with r_p>T tightly enough; the presence of a p-adic lift of a hit does not control its smallest positive integer representative uniformly in p. No implication from profinite Haar convergence to the untruncated integer sequence. Neither GRH alone nor the finite exceptional scan supplies the missing bound. Even the desired opposite-sign-pair infinitude would still not identify which of the two rank-bearing families supplies infinitely many positive signs. No new full root-number evaluations, no H proof, no main or PR83 changes; full CI and independent review pending.


## 41. Bypass of the square-divisor tail for a modified reflected rank-bearing pair (16 December 2026)

Status: unconditional opposite-sign infinitude on an explicitly modified moving-twist family Proved, exact finite certificates PASS; original section39 twist's even-valuation tail and Problem H remain Open. AI-derived, independent human review pending. Owner requests the large-prime square-divisor tail. Read current section40 and PR92 TORUS_LIFTED_LATTICE_GCD_COLLISION_REPULSION, TORUS_REGULAR_SQUARE_DIVISOR_TAIL, TORUS_APPROXIMATION_LITERATURE_AND_HIGHER_RANK_TAIL, TORUS_PRIMARY_PHASE_AND_TARGET_RARE_TAIL. The previous lifted-lattice rigidity already prevents naive compression of a first-block witness when pr>n²+1, and the existing higher-rank and target-order sectors do not cover generic large primes. Instead of claiming an unproved bound, the new result changes the moving twist (explicitly), removing this tail from the enlarged pair theorem by using the simple root at the nodal fiber. This is NOT a proof of neutrality for the specific d=(1+t)/(1-t) of section39 and not an absolute sign theorem for the original family.

### 41.1 Construct the nodal-square twist

Use E_t:y²=f_t(x)=x³+4A x-8B, A=(1-t²)/(1+t²), B=2t/(1+t²). Put k=12, x_*(t)=k²-6B/A and d_*(t)=f_t(x_*(t)), away from poles and zeros. The curve E_t^{d_*} in convention d_* y²=f_t(x) has the explicit point (x_*,1). Its reflected version E_-t^{-d_*} has point (-x_*,1), since f_-t(-x)=-f_t(x), and is Q-isomorphic to E_t^{d_*} by x->-x. This is a different moving twist from section39, while retaining the exact circle reflection t->-t.

At every p>=5 dividing primitive F, A,B are units and 4A³+27B²=0 mod p. The double root is alpha=3B/A, and f_t(x)=(x-alpha)²(x+2alpha) mod p. Thus
    d_*=k²(k²-9B/A)² mod p.
Unless the second factor vanishes, d_* is a square unit. Vanishing implies p divides Res_t(D(t),144(1-t²)-18t), which was computed exactly:
    26100908829770688 = 2^6 * 3^12 * 767397887.
As 12 is a unit at p>=5, the only new excluded prime for multiplicative reduction is 767397887. Once excluded, E and E^{d_*} are isomorphic locally at EVERY p|F, with no restriction on v_p(F). In particular all large-prime squareful contributions cancel exactly, instead of requiring a density estimate.

### 41.2 All other local root factors and a fixed progression

For n on the original branch, t=u/v primitive, 1+t² is a rational square, so c0=u²+v² is an integer square (v² times that square). Write a=v²-u²,b=2uv. At odd p|c0, a,b are units and b/a satisfies (b/a)²=-1 mod p. The x_* coordinate is integral at p, and
    d_* = x_*³ + (4a k²-32b)/c0.
The numerator of the second term is a unit unless p|k^4+64=20800=2^6*5²*13. Outside these exceptions v_p(d_*)=-v_p(c0) is even, so the quadratic twist is unramified. The conductor exponent at p|c0 for E is zero or two by canonical paper section3 (primitive hypotenuse differs from c0 by at most a power of 2). Unramified twists leave the root factor unchanged. This is why the existing square hypotenuse of our orbit, not merely the circle condition, is useful here.

Let n=1 mod M, where
    M=lcm(512,27,r_5,r_13,r_767397887).
The exact order computation gives
    r_5=4, r_13=8, r_767397887=47965488=2^4*3*23²*1889,
    M=13814060544.
The finite primes are certified prime by SymPy deterministic small-range isprime; BSGS annihilator stripped by its prime factors to obtain exact order. At those primes t_n=0 mod p, hence neither c0 nor F is divisible by them. At 2, [2]P=(1/4,-5/8) has formal parameter 2/5 of valuation one. The integral formal group multiplication-by-2 raises positive depth by at least one, so [512]P lies in formal depth >=9. P is a smooth integral point of the model over Z_2; translation by P on the smooth locus preserves reduction mod 2^9. Hence t_n=0 mod 512. At3 the formal depth of [3]P is one (x=49/9), hence [27]P has depth three, and t_n=0 mod27. These prove the congruences for every n in the progression, not just the first representative. The odd-prime congruences at 1+M were separately verified by the modular Kummer ladder.

At t=0, d_*(0)=144*(144²+4)=2986560. Its valuations at 2 and3 are 6 and2 respectively, with normalized units 1 mod8 and1 mod3. The denominators 1+t² and 1-t² are units when t is close to zero at these primes; the rational function d_* is integral analytic there. Therefore d_*(t_n)-d_*(0) is divisible by 512 at 2 and27 at3, so d_*(t_n)/d_*(0) is a square at both places. The twist is locally trivial there.

Every remaining odd prime with odd valuation of d_* is a prime of good reduction for E. Its twisted local factor is (-1/p), even if the valuation is negative (rescale by a local square). At good primes with unramified twist the factor is unchanged. At infinity both elliptic signs are -1. Hilbert reciprocity for (-1,d_*) with d_* square at 2,3 gives the full root-number quotient
    W(E_t^{d_*})/W(E_t)=prod_(p>=5: v_p(d_*) odd)(-1/p)=sign(d_*).
Equivalently use Jacobi(-1,|ab|) for d_*=a/b in lowest terms, removing the even valuations at2,3; this has the same sign. No factorization of F or d_* required, no independent-prime assumption, and all exceptional primes accounted for. Standard local quadratic-twist formulas are those used in section39. Thus
    W(E_t) W(E_-t^{-d_*}) = sign(d_*(t))
on the progression whenever the twist is defined.

### 41.3 Infinite opposite-sign pairs on the negative real arc

Take the interval -101/100<t<-1. Put s=-t. Then B/A=2s/(s²-1)>100, so x_*< -456. As |A|,|B|<=1, d_*=x_*³+4A x_*-8B <= x_*³+4|x_*|+8<0. The real group J(R) is connected and the point [M]P has infinite order; the progression n=1 mod M is dense in J(R), hence infinitely many distinct orbit parameters lie in this interval. At all those indices,
    W(E_t) W(E_-t^{-d_*})=-1.
Both families are rank-bearing outside a finite set. For E_t this is the canonical section. For E_t^{d_*}, specialize at t=0. The integral short model is y²=x³+4d_*(0)² x, with point (d_*(0)*144,d_*(0)²)=(430064640,8919540633600). Exact rational addition gives
    x(3Q)=309875840031469839344640/6504853339434241,
nonintegral. Nagell-Lutz excludes torsion, so the section is generically nontorsion. Mazur's finite list of possible rational torsion orders then implies only finitely many rational t with torsion specialization of this section: for each possible order m the multiple [m]Q is a nonzero rational section, meeting O only at finitely many points of the base. The reflected model has the same rank by the explicit isomorphism. The j-invariant of E_t is nonconstant, so these infinitely many distinct t also give infinitely many distinct j-values up to finite fibers.

Consequently there are unconditionally infinitely many opposite-root-number pairs of rank-bearing curves in the enlarged union {E_t,E_-t^{-d_*}} on the indicated original orbit progression. At least one of these two families supplies infinitely many positive signs. The canonical 2-parity theorem yields rank>=2 or infinite Sha[2^infty] on those positive-sign members, and rank>=2 if the requisite Sha is finite. This does not select the original family and the modified twists are not claimed to belong to the original Pythagorean family.

### 41.4 Executed certificates and scope

Actual Python 3/SymPy script /tmp/nodal_twist.py executed twice; archived code/verify/pr93_nodal_square_twist.py (commit a7a8e93f344d0a5a85162916a1345e03b8b9ef7f). Exact output:
    5 4 {2:2}
    13 8 {2:3}
    767397887 47965488 {2:4,3:1,23:2,1889:1}
    M 13814060544
    modular checks at odd primes PASS
    exceptional resultants PASS 26100908829770688 20800
    non-torsion by 3P PASS 309875840031469839344640/6504853339434241
The 2-adic progression is proved by formal-group depth, not by the good-prime x-ladder at bad reduction. No full gigantic orbit coordinates or new complete factorizations were constructed. No independent Tate algorithm computation or full CI. The previous section40 squareful tail for the original moving twist remains unresolved; the new construction bypasses it only for an alternate rank-bearing reflected family. In particular it would be incorrect to infer e3(n) even infinitely often from this proof, or to assert that the old d and new d_* are equivalent squareclasses. Next question, if pursuing this route, is whether one can descend the modified positive-sign twist family to the original Pythagorean family or otherwise force positive sign at the original endpoint; no such descent shown. Main and PR83 untouched.


## 42. Positive-sign infinitude entirely within the modified reflection construction (16 December 2026)

Status: Proved for the union of two explicit fixed moving-twist subfamilies, with a positive lower density of positive members in this two-member-per-index family. Which fixed subfamily has infinitely many positive signs is Open; the original untwisted orbit remains Open. Derived with ChatGPT, independent human review pending. Owner asks whether positive-sign infinitude can be proved in the modified version. Read current section41. This extension does not assume a positive sign occurs on the original family and does not claim the specific k=12 subfamily alone has infinitely many.

For k in {12,24}, define x_k=k²-6B/A, d_k=f_t(x_k), C_k(t)=E_-t^(-d_k), as in section41. At any multiplicative prime outside 2,3 and the prime divisors of Res(D,k²(1-t²)-18t), d_k is a square unit by the nodal factorization. At odd hypotenuse primes outside the divisors of k^4+64, its valuation is even on the original orbit, as in section41. The additional local ramification is thus at good primes and yields the global sign ratio sign(d_k), provided d_k is locally square at 2,3.

New exact SymPy resultant, integer factorization, and rational group calculations:
    k=24: Res=106519332472414077888=2^6*3^12*7*5867*76256923;
    k^4+64=2^6*5*17*61.
Union of all exceptional primes >=5 for k12 and k24: 5,7,13,17,61,5867,76256923,767397887. Computed all exact reduction orders by BSGS then prime-factor stripping, checking annihilation and nonannihilation after removing each distinct prime factor. All listed primes verified by SymPy deterministic isprime (within 64-bit range). Respective orders:
    5:4; 7:6; 13:8; 17:5; 61:32; 5867:423; 76256923:38135109; 767397887:47965488.
The prime-to-2 part of the exceptional set is finite; for all n=1 mod M with
    M=lcm(2048,27,4,6,8,5,32,423,38135109,47965488)
     =165064220767785646080,
the t parameter is zero modulo all these primes. At 2 and3 it lies in 2048 Z_2 and 27 Z_3 by the formal group argument of section41. Increased 2-adic precision from 512 to 2048 deliberately: d_24(0)=191105280 has v2=8, v3=2, normalized units 1 mod8 and 1 mod3. d_12(0) has v2=6 and v3=2 as before. Both d_k(t) are integral analytic at t=0 over these two local fields. The congruences ensure each d_k(t_n) is locally square at both 2 and3. Thus by the same complete local analysis as section41,
    W(C_k(t_n))=sign(d_k(t_n))*W(E_t_n)
for BOTH k on this common progression, irrespective of all sextic valuations.

Choose the open interval I=(-51/50,-203/200), i.e. -1.02<t<-1.015. For s=-t, B/A=2s/(s²-1) is decreasing in s>1; the rational endpoint values imply 50<B/A<68. Therefore x_12< -156 and x_24>168. Since |A|,|B|<=1, the cubic is negative at x_12 and positive at x_24, so d_12<0<d_24 throughout I. This interval differs from the earlier section41 chosen arc, but is contained in t<-1; the earlier local theorem holds on it. Hence
    W(C_12(t_n))*W(C_24(t_n))=-1
for every n=1 mod M with t_n in I. There is exactly one positive sign in these two MODIFIED specializations at each admissible index. Neither member is required to be the original curve.

Both carry nontorsion sections generically. For k12 see section41. For k24, at t=0 the integral model y²=x³+4 d_24(0)^2 x and Q=(d_24(0)*576,d_24(0)^2) have exact nonintegral
    x(3Q)=5209214456392292737872146350080/425993875395986903041.
Nagell-Lutz proves generic nontorsion, and Mazur's bounded torsion argument of section41 excludes only finitely many t. These rational additions and the new order computations were executed in Python; no independent root-number engine or full CI. The real elliptic orbit is equidistributed along n=1 mod M. Its positive-measure arc I has normalized Haar measure alpha_I>0. Thus the number of admissible indices through N is (alpha_I/M)N+o(N). Exactly one of the two modified signs is positive at each such index, giving that same asymptotic for positive member-index pairs there, after discarding finitely many torsion specializations. Nonconstant j ensures infinitely many isomorphism classes. At least one fixed k in {12,24} therefore has infinitely many positive signs (indeed positive upper density on the original indices); this does not identify which. Under the usual parity/finite-Sha qualification these give infinitely many rank>=2 curves entirely within the modified family. No use of squarefree tail, GRH, or full factorization of orbit values. If original signs are eventually -1 then C12 specifically has infinitely many positive signs; if eventually +1 then C24 does. No unconditional sign infinitude proved for a preassigned one of these two fixed choices. Main and PR83 unchanged.


## 43. At most one exceptional fixed nodal-twist family; failure implies Problem H with positive lower density (16 December 2026)

Status: uniform local sign formula, nontorsion section and at-most-one-exception theorem Proved; third explicit subfamily k=84 arithmetic certificate executed PASS. Individual identification of k=12 or24 remains Open. AI-derived, independent human review pending. Owner asks to identify which fixed subfamily has infinitely many positive signs. Read section42 and PR92 REAL_ALGEBRAIC_ROOT_NUMBER_RECURRENCE_BALANCE, BAD_FIBRE_SUPPORTED_ROOT_NUMBER_RIGIDITY, PRIME_CLOCK_BINARY_RETURN_RIGIDITY. Earlier real-coding notes do not exclude an eventual real sign representation on a fixed progression. The result here is a uniform infinite collection and a stronger alternative, not an inference of a fixed family's sign from finite orbit data.

### 43.1 Uniform construction for every positive multiple of 12

Let k be any fixed positive multiple of 12. Retain x_k=k²-6B/A, d_k=f_t(x_k), C_k(t)=E_-t^(-d_k). Exact symbolic resultant:
    R_k=Res_t(D(t),k²(1-t²)-18t)=2916*(k^12+81*k^8-11664).
It is nonzero (also follows from irreducibility of D and the degree-two second polynomial). Include in S_k every odd prime p>=5 dividing k R_k (k^4+64). This includes prime divisors of k itself, important for k other than 12 and24. Let
    a_k=2 v_2(k)+5, b_k=2 v_3(k)+1,
    M_k=lcm(2^a_k,3^b_k, {ord_p(P):p in S_k}).
All these quantities are finite and effective, with no uniform bound on M_k claimed. On n=1 mod M_k, t_n=0 modulo all p in S_k, and t_n lies in 2^a_k Z_2 and 3^b_k Z_3 by the formal group proof in section41. At t=0, d_k(0)=k²(k^4+4). Its 2-adic valuation is 2v_2(k)+2 and its normalized unit is 1 mod8 because k divisible by4; at3 its valuation is 2v_3(k), normalized unit a square since k^4+4=1 mod3. The rational function d_k(t) is integral analytic at t=0 at both places, so the chosen precisions ensure d_k(t_n)/d_k(0) is a square there. At every multiplicative prime outside S_k, the square-unit nodal identity of section41 applies. At every odd hypotenuse prime outside S_k, v_p(d_k)=-v_p(u²+v²) is even since the original nP branch has square hypotenuse, and the conductor exponent is 0 or2. All other odd ramified primes are good for E_t and their contributions multiply to sign(d_k) by Hilbert reciprocity. Thus on each progression, away from the finite set of poles and zeros of d_k,
    W(C_k(t_n)) = sign(d_k(t_n)) W(E_(t_n)).
This is an exact generalization, no prime-tail assumption.

### 43.2 A uniform nontorsion proof (no individual rational tripling calculation required)

At t=0 the rational section (x_k,1) on d_k y²=f_t(x) corresponds on the integral short model y²=x³+4 d_0² x to Q=(d_0 k²,d_0²), d_0=k²(k^4+4). Its third division polynomial is
    psi_3(Q)=d_0^4 H_k, H_k=3k^8+24k^4-16.
For k a positive multiple of12, v_2(H_k)=4 and H_k/16>1 is odd; H_k is prime to3. Thus H_k has an odd prime divisor p>=5. No such p divides d_0: if p|k, H_k=-16 mod p; if p|k^4+4, H_k=-64 mod p. At this p the short model has good reduction, Q is finite and not 2-torsion (its y is a unit), and psi_3(Q)=0 mod p forces exact reduction order three. But psi_3(Q)!=0 over Q, so [3]Q is a nonzero rational point reducing to O, with nonintegral x-coordinate at p. Nagell-Lutz therefore proves Q nontorsion. This works for every k in the infinite collection. As in section41, the corresponding rational section is generically nontorsion, and only finitely many rational t specialize to torsion by Mazur's bound and the finiteness of the intersections of each nonzero multiple section with O. No uniform finite exceptional set over varying k needed.

### 43.3 Pairwise incompatible real codings; at most one exceptional k

For any two distinct positive multiples k<l of12, choose t near 0; both d_k and d_l are positive there by their explicit positive values at zero. On the negative real arc t<-1 put s=-t>1. The function B/A=2s/(s²-1) decreases continuously from infinity to zero. At its unique value (k²+l²)/12 we obtain
    x_k=-(l²-k²)/2, x_l=(l²-k²)/2.
The gap l²-k²>=432 implies |x_k|,|x_l|>=216; since |A|,|B|<=1, f_t(x_k)<0<f_t(x_l). Both strict inequalities persist on an open interval. Thus sign(d_k d_l) takes BOTH signs on positive-measure real arcs of J(R). On the common progression n=1 mod lcm(M_k,M_l), the sign formulas cancel W(E_t) and give exactly
    W(C_k(t_n))*W(C_l(t_n))=sign(d_k(t_n)d_l(t_n)).
The real orbit is equidistributed along this progression, so both values of this product occur with positive natural density relative to all positive integers.

If C_k and C_l were each eventually constant (of either sign) on their respective full progressions, their product would be eventually constant on the common progression, contradiction. More strongly define exceptional k to mean that one of its two signs has zero upper natural density among all indices n<=N with n=1 mod M_k. This is equivalent to that sign occurring o(N) times; on the common progression the same o(N) bound holds. If two distinct k,l were exceptional, their two eventually predominant signs would force the product to equal a constant outside o(N) indices on the common progression. This contradicts the positive density of both product signs. Hence among ALL fixed positive multiples of12, at most ONE k lacks positive upper density for BOTH of its root-number signs on its own progression. In particular all but at most one have infinitely many signs of both kinds, and the same assertion holds if the full modified orbit rather than just its chosen progression is considered. A common progression for infinitely many k is NOT required, only the finite pairwise intersections. This improves the two-choice pigeonhole theorem of section42. It does not prove positive lower density for every nonexceptional k, or identify the possible single exception.

### 43.4 Exception implies Problem H with positive lower density

Suppose a fixed k is exceptional in the precise density sense of 43.3. Then on n=1 mod M_k there is a sign sigma in {+1,-1} such that
    W(E_(t_n))=sigma*sign(d_k(t_n))
outside o(N) exceptional indices n<=N. For a single k, d_k>0 on an open real arc near t=0 and d_k<0 on an open real arc sufficiently close to -1 from below (B/A tends to positive infinity). Each has strictly positive real Haar measure. Choose the arc J_sigma where sign(d_k)=sigma. Real equidistribution on the progression implies
    liminf_(N->infty) N^(-1) #{n<=N: W(E_(t_n))=+1}
        >= mu(J_sigma)/M_k >0.
The same argument on the opposite arc gives positive lower density of negative original signs as well. In fact conditional on the exceptional hypothesis the real coding supplies bounded gaps in the eventually-constant case, by compactness/minimality of the real rotation; the o(N) version does not guarantee bounded gaps. Consequently the unconditional alternative is: either EVERY fixed k has both signs with positive upper density on its progression, or Problem H holds with positive lower density and all other k have both signs with positive upper density. If Problem H is false, then every fixed modified subfamily has positive natural density of positive signs on its progression, equal to the Haar measure of its negative-d_k locus divided by M_k; its negative signs likewise have positive density. This is because W(E_tn) is then eventually -1. No claim of a proof that either antecedent holds.

For the original two choices this shows a stronger alternative than merely one of the pair: either BOTH k12 and k24 have positive-sign infinitude (indeed both signs have positive upper density), or failure of one such conclusion forces original positive-sign infinitude. It does not single out k12 or24 without further information on W(E_tn). If considering only the small shared real interval of section42, rather than the full progressions here, the at-most-one theorem still applies pairwise when both real product signs occur in that restricted region; no claim that this is so on the interval specifically chosen to make their signs opposite.

### 43.5 Executed third-family certificate and scope

To give a concrete third example choose k=84 (its resultant has manageable prime factors, unlike k=36 whose largest factor is much larger). Exact symbolic resultant and SymPy factorization:
    R_84=359865040735316973333578688
        =2^6*3^12*19*7433*128431*583333651;
    84^4+64=2^6*5^2*29^2*37.
Including primes dividing k gives S_84={5,7,19,29,37,7433,128431,583333651}. Actual exact reduction orders by BSGS and factor-stripping:
    5:4; 7:6; 19:11; 29:12; 37:24;
    7433:930; 128431:32282; 583333651:41668181.
Primes checked by deterministic-range SymPy isprime, annihilation and all prime-factor-stripped nonannihilation checked. Thus M_84=15852329396121208320 and the common modulus with section42 is 37856660866970619850581721295738880. Exact modular Kummer-ladder test t_(1+M84)=0 at27 and every p in S84 PASS. Uniform resultant symbolic identity and numerical H_k factors for k=12,24,84 checked; H_k/16 respectively 80652671,20639619071,464767370508671, not claimed prime. Reproducible standalone script code/verify/pr93_uniform_nodal_twist.py commit 940f908a4545a3f956d0d0632cd73c325ed7fd17 reconstructs the executed checks and adds the symbolic remainder and factor assertions. No giant rational orbit coordinates or new full root-number evaluations. At least TWO of these THREE specified fixed families have both signs with positive upper density; in the infinite collection at most one exception exists. The identification of a preassigned k remains unresolved; no full CI or independent human review, no main or PR83 change.


## 44. Literature comparison and exactly-one-exception rank-bearing control on the same elliptic progression (16 December 2026)

Status: explicit exactly-one-exception example Proved; rational addition certificate executed PASS. This is a different isotrivial control family, not identification of an exceptional k in section43. AI-derived, independent human review pending. Owner asks whether an object exists for which exactly one subfamily has finite positive-sign set and all others infinite, and what literature says. Read section43 and PR92 PERIOD_SIX_AND_APERIODIC_TWIST_CONTROLS.

### Literature

The Landau–Page exceptional-zero theorem is a structural analogy for uniqueness without existence of an exceptional object, not a tool for resolving section43 (see Three conjectures about character sums, https://link.springer.com/article/10.1007/s00209-023-03374-8). For the actual elliptic setting, Desjardins, Root number of twists of an elliptic curve, J. Théor. Nombres Bordeaux 32 (2020), https://doi.org/10.5802/jtnb.1112, studies criteria for constant root number; Chu–Desjardins, Constant root number on integer fibres of elliptic surfaces, https://arxiv.org/abs/2011.02386, studies constant-root-number subfamilies. Helfgott's https://arxiv.org/abs/math/0408141 and Desjardins's https://arxiv.org/abs/1610.07440 give variation/average results for families under appropriate hypotheses, not automatic transfer to a specified thin elliptic orbit. None of these references is asserted to contain the exact example below or prove the existence of the exception of section43.

### Exact-one example with non-torsion rational sections

Take C:y²=x³-432, conductor27, W(C)=+1 (LMFDB 27.a3, https://www.lmfdb.org/EllipticCurve/Q/27/a/3; minimal model y²+y=x³-7 and local sign -1 at3, checked). This is the established fixed base of the period-six controls. For integers k>=0 set
    x_k(t)=8+3t²+3kt,
    d_k(t)=x_k(t)^3-432,
    A_k(t): d_k(t)y²=x³-432.
Use the same original nP orbit, n=1 mod3. Since J has good reduction at3 and P has exact order3, t_n=0 mod3. Thus x_k(t_n)=2 mod3 and d_k(t_n)=2 mod3 for every k. None of these rational d_k is zero (432 is not a rational cube). The quadratic character is unramified at3. The coprime twist formula, Kellock–Dokchitser, Root numbers and parity phenomena, Bull. LMS (2023), Theorem 2.15, https://doi.org/10.1112/blms.12931, checked in HTML, gives
    W(A_k(t_n))=sign(d_k(t_n))*(d_k(t_n)/3)=-sign(d_k(t_n)).
Here (d/3) is the character of the normalized 3-adic unit, with even valuation; in this example v3=0.

For k=0, x_0>=8 and d_0>=80>0 over the reals. Hence the positive sign set is empty on n=1 mod3. For every k>=1, x_k(0)=8 and x_k(-k/2)=8-3k²/4<=29/4, with (29/4)^3-432=-3259/64<0. Both real t values are in the range of J(R), t<=1; open intervals about them give opposite signs. Weyl equidistribution of nP along n=1 mod3 proves that every k>=1 has both root-number signs with strictly positive natural densities (relative to this progression, or divided by3 in absolute density). Exactly one exceptional subfamily exists, explicitly k=0.

All these families carry the section (x_k(t),1). At t=0, d_k=80 for every k, and the integral short model y²=x³-432*80³ has Q=(640,6400). Executed exact Fraction arithmetic:
    2Q=(7936,-706816),
    3Q=(3183760/3249,4968481600/185193).
The nonintegral x-coordinate of 3Q proves Q is nontorsion by Nagell–Lutz. Thus for every fixed k the section is generically nontorsion and all but finitely many rational t give nontorsion specialization, by Mazur and the finite zero set of each nonzero multiple section. The constant negative sign of k0 is not achieved by a fixed repeated curve. Indeed for any fixed k, d_k has six distinct geometric zeros: the three distinct cube roots of432 are nonrational, while the only critical value of x_k(t) is rational, so each quadratic preimage has two simple roots. None is a branch point of J -> P1_t: at t=1 the value x_k is rational and at t=+/-i it is in Q(i), so neither can be a root of the irreducible cubic X³-432. Infinity is not a zero. Hence d_k(t) on J has twelve simple zeros and a pole of order12 at O. For any fixed squareclass c, the quadratic cover w²=c d_k(t) of J has genus7 by Riemann–Hurwitz. Faltings gives only finitely many rational orbit parameters of that squareclass. Distinct quadratic twist classes of C give distinct Q-isomorphism classes (for j=0, if a rational ratio of cubes is a sixth power, that ratio is a square). Thus even k0 contains infinitely many distinct elliptic curves, with constant -1 root number and all but finitely many carrying the exhibited nontorsion point. For k>=1 each sign separately gives infinitely many distinct curves. No rank parity conjecture needed for the sign theorem; rank>=2 for positive signs uses the usual parity qualification.

This proves that a single exceptional fixed subfamily can genuinely occur in a very close model, without artificial repetition or finite truncation. It also exhibits why section43's at-most-one theorem cannot alone prove absence of the exception: even on exactly the same elliptic progression, an actual root-number family can realize that possibility. The example is isotrivial (j=0), whereas section43's families have nonconstant j and a common unknown residual sign. It is not a construction of an exception in section43, nor a proof of Problem H. No new full CI or independent human review. Main and PR83 untouched.


## 45. The singular parameter k=0: discriminant-absorbing twist and absolute squareful correction (16 December 2026)

Status: algebraic identity, absolute root-number formula and generic nontorsion Proved; exact specialization arithmetic PASS. Constant sign or infinitude of either sign on this particular family Open. AI-derived; independent human review pending. Owner asks about k=0 in our non-isotrivial modified family of sections41–43, not k=0 in the isotrivial control of section44. Read current note and canonical paper section4.

For f_t(x)=x³+4A x-8B, put x_0=-6B/A, d_0=f_t(x_0), C_0(t)=E_-t^(-d_0) isomorphic to E_t^(d_0). Direct expansion gives
    d_0=-8B(4A³+27B²)/A³
       =64t D(t)/((1+t²)(1-t²)^3).
For t_n on the original branch h²=1+t², its rational squareclass is [t(1-t²)D(t)]. The parameter t=0 is excluded (d_0=0), as are the poles t=+/-1. In particular the seed t_1=0 cannot anchor the local-square progression of section43. At every p>=5 dividing primitive F=V^6 D(U/V), t,1-t²,1+t²,V are units. Consequently v_p(d_0)=e=v_p(F)>0. The nodal-square formula for k!=0 degenerates to zero at all such primes, not a nonzero square. The finite-exception construction of section43 is therefore inapplicable; this does not contradict its at-most-one theorem, which explicitly ranges over positive multiples of12 only.

There is nevertheless an exact absolute-sign formula on this k=0 family. For e odd at a multiplicative prime, the twist is ramified and the local sign is (-1/p) (potentially multiplicative quadratic twist in odd residue characteristic). For e even positive, the twist is unramified with character of normalized unit d_0/p^e. By F.28 the sign is
    -(gamma(t)/p)*( (d_0/p^e)/p ) = -(2*(F/p^e)/p).
Indeed gamma=2t(1-t²); multiplying the displayed formula for d_0 by gamma gives 128 t² D/((1+t²)(1-t²)²), and 1+t² and V^6 are rational squares, with units at p|F. At every odd hypotenuse prime p, v_p(d_0)=-v_p(1+t²) is even: t²=-1 mod p, D=-8 mod p, and the orbit hypotenuse is a square. Thus the twist there is unramified and the original local sign is +1 by canonical section4, remaining unchanged since the conductor exponent is even. For p>=5 away from F and the hypotenuse, original good reduction gives local sign (-1/p) if v_p(d_0) odd and +1 otherwise, including poles of t where the original model has good reduction. Therefore the product of all odd-valuation contributions at p>=5 equals sign(d_0)*(-1,d_0)_2*(-1,d_0)_3 by Hilbert reciprocity. Write
    K(t)=-w_2(C_0(t))*w_3(C_0(t))*(-1,d_0)_2*(-1,d_0)_3.
Then the exact formula is
    W(C_0(t_n))=K(t_n)*sign(d_0(t_n))
           *prod_(p>=5: 0<e=v_p(F_n) even) [-(2*(F_n/p^e)/p)].
This differs from the relative pair identity of section39: the original unknown W(E_t) has disappeared from the ABSOLUTE sign formula, and all ordinary multiplicative primes of odd exponent cancel. The remaining even-valuation character depends on the normalized unit, not just on (3/p); every even-valuation prime can potentially contribute. K is a finite local factor, locally constant away from singular parameters and zero/pole twists; it can be held constant on a suitable fixed arithmetic progression through any regular orbit member, e.g. n=2, using continuity of local root numbers for nonsingular curves and openness of squareclasses. No value of K asserted without a local root-number calculation. The rare-prime tail estimates cannot automatically be transferred because the new character is different and the necessary progression is more restrictive.

The real sign of d_0 varies: for -1<t<0 it is positive, for 0<t<1 negative, and for -rho<t<-1 negative, with rho the unique positive real root of D. For t<-rho it is positive. On any fixed nonzero-step progression of the original orbit these arcs occur infinitely often. Thus if the even-valuation product were neutral outside a density-zero set on a progression fixing K, both absolute root-number signs would have positive lower density. No such full tail estimate proved. The k=0 degeneration is not a known constant-negative family, nor is it covered by the k>0 theorem.

Generic nontorsion independently verified at t=3/4 (2P). Exact Fraction arithmetic in container gives x_0=-144/7, d_0=-74913024/8575. The twist d_0 y²=f_t(x) has point (x_0,1); short-model change X=d_0 x,Y=d_0² y followed by X->1225² X,Y->1225³ Y gives integral coefficients a4=192490267953482956800, a6=17304033675558839551619235840000 and point (269686886400,140299029120614400). Elliptic equation checked exactly, and rational doubling then addition gives denominator of x(3Q) equal to 2583982741436788903201=6607²*7693793². Nonintegral x(3Q) excludes torsion by Nagell-Lutz. Thus as before all but finitely many rational t specialize to a nontorsion point. The absolute root-number formula is derived from local formulas, not independently evaluated by a root-number engine in this turn. No complete factorization, full CI or original H proof; main and PR83 unchanged.


## 46. Shared even-valuation radical and a >13% joint neutral margin for the zero twist (16 December 2026)

Status: exact shared-radical identity, explicit all-regular-prime rare mass, and growing-hybrid positive lower density for both absolute zero-twist signs Proved/Certified. Full zero-twist sign infinitude Open. AI-derived, independent human review pending. Owner observes connection between the two squareful-prime problems and asks to neutralize the zero-twist correction. Read current section45, section40, and PR92 TORUS_EXCEPTIONAL_MASK_AND_RARE_ORDER_TAIL. New work: shared support identity; exact all-prime finite scan (not just the (3/p)=-1 half); avoiding ramified 23 on eight of ten index classes; combining the two real signs with an arbitrary finite-local factor K instead of spending density by requiring a single fixed K progression. No claim of full large-prime square-divisor bound.

### 46.1 Shared radical

Use the signed primitive F_n of the canonical paper. Factor abstractly F_n=S_n Q_n², with S_n signed squarefree, Q_n positive integer. Define U_even(n)=product of primes p>=5 with v_p(F_n)>0 even (not the canonical U_n numerator of t_n). Then gcd(S_n,U_even)=1. For each such p of even exponent e, F_n/p^e=S_n*(Q_n/p^(e/2))², with the latter square a unit at p. Consequently the correction in section45 is exactly
    R_zero(n)=(-1)^omega(U_even(n)) (2 S_n / U_even(n)).
The correction in section39 is
    (-1)^e3(n)=(3/U_even(n)).
Here symbols with composite positive odd denominators are Jacobi. The product of these two corrections is (-1)^omega(U_even)*(6 S_n/U_even). This does not eliminate the prime-count parity or claim that the two characters agree. It shows that the two tails have precisely the same supporting radical; absence of all even-valuation primes outside a cutoff is a sufficient common transfer estimate. In particular avoiding square divisors is stronger than needed for either correction individually.

### 46.2 All-prime rare-event estimate and finite arithmetic

For p>=5,p!=23 with regular formal depth s_p=1, put B_p(n)=-1 precisely at positive even valuation of F_n, independently of whether its character in either correction is negative. Off these events B_p=1. For each accessible simple-root hit disk, the formal logarithm law gives conditional measure 1/(p+1) for positive even valuation. Thus mu(B_p=-1)<=h_p/[r_p(p+1)] and its incidence among n<=N is <=h_p(N/(p r_p)+1), with at most 12 hit classes. We use only regular primes here; we do NOT apply the earlier character-mask decomposition to the new normalized-unit character at an exceptional prime.

Executed in container:
    sed 's/(p%12==5||p%12==7)/p!=23/' /tmp/e3_bound.cpp > /tmp/k0_mass.cpp
    g++ -O3 -std=c++17 /tmp/k0_mass.cpp -o /tmp/k0_mass
    /tmp/k0_mass 100000
The source is exactly the section40 archived code/verify/pr93_e3_mass.cpp with the above filter substitution (and without the archived input-range assertion, irrelevant at the default 100000). Thus the new run is reproducible from committed code with one stated edit. Actual output:
    exception 29 12 hits 0
    hit 83 39 12
    hit 83 39 16
    hit 83 39 23
    hit 83 39 27
    exception 797 136 hits 0
    count 9589 exceptions 2 smallhitpr 32 smallnumerator 1913695283 totalnumerator 11186861360 scale 1000000000000
The exact upward-rounded upper bound for the entire regular mass through 100000 is 0.011186861360. Both exceptional primes below cutoff have no hits; no assertion about larger exceptional primes. Use the ALL-good-prime analytic bound of section40.2 for the infinite regular tail, <0.267. Consequently the sum of regular positive-even-valuation event masses, over all p>=5 except23, is <0.279. This is a conservative bound on incidence, not a factorization of any new F_n. The special ramified prime23 is avoided entirely: independent exact affine orbit walk modulo23 yields ord(P)=10 and t coordinates for n=1..9 respectively 0,18,16,22,1,22,16,18,0; D vanishes only at residues n=2,8 mod10. At n=0 mod10 the parameter has a pole and primitive sextic is a unit. Therefore the set L of indices avoiding 23 has Haar and natural measure 4/5. By the union bound the profinite set L with every regular B_p=1 has measure >0.8-0.279=0.521. No independence of primes is used.

### 46.3 Real arcs and arbitrary finite-local factor

Let G=sign(d_0(t)), and K be the section45 factor depending only on the local values at2,3. K is locally constant on the p-adic orbit closure away from the finitely many points at t=0,+/-1, poles and zeros of D. Such finite subsets have zero Haar measure in the local cyclic closure since P is nontorsion. Thus K is a Riemann-integrable binary function on the profinite index group, with arbitrary assigned values on null exceptional sets; no particular local sign or progression is needed. For finite collections of B_p and L, their joint profinite distribution with K and the real elliptic point is product with normalized real Haar measure: finite congruence approximations follow from irrational rotation along every fixed arithmetic progression. Approximate K and the finite B_p by finite congruence tests up to arbitrarily small Haar/natural density error using the null boundaries. This is the finite-real/local independence established in the earlier real-coding note, not an assumption of independence among primes.

In fact both real values of G have measure greater than 1/4. Write x=1-t and f(x)=x((x-1)²+1). Normalized real Haar measure for x intervals is proportional to integral f(x)^(-1/2) dx over x>0 (the two ordinates contribute the same factor). The total integral is at most 2 sqrt2+2: for x in (0,2), f>=x, and for x>=2, f>=x³/2. The positive G region includes x in (1,2) and x>7, since the positive D root rho<6 (D(5)<0<D(6) and uniqueness of the positive real root). Its integral is >1/2+2/sqrt7 (use f<=4 on [1,2] and f<x³ for x>7). The negative G region contains x in (0,1), with integral >=sqrt2 by f<=2x. Both ratios to the upper bound of the total exceed 1/4. Numerical quadrature in Python/SciPy gives the positive real mass approximately 0.3865868070 and negative 0.6134131930 (illustrative only; rigorous lower bound uses elementary inequalities).

It follows for EACH desired sign sigma=+1,-1 that, on L and with all regular masks in a finite set neutral, the natural density of indices with K*G=sigma is >0.521/4=0.13025. For every possible value of the finite-local K, choose the real G of the required sign; it is the product equidistribution that guarantees the same lower bound for either sigma. This is stronger than requiring a prechosen small arithmetic progression on which K is a particular sign. In the full profinite measure all regular masks can be included by summability; the measure bound still holds after taking the decreasing intersection. This is not yet a statement about the untruncated integer sequence.

### 46.4 Growing integer-index hybrid and exact remaining obstruction

Include all regular p>=5, p!=23 with p<=Y(N)=N sqrt(log N) OR r_p<=T(N)=sqrt(N)(log N)^(1/4). The transfer argument of section40.4 applies verbatim to these masks: for fixed B, tail incidence among B<p<=Y is <=12N sum_(p>B)1/(pr_p)+12 pi(Y)=O(N tail(B))+o(N). For p>Y and r_p<=T use the archived rank-two accessibility estimate sum_(p accessible:r_p<=T) log p << T², based on independence of P and one algebraic target and the short relation lattice, as reproduced in PR92 TORUS_EXCEPTIONAL_MASK_AND_RARE_ORDER_TAIL. It gives O(T²/log Y)=o(N) such primes, each affecting at most12 indices of a first rare lift since p*r_p>N. Thus for EACH sigma
    liminf_(N->infty) (1/N) #{n<=N : n not in {2,8} mod10,
       K(t_n) sign(d_0(t_n))=sigma,
       no positive even F_n valuation at any included regular prime}
       >= (0.8-0.279)*min(mu(G=+1),mu(G=-1)) > 0.13.
All rational singular parameters excluded from the sign formula contribute at most finitely many orbit indices. On this set the correction truncated to those primes and to p23 (absent) is +1, so the truncated absolute root number equals sigma. The original full W(E_t) plays no role in this result.

Define the omitted-event set O_N of indices <=N avoiding p23 at which some p>=5 with positive even F_n valuation is either exceptional with p>100000 or regular with BOTH p>Y and r_p>T. These are the only ways the actual R_zero could disagree with +1 on the neutral hybrid set. If liminf #O_N/N <0.13, then along the corresponding infinite sequence of N there are linearly many neutral indices of EACH desired sign, giving positive upper density of both signs of C0 and positive upper density of R_zero=+1 on each appropriate finite-local/real sign region. If limsup #O_N/N <0.13, positive LOWER densities follow. Conversely if either actual zero-twist sign has only finitely many occurrences (or zero upper density), the omitted population must affect more than 13% of all indices in the liminf. This lower bound is stronger than the earlier >2% reflected-pair obstruction because we have not required n=1,5 mod6 or fixed K. It is a quantitative necessary condition, not a contradiction. In particular if all p>100000 exceptional even hits and the remaining high-high regular hits have o(N) incidence, both full signs follow. No unconditional proof of either estimate supplied. No inference from summable Haar measure to full integer tail.

The same shared radical formula explains why an upper bound for the omitted squareful support can serve both problems, even though the two corrections have different signs. A bound <13% suffices for the zero-twist sign infinitude as above; the section39 restricted-pair theorem had its own smaller sufficient margin. The full problem is not reduced to the finite computation, and this does not establish neutrality infinitely often unconditionally or prove Problem H. No new full root-number evaluation or full CI, no main or PR83 change.


## 47. Retain local signs instead of requiring neutrality: >38.6% absolute-sign margin and exceptional character decomposition

Status: exact finite-product density interval, full growing-hybrid sign density, and exceptional baseline/rare decomposition Proved subject to the previously established section45 local formula and section40.4 rank-two accessibility estimate. Real integral enclosure independently executed with integer arithmetic. Full tail transfer and actual k=0 sign infinitude Open. AI-derived; independent human review pending. Continues section46 on PR93, no main or PR83 changes.

### 47.1 Eliminate the finite-prime neutrality cost

Let G=sign(d_0(t)), alpha=mu_real(G=+1), and L_p(n)=-(2*(F_n/p^e)/p) at positive even e=v_p(F_n), +1 otherwise, for p>=5. At even e this equals -(2 S_n/p), but its local dependence is on the normalized unit, not a global factorization of S_n. For any finite set of primes A (including 23 if desired), K_A=K prod_(p in A) L_p is a binary finite-local function. It is Riemann integrable on profinite indices: on each p-adic orbit coset the rational functions involved are analytic away from finitely many exceptional points; the valuation and normalized unit are locally constant away from zeros and poles; these boundary points have zero Haar measure because P is nontorsion. This applies to ramified 23 as well; no simple-root lifting law at 23 is needed. On each fixed index progression the real rotation is equidistributed. Finite congruence approximation thus gives independence of G and K_A. If beta_A=mu(K_A=+1), the exact positive sign density is alpha beta_A+(1-alpha)(1-beta_A). Both signs have density between min(alpha,1-alpha) and max(alpha,1-alpha). In particular the section46 loss of 0.2 for avoiding 23 and the 0.279 union-bound loss for requiring all regular masks individually neutral are unnecessary for the sign-infinitude question. This does not show the correction itself is +1 on that many indices.

### 47.2 Exact real integral certificate

For x=1-t>0, the real invariant measure is proportional to dx/sqrt(x((x-1)^2+1)). By x=u², then u=1/w on u>1, the total integral is twice the sum of integrals on [0,1] of g1^(-1/2) and g2^(-1/2), where g1(u)=u^4-2u²+2 and g2(w)=2w^4-2w²+1. The positive-G region 1<x<2 or x>1+rho becomes 1/sqrt(2)<w<1 or 0<w<1/sqrt(1+rho). Here rho is the unique positive root of D (Descartes' rule of signs). Exact Python 3 certificate executed in container; no floating arithmetic in assertions:

~~~python
from fractions import Fraction as F
from math import isqrt
M=10000; Q=10**8; den=M**4
def g1(i): return i**4-2*i*i*M*M+2*den
def g2(i): return 2*i**4-2*i*i*M*M+den
def bounds(g,a,b):
    lo=hi=0
    for i in range(a,b):
        x,y=g(i),g(i+1)
        mn,mx=min(x,y),max(x,y)
        if g==g2 and 2*i*i<=M*M<=2*(i+1)**2:
            mn=den//2
        lo+=isqrt(Q*Q*den//mx)
        hi+=isqrt(Q*Q*den//mn)+1
    return lo,hi
D=lambda t:t**6-30*t**4-24*t*t-1
assert D(F(5548,1000))<0<D(F(5549,1000))
assert F(3907,M)**2*(1+F(5549,1000))<1<F(3909,M)**2*(1+F(5548,1000))
assert 2*7071**2<M*M<2*7072**2
l1,h1=bounds(g1,0,M); l2,h2=bounds(g2,0,M)
l=bounds(g2,0,3907)[0]+bounds(g2,7072,M)[0]
h=bounds(g2,0,3909)[1]+bounds(g2,7071,M)[1]
print(l1,h1,l2,h2,l,h)
assert 1000*l>386*(h1+h2)
assert 1000*h<387*(l1+l2)
~~~

Actual output: 824715705977 824745005299 1193459043261 1193541895973 779955369805 780386679763. Each integral lies between its integer sums divided by M*Q: on a mesh cell g1 is monotone, and g2 has only the interior minimum 1/2 at 1/sqrt(2); its maximum is at an endpoint. isqrt gives downward and upward scaled reciprocal-square-root bounds. Therefore 0.386<alpha<0.387 (more precisely the certificate endpoints are about 0.38644425 and 0.38667944). Both finite-truncation signs have density >0.386.

### 47.3 Exact exceptional-prime decomposition for the normalized-unit character

For every p>=5, p!=23, put r=ord(P mod p), s=v_p(formal parameter([r]P)). Off the at most 12 hit classes modulo r, L_p=+1. On a hit disk n=h+kr, use section40.1's scaled isometry D(t_(h+kr)) onto its p^s ball, with the denominator in F a p-adic unit whose sixth power is a square. Write e0=v_p(D(t_h)).

If e0<s, the valuation and normalized unit modulo p are constant on the disk. Define baseline A_p=L_p, rare H_p=1; nontrivial baseline requires positive even e0<s. If e0>=s, there is a unique p-adic k_* with D(t_(h+k_*r))=0, and v_p(F)=s+j, j=v_p(k-k_*). The scaled isometry gives a bijection Z_p onto Z_p after translation/scaling; conditional on any finite j, its normalized unit is uniform in F_p^*. The sixth-power denominator does not alter its quadratic character. If s is odd, set A_p=1, H_p=L_p, whose negative event requires odd j>=1. If s is even, set A_p=L_p on j=0, and A_p=1 on j>=1; this is a finite congruence function of k mod p. Set H_p=L_p/A_p. A negative H_p then requires even j>=2. In all cases L_p=A_p H_p, with A_p identically 1 for regular s=1. Off hit disks set both factors to 1. At any p-adic exact zero assign arbitrary values (null set; no rational zero of D).

For a reachable-root disk with s odd the conditional negative rare mass is exactly 1/[2(p+1)], since sum_(j>=1 odd) (1-1/p)p^(-j)=1/(p+1) and half the normalized units have negative local factor. For s even it is 1/[2p(p+1)], from the sum over positive even j. For unreachable-root disks the rare mass is zero. Thus for all primes, including exceptional,
    mu(H_p=-1)<=h_p/[2 r_p (p+1)],
    #{n<=N:H_p(n)=-1}<=h_p (N/(p r_p)+1).
For reachable-root even-s disks one can replace p by p² in the incidence estimate. The negative baseline at exceptional primes is a genuine unresolved population: either a constant negative even valuation e0<s, or s even with reachable root and j=0 with negative normalized-unit character. Both require s>=2 and p²|F_h (use primitive parameter at representative h). Unlike the constant (3/p) character of section40, the even-s baseline may vary with k mod p. The rare part still has the same first-lift bound. No unjustified half factor in a finite integer interval.

### 47.4 Growing-hybrid sign limit

Fix any finite exceptional baseline cutoff B0>=23, e.g. 100000. Include p23's complete L_23 and all A_p for p<=B0 in K. Include all H_p (regular AND exceptional, p>=5,p!=23) with p<=Y(N)=N sqrt(log N) OR r_p<=T(N)=sqrt(N)(log N)^(1/4). Let V_N(n) be this combined finite-local factor and W_hyb(n)=G(t_n)V_N(n). For a fixed finite cutoff B>=B0, replace the growing rare product by all p<=B. Its sign factor has profinite positive mass beta_B. The union bound and summability of sum h_p/(p r_p) (section40.2) show beta_B is Cauchy, tending to beta in [0,1]. In the actual integer interval, discrepancy between the growing and fixed rare products is at most
    12N sum_(p>B)1/(p r_p)+12 pi(Y)+O(T²/log Y).
The first term uses the first-lift bound for all rare masks, the second is o(N), and the third follows from section40.4's rank-two accessibility estimate, which counts all accessible primes including exceptional ones; p r_p>N in that sector so at most 12 indices per prime. The third is also o(N). This gives a limsup discrepancy proportion tending to zero as B->infty. For each fixed B the real-local product formula of 47.1 applies, hence the growing hybrid has an actual limiting positive sign density
    delta_hyb=alpha beta+(1-alpha)(1-beta),
not just a lower bound on neutral indices. Each sign has limiting density >0.386. This does not require estimating beta or total rare mass numerically, only summability and the hybrid transfer. The exceptional 23 and the finitely many baseline factors do not change the uniform density interval.

### 47.5 Revised full-tail condition

Let O'_N comprise n<=N with at least one negative omitted factor: A_p(n)=-1 for exceptional p>B0, or H_p(n)=-1 for p!=23 satisfying BOTH p>Y(N) and r_p>T(N). Then actual W(C0) equals the hybrid sign except possibly on O'_N (finitely many undefined parameters excluded). If liminf #O'_N/N <0.386, both actual signs have positive upper density; if limsup <0.386, both have positive lower density. Conversely if either sign is finite (or has zero upper density), liminf #O'_N/N >=min(alpha,1-alpha)>0.386. One can replace O'_N by the set where the product of omitted factors is negative, which is smaller, since even cancellation is harmless. The threshold improves the earlier 13% support-neutral margin for absolute signs to >38.6%; no conclusion of absolute R_zero neutrality on >38.6% is implied. The only exceptional terms still omitted are the specified baselines, not their rare fluctuations at controlled primes. The old all-even-valuation support estimate remains useful for simultaneous neutrality of the reflection correction on its prescribed arc.

No unconditional bound below 0.386 for O'_N obtained. Summability of the rare Haar measures alone cannot bound the omitted integer events with p>Y and r_p>T, nor the nonsummable/unknown exceptional baseline masses. The arithmetic difficulty is now the incidence (or parity) of the negative omitted factors, not the finite-prime union-bound cost. No claim of Problem H, full squarefreeness, or independent root-number engine verification. Full CI not run.


## 48. Auxiliary object across k=0: quadratic base change and a dimension-one local obstruction at 83

Status: exact auxiliary quadratic-base-change / abelian-surface identity Proved; no-go theorem for a single elliptic curve reproducing the local pair factors at p=83 on the k=12 and k=24 progressions Proved, with exact arithmetic certificate executed. Independent variation of the auxiliary global sign Open. AI-derived, independent human review pending. Owner requests an auxiliary curve extending the at-most-one-exception theorem across k=0. Read sections 43,45,47. No main or PR83 change.

### 48.1 Positive construction and its limitation

For k,l>0 multiples of12 on their common progression, the section43 pair sign G_k G_l equals the root number of the fixed conductor27 curve y²=x³-432 twisted by d_k d_l, since both d factors are locally square at3 and the standard coprime quadratic-twist formula gives the real sign. At k=0 this simple isotrivial construction no longer works by the same argument: the pair includes the original W(E_t) and the even-valuation correction of section45.

There is an exact auxiliary object for every k, however. Put q_k=d_0 d_k (nonzero rational specialization) and L_k=Q(sqrt(q_k)); if q_k is square use the split quadratic etale algebra. Since C_k^(q_k) is Q-isomorphic to C_0, Artin formalism gives
    W(C_k/L_k)=W(C_k/Q) W(C_0/Q)
where for split algebra the left side is the product over its two factors. Equivalently the abelian surface Res_{L_k/Q}(C_k over L_k) is Q-isogenous to C_k x C_0 and has their product root number, both globally and locally as an abelian variety over Q. The local root over L_k itself is not necessarily the product of the two Q_p root numbers without the induction epsilon factor. See Kellock–Dokchitser, Root numbers and parity phenomena, Lemma 2.10 and Theorem 2.3, https://doi.org/10.1112/blms.12931 (HTML checked). This object has the exact product sign but its global variation is not established merely by induction. If both C0 and Ck are eventually negative, its global sign is eventually +1. Negative-sign infinitude for it would rule out simultaneous exception.

### 48.2 Accessible split node at p=83

Use J:y²=x³-2x²+2x, P=(1,1), t=1-x. Exact affine orbit mod83 gives order39 and discriminant hits:
    n mod39    (x,y)     t    gamma=2t(1-t²) mod83
    12         (51,48)   33   70
    16         (33,25)   51   68
    23         (33,58)   51   68
    27         (51,35)   33   70
Both 68 and70 are nonzero squares mod83. For the n=16 disk D'(51)=28 mod83, y=25 is nonzero, and exact rational addition gives v83(x(39P))=-2, v83(y(39P))=-3, hence v83(-x/y)=1. This is a regular accessible simple-root disk with split multiplicative E (F.28). Also (-1/83)=-1.

Take M=13814060544 for k12 (section41), or M=165064220767785646080 for the joint k12,k24 progression (section42). Exact checks gcd(M,39)=3 and M mod83 respectively32,53. Thus n=1 mod M intersects n=16 mod39, and the step on this intersection is lcm(M,39), a multiple of39 with quotient prime to83. The p-adic formal logarithm identifies the closure on this progression with the full 83-adic hit disk, since [39]P has depth1 and the step quotient is a unit. As y and D' are units, t is a local coordinate and D(t) is an isometry to 83 Z_83. In particular every valuation e>=1 and every normalized nonzero D-unit modulo83 occurs infinitely often among positive indices on this progression, by congruence density; there is a unique lifted root theta in the t disk. The primitive denominator is a unit and its sixth power is a square, so D and F normalized-unit quadratic characters agree.

At this node k12 and k24 have square-unit d_k: k²(1-t²)-18t equals8 or47 mod83 respectively; k and denominator are units. Thus w83(C_k)=-1, and by section45's local formula w83(C0)=(-1/83)=-1 for odd e, and -(2(F/83^e)/83) for positive even e. Hence the required local pair sign is
    w83(C_k)w83(C0) = +1                         (odd e)
                     (2(F/83^e)/83)             (even e).
At each even e the pair sign takes both values as the normalized unit varies. At each odd e it is identically +1.

Executed independent exact Python Fraction orbit walk and modular arithmetic:
    v83 x(39P),y(39P),formal -2 -3 1
    Dprime 28 gamma 68 legendre 1
    12 gcd M,39 3 Mmod83 32 nodal unit 8 res mod83 46 k^4+64 mod83 50
    24 gcd M,39 3 Mmod83 53 nodal unit 47 res mod83 24 k^4+64 mod83 6
The mod83 orbit hits and order were independently enumerated in the same turn. No full root-number engine used.

### 48.3 Local no-go theorem for a single auxiliary elliptic curve

Suppose an elliptic curve A over Q(J) (in particular over Q(t)) has w83(A(nP))=w83(C0(t_n))w83(Ck(t_n)) for all sufficiently large indices on the k12 or joint k12,k24 progression above. We prove a contradiction; it suffices to work in the lifted root disk of 48.2. On the chosen ordinate branch y is analytic in t near theta since y is a unit. Any nonzero rational function on J admits a Laurent expansion in u=t-theta with nonzero leading coefficient in Q_83; for all sufficiently large e=v83(u), its valuation is a+me and normalized unit modulo83 is a fixed unit times (u/83^e)^m. Since D'(theta) is a unit, the target at even e varies with this unit, while the target at odd e is +1.

For a short Weierstrass model of A, its invariants c4,c6,Delta,j satisfy these expansions (identically zero invariants handled by omission, and j=0 is potentially good). For sufficiently large e the sign of v83(j) relative to zero is fixed by its affine-linear valuation. If potentially good, the local root number at residue characteristic>=5 depends only on the minimal discriminant valuation (Theorem2.3(vii), with good reduction sign+1). This valuation depends only on e: the short-model minimal scaling at p>=5 is determined by the valuations of its two coefficients. Hence the root number cannot vary with the unit at fixed even e, contradiction.

If potentially multiplicative, the splitting character is the squareclass of -c6. At all sufficiently large even e the local sign must vary with the normalized unit. It follows that v83(-c6) is even there (otherwise additive potentially multiplicative sign is the constant (-1/83)=-1), and that the Laurent exponent m of -c6 is odd (otherwise its unit quadratic character is independent of the normalized u-unit). Writing v83(-c6)=a+me, the even-e condition forces a even. For every sufficiently large odd e the valuation is therefore odd: A has additive potentially multiplicative reduction and w83(A)=-1, whereas the desired pair factor is +1. Contradiction. Both choices of unit and arbitrarily large e are actually realized infinitely often by orbit indices on the specified progression, so finite excluded specializations cannot repair this.

The obstruction generalizes to any accessible regular split-multiplicative node at odd p>=5 on a progression permitting all sufficiently deep unit lifts: the target pair at odd e is -(-1/p), but the forced additive potentially multiplicative auxiliary sign is (-1/p). At even e the target is a nontrivial quadratic character of the normalized discriminant unit. No genus-one family over Q(J) can reproduce these local factors at such a prime. This is a local exact-match theorem, NOT a no-go theorem for equality of global root numbers: a compensating local discrepancy at other primes, or a finite-local correction factor, has not been excluded. In particular it does not rule out an auxiliary curve with global equality obtained via reciprocity rather than termwise matching. It does rule out the naive single-elliptic-curve local absorption strategy even for the first two positive k. Dimension two is sufficient and dimension one impossible for exact termwise reproduction on these progressions (the abelian surface above supplies dimension two).

### 48.4 Remaining target

To extend uniqueness across k0, need independent proof of infinitely many negative global signs of the auxiliary quadratic base-change object, or a nonlocal global identity involving an auxiliary curve and a controlled compensation. The obstruction at83 identifies the sign mismatch specifically at odd discriminant valuation; one cannot remove it by choosing a different rational twist of a potentially multiplicative auxiliary family while retaining both normalized-unit signs at even valuation. No proof of such compensation or global variation obtained. Section47's >38.6% margin remains available for absolute k0 signs. No proof of Problem H, full CI or independent human review.


## 49. Projective boundary at k=infinity, extended exclusion and a conditional finite parameter cutoff

Status: projective infinity is the original E; at-most-one theorem extended to include infinity; explicit real negative-arc bound <1/k and asymptotic Proved. Conditional finite candidate cutoff requires a uniform relative positive-sign density on the k-dependent progressions; such a bound is Open. AI-derived, independent review pending. Owner suggests studying infinity instead of the degeneracy at zero and asks for a finite candidate set using multiples of12. Read sections43,45,48. Main and PR83 untouched.

### 49.1 The regular boundary

Put b=B/A, and homogenize the degree-six twist polynomial in k using projective coordinates [K:L]:
    dbar(K,L;t)=(K²-6b L²)^3+4A L^4(K²-6b L²)-8B L^6.
This has degree6 in K,L; changing the representative multiplies it by a sixth power, hence leaves its rational squareclass unchanged. On L!=0 it equals L^6 d_(K/L). At [1:0] it equals1, and at [0:1] it equals d0. Use the equivalent twist C_k=E_t^(d_k), rather than its reflected presentation. Thus C_infty=E_t exactly (the section in the finite twist chart need not have a finite affine specialization at infinity). This is an exact projective specialization, not continuity of the global root number as k tends to infinity.

Define G_k=sign(d_k), G_infty=1, M_infty=1. On n=1 mod M_k, section43 gives W(C_k)=G_k W(C_infty), so W(C_k)W(C_infty)=G_k. Each G_k has both signs on open real arcs: near t=0 it is positive, near t=-1 from below x_k tends to minus infinity and d_k is negative. Real equidistribution on the fixed progression gives positive densities of both pair signs. All pairs of finite positive multiples of12 were already handled in section43. Hence at most one member of {12,24,36,...,infty} lacks positive upper density of both signs on its own specified progression. If the original curve has only finitely many positive signs (or zero upper density of them), every fixed positive multiple of12 has both signs with positive relative natural density on its progression; the positive density is exactly mu_real(G_k=-1). Conversely, an exceptional finite k forces both original signs to have positive lower density, by section43.4. For any finite collection of m positive multiples of12, at least m of the m+1 members obtained by adjoining infinity have both signs with positive upper density. Already {12,infty} gives at least one; {12,24,infty} gives at least two. No identification of which member is exceptional, or proof of existence of an exception. Zero still excluded from this theorem.

### 49.2 Real negative arc collapses at infinity

Write z=1-t, with z>0 on the real base, and
    I=integral_0^infty dz/sqrt(z((z-1)^2+1)).
Then b=1/z-1/(2-z). For z in (0,1) it is positive and strictly decreasing; for 1<=z<2 it is nonpositive; for z>2 it is 1/z+1/(z-2), strictly decreasing from infinity to0. Since |A|,|B|<=1, the cubic f_t(X) is strictly positive for X>=3 and strictly negative for X<=-3 (3^3-4*3-8=7). Thus {b>(k²+3)/6} is contained in {d_k<0}, which is contained in {b>(k²-3)/6}. For k>=12 the latter is contained in the two intervals
    0<z<a=6/(k²-3),     2<z<2+c, c=6/(k²-6).
Indeed b<1/z on the first arc and b<=1/2+1/(z-2) on the second. The negative locus mass gamma_k obeys
    I gamma_k <= 2 sqrt(a)/sqrt(2-2a)+c/2,
using z((z-1)^2+1)>=z(2-2a) on the first arc and >=4 on the second. Multiplying by k, the first term is at most 8/sqrt(5), the second at most 6/23. Their sum is <4 (e.g. 8/sqrt(5)<18/5 and 6/23<2/5). Also I>4: after the substitutions of section47.2, I=2 times the sum of the integrals of g1^(-1/2),g2^(-1/2) on [0,1]. Jensen on each of four equal subintervals bounds each integral below by the quarter-weighted inverse square roots of the polynomial averages. Exact Python Fraction/isqrt arithmetic on these averages was executed:
    g1 averages [7523/3840,6653/3840,5273/3840,4103/3840]
    floor(10000/sqrt(avg)) [7144,7597,8533,9674], sum32948
    g2 averages [1843/1920,1453/1920,1033/1920,1303/1920]
    floor(10000/sqrt(avg)) [10206,11495,13633,12138], sum47472.
Thus I>=2*(32948+47472)/40000=4.021>4. Consequently the unconditional real estimate is
    0<gamma_k<1/k  (k>=12).
More precisely the two threshold sets b>(k² +/-3)/6 have endpoints z=6/k²+O(k^-4) near0 and z=2+6/k²+O(k^-4) near2, by the displayed rational formula for b. Squeezing the negative locus between them, the real density at z=0 is (2z)^(-1/2)(1+O(z)) and at z=2 is 1/2+O(z-2). Integration gives
    gamma_k=(sqrt(12)/k+3/k²+O(k^-3))/I.
The first arc, near t=1, dominates because t is ramified at the real 2-torsion point; the second is near t=-1 from below. This quantitative geometric degeneration does not prove any convergence uniform in n of the arithmetic root numbers.

### 49.3 Conditional finite candidate set

If C_k has only finitely many positive signs on n=1 mod M_k (or zero relative upper density there), then outside o(N) indices on this progression W(E_tn)=-G_k(t_n). Hence the original positive signs have relative natural density exactly gamma_k, strictly between0 and1/k. Define
    delta_k=liminf_(N->infty) #{n<=N:n=1 mod M_k,W(E_tn)=+1}/#{n<=N:n=1 mod M_k}.
For an exceptional eventually-negative C_k, necessarily delta_k=gamma_k<1/k. Therefore any proved uniform bound delta_k>=delta>0 across all positive multiples of12 restricts these possible exceptional finite parameters to k<1/delta, a finite subset of 12Z_{>0}. In particular delta>=1/12 would exclude all such exceptional finite k. If treating eventual positivity as exceptional too, the analogous necessary condition is the relative density of original negative signs equals gamma_k, and a uniform two-sign lower bound would exclude both types. A lower bound only for the original unrestricted orbit does not imply the required progression-uniform estimate. The M_k vary without a known uniform bound, and the order of the limits N->infty for fixed k and k->infty matters. No finite candidate cutoff unconditional beyond cardinality at most one; no assertion that positive density on a single progression for k12 transfers to the others. Infinity is now a genuine member of the exclusion theorem but its independent sign infinitude is precisely the original open problem. Zero retains the distinct local obstruction of section48. No full CI, independent review or new full root-number computation.


## 50. A fixed-progression projective deformation through k=12 and infinity

Status: exact common-modulus local sign formula, uniform rank-bearing sections, nested negative arcs, projective boundary and conditional finite-cutoff criterion Proved. Exact symbolic and rational checks executed PASS. New modified family, not a uniform-modulus assertion for the old constant-k family. Absolute original sign infinitude and identification of a possible exception Open. AI-derived; independent review pending. Owner continues the projective-boundary investigation. Read sections41,43,49 and the PR92 real coding/bad-fibre-supported rigidity notes. Main and PR83 unchanged.

### 50.1 Keep the bad-fibre values fixed while deforming the real geometry

Set x_*=144-6B/A, H=t(1+t²)D(t), and for every integer m>=0 put
    X_m=x_*+m² H²,
    e_m=f_t(X_m),   f_t(X)=X³+4AX-8B,
    V_m=E_t^(e_m).
These are distinct candidates for a new nodal-square deformation, not the old constant-k choices except at m=0, where V_0=C_12. The rational point (X_m,1) on e_m y²=f_t(x) provides a section. At t=0 all X_m=144 and e_m=2986560, so every section specializes to the same certified nontorsion point of section41. Thus for each fixed finite m the section is generically nontorsion, and all but finitely many rational t have a nontorsion specialized point by the same Mazur argument. No uniform bound on the torsion exceptions is needed. Nonconstant j is inherited from E_t.

Homogenize with [U:V] the degree-six expression
    ebar=(x_* V²+U² H²)^3+4A V^4(x_* V²+U² H²)-8B V^6.
At [1:0] this equals H^6, a nonzero rational-function square, hence the generic projective boundary V_infty=E_t. At t=0 the displayed homogeneous coefficient vanishes at infinity; the boundary family is understood after taking its generic squareclass (untwisting H^6), not an assertion of smoothness of the unmodified two-parameter model at that base point. The other endpoint [0:1] is C12, not the discriminant-absorbing zero twist.

### 50.2 Same progression for all integer m

Use EXACTLY the fixed modulus M=13814060544 of section41, with n=1 mod M. Then t=0 mod 512 at2, mod27 at3, and mod p for p in {5,13,767397887}, which are the finite exceptional primes for the seed k12. On this progression those odd primes do not divide the primitive discriminant sextic F or the hypotenuse c0. For all integer m:
* At any p>=5 dividing F, t is integral, D(t)=0 mod p and 1-t² is a unit. Thus X_m=x_* mod p, e_m=e_0 mod p, and the seed nodal-square-unit formula applies with precisely the same finite exception set. No new resultant depending on m.
* At any odd p|c0, t is integral, 1+t²=0 mod p and 1-t² is a unit. Thus X_m=x_* mod p. The numerator of (4(1-t²)X_m-16t)/(1+t²) is unchanged mod p and is a unit by the seed condition excluding 5,13. The cubic X_m³ is integral. Hence v_p(e_m)=-v_p(c0) is even since the original branch has square hypotenuse; the original local conductor exponent 0 or2 makes the unramified twist sign unchanged.
* At 2,3 on the prescribed progression the functions x_*, H, A,B are integral, and H is divisible by t. The difference e_m-e_0=m² H² (X_m²+X_m x_*+x_*²+4A) is divisible by t². In particular e_m is congruent to the seed's value at t=0 to the same required 2^9 and 3^3 precision, so it is locally square at2 and3 for every integer m.
* At other p>=5 the original curve has good reduction. Odd v_p(e_m) gives the local twist sign (-1/p), even valuation leaves the sign unchanged. This includes primes at which t or X_m has a pole (local squareclasses are used). Hilbert reciprocity with the two local square conditions gives the exact real sign ratio.

Consequently for every finite m>=0, outside the finitely many zeros/poles relevant to that parameter,
    W(V_m(t_n))=G_m(t_n) W(E_tn),  G_m=sign(e_m),   n=1 mod M.
For infinity use G_infty=+1. The same proof even allows m in Z[1/5], since 5 is excluded from F and c0 throughout the progression and E has good reduction there; use integer m for the finite-cutoff discussion. This is a new fixed-progression path in the parameter space. It is not a claim of one common M for every constant k in section43, nor a proof about C0 from section45.

### 50.3 Strictly nested real codings and the rate of convergence

Write z=1-t, b=B/A=1/z-1/(2-z), and I as in section49. For all real t<1 in the domain, e_m<0 implies X_m<3 by the elementary bound f_t(X)>0 for X>=3. Since X_m>=x_*, necessarily b>(144-3)/6. As in section49 this restricts z to
    0<z<6/141  or  2<z<2+6/138.
Thus 19/20<|t|<21/20 on the negative locus (and on the whole region x_*<3). On this region D<0, with |H| bounded below by
    (19/20)(1+(19/20)^2)(1+24(19/20)^2+30(19/20)^4-(21/20)^6)
      =42340663884461/512000000000 > 80.
Also 4A³+27B²=-4D/(1+t²)^3>0 there, so f_t has exactly one real root and its sign increases across that root. Outside the region x_*<3 every e_m>0. Since X_m increases with m and H!=0 in the negative region, the negative sets A_m={e_m<0} are nested. Strictness in positive Haar measure for any l>m: on 0<t<1, e_m is positive near t=0, tends to minus infinity as t->1^- (for fixed m), and at a boundary zero in this interval H!=0 and f_t strictly increasing in X since A>0. Thus e_l>0 at that zero and on a nearby open arc where e_m<0. Near t=0 both are positive. Each finite m has both signs on real open arcs, A_infty is empty.

Let gamma_m=mu_real(A_m). On A_m one has X_m>=144+6400m²-6b, so
    A_m subset {b>(144+6400m²-3)/6}.
The section49 upper bound applies to this threshold set for all real k>=12 (the derivation did not require integer k). Therefore
    0<gamma_m<1/sqrt(144+6400m²).
In particular gamma_0<1/12 and gamma_m<1/(80m) for m>=1. The strict nesting gives gamma_0>gamma_1>...->0. More precisely H(1)=-108, H(-1)=108; the two localized intervals have negative-set boundaries squeezed by b=(144+m²H² +/-3)/6, and |H|=108+O(z) or 108+O(z-2) on them. Since their lengths are O(m^-2), these give endpoint displacements 6/(108²m²)+O(m^-4). Integrating the section49 real measure yields
    gamma_m=(sqrt(12)/(108m)+3/(108²m²)+O(m^-3))/I.
The first arc near t=1 gives the leading term. The old constant-k negative arcs do not have this new common arithmetic progression; no identification between the two deformations is implied.

Exact symbolic/rational checks executed in Python 3/SymPy:
    H lower bound: 42340663884461/512000000000 82.69660914933789
    M divisibilities PASS
    deformation, discriminant, common seed, projective leading coefficient PASS
Assertions used Fraction for the lower bound and the inclusions 6/141<1/20,6/138<1/20; integer divisibility by 512,27,47965488; SymPy exact cancellation of (e_m-e_0)/(m²H²)-(X_m²+X_m x_*+x_*²+4A), and 4A³+27B²+4D/(1+t²)^3; H(1)=-108,H(-1)=108; e_m(0)=2986560. The local arithmetic/order and nontorsion certificates at the seed are inherited from section41, not newly recomputed or a new full root-number engine check.

### 50.4 Boundary criterion using only ONE original sign density

Measure densities relative to n=1 mod M. Write w(n)=W(E_tn). The relative Hamming density between V_m and V_l for l>m is exactly gamma_m-gamma_l, since their pair product is G_m G_l and their negative sets are nested. In particular their distance to V_infty is gamma_m. Thus the boundary is approached in the density (Besicovitch) metric on a single common progression, with explicit O(1/m) error. All pairs including infinity have both product signs with positive relative natural density, so at most one member of {0,1,2,...,infty} in this NEW m parametrization can lack positive upper density for one of its signs.

If a finite V_m has only finitely many positive signs (or zero upper relative density), then w=-G_m outside a density-zero set on the SAME fixed progression; hence original positive signs have relative natural density exactly gamma_m. If infinity is exceptional on the positive side, original positive relative density is zero. Thus if original positive density on this progression fails to exist, or exists and does not belong to the discrete set {0,gamma_0,gamma_1,...}, no member is exceptional on the positive side. A positive lower relative density delta for w gives a finite explicit candidate set from gamma_m<1/sqrt(144+6400m²): a finite exceptional m must satisfy 144+6400m²<delta^-2. An analogous condition for the negative side follows from w=G_m. For example delta>=1/80 eliminates every m>=1, leaving at most the seed; delta>=1/12 eliminates every finite m. These are conditional bounds, not claimed values of the original density.

This removes the former need for uniform density estimates across different M_k by explicitly changing the deformation, while keeping both endpoints C12 and the original E. It cannot retroactively solve the old constant-k cutoff, nor identify whether the original E has positive-sign infinitude on even this fixed progression. If the original positive relative upper density is zero, every finite V_m has both signs with positive relative natural densities gamma_m and 1-gamma_m. If it is positive, all sufficiently large m have positive upper relative density by the Hamming distance bound. No quantitative positive lower bound for the original signs is supplied. No proof of Problem H, full CI or independent human review.


## 51. Arithmetic of the discrete density spectrum: Galois trace and elliptic transcendence

Status: rational-or-transcendental dichotomy for every gamma_m; transcendence certified for m=0,1,2,3; transcendence for all integer parameters outside a thin set via Hilbert irreducibility; pairwise irrational (indeed transcendental) ratios in this certified population. Original arithmetic density existence/value Open. Derived with ChatGPT; independent review pending. Continues section50 on request to investigate arithmetic restrictions on the discrete spectrum. Main and PR83 untouched.

### 51.1 Algebraic point underlying each density

Use z=1-t, T=(0,0), Q_2=(2,2)=-P+T on J, and the invariant differential dz/(2y). The real period Omega is I of section49. On the upper real branch y>0, the normalized mass of the two corresponding arcs (upper and lower) over any z interval (a,b) is 2(u(Q_b)-u(Q_a))/Omega, choosing the continuous increasing real elliptic logarithm u along the upper branch. By section50 the negative locus is confined to short intervals just to the right of z=0 and z=2. For each finite m it contains an interval immediately to the right of each of these two endpoints, since x_* tends to negative infinity there and the deformation is bounded for fixed m. Outside this locus the sign is positive. Any additional negative intervals have only algebraic zero endpoints. Let S_m be the sum in J of upper-branch points at right endpoints minus those at left endpoints, counting all intervals of negative sign. Then R_m=[2]S_m is algebraic, and gamma_m Omega is an elliptic logarithm of R_m (modulo the period). The only endpoints not zeros of e_m are T and Q_2, both left endpoints, with contribution -T-Q_2=P. Thus S_m=P+sum of signed algebraic zero-endpoint points. No assumption of exactly two intervals needed for this identity.

Schneider's theorem on elliptic logarithms (Waldschmidt, AWS Lecture 3, Theorem 3.16.2 and discussion, https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/AWSLecture3.pdf) implies a real quotient of an elliptic logarithm of an algebraic point by a nonzero real period is rational or transcendental (the real part of the endomorphism field is Q even in the CM case). In particular gamma_m is rational iff R_m is torsion, otherwise transcendental. More generally a real algebraic ratio of two nonzero elliptic logarithms of algebraic points must be rational, by applying the same theorem to the original Weierstrass function and its algebraically rescaled version; algebraic dependence forces commensurable period lattices, and real scalars in the endomorphism field are rational.

### 51.2 Trace obstruction and exact finite certificates

Let
    N_m(t)=(144+m² H(t)²)(1-t²)-12t,
    F_m(t)=(1+t²)N_m³+4(1-t²)³ N_m-16t(1-t²)³,
so e_m=F_m/((1+t²)(1-t²)³). Put g(t)=(1-t)(1+t²).
If F_m is irreducible over Q and g(t) is nonsquare in Q[t]/(F_m), then for every zero-endpoint point Q=(1-t,sqrt(g(t))) the nontrivial automorphism over Q(t) sends Q to -Q. Consequently the group trace of Q over Q in a finite common normal extension L/Q is O (pair the automorphisms); the rational points have trace [L:Q] times themselves. From 51.1,
    Tr_(L/Q) R_m=[2[L:Q]]P != torsion.
Since a group trace of a torsion point is torsion, R_m is nontorsion. Hence gamma_m is transcendental.

Executed exact SymPy arithmetic: for m=0,1,2,3, F_m is irreducible over Q, with respective degrees 8,62,62,62. Sturm root counts in (-21/20,-1) and (19/20,1) are each one for all four. The following unramified finite-field factors certify nonsquareness of g in the number field: the reductions of F_m have full degree and are squarefree at the respective primes; in each factor field g^((p^d-1)/2)=-1.
    m=0, p=7, d=4: t^4+2t^3-3t²+t+2
    m=1, p=7, d=3: t³+3t+2
    m=2, p=7, d=9: t^9-3t^8+2t^7-t^5+t³-3t²+t-2
    m=3, p=11,d=12: t^12+5t^11-2t^10+2t^9+4t^8+5t^7-4t^6-5t^5-3t^4-3t³-4t²-1.
Full-degree squarefree reduction ensures a corresponding unramified place with that residue field (equivalently use the p-integral monic rescaling of F_m); g is a unit there and cannot be a square. The following reproduces the executed certificates (same polynomial and factor/exponent checks; exact root counts and irreducibility were executed separately in the turn):

~~~python
import sympy as s
from sympy import Poly
t=s.symbols('t')
D=t**6-30*t**4-24*t*t-1
H=t*(1+t*t)*D
g=(1-t)*(1+t*t)
def powmod(a,n,b):
    r=Poly(1,t,modulus=b.get_modulus())
    while n:
        if n&1: r=r*a%b
        a=a*a%b
        n//=2
    return r
for m,p,d in [(0,7,4),(1,7,3),(2,7,9),(3,11,12)]:
    N=(144+m*m*H**2)*(1-t*t)-12*t
    F=Poly((1+t*t)*N**3+4*(1-t*t)**3*N-16*t*(1-t*t)**3,t)
    assert F.is_irreducible
    assert F.count_roots(-s.Rational(21,20),-1)==1
    assert F.count_roots(s.Rational(19,20),1)==1
    ff=Poly(F,t,modulus=p)
    assert ff.degree()==F.degree() and s.gcd(ff,ff.diff()).degree()==0
    hits=[a for a,e in s.factor_list(ff)[1] if a.degree()==d
          and powmod(Poly(g,t,modulus=p)%a,(p**d-1)//2,a).as_expr()==-1]
    assert hits
    print(m,p,d,hits[0].as_expr())
~~~

### 51.3 Generic irreducibility and Hilbert transfer

Treat m as indeterminate. Over Q(t), the monic cubic f_t(x)=x³+4Ax-8B is irreducible: its specialization at t=1/2 is proportional to 5x³+12x-32, which has no root mod11 (executed exact residue check). A monic factorization over Q(t) would specialize there because the coefficients are integral in the local ring at t=1/2. Let K=Q(t,r) for a root r of the cubic. At t=+1 and -1 the specialized cubics x³-8 and x³+8 are separable; every place of K over either simple base place is unramified, with r integral. The element a=r-x_* has valuation -1 at each such place, because x_*=144-12t/(1-t²) has a simple pole. Thus a is nonsquare in K. Adjoining m with m²=a/H² gives a quadratic extension of K. As r=x_*+m²H² is in Q(t,m), this shows the degree-six polynomial in m is irreducible over Q(t). Clearing denominators gives F_m(t) with no nonconstant content in Q[t] (exact SymPy gcd of its coefficients as polynomial in m returned 1; equivalently check t=0,+/-1,+/-i and the roots of D, the only possible common roots of the leading coefficient). Hence F is irreducible in Q[m,t] and over Q(m) as a degree-62 polynomial in t.

Moreover g=(1-t)(1+t²) has odd valuation at the places over t=1, so is nonsquare in K. At places over t=-1 it is a unit, whereas a has valuation -1, so ag is nonsquare too. Therefore g remains nonsquare in K(sqrt(a))=Q(t,m) on this irreducible curve: a squareclass from K can become square in K(sqrt(a)) only if it is 1 or [a]. The full algebraic endpoint cover obtained by adjoining y=sqrt(g) is thus irreducible and degree 124 over Q(m).

Apply Hilbert irreducibility to a primitive element of this degree-124 function-field extension, excluding the finitely many poles/branch values and denominators of the primitive-element coordinate formulas. Outside a thin set of rational m, the specialized fiber is a degree-124 field. Its t coordinate has degree 62 and adjoining y doubles that degree (since those degrees can only be <=62 and <=2 respectively and t,y generate the fiber). Thus the trace argument applies to every such integer m. The integer intersection of a thin subset of A1(Q) has natural density zero (the standard quantitative Hilbert irreducibility theorem / large sieve form; see Serre, Lectures on the Mordell-Weil Theorem, chapter 3). In particular gamma_m is transcendental for a density-one set of nonnegative integers m. This is not a proof that all m have the irreducibility or nonsquare property; the exceptional thin set is not effectively enumerated here.

### 51.4 Further arithmetic restrictions and limitations

For any finite set of trace-certified parameters choose one common normal extension L. A rational linear combination sum a_m gamma_m in Q, after clearing denominators, gives a torsion combination of R_m. Its group trace implies sum a_m=0, since every Tr R_m=2[L:Q] P. In particular if gamma_m/gamma_l is rational, the two coefficients in this relation must be opposite and equal in magnitude, so gamma_m=gamma_l, contradicting strict nesting for distinct m,l. Schneider's quotient theorem strengthens this to transcendence of the ratio. No claim of algebraic independence of the densities.

If the original positive root-number density delta on the section50 fixed progression exists and is a positive algebraic number, infinity cannot be exceptional on the positive side, and none of the trace-certified finite parameters can have zero positive upper density: an exceptional finite member forces delta=gamma_m. The finitely many candidates kinematically allowed by 144+6400m²<delta^-2 can be tested via the algebraic trace certificate. If delta=0, infinity remains exceptional on the density criterion; the existing theorem then guarantees both signs for every finite member. If delta is transcendental, it may still equal one of the spectrum values. No reason is known that the actual root-number density exists or is algebraic. Thus this is a substantive arithmetic restriction on the possible values but not an unconditional exclusion of the finite exceptional parameter, nor a proof of Problem H. Full CI and independent human review pending.


## 52. Prime-side density rationality is not automatic; a single elliptic Fourier mode excludes every finite exception

Status: unconditional uniform geometric Fourier inequality and necessary spectral signature of all finite exceptions Proved; conditional one-frequency exclusion criterion Proved. The actual arithmetic cancellation, density algebraicity, and Problem H remain Open. AI-derived; independent review pending. Continues section51, owner requests investigating whether prime-side arithmetic forces rational/algebraic density. Read sections16–19,49–51 and elliptic_circle_zeta_transform sections2–5. No main or PR83 changes.

### 52.1 Why finite arithmetic rationality does not pass to the limit

For a periodic sign model its natural density is rational. Even a binary sequence approximated in upper-density discrepancy by periodic models with exponentially small errors can have ANY real density delta in [0,1]. Indeed for n>=0 reverse its binary digits into the fractional binary expansion x_n=sum_(j>=0) b_j(n) 2^(-j-1). The first k reversed digits run through every k-bit word on each period 2^k. The indicator x_n<delta differs from the indicator that the first k digits form a number less than floor(2^k delta)/2^k only on one possible residue class modulo 2^k. The periodic approximant has rational density floor(2^k delta)/2^k and the discrepancy is <=2^-k. Consequently the limiting density exists and equals delta, including any prescribed transcendental delta. Rational finite-local congruence densities and quantitative approximation alone cannot establish algebraicity. A genuine arithmetic theorem beyond this is needed.

The standard root-number average literature (Helfgott, arXiv:math/0408141, arXiv:math/0305435) concerns integer/rational parameter sampling and appropriate parity/squarefree hypotheses, not this prescribed elliptic orbit in index order. The section16–19 finite-mask Chebotarev cancellation estimates are prime-side first moments and do not give orbit-index means of products of signs. No inference from the prime Dirichlet residue to rationality of the actual index density is available.

### 52.2 One fixed irrational frequency suffices for all finite m

Use the section50 common progression n=1 mod M (M=13814060544), w_n=W(E_tn), theta(n) the real elliptic logarithm modulo the real period, normalized to R/Z with theta(O)=0. Let A_m={e_m<0} with normalized Haar mass gamma_m>0. Write a_m for its mass near z=0 and b_m for its mass near z=2. By section50, with z=1-t, f_J(z)=z((z-1)^2+1), and I=integral dz/sqrt(f_J(z))>4, the negative set lies in 0<z<6/141 or 2<z<2+6/138, and |H|>80 there. Its part near z=2 is more tightly contained in
    2<z<2+6/(138+6400m²),
because X_m<3 implies B/A>(141+6400m²)/6, and B/A=1/z+1/(z-2)<=1/2+1/(z-2). Thus
    I b_m <= 3/(138+6400m²)
using f_J(z)>=4 for z>=2.

For the first part, throughout 0<z<6/153 we have 19/20<t<1 and |H|<150; indeed on 19/20<|t|<21/20 the upper bound
    (21/20)(1+(21/20)^2)(1+24(21/20)^2+30(21/20)^4)
    =18063723783/128000000 <150
follows from D<0 in that region. Also B/A=1/z-1/(2-z)>1/z-1 for z<1. Hence
    0<z<6/(153+22500m²) implies X_m<-3,
so the entire interval belongs to A_m, using f_t(X)<0 for X<=-3. Since f_J(z)<=2z for z<1,
    I a_m >= sqrt(12/(153+22500m²)).
It follows that b_m<a_m/10 for all real m>=0: after squaring, the required inequality is
    12(138+6400u)^2-900(153+22500u)
       =491520000u²+946800u+90828>0,   u=m².
Exact Fraction/SymPy checks of these constants and polynomial were executed in the container.

The two ordinate branches give the same real cosine and the normalized z-density dz/(I sqrt(f_J(z))). Near the rational point T=(0,0), theta(T)=1/2, the distance on either branch from theta(T) is at most
    (1/(2I)) integral_0^(6/141) dz/sqrt(f_J(z))
    <= sqrt(a/(2-2a))/I < 1/6,   a=6/141,
using I>4 and a/(2-2a)<4/9 (exact rational check executed). Consequently cos(2 pi theta)<-1/2 throughout the first negative region. On the second use the trivial upper bound 1. We obtain
    2 Re integral_(A_m) exp(-2 pi i theta) dmu
       <= -a_m+2 b_m < -(8/11)(a_m+b_m)
       = -(8/11) gamma_m.                                      (52.1)
The strict inequality uses b_m<a_m/10. This is uniform for all nonnegative finite m; no irreducibility, transcendence or numerical elliptic-logarithm approximation required.

Suppose V_m has only finitely many positive signs on the common progression, or zero relative upper positive density. Section50 then implies w_n=2*1_(A_m)(nP)-1 outside a relative density-zero set. By real equidistribution the first frequency coefficient
    C_1=lim_(L->infty) (1/L) sum_(j=0)^(L-1) w_(1+jM) exp(-2 pi i theta(1+jM))
exists and equals twice the Fourier integral of A_m, hence Re C_1<-(8/11) gamma_m<0. The mean term -1 has zero coefficient at that frequency. If V_m instead has zero upper negative density, the coding is negated and Re C_1>(8/11) gamma_m. Thus every finite two-sided exception forces a definite nonzero first harmonic. The same one frequency works for the entire countable family (even all admissible nonnegative rational m in the fixed-progression variant). The amplitude lower bound tends to zero at infinity, consistent with the original curve's possible constant sign.

### 52.3 Consequences and the exact analytic target

The sufficient arithmetic statement is
    lim_(L->infty) (1/L) sum_(j<L) w_(1+jM) exp(-2 pi i theta(1+jM)) = 0.   (52.2)
This excludes every finite exceptional V_m for either sign, including the k=12 seed. It does not exclude infinity: an eventually constant original w also satisfies (52.2).

A stronger sufficient condition is rationally almost periodic (RAP) approximation in the Besicovitch upper mean of |w-v| on this progression by periodic sequences v in j. See Bergelson, Kułaga-Przymus, Lemańczyk and Richter, Rationally almost periodic sequences, https://people.math.osu.edu/bergelson.1/BK-PLR_APS_Symb.pdf. Indeed theta(1+jM)=theta(P)+j M theta(P), with irrational M theta(P), so every periodic approximant has zero coefficient at this irrational frequency by geometric sums on residue classes. The error in the coefficient is at most the upper mean of |w-v|. The same deduction holds for limits of bounded finite-local functions approximated in this metric by finite congruences. No RAP property of the actual root sequence, nor convergence of the natural truncated-prime product in that metric, is proved here. Random-like sequences can also satisfy (52.2) without being RAP. If a binary periodic approximation has upper-density discrepancy eps, a positive-side exceptional m would require eps>(4/11)gamma_m (absolute coefficient bound <=2 eps and (52.1)); this is a quantitative obstruction for small finite m but not a uniform positive tolerance for all m.

Equivalently define the ordinary progression root-sign transform
    Z_M(q)=sum_(j>=0) w_(1+jM) q^j, |q|<1,
    xi=exp(-2 pi i M theta(P)).
If a finite member is exceptional then Cesaro-to-Abel summation implies the radial Abel residue
    lim_(r->1^-) (1-r) exp(-2 pi i theta(P)) Z_M(r xi)
exists with real part of strict sign and magnitude >8 gamma_m/11. Therefore proving this radial quantity tends to zero, or even has a subsequence tending to zero, excludes every finite exception. It is not necessary to prove analytic continuation through xi or to control the full boundary. The earlier geometric zeta natural-boundary theorem does not imply this cancellation for the arithmetic root-sign transform. Nor does the prime-side relative Hecke quotient have an established identity with this progression transform. Those are distinct series; an arithmetic transfer is still needed. The new reduction replaces the demand for algebraicity of an unknown average by one specifically located twisted mean.

A further elementary diagnostic: every finite exceptional coding has the same mean on EVERY fixed subprogression of j, by irrational equidistribution; infinity with zero upper density of one sign likewise does. Thus any proven nonzero nonconstant rational-frequency coefficient of w (or different limiting means on two index residue classes) excludes all exceptions, including infinity. It also directly proves original sign variation. Existing local prime masks by themselves do not establish such a coefficient because the omitted signs may cancel it. No original root-number density or full prime-tail estimate is claimed.

Scope: exact constants checked via Fraction and SymPy, no new complete factorization or independent root-number evaluation. Full CI and independent human review pending.


## 53. Near-real-return versus prime-83 clock: a uniform conditional shifted-parity test

Status: exact finite-field clock and certified real near-return; unconditional necessary compensation estimate for EVERY finite exception in section50 (and infinity). Alternative sufficient shifted-correlation criterion proved; direct irrational-frequency Abel vanishing and actual complementary-prime correlation estimate Open. AI-derived; independent review pending. Continues section52 at owner's request. Read sections25,48–52 and earlier arithmetic zeta notes. No change to main or PR83.

### 53.1 One explicit arithmetic shift

Index the common progression by j>=0, n_j=1+jM, M=13814060544, w_j=W(E_(t_nj)), omega=M theta(P) mod1, theta(O)=0. Exact affine group enumeration on J modulo83 gives ord(P)=39, and the four D-root hits (n mod39,t,Legendre(gamma/83)) are (12,33,+1),(16,51,+1),(23,51,+1),(27,33,+1). This independently replays section48. M=24 mod39, so n_j=1 mod3 and the only hit on this progression is n_j=16 mod39, equivalent to j=12 mod13. Since 83=3 mod4, the hypotenuse cannot vanish modulo83, and there is no additional bad reduction at a pole of t (canonical local formula). Thus the exact local factor l_j=w83(E_tnj) is -1 on j=12 mod13, +1 otherwise, irrespective of valuation.

Take q=71137=1 mod13, h=M q=982690824918528. Then l_j l_(j+q)=-1 exactly on B={j=11 or12 mod13}, of relative density 2/13. The real displacement has the following independently executed exact rational certificate:
    nearest integer to h theta(P): 692128926092102
    106013495/10^12 < h theta(P)-692128926092102 < 106013549/10^12.
In particular epsilon=||h theta(P)||<1/6656, and 128 epsilon<0.013569735. Reversal of elliptic logarithm orientation changes the sign of the small displacement but not its absolute value.

Certificate uses the substitutions of section47.2. With g1(u)=u^4-2u²+2, g2(u)=2u^4-2u²+1, write A=int_0^1(1-(2-g1)/2)^(-1/2)du and B analogously for g2. Common sqrt(2) factor cancels, giving theta(P)=1/2+A/[2(A+B)] on the upper increasing branch. The positive binomial series for each integrand has truncation error <=4(3/4)^201 at degree200, because 0<=(2-g_i)/2<=3/4 and binomial(2k,k)/4^k<=1. All truncated integrals are rational. Executed Python 3 (the two exact decimal enclosure assertions below follow from the printed exact integer floor and ceiling):
~~~python
from fractions import Fraction as F
from math import comb
M=13814060544
p=83
P=(1,1)
def add(A,B):
    if A is None: return B
    if B is None: return A
    x,y=A; u,v=B
    if x==u and (y+v)%p==0: return None
    a=((v-y)*pow(u-x,-1,p) if x!=u else
       (3*x*x-4*x+2)*pow(2*y,-1,p))%p
    z=(a*a+2-x-u)%p
    return z,(a*(x-z)-y)%p
R=None; hits=[]
for n in range(1,40):
    R=add(R,P)
    if R is None: break
    t=(1-R[0])%p
    if (t**6-30*t**4-24*t*t-1)%p==0:
        hits.append((n,t,pow(2*t*(1-t*t)%p,41,p)))
assert n==39 and hits==[(12,33,1),(16,51,1),(23,51,1),(27,33,1)]
assert M%39==24
def integ(H):
    power=[1]; s=F(1)
    for k in range(1,201):
        new=[0]*(len(power)+len(H)-1)
        for i,a in enumerate(power):
            for j,b in enumerate(H): new[i+j]+=a*b
        power=new
        s+=F(comb(2*k,k),8**k)*sum((F(a,2*i+1) for i,a in enumerate(power)),F(0))
    return s
A=integ([0,2,-1]); B=integ([1,2,-2])
err=4*F(3,4)**201
lo=F(1,2)+A/(2*(A+B+err))
hi=F(1,2)+(A+err)/(2*(A+B+err))
q=71137; h=M*q; K=692128926092102
assert q%13==1
assert F(106013495,10**12)<h*lo-K<h*hi-K<F(106013549,10**12)
assert h*hi-K<F(1,6656)
~~~
The computed enclosure width for theta(P) was about 5.41e-26. The q was obtained by searching positive q=1 mod13 using these rational enclosures, not by approximating a huge rational nP coordinate.

### 53.2 Uniform obstruction for all finite real codings

For every integer m>=0 the rational sign G_m of section50 has at most 128 possible discontinuities on J(R). Indeed the numerator of e_m has degree <=62 in t (section51), hence at most124 real points on J above its roots, plus at most four points above the denominator poles and t=infinity: T, the two points above t=-1, and O (the nonreal t=+/-i do not occur). This counts possible sign changes, not assuming every zero causes one. Infinity has no discontinuities. For a binary real coding with at most128 boundary points, a translation by a real circle distance epsilon changes its sign only on the union of 128 oriented intervals of length epsilon; its symmetric-difference measure is <=128 epsilon. This bound is uniform in m, including arbitrary small gamma_m and any density-zero exceptions. By equidistribution, if ANY V_m has one sign of zero relative upper density (including m=infty), then w_j agrees up to a fixed sign with G_m(n_jP) outside a density-zero set and
    lim_(L->infty) L^-1 #{j<L:w_j w_(j+q)=-1}
        <=128 epsilon < 0.013569735 <1/52.
Fixed translations of a density-zero error set remain density zero.

Now put R_j=w_j/l_j, the product of all other local signs including 2,3,infinity. On B, the pair R_j R_(j+q) equals -w_j w_(j+q); outside B it equals w_j w_(j+q). Hence under ANY exception hypothesis,
    liminf_(L->infty) #{j<L:j in B, R_j R_(j+q)=-1}/#{j<L:j in B}
        >= 1 - (13/2)*128 epsilon > 0.9117 >7/8,
    limsup_(L->infty) #{j<L:j notin B, R_j R_(j+q)=-1}/#{j<L:j notin B}
        <= (13/11)*128 epsilon < 0.0161.
The simpler upper bound for the conditional signed correlation on B is
    limsup_(L->infty) [sum_(j<L,j in B) R_j R_(j+q)]/#{j<L:j in B}
        < -0.8234 < -3/4.                                    (53.1)
For example a proof that the limsup is >=-3/4 would contradict every exceptional member, including infinity. It would therefore also establish original positive AND negative upper density on this fixed progression. No such correlation bound has been established. The bound required on the complementary product is one-sided, much weaker than asking for its full equidistribution or a zero mean, but is an actual additional parity problem.

There is also an asymptotic necessary condition with q varying through q=1 mod13 and ||q omega||->0 (infinitely many such q by irrational rotation). Under an exception the conditional complementary flip rate on B tends to1 and on its complement tends to0, in the iterated limit L->infty first then q. Thus a real coding forces increasingly exact reproduction of the local clock by the complement. No interchange of the two limits is used.

### 53.3 Arithmetic target and scope

By the section25 rank-seven gcd bound, for this fixed shift h the set of good rational primes dividing both F_n and F_(n+h) is confined to a fixed finite set, with common exponents bounded. Apart from this finite overlap and fixed local factors, R_j R_(j+q) is the parity of the eligible primes in the two disjoint discriminant supports (83 removed). The height bound alone does not prove statistical independence of these parities or of either parity from the 83-clock. In particular disjoint prime factors are not evidence sufficient to assert (53.1) false. Earlier finite-mask Chebotarev results only control first moments over primes and do not control this shifted two-index parity mean. The reviewed general root-number average literature (Helfgott arXiv:math/0305435 and math/0408141; Desjardins arXiv:1610.07440) does not supply the missing result for the thin elliptic orbit. The criterion is a different, concrete sufficient route to exclusion, not a proof that the Abel residue of section52 vanishes. It involves an explicit shift, an explicit pair of index classes, and one real inequality. The auxiliary theorem does not assume density algebraicity.

For the direct Abel route there is a separate standard shift inequality. If A(r)=(1-r)sum_(j>=0) w_j r^j exp(-2 pi i j omega), then for each fixed q,
    limsup_(r->1) |(1-exp(2 pi i q omega)) A(r)|
      <= 2 limsup_(L->infty) L^-1 #{j<L:w_(j+q)!=w_j}.
This follows by shifting the Abel sum (the finite initial terms and r^q factors disappear) and the Cesaro-upper-bound-to-Abel-upper-bound inequality for bounded nonnegative sequences. Consequently a sequence of q with ||q omega-1/2||->0 and upper-density shift discrepancy tending to0 proves the desired residue vanishing. Such q can be taken multiples of any prescribed finite congruence modulus, so every finite set of prime clocks with exact periodic sign factors can be fixed. The missing assertion is that the full product has small discrepancy along some such sequence. This is weaker than approximating w itself by periodic sequences, but is not inferred from finite clock control. No numerical full-root-number evaluation, full CI or independent human review.


## 54. Coupled original/reflected circle recurrences: norm group, two-step reconstruction and parity channels

Status: exact algebraic identities and two-step reconstruction Proved; independent SymPy and Fraction checks PASS. No new full root-number factorization or arithmetic correlation bound. AI-derived; independent review pending. Owner asks what addition, subtraction, multiplication, division of the coupled recurrences do and whether their domain is a field, ring or group. Read sections16,23,28,36,38,39,53. Main and PR83 unchanged.

### 54.1 Domains and the four operations

Put Z=(1+it)/(1-it)=A+iB, Z*=conjugate(Z)=Z(-t), with A=(1-t²)/(1+t²), B=2t/(1+t²). For rational t these values are in Q(i), and the rational circle is the norm-one group U={Z in Q(i)^*:Z conjugate(Z)=1}. It is an abelian multiplicative group, not a subfield or subring under ordinary operations. Cayley coordinates turn multiplication into t op s=(t+s)/(1-ts), with identity t=0 and inverse -t, interpreted projectively at poles. This operation is NOT the elliptic addition on J; t(nP) is not a homomorphism from Z to U.

Pointwise Z+Z*=2A, Z-Z*=2iB, ZZ*=1, Z/Z*=Z². In t-coordinates t+(-t)=0, t-(-t)=2t, t(-t)=-t², t/(-t)=-1 when defined. Formally the involution t->-t on Q(t) has fixed field Q(t²); the invariant polynomial ring is Q[t²]. This formal involution differs from complex conjugation on Q(i), which fixes rational t. It also does not lift to an automorphism of the original rational elliptic base sending t to -t (section28). The pair of dynamical invariant curves can be viewed as a disjoint union with product of their function fields, a ring with zero divisors, not a single field; reflection exchanges its two components. The natural two-step state on either invariant curve is genus one, and time evolution is conjugate to elliptic translation. Norm-one circle multiplication is a separate group law.

### 54.2 Two-step symmetric reconstruction

Original sequence satisfies t_next+t_prev=(2t-4)/t² on its nonsingular affine domain and its invariant
    t²u²-2tu+4(t+u)=3,  u=t_prev.
The reflected sequence s=-t satisfies s_next+s_prev=(2s+4)/s², with invariant s²v²-2sv-4(s+v)=3. Both are exactly conjugate by (t,u)->(-t,-u). The invariant is preserved by the original update (symbolically verified), with value3 at (0,3/4); at t=0 use elliptic coordinates to resolve the recurrence.

Unlike a single square t², two consecutive squares retain the orientation within the ORIGINAL invariant curve. Set x=t², y=u², p=tu and S=t+u. Then p²=xy and 4S=3+2p-p². Squaring the latter and using S²=x+y+2p gives the linear equation in p after reducing p²=xy:
    4(xy+5)p=(3-xy)²+4xy-16(x+y).
Thus
    p=((3-xy)²+4xy-16(x+y))/(4(xy+5)),
    S=(3+2p-xy)/4,
    t=(x+p)/S, u=(y+p)/S.
For real rational orbit pairs xy+5>0. If S=0, the invariant forces p=3 or -1; as p=-t²<=0 this requires t=+/-1, not on the original orbit. Thus the formula applies to every finite consecutive pair on nP, even one coordinate zero. On the reflected invariant curve the reconstruction has the same p and the opposite S, hence gives (-t,-u). In function field language Q(t,u)=Q(t²,u²) on the original invariant curve: the two-step squared-coordinate map is birational onto its image, not a loss of half the information within a chosen invariant component. The reflected component gives the alternative oriented lift. In particular two consecutive symmetric circle traces A(t),A(u), which rationally determine x,y via x=(1-A)/(1+A), reconstruct the oriented original state. This is a purely algebraic memory effect of the recurrence, not a recovery of global root numbers without factoring.

Independent executed Python 3 Fraction orbit addition for n=1..12: first t values 0,3/4,-40/9,-561/400,34440/34969; all eleven consecutive pairs satisfied the invariant and reconstructed p,S,t,u exactly. SymPy verified preservation of the invariant under the update and expanded the squared equation to p^4-4p^3-2p²-20p-16x-16y+9. No new enormous-index arithmetic.

### 54.3 Shared invariant of the discriminant and opposite local characters

Write gamma=2t(1-t²). Exact identities (SymPy verified):
    4A³+27B²=4A³-27A²+27=-4D(t)/(1+t²)^3,
    gamma=A B (1+t²)^2.
Thus the bad discriminant locus is reflection invariant and depends only on A, whereas the eligibility character at p>=5 dividing the primitive sextic F depends on the antisymmetric B, through (gamma/p)=(AB/p). These statements use p-adic units of the denominators at discriminant primes. The discriminant itself is the same for E_t and E_-t, and E_-t=E_t^(-1). At each such prime put a_p=(-1/p), l_p=- (gamma/p). The local pair is (l_p,a_p l_p). If a_p=+1, addition of the pair is 2l_p and subtraction zero; if a_p=-1, addition zero and subtraction 2l_p. Multiplication (equivalently division) is a_p and cancels the eligibility character exactly, including p=83. This projects onto the two mod4 prime populations but is not a multiplicative factorization of a global SUM of signs.

On the common progression n=1 mod M of section50, the small-place factors for E_t and E_-t coincide (section39 and canonical paper), and F is prime to6 with F=-1 mod4, as u divisible by8 and v odd. At hypotenuse primes local factors coincide, so the exact full pair product is
    W(E_t) W(E_-t)=prod_(p>=5,p|F)(-1/p)
                   =-sign(D(t)) prod_(p>=5:0<v_p(F) even)(-1/p).
Indeed the parity-weighted product is Jacobi(-1,|F|)=-sign(F) on this progression; to recover the distinct-prime product multiply by the even-positive-valuation factors. This is the untwisted reflection analogue of section39's (3/p) moving-twist correction. It is derived from the archived local formula rather than independently evaluated by a root-number engine. The remaining correction is supported on exactly the shared even-valuation radical from section46, with character -1 rather than 3 or 2S. In particular the product cancels the original eligibility sign at every discriminant prime; it does NOT determine either individual global sign. The reflected E_-t need not carry the rational nontorsion section of E_t; do not conflate it with the rank-bearing reflected moving twists.

For finite prime products, decompose S=prod_(p=1 mod4,p|F) l_p, T=prod_(p=3 mod4,p|F) l_p, C=(-1)^#{p=3 mod4,p|F}. Including the common small/other-place factor f, the global signs are (f S T, f S T C). Their sum and difference are f S T(1+C) and f S T(1-C), respectively; their product is C. Hence reflection supplies the parity of the number of inert Gaussian primes in the discriminant radical, but leaves one common sign bit. The period13 clock at83 lies in that inert population; its local product is -1 at a hit and +1 otherwise. The full shared radical does not yet determine whether the other primes compensate for this clock in the original root-number sequence.

### 54.4 Scope and next target

The two recurrences have identical discriminant geometry and recoverable oriented two-step arithmetic states. Their reflection product has a simpler sign formula with the same even-valuation support as the earlier corrections. This is not an independent second orbit of J(Q), not a field of unit-circle values under all four operations, and not a proof of sign infinitude. The outstanding common bit f S T is exactly the information not supplied by the reflection product. A further independent arithmetic identity or a signed tail/correlation bound is required to isolate it. Full CI and independent human review pending.


## 55. Joint three-character dynamics: triangular prime clocks, independent eight-state certificate and finite-memory obstruction

Status: exact local skew-product recurrence and triangular prime filtration Proved; exact four-prime independence and full eight-state distribution on section50's common progression Certified; nonperiodicity of every finite-prime truncation containing 83 Proved. Full untruncated correction recurrence on three signs alone, cancellation and tail transfer Open. AI-derived; independent review pending. Owner asks whether section54's two-step symmetric reconstruction induces a recurrence on the three characters of the even-valuation radical. Read sections25,32,46–47,53–54. Main and PR83 unchanged.

### 55.1 The actual state and its local update

Use G={+1,-1}^3 with componentwise multiplication. For a prime p>=5 let e=v_p(F_n), u=F_n/p^e. The local vector is 1_G if e=0 or e odd; at positive even e it is
    L_p(n)=((-1/p),(3/p),-(2u/p)).
Then the exact global correction vector of sections46 and54 is R_n=prod_p L_p(n), finite at every integer index. This is valid also at 23, although its lifting is ramified. No independence assumed.

At a regular good prime p!=23, on an accessible simple-root residue h mod r_p, put n=h+r_p k. The formal-group isometry of section47 gives a unique lifted p-adic kappa with
    e=1+v_p(k-kappa).
The normalized unit's quadratic character is that of c (k-kappa)/p^v_p(k-kappa), with c a fixed nonzero residue on this disk. Indeed the analytic function D evaluated along the formal logarithm coordinate has linear coefficient of valuation1, and its remaining terms after subtraction at the root contribute zero modulo p after dividing by the first nonzero valuation. The primitive denominator's sixth power is a square unit. Hence the additive local state d=k-kappa updates by d->d+1 after r_p index steps. On the fixed progression n=1+M j, put L=r_p/gcd(M,r_p), h' a compatible residue of j mod L. If p does not divide M, the identical result holds with j=h'+L k and the corresponding shifted/scaled kappa, since M/gcd(M,r_p) is a p-adic unit. The full clock uses j mod L and its p-adic coordinate, advancing one per j-step; the d->d+1 update applies when returning to the same hit residue. At exceptional depth or ramified prime use the full p-adic evaluation, not the regular formula.

The two-step trace reconstruction of section54 supplies the rational t state, so the combined system can be written as an exact group-valued skew product over all these clocks, with update R_(n+1)/R_n=prod_p L_p(n+1)L_p(n). This is a pointwise finite product, not a closed three-bit recurrence. Do not replace the infinite clock state by the three signs or a bounded list of leading digits.

### 55.2 A triangular arithmetic filtration

For every p>=5, the prime divisors of r_p are STRICTLY less than p. Proof: J has rational nonzero 2-torsion, so #J(F_p) is even. For p>=7, the Hasse bound gives #J(F_p)<=p+1+2 sqrt(p)<2p. If a prime ell>=p divides this even group order, then ell is odd and the order is >=2ell>=2p, impossible. For p=5 the group has order8 by direct enumeration. Since r_p divides the group order the assertion follows. Executed enumeration confirmed #J(F_p)=8,12,78,326,1232,2108 at p=5,7,83,307,1229,2089 respectively.

In the profinite index space Zhat=prod_l Z_l, L_p depends only on the p-adic index coordinate and the residue modulo r_p. The latter depends solely on smaller-prime coordinates. This follows by splitting the cyclic local orbit into cosets modulo its reduction order and translating inside the formal group. Thus the prime clocks have a triangular filtration, not generic mutual independence. The same statement holds in j on n=1+M j, where r_p is replaced by L=r_p/gcd(M,r_p).

At a regular p not dividing M, condition on ALL smaller-prime coordinates. Whether j is in a hit residue is then determined; write I_p=0 or1 for that indicator. The p-adic coordinate remains uniform and independent. The conditional law on a hit is
    mass 1-1/(p+1) at 1_G,
    mass 1/[2(p+1)] at (a_p,b_p,+1),
    mass 1/[2(p+1)] at (a_p,b_p,-1),
where a_p=(-1/p), b_p=(3/p); combine masses when states coincide. This follows from P(v_p(d) odd)=1/(p+1) and uniform nonzero first digits at each finite valuation. Off hits the state is 1_G. For a Fourier character chi_(a,b,c)(g)=g1^a g2^b g3^c, a,b,c in {0,1}, the exact conditional moment is
    E[chi(L_p) | smaller prime coordinates]
      = 1 - I_p/(p+1) * (1 - a_p^a b_p^b * 1_(c=0)).
In particular all four characters with c=1 have identical one-prime conditional moments. This provides an ascending-prime conditional recursion for the finite-product expectation: multiply the preceding lower-prime product by this conditional moment inside its expectation. One cannot pull the hit indicator outside that expectation in general. For p|M the p-adic coset is restricted and this uniform formula need not apply. For exceptional depths the local measures must instead use section47 or actual lifting. The triangular law is exact for finite Haar models, and finite-local joint densities along integer indices follow from finite congruence approximation; no assertion of uniform integer transfer to the full prime product.

### 55.3 Four independent actual clocks on the common progression

Use M=13814060544=2^9*3^3*23^2*1889. Exact finite-field orbit walks and projective x-ladder modulo p^5 give the following table. Every listed p is prime, does not divide M, has s_p=1, and D and the ordinate are units in the relevant derivative tests (D' and y nonzero at the hit roots; good simple-root property away from 2,3,23). The table lists r_p, all hit residues of n, L, compatible hit residues of j, and (a_p,b_p):
    83 39 [12,16,23,27] 13 [12] (-,+)
    307 163 [3,23,37,53,110,126,140,160] 163 [7,12,13,71,79,137,138,143] (-,-)
    1229 616 [137,287,329,479] 77 [12,20] (+,-)
    2089 527 [150,248,279,377] 527 [213,317,326,430] (+,+)
The L values 13,163,77,527 are pairwise coprime and none of the four p divides any of the L values. Thus the four sets of profinite prime coordinates needed for these clocks are pairwise disjoint. CRT yields mutual independence, not just heuristics. Every finite joint valuation/unit event has the corresponding natural density; the unbounded depths can be truncated at p^k with vanishing error.

Their unconditional even-valuation probabilities eps=h/[L(p+1)] are respectively
    1/1092, 2/12551, 1/47355, 2/550715.
For the four-prime truncated product the exact distribution is convolution in G of
    (1-eps) delta_(1,1,1) + eps/2 (delta_(a_p,b_p,1)+delta_(a_p,b_p,-1)).
The executed rational convolution gives percentages (rounded for display):
    +++ 99.8902136933
    ++- 0.0001813833
    +-+ 0.0010620158
    +-- 0.0010620158
    -++ 0.0457794509
    -+- 0.0457794509
    --+ 0.0079609950
    --- 0.0079609950.
Every probability is strictly positive by exact rational calculation. In particular these independent prime clocks already generate all three independent binary coordinates of G. No identity among the three signs follows universally from the local reflection/reconstruction laws; this does not rule out a relation induced by compensation in the full untruncated global product.

Reproduction script below combines the actual executed finite-field walks, modular ladder and exact convolution (same checks, with extra asserts for good derivative and pairwise coprimality).
~~~python
from fractions import Fraction as F
from math import gcd
from itertools import combinations
from sympy import isprime
M=13814060544
rows=[(83,39,[12,16,23,27],13,[12],-1,1),
      (307,163,[3,23,37,53,110,126,140,160],163,[7,12,13,71,79,137,138,143],-1,-1),
      (1229,616,[137,287,329,479],77,[12,20],1,-1),
      (2089,527,[150,248,279,377],527,[213,317,326,430],1,1)]
dist={(1,1,1):F(1)}
for p,r,expected,L,js,a,b in rows:
    assert isprime(p) and M%p
    def add(A,B):
        if A is None:return B
        if B is None:return A
        x,y=A; u,v=B
        if x==u and (y+v)%p==0:return None
        s=((v-y)*pow(u-x,-1,p) if x!=u else (3*x*x-4*x+2)*pow(2*y,-1,p))%p
        X=(s*s+2-x-u)%p
        return X,(s*(x-X)-y)%p
    R=None; hits=[]
    for n in range(1,r+1):
        R=add(R,(1,1))
        if R is None:break
        t=(1-R[0])%p
        if (t**6-30*t**4-24*t*t-1)%p==0:
            assert R[1]%p and (6*t**5-120*t**3-48*t)%p
            hits.append(n)
    assert n==r and R is None and hits==expected
    assert L==r//gcd(M,r)
    assert [j for j in range(L) if (1+j*M)%r in hits]==js
    assert a==(1 if p%4==1 else -1)
    assert b==(1 if pow(3,(p-1)//2,p)==1 else -1)
    mod=p**5
    def dbl(v):
        x,z=v
        return (x*x-2*z*z)**2%mod,4*x*z*(x*x-2*x*z+2*z*z)%mod
    def diff(v,w):
        x,z=v; X,Z=w
        return (x*X-2*z*Z)**2%mod,(x*Z-X*z)**2%mod
    v,w=(1,1),(1,4)
    for bit in bin(r)[3:]:
        v,w=(dbl(v),diff(v,w)) if bit=='0' else (diff(v,w),dbl(w))
    assert v[0]%p and v[1]%p**2==0 and v[1]%p**3
    print(p,r,L,js,tuple(x%p**3 for x in v))
    eps=F(len(js),L*(p+1))
    local={}
    for g,s in [((1,1,1),1-eps),((a,b,1),eps/2),((a,b,-1),eps/2)]:
        local[g]=local.get(g,F(0))+s
    new={}
    for g,s in dist.items():
        for h,t in local.items():
            k=tuple(x*y for x,y in zip(g,h))
            new[k]=new.get(k,F(0))+s*t
    dist=new
assert all(gcd(x[3],y[3])==1 for x,y in combinations(rows,2))
assert all(y[3]%x[0] for x in rows for y in rows)
assert sum(dist.values())==1 and len(dist)==8 and min(dist.values())>0
for g in sorted(dist,reverse=True):print(g,float(dist[g])*100)
~~~
The ladder coordinates modulo p^3 actually obtained were (298396,282449), (21429943,17907310), (57701205,771835351), (6821399739,6428055633) in the row order above. This certifies v_p(x([r_p]P))=-2 and regular depth1.

### 55.4 Why a finite three-bit recurrence cannot close even for finite-prime truncations

The single clock 83 on the fixed progression has a hit residue j=12 mod13, and its first coordinate is -1 exactly when v83(k-kappa) is odd in j=12+13k. In arbitrarily deep congruence neighborhoods of kappa both parities occur on nonempty open p-adic subballs, hence infinitely many positive integer indices. It is not eventually periodic.

In fact every finite-prime truncation containing 83 has non-eventually-periodic FIRST coordinate on this progression. Fix a proposed period d in j and consider a profinite index at the 83-root coordinate with j=12 mod13. Choose the other p-adic coordinates outside the finitely many zero/pole points of their respective local functions, subject to the hit congruence; this is possible since the remaining coordinates have nonatomic Haar measure and only finite congruence restrictions. All other finitely many local functions are continuous at the chosen point, including their reduction-order congruences (even if these involve powers of83). Intersect their constant neighborhoods with the fixed residue class mod d of the chosen point. Within this open congruence neighborhood vary only the 83-adic coordinate sufficiently deeply, making v83(k-kappa) respectively odd and even. The resulting two nonempty open sets have opposite first-coordinate signs and the same residue mod d; each contains arbitrarily large positive integer indices. This contradicts eventual periodicity. The proof uses continuity away from finitely many zeros/poles on each local orbit, also at exceptional finite primes.

Any deterministic autonomous fixed-length recurrence on G alone would have finitely many possible history states and hence eventually periodic output. Such a recurrence is therefore impossible for the single clock or any finite truncation containing83. This is not a theorem that the full product is nonperiodic: omitted primes might compensate exactly, the obstruction is the same issue as section53. Nor does it exclude recurrences using n, the rational orbit coordinates, an unbounded state or the profinite state described above.

### 55.5 Next target and scope

The exact arithmetic system is triangular: a prime's local valuation/leading-unit response is driven by its own additive p-adic state and by the smaller-prime coordinates deciding accessibility. Four independent clocks already produce all eight states at positive densities. The remaining problem is to control how higher primes, whose hit residues may involve the lower-prime clocks, can compensate the lower-prime character changes. The conditional Fourier formula identifies that dependence explicitly. A marginal finite-prime distribution, or an independent four-clock calculation, does not establish the distribution of the full correction. The high-high integer tail and exceptional baseline transfer of section47 remain open; no new full root-number calculation, actual three-sign recurrence on a finite state, or Problem H proof. Full CI and independent review pending.


## 56. Solving all eight group equations: full support of the infinite rare model and growing integer hybrid

Status: full eight-state positive Haar support of the infinite RARE correction and positive relative natural density of every state in the growing integer rare hybrid Proved, including simultaneous returns to arbitrary positive-measure Riemann-integrable real arcs. Exact CRT and local clock certificates executed. Full untruncated correction support Open (exceptional baselines and high-high rare tail). AI-derived; independent review pending. Owner asks whether the group structure can be exploited for solving equations. Continues sections40,46–47,54–55. No main or PR83 changes.

### 56.1 A basis of the character group with compatible hit constraints

Identify G={+1,-1}^3 with F_2^3 via signs (-1)^bit. Use three of the section55 certified regular primes:
    83: choose (-,+,+), binary (1,0,0).
    1229: choose (+,-,+), binary (0,1,0).
    2089: choose (+,+,-), binary (0,0,1).
Each also permits the identity state. For every desired g in G there is a unique combination of these three displayed basis states giving g, by binary addition. The relevant local conditions are not merely abstract character assignments: they can be realized simultaneously by the same profinite index.

Work on n=1+M j, M=13814060544. Fix
    j=12 mod13, j=12 mod77, j=213 mod527.
Executed exact CRT:
    j=384396 mod527527,
    527527=13*7*11*17*31.
Each selected clock is now on a hit residue. All the constrained prime coordinates (7,11,13,17,31) lie below 83. Importantly, NONE of these five primes has a discriminant hit anywhere on the fixed progression, so their forced congruences cannot introduce unwanted correction contributions. Neither do p=23 and1889, the only primes >=5 dividing M. (At 23 the original hits are even n, excluded by the progression.)

Independent executed affine group walks and projective x-ladder checks:
    p     r_p   r_p/gcd(M,r_p)    compatible j hit residues
    7      6        1              []
    11     5        5              []
    13     8        1              []
    17     5        5              []
    31     8        1              []
    83     39       13             [12]
    1229   616      77             [12,20]
    2089   527      527            [213,317,326,430]
    23     10       5              []
    1889   29       29             []
All these tested orders had v_p(x([r_p]P))=-2 by the ladder (only the three selected primes need regular simple-root lifting for the basis argument). Also p=5, r=4, L=1, no compatible hits. M factorization 2^9*3^3*23^2*1889 and CRT were checked with SymPy. At each selected p, conditional on smaller coordinates and the CRT event, the desired basis contribution has probability 1/[2(p+1)], while the identity can be realized with at least p/(p+1). Thus either choice has conditional probability at least 1/[2(p+1)].

### 56.2 The rare factor and exceptional baseline

This theorem deliberately treats the group-valued analogue of the rare masks of section47, not every exceptional baseline. Define A_p,H_p in G with L_p=A_p H_p. At a simple accessible hit with formal depth s, if the valuation e0 of D at the representative is <s, L_p is constant on the disk (including its normalized-unit character), set A_p=L_p,H_p=1. Otherwise use the scaled analytic root with e=s+v_p(d), d the shifted p-adic clock:
    s odd: A_p=1,H_p=L_p (nonidentity only at odd v_p(d)>=1);
    s even: A_p=L_p on v_p(d)=0 and 1 elsewhere; H_p=L_p on positive even v_p(d)>=2 and 1 elsewhere.
Off hits both factors are identity. At regular depth1 this is H_p=L_p, A_p=1. At p=23 or p|M no hit on the chosen progression, set both identity. This defines the rare factor H_p exactly, componentwise. At other p condition on all smaller-prime coordinates in the profinite j space; since p does not divide M, its own coordinate is uniform. By section55 triangularity, the hit residue is fixed under that conditioning. Therefore for every unselected prime, even at exceptional depth,
    Pr(H_p=1 | smaller-prime coordinates) >= p/(p+1).
In particular there is no uncontrolled exceptional BASELINE hiding in this inequality; those factors were explicitly separated. The rare nonidentity event requires the first additional p-lift inside a hit disk. Its unconditional n-density is <=12/(p r_p), with the interval incidence estimate <=12(N/(p r_p)+1), as in section47. The p=23 factor is trivial on this progression.

### 56.3 A lower bound that beats the infinite rare-tail upper bound

Fix any target g in G, and B>=2089. In the ascending prime-coordinate filtration first impose the CRT cylinder (Haar probability 1/527527), then at the three selected primes require the specific basis choices giving g; at every other prime <=B require H_p=1. The CRT restrictions on smaller prime coordinates cause no unwanted factors as proved above. At each unrestricted coordinate the conditional success bounds hold for EVERY allowed history. Hence by the tower property
    Pr(product_(p<=B) H_p=g, with the specified choices)
      >= C product_(p<=B) p/(p+1),
    C=1/[527527*168*2460*4180]=1/911308378780800.
The extra factors at selected and constrained primes in the product only weaken the bound. The exact rational C was independently evaluated. This is a joint-event construction, not an independence assumption between all the clocks.

The standard Mertens product theorem gives product_(p<=B) p/(p+1) asymptotic to e^(-EulerGamma) zeta(2)/log B. Even the following elementary bound suffices:
    product_(p<=B) p/(p+1) >= (1/100) B^(-4/15), B>=30.
Proof: retain the factors at 2,3,5, whose product is 5/12, and replace the remaining primes by ALL positive integers <=B coprime to30 (extra factors <=1). The sum of reciprocal integers in these eight residue classes is <3+(4/15)log B: in the first block the sum over residues 1,7,11,13,17,19,23,29 is <2; each subsequent full or partial block is bounded by 8/(30 k), and sum_(k<=B/30) 1/k<=1+log B. Apply log(1+1/n)<=1/n and use (5/12)e^-3>1/100.

Meanwhile section40.2's height estimate implies for B>=100000
    sum_(p>B) 12/(p r_p) <= 200/[B^(1/3) log B].
Haar restriction to the common progression multiplies this upper bound by at most M. Thus the total probability of ANY omitted rare nonidentity is <=200 M/(B^(1/3)log B). The bound is for all rare factors, including exceptional-depth rare factors, not their baselines. The sum is finite, so Borel-Cantelli defines an almost surely finite product H_infty=prod_p H_p in the profinite model. For each g,
    Pr(H_infty=g) >= C/(100 B^(4/15)) - 200 M/(B^(1/3) log B).
The right-hand side is positive for sufficiently large B because 4/15<1/3. No enumeration through such a B is required. For example B=10^480 gives first term >10^-145 and second <3*10^-151, so the bound >5*10^-146 follows (grossly conservative, not a practical estimate of the actual distribution). The Mertens version gives a stronger asymptotic comparison. This proves full support of all eight states of the ENTIRE rare Haar model, not just the three- or four-prime truncation. No claim that the full rare state distribution is uniform.

### 56.4 Transfer to growing integer hybrid; arbitrary real arc

Define H_N(n)=prod_(p<=Y(N) OR r_p<=T(N)) H_p(n), with Y=N sqrt(log N), T=sqrt(N)(log N)^(1/4), n<=N on the fixed progression. Section47's first-lift incidence and rank-two accessibility height estimates apply to the union of nonidentity H_p events without change (the three-vector event has the same first-lift bound). For fixed B and N sufficiently large the discrepancy set between H_N and prod_(p<=B) H_p has size
    <=12N sum_(p>B) 1/(p r_p) + O(pi(Y)) + O(T²/log Y)
    = O(N B^(-1/3)/log B)+o(N).
More precisely the first term has coefficient12 as displayed; relative to the common progression use factor M. For every finite B the state event is Riemann integrable on the profinite space, by finite congruence approximation away from null p-adic roots. Its limiting natural density on the progression is therefore its Haar probability. The limiting finite-cutoff distributions converge to that of H_infty by the summable tail. Taking N->infty then B->infty proves that each g has a relative natural density in the growing integer hybrid equal to Pr(H_infty=g)>0. The same argument with any fixed real Haar-Riemann-integrable arc A of positive mass proves the joint density equals mu_real(A)*Pr(H_infty=g)>0. Independence of the real rotation and finite congruences follows from irrational rotation on every subprogression; the discrepancy bound permits the limit. For any finite set of rare factors the group equations can also be imposed on a single ordinary arithmetic progression by taking a regular open cylinder within the positive-measure solution event.

### 56.5 What is not solved

The exact correction on integer n is R_n=H_N(n) times the omitted group factor, including all exceptional A_p and the high-high rare factors outside the hybrid. The known finite exceptional scan through100000 (29 and797 have no hits, 23 excluded here) leaves possible higher exceptional baselines. These cannot be dropped on the basis of the summable rare estimate. Full support in the hybrid does not imply full support for R_n; a compensating tail could multiply each observed state by its inverse (or any fixed target times its inverse). If R_n were eventually constant g0, on every hybrid state g and every fixed real arc the omitted group factor would have to equal g0*g outside finitely many indices. Thus all eight distinct compensations would be required on positive-density hybrid populations, not just one global binary sign. A sufficient transfer is that the omitted group product is nonidentity on a set of relative upper density smaller than the minimum of the eight hybrid state densities; a sharper condition can be restricted to desired joint states/arcs. No such bound obtained; the explicit general lower bound is extremely small. This is a rigorous group-based existence result for the controlled arithmetic model, not Problem H, full correction infinitude, or an unconditional root-number sign theorem. No full CI or independent human review.

### Reproducibility of the new finite certificate

Executed in Python (standard modular affine arithmetic and SymPy CRT) with output listed in 56.1. The following is the executed check with compact printing:
~~~python
from math import gcd
from fractions import Fraction
from sympy.ntheory.modular import crt
from sympy import factorint
M=13814060544
assert factorint(M)=={2:9,3:3,23:2,1889:1}
j,L0=map(int,crt([13,77,527],[12,12,213]))
assert (j,L0)==(384396,527527)
for p in [7,11,13,17,31,83,1229,2089,23,1889]:
    def add(A,B):
        if A is None:return B
        if B is None:return A
        x,y=A;u,v=B
        if x==u and (y+v)%p==0:return None
        s=((v-y)*pow(u-x,-1,p) if x!=u else (3*x*x-4*x+2)*pow(2*y,-1,p))%p
        z=(s*s+2-x-u)%p
        return z,(s*(x-z)-y)%p
    R=None;hits=[]
    for r in range(1,2*p+1):
        R=add(R,(1,1))
        if R is None:break
        t=(1-R[0])%p
        if (t**6-30*t**4-24*t*t-1)%p==0:hits.append(r)
    mod=p**5
    def dbl(v):
        x,z=v
        return (x*x-2*z*z)**2%mod,4*x*z*(x*x-2*x*z+2*z*z)%mod
    def diff(v,w):
        x,z=v;X,Z=w
        return (x*X-2*z*Z)**2%mod,(x*Z-X*z)**2%mod
    v,w=(1,1),(1,4)
    for bit in bin(r)[3:]:
        v,w=(dbl(v),diff(v,w)) if bit=='0' else (diff(v,w),dbl(w))
    l=r//gcd(M,r);js=[a for a in range(l) if (1+a*M)%r in hits]
    print(p,r,l,js,'depth1',v[0]%p!=0 and v[1]%p**2==0 and v[1]%p**3!=0)
    if p in [83,1229,2089]:assert j%l in js
    else:assert not js
    assert v[0]%p and v[1]%p**2==0 and v[1]%p**3
C=Fraction(1,L0*168*2460*4180)
assert C==Fraction(1,911308378780800)
print(C,float(C))
~~~
The no-hit and depth assertions above agree with the actual printed rows; the group-theoretic tail comparison is a proof, not a numerical simulation of the infinite product.


## 57. Group-algebra projection of the observable sign vector: four affinely independent real states and large compensation margins

Status: exact observable vector identity from sections39,45,54; affine-rank, Fourier, quotient and compensation-margin theorems Proved for the growing hybrid and arbitrary fixed finite exceptional baseline factors. Rational integral interval certificate actually executed PASS (Python3, see below). Actual omitted-tail transfer and Problem H remain Open. AI-derived; independent review pending. Continues section56 at owner's request. The advance replaces the tiny minimum eight-state rare probability by substantial geometric margins for linear characters/affine constraints on OBSERVABLE root-number products. It does not increase the minimum probability of the bare rare correction itself. Main and PR83 unchanged.

### 57.1 Observable group, rather than neutral correction

On the common progression n=1 mod M, write d=(1+t)/(1-t), and define the three observable signs
    V1=W(E_t) W(E_-t)
    V2=W(E_t) W(E_-t^(d))
    V3=W(C_0(t)).
Use the moving twist of section39 for V2, not C12 or the reflected nodal-square twist. Then the exact earlier identities give V=G(t) Kvec(t) R(n) with componentwise product, where
    G=(-sign D, sign d, sign d0),
    Kvec=(1,1,K(t)),
    R=((-1/U),(3/U),(-1)^omega(U)(2S/U)).
The finite factor K is the section45 factor at 2,3. All three identities apply here since n=1 mod6; all relevant singular specializations are finite and may be discarded. No assumption that the untwisted E_-t has a rational section.

With rho the unique positive real root of D, the real parameter t<1 and sign table is
    real region     G signs   binary vector
    0<t<1           ++-       001
    -1<t<0          +++       000
    -rho<t<-1       +--       011
    t<-rho          --+       110
The three nonzero vectors are a basis of F_2^3: 001, 011, 110 have determinant 1 mod2. Hence the support of G is an affine basis. Write the four masses in the displayed order as a,b,c,d_mass. (The last mass is not the twisting parameter d.) Numerical quadrature, executed separately with mpmath at 35 digits, gave respectively
    0.4086402529493, 0.1827194941014, 0.2047729400298, 0.2038673129195.
The bounds used below are rigorous rational enclosures, not this floating quadrature:
    a in (0.40862164118,0.40865886644)
    b in (0.18263883608,0.18273958503)
    c in (0.20469337308,0.20490245118)
    d_mass in (0.20380541488,0.20393985395).
Displayed endpoints here rounded outwards; actual rational bounds computed by script below. In particular max mass <.409, min mass >.182, sum of two largest <.614. The exact interval mass bounds reuse the substitutions from section47 but compute all four disjoint regions.

### 57.2 Convolution and quotient theorem

Let H_N be the growing rare hybrid of section56, and let A_f be the product of any FIXED finite collection of exceptional baseline factors (possibly none). Define Z_N=Kvec A_f H_N and V_N=G(t_n) Z_N on integer indices n<=N in the common progression. The earlier joint finite-local/real equidistribution and section56 discrepancy estimate show that Z_N has a limiting group law nu and is asymptotically independent of G. Indeed for each fixed rare cutoff all factors are finite-local Riemann-integrable, including Kvec and A_f (these may depend on unbounded valuations at finitely many primes, approximated by finite congruences). The relative discrepancy bound as cutoff tends to infinity is unchanged by multiplying the same Kvec A_f. Therefore the limiting distribution of V_N is exactly mu_G * nu on G=F_2^3. No independence of the individual factors of Z_N is assumed. There is also no assumption of a uniform nu or that it is the law of H_N alone.

For any affine subspace C of dimension k in F_2^3, the probability V_N in C is at most the maximal mu_G mass of an affine k-subspace. This follows by conditioning on the translating state of Z_N. Since the four supporting points are affinely independent, a k-dimensional affine subspace contains at most k+1 of them. Consequently:
    k=0: Pr(V_N in C) < .409, escape density > .591;
    k=1: Pr(V_N in C) < .614, escape density > .386;
    k=2: Pr(V_N in C) < .818, escape density > .182.
These are limiting relative natural densities, and hold uniformly in the translate, the finite baseline choice and the unknown law nu. The bounds are for observable root products, not for the bare rare H. Every nonzero linear projection to a binary group therefore takes BOTH values with positive relative natural density in V_N. The result uses the real affine-basis property and not the tiny section56 lower bound on every rare state.

### 57.3 Seven explicit Fourier margins and their arithmetic tail targets

For a=(a1,a2,a3) nonzero in F_2^3 put chi_a(v)=v1^a1 v2^a2 v3^a3 in sign notation. Fourier transform of the group convolution gives E chi_a(V_N)=(E chi_a(G))(E chi_a(Z_N)). Since the second factor has absolute value <=1, the smaller of the two sign densities is at least min(Pr(chi_a(G)=+),Pr(chi_a(G)=-)). The following STRICT lower bounds were certified by exact rational summation of the intervals in 57.1:
    character a   real negative populations (a,b,c,d_mass)   lower bound on BOTH signs
    100            d_mass                                      .2038
    010            c,d_mass                                    .4084
    001            a,c                                         .3864
    110            c                                           .2046
    101            a,c,d_mass                                  .1826
    011            a,d_mass                                    .3873
    111            a                                           .4086
The seven actual lower bounds are independent of the local distribution. In particular 111 gives a new combined observable with near 40.864% margin, while 010 gives the reflected rank-bearing pair with >40.84% margin. The margins are strict relative to the fixed progression, not all integers. Neither statement gives the original individual E root-number sign variation without extra arguments.

Write E_N=R/H_N/A_f for the omitted group correction (multiplication and division are identical in G). Then V=V_N E_N exactly. For any a the actual chi_a(V) has each sign's relative lower density at least its certified hybrid margin minus the relative upper density of chi_a(E_N)=-1. Thus it suffices to control a SINGLE projected tail with the corresponding threshold, not force E_N=1. If E_N belongs to a fixed proper subgroup S outside a relative density-zero set (even if nontrivial everywhere), the quotient by S retains all nontrivial quotient characters' variation, since they annihilate S. More quantitatively if actual V lies eventually, or outside density zero, in an affine k-subspace C with direction S, then the relative lower density of E_N outside S is >.591, >.386, >.182 for k=0,1,2 respectively: whenever V_N is outside C, multiplying by a member of S cannot put it inside C. This is an affine-subspace obstruction, not proof that any specific prime-side tail lies in S.

For 111 the omitted-prime projection is supported only on omitted primes with negative combined local correction. At a positive even valuation of F, its local value is
    (-1/p)(3/p)*[-(2S/p)] = -( -6 S/p).
For 010 it is (3/p), the earlier e3 correction. For 100 it is (-1/p), for 001 it is -(2S/p). For all projections one must apply the corresponding local character to A_p,H_p separately at exceptional depth or account for both omitted factors exactly; no independence or absence of exceptional baselines is inferred. A prime of nontrivial omitted local vector may disappear completely under a chosen character. Group projection is thus a valid way to weaken the sufficient tail bound. The selection of 111 as a strong geometric margin does NOT show that its tail is easier to bound than 010; the normalized-unit character in 111 is a genuine extra arithmetic input.

### 57.4 Exact arithmetic certificate

Actually executed in the container with Python3. The upper/lower Riemann sums use monotonicity of g1 on [0,1], and of g2 on either side of 1/sqrt(2); on the unique crossing cell the minimum is exactly 1/2. Truncation of endpoint ranges in the positive integrals yields lower/upper enclosures. The common factor 2 from the substitutions cancels in all ratios. With the floor square-root bounds the integer sums enclose the integrals multiplied by Q*M. Script:
~~~python
from fractions import Fraction as F
from math import isqrt
from itertools import product
M=10000; Q=10**8; den=M**4
def g1(i): return i**4-2*i*i*M*M+2*den
def g2(i): return 2*i**4-2*i*i*M*M+den
def bounds(g,a,b):
    lo=hi=0
    for i in range(a,b):
        x,y=g(i),g(i+1); mn,mx=min(x,y),max(x,y)
        if g==g2 and 2*i*i<=M*M<=2*(i+1)**2: mn=den//2
        lo+=isqrt(Q*Q*den//mx)
        hi+=isqrt(Q*Q*den//mn)+1
    return lo,hi
D=lambda t:t**6-30*t**4-24*t*t-1
assert D(F(5548,1000))<0<D(F(5549,1000))
assert F(3907,M)**2*(1+F(5549,1000))<1<F(3909,M)**2*(1+F(5548,1000))
assert 2*7071**2<M*M<2*7072**2
l1,h1=bounds(g1,0,M); l2,h2=bounds(g2,0,M)
L=l1+l2; H=h1+h2
arcs=[(l1,h1),
      (bounds(g2,7072,M)[0],bounds(g2,7071,M)[1]),
      (bounds(g2,3909,7071)[0],bounds(g2,3907,7072)[1]),
      (bounds(g2,0,3907)[0],bounds(g2,0,3909)[1])]
states=[(0,0,1),(0,0,0),(0,1,1),(1,1,0)]
intervals=[(F(l,H),F(h,L)) for l,h in arcs]
for st,(l,h) in zip(states,intervals): print(st,float(l),float(h))
for a in product(range(2),repeat=3):
    if not any(a):continue
    minus=[i for i,st in enumerate(states) if sum(x*y for x,y in zip(a,st))%2]
    plus=[i for i in range(4) if i not in minus]
    low=min(sum(intervals[i][0] for i in minus),sum(intervals[i][0] for i in plus))
    print(a,minus,float(low))
assert all(l>F(182,1000) for l,h in intervals)
assert max(h for l,h in intervals)<F(409,1000)
assert sum(sorted([h for l,h in intervals],reverse=True)[:2])<F(614,1000)
print('CERT PASS')
~~~
Actual output of the seven rational lower bounds converted to float: 001 .3864442509701881; 010 .4084987879648773; 011 .3873322091717057; 100 .20380541488167986; 101 .18263883608850823; 110 .20469337308319746; 111 .408621641183537. The displayed rounded-down thresholds in 57.3 follow from these rational sums (can be asserted directly without floats). Full CI and independent review not run. No new factorization or root-number engine evaluation. Next substantive target is a projected tail bound for one character, preferably 010 where normalized-unit data cancels, or a structural subgroup restriction on the omitted factors. No claim of actual sign variation from the group algebra alone.


## 58. The projected 010 character on the entire orbit, including a growing exceptional baseline sector

Status: all-index exact reflected pair identity, unconditional growing periodic-baseline equidistribution lemma, and >40.86% lower density for each sign of the enlarged hybrid Proved using the earlier local root formula, scalar lifting decomposition and rank-two accessibility bound. Executed new rational quadrature, polynomial and orbit Jacobi checks PASS. Full projected tail and Problem H remain Open. AI-derived; independent review pending. Owner selects chi_010 from section57 and requests continuation. Read sections28,38–40,45–47,57 and PR92 TORUS_WEIGHTED_NEUTRALITY_EVEN_POWER_ESCAPE, TORUS_PRIMARY_AWARE_TARGET_ORDER_TAIL, TORUS_HYBRID_DIRECT_PROBLEM_H_BRIDGE, JOINT_BRIDGE_CUBIC_NORM. No change to main or PR83.

### 58.1 Remove the n=1 mod6 / common progression restriction

Use all positive indices n on the nP branch. As before t=1-x(nP), d=(1+t)/(1-t), E_ref=E_-t^(d), which is rationally isomorphic to E_t^(-d). Write F=v^6 D(u/v) for primitive t=u/v, U the radical of good primes of positive even valuation, epsilon_n=(3/|F|) the established period-six sequence. The same nontorsion-section argument of section39.2 applies without restricting n. The endpoints t=+/-1 do not occur (T is torsion, and 1+t² is a rational square on the orbit); t=0 causes no problem for this moving twist (d=1).

At every p>=5 dividing F all of t,1-t,1+t,1+t² are units. By section28.3 the identity
    [t(t^4-29t²-26)/3]^2+3(1-t^4)=D(t)(t^4-28t²-27)/9
gives (d/p)=(-3/p) because 1+t² is a square unit and d=(1-t²)/(1-t)^2. This works even at 23. Since E_t has multiplicative reduction at these primes and -d is a unit, the pair of local signs multiplies to (-d/p)=(3/p), independently of the original eligibility character. At odd hypotenuse primes d is a unit, and the conductor exponent of E_t is even (canonical local formula), so its local root number is unchanged by the unramified twist -d; pair product +1. At all remaining p>=5 E_t has good reduction and the pair product is (-1/p) if v_p(d) odd, +1 otherwise. This includes primes at which t has a pole, by the good integral model there. Odd valuations of d cannot occur at p|F or p|c. Hilbert reciprocity yields
    product_(p>=5:v_p(d) odd) (-1/p)=sign(d)*(-1,d)_2*(-1,d)_3.
The product at infinity is +1. Define the finite-local sign
    K_23(n)=w2(E_t) w2(E_t^(-d)) w3(E_t) w3(E_t^(-d))
            *(-1,d)_2*(-1,d)_3.
Here subscript 23 means places TWO AND THREE, not prime twenty-three. The exact identity on ALL n is
    V2(n)=W(E_t) W(E_-t^(d))
         =K_23(n) epsilon_n sign(d) (3/U).
Indeed product_(p|F)(3/p)=(3/|F|)*(3/U). There are no p=2,3 in F by the archived primitive congruences; p=23 contributes identically +1 to this projected correction since (3/23)=+1. On n=1,5 mod6, K_23 epsilon=+1 by section39. No new value of K_23 asserted elsewhere; it is a finite-local Riemann-integrable function of profinite n by continuity of local root numbers and Hilbert symbols off the finitely many zeros/poles/singular fibers on each local elliptic orbit closure. Each local marginal is nonatomic, by nontorsion of P. Thus it admits finite congruence approximation with arbitrarily small limiting error. The original untwisted reflected family is not substituted for this rank-bearing moving twist.

New exact Python checks actually executed: symbolic expansion of the polynomial identity above; rational chord/tangent generation n=1..24, primitive F prime to6 and Jacobi(3,abs(F))=+1 iff n=0,1,5 mod6. These are checks of algebra and the weighted law, not independently computed local Tate-algorithm signs.

### 58.2 Real geometric margin on the whole orbit

The real sign G=sign(d) is negative iff x(nP)>2. Its Haar mass alpha is I^-1 times integral from2 to infinity dz/sqrt(z((z-1)^2+1)), with I the full integral. The exact integral certificate below was newly executed in the container. It gives
    .4086138847996502 < alpha < .40872719345262354
when rounded for display (use the rational bounds for assertions; safe decimal endpoints .4086138847 and .4087271935). In particular min(alpha,1-alpha)>.4086. This is now a margin relative to ALL positive integer indices, not relative to a fixed thin progression. For any fixed finite-local correction, including K_23 epsilon, real equidistribution on fixed congruence classes gives both hybrid signs limiting density at least alpha. No claim the omitted full correction is small.

### 58.3 Include a growing, not merely fixed, family of exceptional deterministic baselines

Use the SCALAR projected lifting decomposition of section40.1 for p=5,7 mod12 (other primes give trivial factor). Write B_p=(3/p) at positive even v_p(F), +1 otherwise, B_p=C_p R_p, where C_p is periodic of period r_p and R_p requires the first extra p-lift in a hit residue. This is the scalar decomposition; at exceptional even s_p it need not coincide term by term with the projection of the three-vector decomposition of section56. Both are valid exact factorizations. At all regular primes C_p=1. Let
    T0(N)=max(1,floor(log log N/16)),
    L_N=lcm(1,...,T0(N)),
    D_N(n)=product_(p: r_p<=T0(N)) C_p(n).
The product is finite: every p with fixed reduction order r divides the x-denominator of [r]P, a nonzero integer. D_N is periodic with period dividing L_N. In particular this includes ALL exceptional baseline factors with r_p<=T0(N), however their signs are distributed, not just a fixed finite collection. Any additional fixed finite baseline factors may be included as well without changing the proof.

Here is an unconditional uniform real equidistribution argument for these growing periods. Write theta(P) for the irrational normalized real elliptic logarithm and ||.|| for distance modulo1. Canonical height comparison (or the explicit section40.2 bound log H_m<=m² log8) and the local real parameter at O give
    ||m theta(P)|| >= c exp(-C m²), m>=1
for some fixed positive c,C. To justify this, near O the elliptic logarithm has absolute normalized value comparable to 1/sqrt(x), while rational x([m]P) has height at most exp(O(m²)); away from O the circle distance has a fixed positive lower bound. No transcendence estimate for theta is assumed.

For integer T>=1, log lcm(1,...,T)=psi(T)<=4(log2)T. Indeed for m integer every prime power in (m,2m] contributes one factor of its prime to binomial(2m,m), so psi(2m)-psi(m)<=2m log2; summing dyadic intervals and bounding T by the next power of2 proves the assertion. Thus L_N <= (log N)^(1/4) for large N. For every fixed positive integer L0 (an auxiliary congruence modulus), take period L=L0 L_N. Each residue class modulo L has N/L+O(1) integer indices. For every fixed nonzero integer Fourier mode k the absolute mean of exp(2 pi i k n theta(P)) on any such class is bounded, uniformly in the class, by
    O( (L/N) / ||k L theta(P)|| )
      <= O( (L/N) exp(C k² L²) ) = o(1),
because L=O((log N)^(1/4)). This follows from the geometric progression formula, with constants allowed to depend on fixed L0,k. Approximation by trigonometric polynomials then proves equidistribution uniformly in the residue class for any fixed real Haar-Riemann-integrable function, particularly the two arcs of G. It follows that for EVERY binary periodic multiplier Z_N of period dividing L0 L_N, the sign G(nP) Z_N(n) has each sign's relative frequency at least alpha-o(1) among n<=N. The multiplier may be chosen differently for each N and need not have a limiting law. This is the new baseline absorption lemma. The logarithmic-logarithmic cutoff is intentionally conservative; no stronger elliptic-logarithm bound used.

### 58.4 Enlarged hybrid and remaining projected tail

Set Y=N sqrt(log N), T=sqrt(N)(log N)^(1/4), and H_N=product R_p over p<=Y OR r_p<=T as in section40.4. Work on the whole interval [1,N], not conditioning on any progression. Define
    V2_hyb,N(n)=G(nP) K_23(n) epsilon_n D_N(n) H_N(n).
For fixed B, the rare product through p<=B differs from H_N on at most
    12 N sum_(p>B) 1/(p r_p)+o(N)
indices, using the first-lift count and archived rank-two accessibility bound of section40.4. The sum tends to zero as B grows. For this fixed B, approximate the finite-local factor K_23 epsilon prod_(p<=B) R_p by a fixed-period binary sequence with arbitrarily small density error, via its profinite Riemann integrability. Multiplying by D_N does not change the discrepancy. Apply the uniform real equidistribution lemma of 58.3 to the resulting periodic multiplier of G. Let N tend to infinity first, then the finite-local approximation error tend to zero and B tend to infinity. This proves
    liminf_(N->infty) N^-1 #{n<=N: V2_hyb,N(n)=sigma} >= alpha > .4086
for BOTH sigma=+1 and -1. The hybrid need not have a limiting density, because D_N need not converge in mean. The conclusion is a lower-density statement sufficient for the sign comparison. It includes all low-order exceptional baselines without a summability hypothesis on their product.

The actual pair satisfies exactly V2(n)=V2_hyb,N(n) T_N(n), with
    T_N(n) = product_(p:r_p>T0(N)) C_p(n)
             *product_(p>Y AND r_p>T) R_p(n).
In both products only p=5,7 mod12 are relevant. No nontrivial C_p exists below100000 by the earlier finite scan (exceptional primes there have no hits); every other C_p is associated with exceptional formal depth. The first omitted product therefore only contains exceptional baselines with growing reduction order. The second is the projected high-high rare tail. The cutoff T0 grows very slowly, but removes the need to bound any fixed exceptional baseline population in advance.

If liminf_N N^-1 #{n<=N:T_N(n)=-1}<.4086, there are infinitely many opposite-sign pairs of the two rank-bearing families (indeed positive upper density of each pair sign). If the limsup is <.4086, both pair signs have positive lower density. Conversely eventual V2=+1 (or zero upper density of negative signs) forces the omitted projected product to be negative on at least alpha of all indices in relative lower limit. The same bound holds for eventual V2=-1 by interchanging the two hybrid signs. This improves the scope of the section57 threshold from one fixed congruence class to the full orbit, and absorbs a growing exceptional baseline sector. No bound below that threshold for the actual omitted product is established. Opposite-sign-pair infinitude would imply at least one of the two rank-bearing families has infinitely many positive signs, but still would not identify the original E_t family. Standard parity/finite-Sha qualification for rank>=2 remains.

### 58.5 Reproducible arithmetic certificate and scope

Actually executed in the container:
~~~python
from fractions import Fraction as F
from math import isqrt
import sympy as s
M=10000; Q=10**8; den=M**4
def g1(i): return i**4-2*i*i*M*M+2*den
def g2(i): return 2*i**4-2*i*i*M*M+den
def bounds(g,a,b):
    lo=hi=0
    for i in range(a,b):
        x,y=g(i),g(i+1); mn,mx=min(x,y),max(x,y)
        if g==g2 and 2*i*i<=M*M<=2*(i+1)**2: mn=den//2
        lo+=isqrt(Q*Q*den//mx); hi+=isqrt(Q*Q*den//mn)+1
    return lo,hi
l1,h1=bounds(g1,0,M); l2,h2=bounds(g2,0,M)
l,h=bounds(g2,0,7071)[0],bounds(g2,0,7072)[1]
lo,hi=F(l,h1+h2),F(h,l1+l2)
print('negative d arc mass',float(lo),float(hi))
assert lo>F(4084,10000) and hi<F(1,2)
t=s.symbols('t'); D=t**6-30*t**4-24*t*t-1
L=t*(t**4-29*t*t-26)/3
assert s.expand(9*(L**2+3*(1-t**4))-D*(t**4-28*t*t-27))==0
print('polynomial identity PASS')
P=(F(1),F(1)); R=None
def add(A,B):
    if A is None:return B
    if B is None:return A
    x,y=A;u,v=B
    if x==u and y==-v:return None
    m=(v-y)/(u-x) if x!=u else (3*x*x-4*x+2)/(2*y)
    z=m*m+2-x-u
    return z,m*(x-z)-y
for n in range(1,25):
    R=add(R,P); x,y=R; t=1-x; u,v=t.numerator,t.denominator
    Fn=u**6-30*u**4*v*v-24*u*u*v**4-v**6
    assert Fn%2 and Fn%3
    assert s.jacobi_symbol(3,abs(Fn))==(1 if n%6 in (0,1,5) else -1)
print('weighted Jacobi law n=1..24 PASS')
~~~
The alpha lower bound .4086 follows directly from the computed rational lower endpoint (the executed assertion used the weaker .4084). No new factorization, full root-number engine computation, full CI or independent review. The new proof does not assert that the large-prime tail is o(N) or that the original H is solved.


## 59. High-order exceptional baseline: smooth-order absorption by elliptic logarithms and an all-prime small-target integer tail

Status: two unconditional sector reductions Proved using David's elliptic-logarithm theorem and the archived local depth and fixed-target height results. The first enlarges section58's periodic-baseline cutoff; the second transfers a small-target exceptional-baseline sector to actual integer indices with NO prime ceiling, including r_p>N. The generic high-order sector, high-high rare tail and Problem H remain Open. AI-derived; independent review pending. Owner selects the projected 010 exceptional baseline for p=5,7 mod12. Consulted PR92 (head 6e4ad161d3d333ff71b695426bc921a94c93b124) TORUS_EXCEPTIONAL_LIFTING_SIMULTANEOUS_DEPTH, TORUS_EXCEPTIONAL_MASK_AND_RARE_ORDER_TAIL, TORUS_EXCEPTIONAL_ORDER_CERTIFICATE, TORUS_MASK_TARGET_ORDER_RESULTANT, TORUS_PRIMARY_AWARE_TARGET_ORDER_TAIL, TORUS_PRIMARY_PHASE_AND_TARGET_RARE_TAIL, TORUS_GROWING_ORDER_FULL_CORRECTION, TORUS_LIFTED_LATTICE_GCD_COLLISION_REPULSION; no repetition of their finite scans. Main and PR83 unchanged.

### 59.1 The baseline population and its two independent order coordinates

Keep the scalar projected decomposition from section58: B_p=C_p R_p for p=5,7 mod12. A negative baseline at index n requires s_p>=2 and a discriminant hit of depth at least two in its fixed residue class modulo r_p. Let A be the corresponding simple Hensel target with correct ordinate (one of a fixed finite collection of algebraic points, over its degree-one place above p), and set
    r=r_p, g=gcd(r,n), m=r/g.
Then m is the exact order of the target reduction. The archived simultaneous-depth lemma gives
    [r]P=O mod p^2, A=[n]P mod p^2,
    [m]A=[n/g][r]P=O mod p^2.
The nontorsion of the target points and independence of P,A are prior certified inputs. For a fixed p, there are at most twelve hit classes h modulo r. For a hit class the target order m=r/gcd(r,h) is fixed. These facts are necessary conditions for a negative baseline, not sufficient: the parity of min(s_p,e0) must also be even. The previous order<=450 and target order<=6 certificates exclude simultaneous square hits regardless of prime magnitude. This section does not recompute them or assert a new prime-bounded scan.

By rational 2-torsion and Hasse (p>=7), and direct #J(F_5)=8 for p=5, r<=#J(F_p)<2p. Also p does not divide r. For every m>=2 the set of primes and target-hit incidences with target order exactly m is finite and
    sum_(p,h: target order m, C_p(h)=-1) log p << m^2.       (59.1)
Indeed [m]A reduces to O, so p divides the norm of the x-denominator ideal of [m]A in its fixed field. Its log norm is O(m^2) by canonical-height comparison for this fixed nontorsion target. Count the at most twelve hit classes per p by a fixed factor, and sum over the fixed finite set of algebraic targets. At simultaneous depth two the valuation is at least two, but the present bound does not use a fictitious extra power saving from that fact. In particular the bound is valid with no prime ceiling and no assumed distribution of exceptional primes. This is the previously established fixed-target height input, not a new Vojta or Wieferich estimate.

### 59.2 Strengthen the absorbed order range using a verified elliptic logarithm lower bound

Let theta be the normalized real elliptic logarithm of P on the connected real group. For this fixed rational elliptic curve and fixed nontorsion P, David's theorem gives, for integer q>=1,
    ||q theta|| >= exp[-C log(3q) (log log(10q))^3]           (59.2)
with a constant C depending only on J,P (enlarge it for small q). Reference: P. Ingram, Multiples of integral points on elliptic curves, arXiv:0802.2651v2, Lemma 10, equation (9), printed p.12, https://arxiv.org/pdf/0802.2651#page=12 . The exact formula was checked on the PDF page image on this turn. Choose V1,V2 fixed for J,P and the fixed real and complex periods in that lemma; the nearest integer coefficient of the real period is O(q), so log B=O(log(3q)). The linear form is nonzero by nontorsion. Divide by the fixed real period. The lemma itself is not conditional on integrality of qP (the later proposition of Ingram is). No numerical value of C evaluated here.

Suppose an arbitrary periodic binary multiplier D_N has period dividing L_N, with
    log(3 L_N) (log log(10 L_N))^3 = o(log N).               (59.3)
For every fixed positive integer auxiliary modulus L0 and fixed nonzero Fourier mode k, on every residue class of L=L0 L_N the mean of exp(2 pi i k n theta) over n<=N is bounded uniformly by
    O((L/N)/||k L theta||)=N^(-1+o(1)).
This uses the geometric sum and (59.2), with L=N^o(1) from (59.3). Approximation by trigonometric polynomials implies real Haar equidistribution uniformly over ALL residue classes of L for a fixed Riemann-integrable real sign observable. In particular G=sign(d) from section58 is balanced in the sense that either sign of G D_N occurs with lower frequency at least min(alpha,1-alpha)-o(1)=alpha-o(1), uniformly in the arbitrary choice of D_N. Additional fixed finite-local factors are handled by the same congruence approximation argument as section58. No limiting distribution of D_N needed.

Take, for sufficiently large N,
    T_*(N)=floor(log N/(log log N)^4),
    L_*(N)=lcm(1,...,max(1,T_*(N))).
Section58's elementary bound log L_*<=4(log 2)T_* implies (59.3). This replaces the former floor(log log N/16) bound by a nearly logarithmic order bound without any unknown constant in the chosen asymptotic rate. A sufficiently small fixed multiple of log N/(log log N)^3 also works by the same geometric-sum estimate (constant depending on (59.2)), even though the little-o formulation (59.3) is stronger than needed.

More importantly include ALL exceptional masks with r_p | L_*(N), not just r_p<=T_*(N). The set of primes is finite because every included prime divides the denominator of x([L_*]P). Their product is periodic modulo L_*. Equivalently the largest prime power dividing each included order is <=T_* (with r=1 vacuous). Thus some much higher smooth composite orders are absorbed at no extra period cost. This is the smooth-order refinement of section58, using the stronger elliptic-log bound to retain its full constant sign margin. Any additional set of exact orders whose joint lcm meets (59.3) may be absorbed instead or together. The high-order baseline residual must have a prime power dividing r greater than T_* for this specified choice of multiplier. This is a uniform equidistribution theorem about a periodic multiplier, not an assertion that omitted exceptional primes are sparse.

### 59.3 Unconditional integer-tail estimate for large r relative to target order

This section addresses the integer-transfer gap of the previously archived summable small-target sector. Fix 0<=beta<1. Define the sector S_beta of exceptional negative hit classes by
    r >= m^4/(log(2m))^beta.                                (59.4)
For every cutoff T=T(N) tending to infinity, the number of n<=N at which ANY negative baseline from this sector with r>T occurs is o(N). No ceiling on p or r is imposed.

Proof, first r<=N. Count a hit class by N/r+1<=2N/r. If m<=Z, where Z>=2 is a splitting parameter, r>T implies p>T/2, so (59.1) bounds the sum of 1/r over all these classes by O(Z^3/(T log(2T))) for large T. If m>Z, (59.4) and p>r/2 give log p >> log(2m) and the sum is at most
    O(sum_(m>Z) m^(-2) (log(2m))^(beta-1))
      = O(Z^(-1) (log(2Z))^(beta-1)).
Taking Z of order T^(1/4) (log(2T))^(beta/4) proves the index count in this range is
    O(N T^(-1/4) (log(2T))^(3beta/4-1)).
If T>N the range is empty; the displayed bound remains harmless.

For r>N, a hit class contains at most one index n<=N, so the +1 in periodic counting cannot be replaced by N/r. Instead use the target relation at that actual index: r/m=gcd(r,n)<=N. In (59.4) this yields
    m^3 <= N (log(2m))^beta,
hence m<=O(N^(1/3) (log(2N))^(beta/3)); the elementary inversion follows for large N by m^3/log^beta(2m) increasing and evaluating at a sufficiently large constant times the proposed bound. Also p>r/2>N/2. By (59.1) the total number of prime-hit classes in this range, and therefore the number of covered integer indices, is at most
    O((1/log N) sum_(m<=O(N^(1/3)log^(beta/3)(2N))) m^2)
     = O(N/(log N)^(1-beta))=o(N).
Combining,
    #{n<=N: a negative exceptional baseline with r>T in S_beta}
      << N/[T^(1/4) (log(2T))^(1-3beta/4)]
            + N/(log N)^(1-beta).                            (59.5)
Constants depend on fixed target data and beta. This counts even the union of individual negative factors, stronger than a bound on their negative parity. It does not rely on cancellations between different primes.

There is a limiting logarithmic refinement, useful to locate the boundary. Replace (59.4) by
    r >= m^4 lambda(m)/log(2m),                              (59.6)
where lambda(m)>=1 tends to infinity, e.g. lambda(m)=max(1,log log(3m)). For r<=N, the sum of 1/r over all such classes converges by (59.1): for fixed m it is O(1/m^2) (since r>=m^4/log(2m), log p>>log(2m)). Each fixed m has only finitely many primes by (59.1), hence the tail r>T tends to zero by dominated convergence. For r>N, m^3 lambda(m)<=N log(2m); initially m=O((N log N)^(1/3)), and then uniformly among those m one has m^3=o(N log N): for bounded m this is immediate, while on m above any fixed large bound lambda(m) is uniformly large. Thus the largest possible m, if any, has cube o(N log N), so (59.1) gives o(N) classes, exactly as above. With the displayed log-log lambda, split m<=N^(1/4) and m>N^(1/4); in the latter log log(3m)>>log log N, giving the explicit r>N bound O(N/log log N). For r<=N a quantitative bound O(N T^(-1/4)(log(2T))^(-1/4)) follows by the preceding Z split using beta=1 and lambda>=1. This is an unconditional all-index transfer of (59.6). The archived small-target Haar summability sector near exponent 3 is wider; no claim that its entire r>N integer tail is controlled. These are new integer-tail results, not a new finite-order scan.

### 59.4 Refined projected residual and the unchanged geometric threshold

Use the enlarged periodic product of C_p over r_p|L_* from 59.2, together with K_23 epsilon and the rare hybrid of section58.4. For either sign the same lower limiting frequency alpha>.4086 holds by uniform real equidistribution and the previously proved rare hybrid discrepancy bound. Any remaining negative baseline satisfying (59.6) has r_p>T_* because r_p<=T_* would divide L_*. Its incidence is o(N) by 59.3. Thus removing the whole small-target sector (59.6) from the OMITTED product changes the actual-vs-hybrid comparison only on o(N) indices.

The residual deterministic projected factors may now be restricted to
    p=5,7 mod12,
    s_p>=2, [m]A=O mod p^2,
    r_p has a prime-power divisor >T_*(N),
    r_p < m^4 lambda(m)/log(2m),
with m=r_p/gcd(r_p,n) for a contributing hit. In addition retain the actual even baseline parity requirement. The rare high-high sector p>N sqrt(log N), r_p>sqrt(N)(log N)^(1/4) remains as before, including the separate target-order reductions archived in PR92. No assertion that the residual generic sector (e.g. m comparable to r_p) has negligible density. If the combined remaining projected tail is negative on a relative liminf fraction below .4086, opposite-sign rank-bearing pairs occur infinitely often; the original E alone is not selected by that result. If V2 is eventually constant, the remaining projected tail must still be negative on a lower limiting fraction >=alpha. The present theorem narrows that necessary compensation; it does not exclude it.

No new numerical prime scan, CAS execution, full CI or independent review claimed. The new inequalities are deductions from the cited fixed-target height inputs and the verified published elliptic-logarithm estimate, with no GRH or conjectural distribution of exceptional primes used.


## 60. Choosing a reflected auxiliary cover: generic rank-zero obstruction on the original C2 and a constant-x finiteness theorem

Status: exact deductions from the canonical paper's geometric ranks in sections 2 and 7 (including F.45 correction); elementary constant-coordinate cover classification and rank-zero proofs for the two other degenerate-leading-coefficient covers. Symbolic polynomial and mod16 checks executed PASS. No actual specialization-rank upper bound or new sign infinitude theorem. AI-derived; independent review pending. Owner asks for a favorable auxiliary cover of the reflected family relevant to Problem H on the ORIGINAL C2 orbit.

Let h=(1-t)(1+t²), K=Q(t), L=K(sqrt(h))=Q(C2). Write E_ref=E_-t=E_t^(-1). The x=c reflected cover has equation w²=(1+t²)N_c^ref(t), where
    N_c^ref=(c³-4c)t²+16t+c³+4c.
For c=2,-2,0 respectively, removing a square16 gives v²=(1+t)(1+t²), v²=-(1-t)(1+t²), v²=t(1+t²). The first is just C2 after t->-t: its parameters -t_n give E_ref(-t_n)=E_(t_n), not a new synchronized rank-bearing reflected family.

The second is J^(-1): y²=z³+2z²+2z with z=t-1. Its rank is zero by elementary 2-isogeny descent. For a model y²=x³+a x²+b x with rational 2-torsion, the descent map to Q*/Q*² sends O to 1, (0,0) to b, and other points to x; its classes have squarefree representatives dividing b. The 2-isogenous curve has coefficients -2a,a²-4b, and 2^rank=|alpha(E)| |alpha(E')|/4. Here x>=0 on J^(-1), so alpha={1,2}; the dual is y²=x³-4x²-4x, with possible classes ±1,±2, and ±1 attained. Class 2 would require a primitive integral solution N²=2U⁴-4U²V²-2V⁴, impossible mod16 whenever at least one of U,V is odd (residues 2,14,12). Class -2 is excluded by swapping U,V. Thus rank zero. The third curve y²=t³+t has alpha={1} by nonnegative x and b=1, and the dual y²=x³-4x has exactly four possible classes ±1,±2, attained by O and the three rational 2-torsion points; its rank is also zero. These ranks are not numerical estimates.

A stronger obstruction over L uses the canonical paper's rank E_t(Qbar(t))=0 and rank E_t^h(Qbar(t))=1, with a non-torsion section over K. Quadratic twist decomposition gives rank E_t(Qbar(C2))=1, and its Q(C2) rank is already 1. Thus Gal(Qbar/Q) acts trivially on the one-dimensional rational geometric Mordell-Weil vector space of E_t over the cover. The constant twist by -1 multiplies that Galois representation by the nontrivial quadratic character of Q(i)/Q; its invariant subspace is zero. Equivalently over K, E_t^(-h) has geometric rank one and rational rank zero, while E_t^(-1) has geometric rank zero. Hence
    rank E_-t(Q(C2))=0.
This rules out ANY generically nontorsion rational section on the untwisted reflected family over the SAME original cover, not merely constant x. It is a deduction using the existing geometric rank theorem, not a new surface computation. It does not rule out infinitely many individual rank jumps, nor automatically rule out sections over finite extensions/isogeny covers of C2.

There is also a fixed-constant-x finiteness result for original-orbit specializations. N_c^ref(1)=2(c+2)(c²-2c+4), Res(N_c^ref,1+t²)=64(c²+4), and the degree-two discriminant is -4(c^6-16c²-64), nonzero for rational c as in the canonical paper F.43. If c is not 0,±2 the branch set of the reflected cover consists of ±i and two distinct roots of N, neither 1 nor infinity. The original C2 branch set is {1,±i,infty}. The union has six points; independent quadratic extensions give a connected biquadratic cover of genus 3 by Riemann-Hurwitz. If c=0 or2 the union instead has five points and the connected fiber product has genus 2. For c=-2 the radicands differ by -1, so there are no simultaneous rational affine nonsingular points with h nonzero. Therefore for EVERY fixed rational c, only finitely many original orbit parameters can admit a rational point on E_-t with x=c (Faltings in the independent cases). This is not a uniform finiteness statement over all c; x can vary with n and specialization rank may jump.

The natural way around the obstruction while preserving the original t_n and the favorable x=2 construction is the already-established moving twist d=(1+t)/(1-t). In the model d y²=f_-t(x), the point (2,4v/(1+t²)) on C2 is rational, since f_-t(2)=d f_t(2). This gives the rank-bearing reflected companion of section39 and its exact projected pair formula of section58. Since E_-t^d is genuinely twisted, positive signs there do not prove H for E_t. An independent untwisted cover C_c^ref with c different from 2 may generate its own rank-bearing specializations (equivalent to C_c under parameter negation), but the fixed-c finiteness theorem precludes infinitely many common original parameters. A meaningful different route would require a nonconstant point construction on an additional genus-one cover dominating C2 (whose rank must be checked anew), or an independently useful arithmetic relation connecting differing parameters. No such new cover is asserted.

Executed SymPy checks: expansion and factorization of N(1), discriminant, resultant, and c=0,±2 cases; exhaustive mod16 evaluation for primitive parity pairs excluded the class 2 descent above. Class -2 follows by swapping. No full CI, independent review or new rank engine computation. Main and PR83 unchanged.


## 61. Auxiliary covers for the EXACT opposite-sign modified reflection: degree-five obstruction and a minimal isogeny search space

Status: exact degree obstruction and genus bound Proved, new SymPy irreducibility and finite-field nonsquare certificate actually executed PASS. Natural biquadratic genus-one cover identified using the archived dual isogeny. No second independent section found, no full rank computation for the new twists, no Problem H proof. Independent review pending. Owner clarifies that the auxiliary curve must be adapted to the section41 modified reflected family, rather than the untwisted reflection of section60 or the different section39 moving twist. Main and PR83 unchanged.

### 61.1 Fix the correct family and objective

Let f_t(x)=x^3+4Ax-8B, x_*=144-6B/A, d_*=f_t(x_*). Work with V: d_* y^2=f_t(x), Q_*=(x_*,1), Q-isomorphic to E_-t^(-d_*) via negating x. Section41 proves the root product sign(d_*) on n=1 mod M and hence -1 on the negative-d_* arcs, with nontorsion sections on both sides except finitely many specializations. Do not replace this d_* by (1+t)/(1-t). V already has generic rank >=1 over Q(t). A new auxiliary construction must do more than produce this first section. Even a second independent section on V would not by itself contradict the forced positive root signs under H^-, because even rank >=2 is compatible with positive root number. The actual sign objective for H is infinitely many negative V signs on the negative-d_* arcs (or positive V signs on the positive-d_* arcs) of the fixed original progression, or another independent relation giving such a conclusion. No implication from generic rank alone to specialization root number.

### 61.2 Eight forced branch points and a residue-field uniqueness certificate

Put N=144(1-t^2)-12t, x_*=N/(1-t^2),
    F_*=(1+t^2)N^3+4(1-t^2)^3 N-16t(1-t^2)^3.
Then d_*=F_*/[(1+t^2)(1-t^2)^3]. The primitive polynomial F_*/64 is
    -46647t^8-11663t^7+92304t^6+11634t^5+54t^4+11640t^3-92376t^2-11665t+46665.
Exact SymPy factorization gives irreducibility over Q and squarefreeness, with gcd(F_*,(1-t^2)(1+t^2))=1. In K_*=Q[t]/(F_*) (using its primitive part), the cubic splits as
    f_t(X)=(X-x_*)(X^2+x_*X+x_*^2+4A).
The discriminant of the second factor is Delta_q=-3x_*^2-16A. Its squareclass is that of the polynomial
    G=(1+t^2)*[-3N^2(1+t^2)-16(1-t^2)^3].
At p=7, the primitive F_* has full degree and squarefree reduction. The irreducible degree-four factor w=t^4+2t^3-3t^2+t+2 gives a residue field of cardinality 2401. In this field G^1200=-1 (actually computed by polynomial modular exponentiation). Thus Delta_q is a nonsquare unit at a place of K_* above 7, hence nonsquare in K_*. Consequently x_* is the UNIQUE root of f_t in K_* at a zero of d_*; the three geometric roots are distinct (the quadratic discriminant is nonzero and f_t is separable there, e.g. gcd with the irreducible sextic D follows by degrees).

### 61.3 A sharp low-degree exclusion for the direct C2-style ansatz

Take any rational function c=P_c/Q_c in Q(t), reduced numerator and denominator, deg(c)=max(deg P_c,deg Q_c)<=5, c!=x_*. The proposed auxiliary cover is v^2=f_t(c)/d_*. Neither Q_c nor the numerator P_c(1-t^2)-N Q_c, of degree <=7, can be divisible by the degree-eight irreducible polynomial F_*. Hence at a root of F_*, c is finite and differs from x_* in K_*. By 61.2, f_t(c) is nonzero there. It follows that f_t(c)/d_* has a simple pole at EACH of the eight geometric zeros of F_*. Thus its quadratic cover of P1 has genus at least 3. It is not a second rational section.

More strongly pull this cover back to the original C2, whose four branch points over P1 are 1,+i,-i,infty. The eight zeros of F_* are disjoint from those branch points. Above each there are two geometric points of C2 at which f_t(c)/d_* has odd valuation. The pulled-back double cover is geometrically connected (odd valuations exist), ramified at >=16 points. Riemann-Hurwitz over the genus-one base gives genus >=9. By Faltings it has finitely many rational points. Therefore no distinct rational c(t) of degree <=5 yields even infinitely many common original orbit parameters admitting its point, regardless of real arc or arithmetic progression. This includes every constant c and includes low-degree changes of x_*. Reflecting x negates c, without changing the bound. This is stronger than failure to find a second generic section in a finite search. It is not a uniform finiteness theorem across all c, nor an exclusion of functions on higher isogeny covers which do not descend to Q(t).

For deg(c)=6 or7 a necessary condition for an infinite original intersection is
    P_c(1-t^2)-N Q_c=F_* S
with deg S<=deg(c)-6 (using the unnormalized F_*). Indeed denominators still have degree <8; failure to vanish at the degree-eight prime forces all eight branch points as before. At degree6, after common rescaling of P_c,Q_c, the nonzero S can be taken equal to 1. Then P_c=(N Q_c+F_*)/(1-t^2) and Q_c(1)=Q_c(-1)=-288, since F_*(+/-1)=2 N(+/-1)^3 and N(+/-1)=minus/plus 12. This parametrizes a necessary cancellation ansatz; it does NOT ensure that the remaining squareclass equals 1 or h=(1-t)(1+t^2). Other branches and rank independence must still be checked. No such search claimed completed.

### 61.4 A concrete favorable genus-one base already synchronized with the original orbit

Use the dual-isogenous curve of section38,
    J':Y^2=L^3+4L^2-4L, R=(2,4), phi(R)=P,
    t=1/L-L/4.
The new base simultaneously makes both factors a=1-t and b=1+t^2 squares:
    a=(Y/(2L))^2,
    b=(1/L+L/4)^2.
Conversely L=2(sqrt(b)-t) for the indicated choices of square roots, and Y=2L sqrt(a). Hence Q(J')=Q(t,sqrt(a),sqrt(b)), a degree-four biquadratic extension of Q(t), with intermediate Q(C2)=Q(t,sqrt(ab)). The map J'->C2 is the fixed degree-two isogeny (coordinates z=(L+4-4/L)/4, v=Y(1+4/L^2)/8). It sends every nR to nP and preserves EXACTLY the same t_n. In particular we need not search for an infinite intersection of independent rational orbits. J' has positive rank because its image P has infinite order; indeed isogenous curves have equal rational rank. This cover is favorable in the same precise sense as C2 for synchronization, not because any new rank direction on V has been found.

Let r(d)=rank E_t^(d)(Q(t)) for nonzero rational function squareclasses. By quadratic-character decomposition of Mordell-Weil vector spaces for the biquadratic extension (using that finite torsion does not change rank),
    rank V(Q(C2))=r(d_*)+r(d_*ab),
    rank V(Q(J'))=r(d_*)+r(d_*a)+r(d_*b)+r(d_*ab).
Thus the rank gain from this minimal isogeny cover is exactly r(d_*a)+r(d_*b). A nonzero one yields a new independent section over J' relative to the entire Mordell-Weil space over C2, not just relative to Q_*. The two explicit twists to investigate are d_*(1-t) and d_*(1+t^2). They are NOT the original h twist or the untwisted reflection's rank-zero result. Their generic ranks are not determined here. Even if a rank gain is proved, a further root-number argument is necessary for H. The degree-five obstruction in 61.3 also applies to low-degree rational X(t) attempts on these twists, since a,b are units at F_*; it does not exclude larger functions or X in Q(J').

### 61.5 Reproducibility

Actually executed Python/SymPy checks in this turn (shortened equivalent script):
~~~python
import sympy as s
from sympy import Poly
t,L=s.symbols('t L')
b=1+t*t; A=(1-t*t)/b
N=144*(1-t*t)-12*t; xs=N/(1-t*t)
F=b*N**3+4*(1-t*t)**3*N-16*t*(1-t*t)**3
fp=Poly(F,t).primitive()[1]
assert fp.degree()==8 and fp.is_irreducible
assert s.gcd(fp,fp.diff()).degree()==0
assert s.gcd(fp,Poly((1-t*t)*b,t)).degree()==0
G=Poly(b*(-3*N**2*b-16*(1-t*t)**3),t)
assert s.cancel(G.as_expr()/((1-t*t)**2*b*b)-(-3*xs**2-16*A))==0
p=7; f=Poly(fp,t,modulus=p)
w=Poly(t**4+2*t**3-3*t*t+t+2,t,modulus=p)
assert f.degree()==8 and s.gcd(f,f.diff()).degree()==0
assert (f%w).is_zero and w.is_irreducible
n=(p**4-1)//2; r=Poly(1,t,modulus=p); z=Poly(G,t,modulus=p)%w
while n:
    if n&1:r=r*z%w
    z=z*z%w;n//=2
assert r.as_expr()==-1
T=1/L-L/4; hh=1/L+L/4; GG=L**3+4*L**2-4*L
assert s.cancel(hh**2-(1+T*T))==0
assert s.cancel(GG/(4*L**2)-(1-T))==0
assert s.cancel((L+4-4/L)/4-(1-T))==0
assert F.subs(t,1)==-3456 and F.subs(t,-1)==3456
print('PASS')
~~~
All assertions passed in container. No new full root-number evaluations, full rank computations, independent review or CI. Next investigate the two explicit rank-gain twists (or a direct arithmetic sign relation); do not mistake a larger genus cover or mere existence of Q_* for an advance on H.


## 62. User Magma Selmer certificates for both rank-gain twists; finite-field sign-guided prime selection

Status: user-supplied actual Magma V2.30-1 computations archived; polynomial model, good-fibre configuration screen and finite-function-field root-number identities independently checked by symbolic arithmetic. Both rational generic rank targets have upper bound 1 by good elliptic-surface specialization; explicit simultaneous resolution for these higher Euler-number models not separately replayed here. Neither positive generic rank nor rank zero certified yet. Independent review pending. Main and PR83 unchanged.

### 62.1 Models and user output

Write a=1-t², b=1+t², N=144a-12t, F=(bN³+4a³N-16ta³)/64, D=t⁶-30t⁴-24t²-1. Thus d_*=64F/(ba³). The polynomial model E_t^b is y²=x³+4abx-16tb². The target squareclasses relative to this model are h1=F(1+t) and h2=Fab: indeed (d_*(1-t))/b and d_* have these squareclasses respectively. In each direction use
    E_i: y²=x³+4ab h_i² x-16t b² h_i³.
User ran TwoSelmerGroup over F_p(t) with the degree18 squarefree screen a*b*F*D. All results below are user-reported actual computations, not a second local Magma run:
    p      dim Sel2 E1   dim Sel2 E2   E1 seconds   E2 seconds
    7          3            3            2.200       2.260
    11         1            3            1.760       1.810
    17         1            2            3.280       3.150
    19         2            1            3.980       4.670
    31         1            3            6.950       7.390
Groups elementary abelian of the indicated dimension. Magma V2.30-1, wall 38.9s, CPU 37.56s, memory64.12MB, seed1780685592. FullRankBounds=false in the supplied script; these are Selmer dimensions, not computed exact ranks. The standard Selmer inequality rank<=dim Sel2 applies regardless of whether 2-torsion is present. The best finite-characteristic upper bound for each direction is1.

### 62.2 Independent algebraic screen and fibre configurations

Executed Python/SymPy: F exactly as in section61. H=abFD has degree18 and its reduction is squarefree of degree18 at p=7,11,17,19,29,31,37,41,43,47,53,59,61,67,79,83,89,97,101. At 5,13,23 the gcd with derivative has degree2,1,2 respectively; 71,73 have degree drop to17. Discriminants of both models verified identically:
    Delta_i=4096 b³ D h_i^6.
At a screened p>=5 all supports remain disjoint and simple. E1 has eight I0* fibres over F, one I0* at -1, one I0* at infinity (a4 degree22 and a6 degree32, chi=6), two III over b and six I1 over D. E2 has ten I0* over F and a, two III* over b and six I1 over D, infinity good (degrees28,41, chi=7). These Kodaira types follow from the local valuations in residue characteristic >=5, and are the same in characteristic zero. Tame simultaneous local resolution of these constant configurations gives the standard smooth elliptic-surface reduction after extension of the DVR, so specialization of the Neron-Severi lattice modulo the preserved trivial lattice gives rational rank upper bounds (Galois equivariant, use the F_p(t) rational subspace). Explicit resolution charts not separately replayed; distinguish this from checking a polynomial screen alone in a generic model. In particular the two rank targets r1,r2 are each in {0,1} using that specialization input. No lower bound >0.

### 62.3 Exact function-field signs and the new scan

For screened odd p, all I0* local factors are (-1/q) over their residue fields F_q. Their total degree is10 in both directions, so total product+1. At the two conjugate/geometric b roots type III or III* gives (-2/q), with total degree2, product+1. At D the I1 split criterion is (-c6/q)=(-6t h_i/q) because -c6=-13824t b²h_i³ and 13824=6*48². If D factors into k irreducible polynomials mod p, the product of I1 signs is (-1)^k times (Res(D,-6t h_i)/p) by the norm of the quadratic character. D has square nonzero discriminant (canonical paper), so k is even by Frobenius permutation sign for its six roots. Thus W over the finite function field equals the resultant character alone. Exact integer resultants independently computed in container:
    Res(D,-6t h1)=2^15 * 3^51 * 767397887²,
    Res(D,-6t h2)=-2^22 * 3^54 * 767397887².
Therefore
    W(E1/F_p(t))=(6/p), W(E2/F_p(t))=(-1/p)
at screened primes. These are function-field L-function signs, NOT the rational specialized root numbers on the original orbit. Executed finite-field factorization and resultant check:
    p       W1 W2
    7       -  -
    11      -  -
    17      -  +
    19      +  -
    29      +  +
    31      -  -
    37      -  +
    41      -  +
    43      +  -
    47      +  -
    53      +  +
    59      -  -
    61      -  +
    67      +  -
    79      -  -
    83      -  -
    89      -  +
    97      +  +
    101     +  +
No deduction of exact algebraic rank from functional-equation sign on these higher Euler-number surfaces. Positive-sign primes are good candidates to obtain Selmer dimension0 (not guaranteed). First run p=29,53; if necessary 97,101. Use a zero Selmer group to avoid expensive LFunction or RankBounds; finite-field analytic rank0 would also be an unconditional upper bound. Magma handbook (consulted): https://docs.magma-maths.org/ArithmeticGeometry/EllipticCurvesOverFunctionFields/mordell-weil-group.html and https://docs.magma-maths.org/ArithmeticGeometry/EllipticCurvesOverFunctionFields/Lfunction.html . RankBounds may invoke costly L-function computations. No further Magma run here.

Reproducibility of new independent symbolic computation (executed):
~~~python
import sympy as s
t=s.symbols('t');a=1-t*t;b=1+t*t;N=144*a-12*t
F=s.expand((b*N**3+4*a**3*N-16*t*a**3)/64)
D=t**6-30*t**4-24*t*t-1
for h in [F*(1+t),F*a*b]:
    A=4*a*b*h*h;B=-16*t*b*b*h**3
    assert s.expand(-16*(4*A**3+27*B**2)-4096*b**3*D*h**6)==0
    print('degrees',s.degree(A,t),s.degree(B,t),s.degree(h,t))
    print('resultant factors',s.factorint(s.resultant(D,-6*t*h,t)))
for p in s.primerange(5,102):
    H=s.Poly(a*b*F*D,t,modulus=p)
    if H.degree()!=18 or s.gcd(H,H.diff()).degree():continue
    k=len(s.factor_list(s.Poly(D,t,modulus=p))[1])
    assert k%2==0
    vals=[]
    for h in [F*(1+t),F*a*b]:
        R=s.resultant(s.Poly(D,t,modulus=p),s.Poly(-6*t*h,t,modulus=p))
        vals.append((-1)**k*int(s.legendre_symbol(int(R),p)))
    assert vals==[int(s.legendre_symbol(6,p)),int(s.legendre_symbol(-1,p))]
    print(p,k,vals)
~~~
The executed runs computed and printed k even in every row and the displayed resultant signs; the assertions combine these outputs into a standalone replay. No claim of resolving H even if both rank directions vanish, since other isogeny covers or arithmetic sign relations remain possible.


## 63. Direction 2 rank zero: second user Magma certificate, published good-reduction criterion and targeted Cassels–Tate test for direction 1

Status: user-supplied Magma V2.30-1 computation gives rank zero of direction 2 over F_101(t). Good reduction at 101 verified by the sufficient criterion of Kazalicki–Naskrecki, Lemma 3.11, using executed exact polynomial checks and minimality below. Hence direction 2 rational generic rank zero. Direction 1 rational generic rank at most one (11 or31), not yet determined. Independent review pending. No change to main or PR83.

### 63.1 Actual user output (not a new agent Magma run)

Continuation of section62 with identical models and prime screen, Best initialized [1,1]:
    p      dim Sel2 E1    dim Sel2 E2      time E1     time E2
    29          2             2             3.530       3.060
    53          2             4             3.080       2.930
    97          2             4             3.680       3.680
    101         2             0             9.640       9.920
At p101 direction2: "Abelian Group of order 1", "Selmer order: 1", "Upper bound: 0", "RANK ZERO CERTIFICATE", "FINAL UPPER BOUNDS: [ 1, 0 ]". All positive dimensions are elementary abelian groups of that dimension. Magma V2.30-1, wall40.4s, CPU39.64s, memory64.12MB, seed1780685779. Since E(K)/2E(K) injects into Sel2, and the nonisotrivial curve has finitely generated MW group over F_101(t), rank is zero there, without any Sha finiteness or Tate conjecture. These are Selmer computations, not analytic ranks.

### 63.2 Strengthen the good reduction check of section62

Consulted Kazalicki and Naskrecki, Diophantine triples and K3 surfaces, Lemma 3.11, printed pp12–13 (PDF page13 image inspected), https://web.math.pmf.unizg.hr/~mkazal/reprints/triples.pdf . Its statement applies to globally minimal integral polynomial Weierstrass equations over Q(t), not just K3 surfaces. For p>5, sufficient conditions are p not dividing discriminants of the primitive radicals of nonzero coefficients, discriminant and coprime numerator/denominator of j, and global minimality of the reduced Weierstrass model. The proof supplies simultaneous resolution and good reduction of the elliptic surface. Apply to E_i from section62, whose j=-1728 a^3/D is independent of twist. The equations have minimality at finite places: at each simple F root and at a root of h_i outside b, v(a4)=2 or3<4; at b, v(a4)=1 (E1) or3 (E2); away from these supports either Delta is a unit or the fibre is I1 with unit a4. At infinity use chart s=1/t and scale a4,a6 by s^(4chi),s^(6chi). Exact degrees (22,32,66) and (28,41,84) for (a4,a6,Delta) give respective chi=6,7, v(a4)=2 and0, so minimal there too. All these statements persist at tested primes with full-degree squarefree abFD and unchanged degrees.

Actually executed Python3/SymPy checks for primes 7,11,17,19,29,31,53,97,101 and both directions:
~~~python
import sympy as s
t=s.symbols('t');a=1-t*t;b=1+t*t;N=144*a-12*t
F=s.expand((b*N**3+4*a**3*N-16*t*a**3)/64)
D=t**6-30*t**4-24*t*t-1
for p in (7,11,17,19,29,31,53,97,101):
    for i,h in enumerate([F*(1+t),F*a*b],1):
        A=s.Poly(4*a*b*h*h,t)
        B=s.Poly(-16*t*b*b*h**3,t)
        disc=s.Poly(4096*b**3*D*h**6,t)
        checks=[]
        for Q in [A,B,disc,s.Poly(a,t),s.Poly(D,t)]:
            rad=Q.sqf_part().clear_denoms()[1].primitive()[1]
            mod=s.Poly(rad,t,modulus=p)
            checks.append(mod.degree()==rad.degree() and
                          s.gcd(mod,mod.diff()).degree()==0)
        degs=[s.Poly(Q,t,modulus=p).degree() for Q in (A,B,disc)]
        print(p,i,checks,degs)
~~~
All five checks true for both models at 7,11,19,29,31,53,97,101, and all degrees unchanged. At17 the second (radical of a6) fails since F(0)=46665=3^2*5*17*61; this is a failure of a sufficient criterion, NOT evidence of actual bad reduction. Omit 17 from the strict criterion certificate. Upper bound 1 at11/31 remains and zero at101 is certified. Independent screen abFD confirmed degree18, derivative gcd0 at19,29,53,97,101. The earlier section62 screen did not explicitly check the t factor in the radical of a6. This section repairs that omission. No explicit resolution charts run: invoke the published criterion. Specialization of NS is injective and preserves the trivial fibre lattice, which spans the same-dimensional subspace in characteristic p; quotient and Galois invariants give rank over Q(t) <= rank over F_p(t). The specialization is Galois-equivariant, so no unjustified passage from rational rank to geometric rank zero. Hence r(d_*(1+t^2))=0, r(d_*(1-t)) in {0,1}. The exact rank gain from C2 to J' is in {0,1}.

### 63.3 A targeted rank-zero test without large L-function computation

At p19 and29, direction1 has Sel2 dimension2 and positive finite-function-field sign. A nonzero Cassels–Tate pairing of two Selmer classes proves that the rank of the pairing is two (alternating 2-dimensional pairing), so the image of E(K)/2E(K), contained in its radical, is zero. No Sha finiteness needed. Magma V2.30-1 handbook explicitly supports CasselsTatePairing(C,D) on locally soluble quartic 2-coverings over F_p(t), returning 0 or1. See https://docs.magma-maths.org/v2.30-1/ArithmeticGeometry/EllipticCurvesOverQAndNumberFields/mordell-weil.html and https://docs.magma-maths.org/v2.30-1/ArithmeticGeometry/EllipticCurvesOverFunctionFields/two-descent.html . TwoDescent(E) returns nontrivial Selmer classes as quartic covers plus covering maps. For dimension2 expect three nontrivial covers. It suffices to find ONE pair with pairing1, with no dependence on listing order. If all pairings zero, rank zero is not excluded (higher divisible Sha or positive finite-field rank could remain); no inference of rank one over Q(t). AnalyticRank(E) provides another rigorous upper bound but high conductor degree makes full L-function expensive. Recommended next run at19 then29 using the following unexecuted Magma script, verified against documented signatures:
~~~magma
for p in [19,29] do
    printf "\nPRIME = %o\n",p;
    K<t> := FunctionField(GF(p));
    a := 1-t^2;
    b := 1+t^2;
    N := 144*a-12*t;
    F := (b*N^3+4*a^3*N-16*t*a^3)/64;
    h := F*(1+t);
    E := EllipticCurve([4*a*b*h^2,-16*t*b^2*h^3]);
    time S,mp := TwoSelmerGroup(E);
    print "Selmer order:",#S;
    if #S ne 4 then
        print "Unexpected Selmer dimension: no certificate";
        continue;
    end if;
    time C,maps := TwoDescent(E);
    print "Number of nontrivial coverings:",#C;
    found := false;
    for i in [1..#C] do
        if i lt #C then
            for j in [i+1..#C] do
                time v := CasselsTatePairing(C[i],C[j]);
                printf "Pairing (%o,%o) = %o\n",i,j,v;
                if v mod 2 eq 1 then
                    found := true;
                    break;
                end if;
            end for;
        end if;
        if found then break; end if;
    end for;
    if found then
        print "DIRECTION 1 RANK ZERO CERTIFICATE";
        break;
    end if;
    print "No nonzero pairing found at this prime";
end for;
~~~
No new Magma execution, no direction1 zero certificate yet. User computation remains the source of the new rank-zero output. No H conclusion and no assertion that absence of rank gain implies absence of new specialization rank jumps or useful sign constraints.


## 64. Cassels–Tate implementation blocker at 19 and screened continuation

Status: user-reported actual Magma V2.30-1 run reached 2-coverings but internal Hilbert symbol type error aborted pairing. No pairing value obtained; no change to the mathematical ranks from section63. New positive-sign prime selection verified with Python/SymPy. Independent review pending. Main and PR83 unchanged.

User output p=19: Selmer order4 (4.200s); three nontrivial coverings (0.640s). CasselsTatePairing(C,D) -> cassels_tate_pairing_FldFunRat -> HilbertSymbol -> HilbertSymbolInternal. In /opt/magma/current/package/Algebra/AlgQuat/hilbert.m line64, at pi=t+10:
    s:= v ge 0 select s/pi^v else s*pi^-v;
    Runtime error: Bad argument types
    Argument types given: FldFunRatUElt[FldFin], RngUPolElt[FldFin]
Magma V2.30-1 wall34.8s CPU34.09s memory32.09MB seed1780685475. This is an implementation/coercion failure, not proof of a zero Cassels–Tate pairing or of positive rank. For an editable local installation a plausible package repair is to coerce pi into Parent(s) before taking powers; untested, not presented as a verified fix, and hosted calculator users generally cannot edit the package. Report traceback to Magma maintainers. The documented AnalyticRank(E) is an unconditional finite-function-field rank upper bound but requires potentially expensive L-function computation; do not claim it has been computed.

Actually executed independent SymPy screen of all positive-sign primes 7<=p<250. Form the primitive squarefree parts over Q of a4,a6,Delta,a,D and a*b*F*D of direction1; require full degree and derivative gcd0 after reduction mod p; also require Legendre(6,p)=1. Passing primes:
    19 29 43 47 53 67 97 101 139 149 163 167 173 191 193 197 211 239 241
Previously tested 19,29,53,97,101 have Selmer dimension2. New candidates 43,47,67,139,149,163,167,173,191,193,197,211,239,241. The full good-reduction criterion and minimality check follow section63; full-degree discriminant support and coefficient radical screen retained. Recommend bounded initial scan 43,47,67,139,149,163,167,173, stopping only at a genuine trivial 2-Selmer group. These finite-field Selmer computations use the same successful routine as prior user runs, avoiding the failing HilbertSymbol path. If no zero found, remaining options include a corrected local pairing implementation or AnalyticRank at19. A further positive-sign finite-field reduction with Selmer dimension2 is not a new characteristic-zero lower bound. No Magma rerun by agent.

Executed replay (Python3/SymPy):
~~~python
import sympy as s
t=s.symbols('t'); a=1-t*t; b=1+t*t; N=144*a-12*t
F=s.Poly((b*N**3+4*a**3*N-16*t*a**3)/64,t)
D=t**6-30*t**4-24*t*t-1
h=F.as_expr()*(1+t)
polys=[4*a*b*h*h,-16*t*b*b*h**3,4096*b**3*D*h**6,a,D,a*b*F.as_expr()*D]
rads=[s.Poly(x,t).sqf_part().clear_denoms()[1].primitive()[1] for x in polys]
for p in s.primerange(7,250):
    if s.legendre_symbol(6,p)!=1:continue
    if all((v:=s.Poly(u,t,modulus=p)).degree()==u.degree()
           and s.gcd(v,v.diff()).degree()==0 for u in rads):
        print(p,end=' ')
~~~
Documentation consulted: https://docs.magma-maths.org/ArithmeticGeometry/EllipticCurvesOverFunctionFields/Lfunction.html and https://docs.magma-maths.org/MagmaLanguage/StatementsAndExpressions/error-handling.html . No full CI or new rank certificate.


## 65. Both synchronized isogeny rank-gain directions vanish; complete the remaining rank profile

Status: user-supplied Magma V2.30-1 certificate at149, exact good-reduction checks executed by agent at149 and101. The two rank-gain directions of section61 are zero over Q(t), using the published good-reduction criterion and specialization argument of section63. Thus no generic rational rank gain from C2 to J'. Remaining absolute ranks over C2 and Q(t) not yet computed. No H conclusion. Independent review pending. Main and PR83 unchanged.

### 65.1 User's successful final direction1 scan

The models and Twists[1] are exactly those of section62, with positive-sign primes screened in section64. Actual user output:
    p     Selmer order   dim Sel2     time(s)
    43        4              2         37.930
    47        4              2          4.710
    67        4              2          3.570
    139       4              2          3.020
    149       1              0          4.970
At149 "Abelian Group of order 1", "Rank upper bound: 0", "DIRECTION 1 RANK ZERO CERTIFICATE", "COMPUTATION COMPLETE". Magma V2.30-1, wall55.1s CPU54.309s memory32.09MB seed2497569747. This is a genuine zero Selmer group, not a failed Cassels-Tate computation. No separate Magma run by agent. E1(F_149(t))/2E1(F_149(t))=0, hence rank zero by finite generation for this nonisotrivial curve.

### 65.2 Good-reduction verification and conclusion

Independently executed the following exact check in the container with Python3/SymPy (same criterion as section63, not an unverified prime list):
~~~python
import sympy as s
t=s.symbols('t');a=1-t*t;b=1+t*t;N=144*a-12*t
F=s.Poly((b*N**3+4*a**3*N-16*t*a**3)/64,t).as_expr()
D=t**6-30*t**4-24*t*t-1
for i,h,p in [(1,F*(1+t),149),(2,F*a*b,101)]:
    A=s.Poly(4*a*b*h*h,t);B=s.Poly(-16*t*b*b*h**3,t)
    disc=s.Poly(4096*b**3*D*h**6,t)
    assert s.Poly(-16*(4*A.as_expr()**3+27*B.as_expr()**2),t)==disc
    print(i,p,[v.degree() for v in [A,B,disc]])
    for name,v in [('a4',A),('a6',B),('Delta',disc),
                   ('j numerator',s.Poly(a,t)),('j denominator',s.Poly(D,t)),
                   ('support',s.Poly(a*b*F*D,t))]:
        rad=v.sqf_part().clear_denoms()[1].primitive()[1]
        mod=s.Poly(rad,t,modulus=p)
        print(name,rad.degree(),mod.degree(),s.gcd(mod,mod.diff()).degree())
        assert rad.degree()==mod.degree() and s.gcd(mod,mod.diff()).degree()==0
~~~
Output: direction1 p149 coefficient/discriminant degrees [22,32,66], radical degrees respectively [12,12,17,2,6,18], all preserved and derivative gcd degree0. Direction2 p101 degrees [28,41,84], radical degrees [12,13,18,2,6,18], all preserved and derivative gcd degree0. Local minimality follows from the valuations and unchanged support in section63 (infinity a4 valuation2 or0). Thus the sufficient criterion of Kazalicki-Naskrecki Lemma3.11 applies. No explicit blowup charts rerun. Rational specialization upper bounds give
    r(d_*(1-t))=r(d_*(1+t²))=0.
Consequently the exact rank decomposition proves rank V(Q(J'))=rank V(Q(C2)). This rules out a new generic rational rank direction in this specific synchronized degree-two isogeny cover. It does not rule out specialization rank jumps, geometric rank gain over nonrational constants, other covers or a sign relation.

### 65.3 Optional completion of the absolute generic rank profile

This leaves only r0=r(d_*)>=1 (explicit Q_*) and r3=r(d_*(1-t)(1+t²))>=0 in the rank over both covers. Relative to the polynomial model E_t^b use h0=F a and h3=F b(1+t), respectively. The coefficient/discriminant degrees are [24,35,72] and [26,38,78] (chi=6,7). At good screened primes direction0 has ten I0* fibres, two III fibres and six I1, infinity good. Direction3 has nine finite I0*, one at infinity, two III* and six I1. The same finite-field root-number proof as 62.3 gives W0=(-1/p), W3=(6/p). Executed independently with SymPy, the resultants Res(D,-6t h_i) factor as
    i=0: -2^16 * 3^54 * 767397887²
    i=3: 2^21 * 3^51 * 767397887².
The coefficient radicals and full support screen pass for these models at p=7,11,19,29,31,43,47,53,67,97,101,139,149. Suggest Selmer upper bound1 for direction0 at p=7,11,19,31; seek upper bound0 for direction3 at p=19,29,43,47,53,67,97,101,139,149. If found, this would prove rank V(Q(C2))=rank V(Q(J'))=1. This is only a proposed additional rank-profile test; not a new rank certificate or a proof of H. Full rank profile alone cannot contradict forced positive specialized signs under H^- (specializations can jump). The main sign target remains to force infinitely many negative signs of V on the negative d_* arc, or positive signs on the positive d_* arc. No full CI or independent review.


## 66. Complete rational rank profile and full Mordell-Weil rigidity of synchronized degree-two auxiliary covers

Status: actual user Magma certificates complete all four rational generic rank directions of sections61–65. New polynomial verification executed PASS at19 and29; full group equality (including absence of hidden division points), and exclusion of any synchronized degree-two genus-one cover of C2, deduced below. No assertion on individual specialization ranks, higher-degree isogenies or H. Independent review pending. Main and PR83 unchanged.

### 66.1 Final user-supplied Magma output

Models as section65.3, with h0=F a and h3=F b(1+t) relative to E_t^b. The user's actual computation was:
    prime   direction  #Sel2    dimension   seconds
      7         0         8          3        2.220
      7         3         2          1        2.540
     11         0         8          3        1.730
     11         3         2          1        2.110
     19         0         2          1        4.580
     19         3         4          2        4.140
     29         3         1          0        3.690
"COMPLETE RANK PROFILE CERTIFICATE", "FINAL BOUNDS: [ 1, 0 ]". Magma V2.30-1, wall21.8s, CPU21.119s, memory64.12MB, seed2497569578. No agent Magma execution. Rank <= dim Sel2 at both finite function fields. The known explicit nontorsion Q_* of section41 supplies the lower bound1 in direction0 over Q(t); direction3 has lower bound0.

### 66.2 Good-reduction certificate for the final two primes

Actually executed Python3/SymPy in this turn:
~~~python
import sympy as s
t=s.symbols('t'); a=1-t*t; b=1+t*t; N=144*a-12*t
F=s.Poly((b*N**3+4*a**3*N-16*t*a**3)/64,t).as_expr()
D=t**6-30*t**4-24*t*t-1
for i,h,p in [(0,F*a,19),(3,F*b*(1+t),29)]:
    A=s.Poly(4*a*b*h*h,t); B=s.Poly(-16*t*b*b*h**3,t)
    disc=s.Poly(4096*b**3*D*h**6,t)
    assert s.Poly(-16*(4*A.as_expr()**3+27*B.as_expr()**2),t)==disc
    print(i,p,'degrees',[v.degree() for v in [A,B,disc]])
    for name,v in [('a4',A),('a6',B),('Delta',disc),
                   ('jnum',s.Poly(a,t)),('jden',s.Poly(D,t)),
                   ('support',s.Poly(a*b*F*D,t))]:
        rad=v.sqf_part().clear_denoms()[1].primitive()[1]
        mod=s.Poly(rad,t,modulus=p)
        print(name,rad.degree(),mod.degree(),s.gcd(mod,mod.diff()).degree())
        assert mod.degree()==rad.degree() and s.gcd(mod,mod.diff()).degree()==0
    assert all(s.Poly(v,t,modulus=p).degree()==v.degree() for v in [A,B,disc])
assert s.Poly(F,t).is_irreducible
assert s.gcd(s.Poly(F,t),s.Poly(a*b*D,t)).degree()==0
assert all((5*x**3+12*x-32)%11 for x in range(11))
print('F irreducible and coprime to a*b*D; cubic at t=1/2 irreducible mod 11: PASS')
~~~
Output: direction0 p19 coefficient/discriminant degrees [24,35,72], radicals [12,13,18,2,6,18]; direction3 p29 degrees [26,38,78], radicals [12,12,17,2,6,18]. All degrees preserved, all derivative gcd degrees0. At finite bad places the simple supports are disjoint and a4 has valuation at most3 except at I1 where it is a unit; at infinity the a4 valuations after the minimal scaling s^(4chi) are 0 and2 respectively, with chi6 and7. Thus the reduced equations are globally minimal. The published criterion of Kazalicki–Naskrecki Lemma3.11 used in section63 gives good elliptic-surface reduction; rational NS specialization and the unchanged trivial lattice give the rank inequalities over Q(t) as in that section. Explicit resolution charts not rerun. In conjunction with sections63 and65:
    (r0,r1,r2,r3)=(1,0,0,0).
Hence rank V(K)=rank V(K(sqrt(ab)))=rank V(K(sqrt(a0),sqrt(b)))=1, where K=Q(t), a0=1-t (not the polynomial a=1-t² used for model coefficients), b=1+t², and ab in the intermediate squareclass here means a0*b. Equivalently all ranks over Q(t), Q(C2), Q(J') are1. This is rational rank, not a geometric rank upper bound.

### 66.3 Strengthen to equality of the full rational Mordell-Weil groups

Use L=Q(J')=K(sqrt(a0),sqrt(b)), biquadratic over K. The x-coordinate polynomial for rational 2-torsion on any of the twists is f_t(X) in the original twist convention. It is an irreducible cubic over K: specialization at t=1/2 gives (5X³+12X-32)/5, whose numerator has no root mod11 (all eleven residues checked above). Since f_t is monic integral at t=1/2, a nontrivial factorization over K would specialize to one of the same degrees. A root cannot enter a degree-four extension, so V(L)[2]=0.

At every geometric zero of F, the original E_t has good reduction, by the executed gcd certificate, whereas d_* has valuation1. Thus V has type I0* at those places, which are unramified under L/K since a0 and b are units there. Over an algebraic closure of the residue field, in characteristic zero, torsion injects into the component group at an additive fibre: the formal kernel is torsion-free and the connected smooth special-fibre group is additive and torsion-free. For I0* the geometric component group has order4 and exponent2. Hence all torsion of V(L) would be 2-torsion, already excluded by the cubic. V(L) is torsion-free. This argument does not assume that Q_* is primitive.

The equality of rational ranks implies that V(K) tensor Q equals V(L) tensor Q. Gal(L/K) acts trivially on this space. For any S in V(L), sigma(S)-S is therefore torsion for all sigma, so it is zero by the preceding paragraph. Hence S is K-rational. This proves the exact group equality
    V(Q(t)) = V(Q(C2)) = V(Q(J')) isomorphic to Z.
Finite generation follows from Lang–Neron (nonisotrivial j, hence zero constant trace). There is not even a finite-index enlargement via division of an existing rational section. The index of Q_* in this infinite cyclic group is not computed; no claim that Q_* generates the group.

### 66.4 Exclude ALL degree-two genus-one covers of C2 that lift an original orbit point

Let C be any smooth projective genus-one curve over Q with a degree-two morphism psi:C->J (J=C2 with its fixed group law). Suppose some rational point c0 maps to [n0]P. Choose c0 as origin. Then psi-[n0]P is a degree-two isogeny over Q. Its dual has kernel a rational subgroup of J[2] of order2. Since J:y²=z(z²-2z+2) has exactly one nonzero rational 2-torsion point T, this kernel must be <T>. By uniqueness of the quotient isogeny and duality, the source is Q-isomorphic to J' and the isogeny identifies with the archived phi:J'->J (up to that source isomorphism). The translation by [n0]P lifts to translation by [n0]R on J' because phi(R)=P. Thus psi, as a covering of the fixed J, is isomorphic over Q to phi. This includes n0=0 and negative indices. The same applies if only an original t-coordinate lifts, since the points above that finite t on J are +/-[n0]P. Consequently no such degree-two genus-one cover containing even one lifted original orbit point can add ANY rational section of V beyond V(Q(t)). A degree-two cover of J without rational points cannot supply original rational lifts. This does not classify degree>2 covers, or covers not dominating J, or rational points in special fibres.

### 66.5 Meaning for H

The modified reflected family has exactly one rational generic MW direction on the original and minimal synchronized auxiliary bases, just as the original family on C2. The already-certified opposite-sign identity on the negative-d_* arc still holds. Rank one over function fields does not force odd rank, or negative root number, at rational specializations. In particular H^- would force positive signs on that arc and parity-predicted rank jumps there, not a contradiction to the generic rank theorem. No additional generic-section searches on degree-two covers of the original base are justified as a way to gain rank. A meaningful arithmetic next test is to examine the forced rank-jump/sign population under H^- or find a further root-number relation; a higher-degree isogeny would need its own new certificate and still would not by itself force the sign. No full CI, human review, or new rational specialized rank computation.


## 67. Specialization rank-jump investigation: persistent primitive 2-Selmer class and classification of every synchronized genus-one cover

Status: new unconditional specialization finiteness results (rational 2-torsion and halving Q_*), classification of all rational genus-one base changes of J meeting the orbit, and a conditional rank-jump propagation theorem. Executed exact polynomial and finite Frobenius arithmetic below. The desired bound on specialization rank jumps, and H, remain Open. No new Magma rank computation. Independent review pending. Main and PR83 unchanged.

### 67.1 Persistent nondivisibility by two on actual specializations

Use V:d_* y²=f_t(x), Q_*=(x_*,1), and K=Q(J), J=C2. The primitive degree8 polynomial F=F_*/64 is irreducible and squarefree, disjoint from a*b*D, a=1-t², b=1+t². Thus above its eight geometric zeros there are sixteen distinct geometric places of J, since the degree-two t-map branches only at 1,+i,-i,infinity. At each of these places E_t has good reduction, x_* is integral, and v(d_*)=1. The integral twisted model has X=d_* x, Y=d_*² y; its reduction is a minimal I0* fibre, and Q_* has X,Y both of positive valuation, hence reduces to the singular point of the reduced Weierstrass cubic. It is not in the identity component of the Neron model over the strict henselization. Its geometric component is nonzero in (Z/2)^2. Multiplication by2 annihilates this component group, so no half of Q_* exists over the maximal unramified local extension.

Consider the finite etale degree-four cover of the smooth locus of J parametrizing S with [2]S=Q_*. At every one of the sixteen indicated geometric places, inertia on V[2] is trivial (E_t has good reduction in residue characteristic zero, and twisting by -1 acts trivially on 2-torsion). Therefore inertia on the four halves acts by translations in V[2]. Absence of an unramified half means the inertia image is nontrivial; its nonidentity elements have no fixed points. In particular every inertia orbit has size at least2. For any geometric connected component of the normalized projective cover, of degree e over J, ramification contribution at each of the sixteen points is at least e/2, and e>=2. By Riemann–Hurwitz over genus1, 2g-2>=8e, so g>=1+4e>=9. This lower bound does not require geometric irreducibility of the whole division cover or exact inertia image. Apply Faltings to each of the finitely many geometric components over its field of definition; rational points of the cover over the smooth locus lift to the normalization. There are only finitely many rational base points admitting a rational half of Q_*. Thus, for all but finitely many original n,
    Q_*(t_n) notin 2V_(t_n)(Q).
This is a result about actual integer orbit specializations, not merely the absence of a generic division point. Does not exclude divisibility by odd integers or establish that Q_* generates the full specialized MW group.

### 67.2 Eventual absence of rational 2-torsion

The cubic f_t(X) is geometrically irreducible over Qbar(t). In fact a rational-function root cannot have a pole at any ordinary point or at infinity, since the coefficients are regular there; at either simple pole t=+/-i of A,B, a root with pole order k>=1 would give X³ of order -3k strictly below the orders -1-k and -1 of the other two terms. Thus any rational-function root must be constant, impossible since the numerator of f_t(c) has coefficient -16 of t. A root cannot enter the quadratic extension Qbar(J)/Qbar(t), by irreducible cubic degree. Thus the 2-torsion cover of J (nonidentity 2-torsion points) is geometrically connected of degree3. At each of the six simple D roots the discriminant has a simple zero and the cubic is integral, with exactly one double root and one simple root. The corresponding inertia is a transposition, contributing one to ramification. These roots are disjoint from the branch locus of J->P1, hence give twelve such geometric points above D. Riemann–Hurwitz yields genus>=7. Faltings gives only finitely many rational points of this normalized cover and hence V_(t_n)(Q)[2]=0 for all but finitely many n. The x-coordinate cubic is unchanged by quadratic twisting (use original twist convention).

For the remaining smooth rational specializations put K_n=Q(theta_n), f_(t_n)(theta_n)=0, a cubic field by absence of rational 2-torsion. In standard twist coordinates X=d_* x, Y=d_*² y, a root of the standard model cubic is d_* theta_n. The ordinary 2-descent Kummer class of Q_* is
    eta_n = d_*(t_n)(x_*(t_n)-theta_n) in K_n^*/K_n^{*2}.
Its norm is d_*³ f_t(x_*)=d_*^4, a rational square. By 67.1 this is a nontrivial Selmer class. It is the persistent section class, not a claim to identify the whole specialized Selmer group. If H^- (eventual negative W(E_tn)) holds, on the negative-d_* arc of the section41 progression W(V_tn)=+1. By the p-parity theorem over Q (Dokchitser-Dokchitser, On the BSD quotients modulo squares, Annals 172 (2010), 567–596, https://annals.math.princeton.edu/2010/172-1/p11), corank Sel_(2^infty) is even; since Q_* is nontorsion, corank>=2, so dim Sel_2>=2. The exact Kummer sequence gives dim Sel_2=rank+dim E(Q)[2]+dim Sha[2], bounding the corank from above. Thus a second independent Selmer class beyond eta_n is forced on every sufficiently large index on the negative arc, without Sha finiteness. Under rank parity this also gives an independent rational point. The obstruction to H^- could be proved by obtaining infinitely many such indices with dim Sel_2=1. No such upper-bound theorem for these actual specialized number-field Selmer groups proved here. A useful next direction is to distinguish their ramified squareclasses at moving bad primes from unramified cubic field ideal classes; do not extrapolate the earlier finite-function-field Selmer bounds to specialized number fields.

### 67.3 All rational genus-one covers meeting the orbit are multiplication/isogeny covers

The previous section66 excluded every degree-two cover of J admitting a lift of an original orbit point. We can classify possible arbitrary degrees. Mazur's rational prime-degree isogeny theorem gives possible prime degrees 2,3,5,7,11,13,17,19,37,43,67,163 over Q (Rational isogenies of prime degree, Invent. Math. 44 (1978), 129–162, https://www.math.columbia.edu/~goldfeld/Mazur-Goldfeld1978.pdf ; theorem summary also https://celebratio.org/Mazur_BC/article/1148/). A rational cyclic ell-isogeny forces the Frobenius characteristic polynomial to have a root mod ell at every good p !=ell. Three point-count witnesses exclude all the odd degrees for J:
    p     a_p    a_p²-4p       excluded ell
    3     -2       -8          5,7,13,37
    5     -2       -16         3,11,19,43,67,163
    7     -4       -12         17
All the displayed discriminants are quadratic nonresidues mod the indicated ell. These computations were executed independently in container using explicit Legendre sums, not a database lookup. At 2 there is exactly one rational order2 subgroup <T>. Its quotient is J':Y²=L³+4L²-4L. The latter also has exactly one rational order2 subgroup (the other quadratic roots have discriminant32). The only next rational degree-two isogeny is therefore the dual, whose composition is multiplication by2 up to isomorphism. Hence J has no rational cyclic 4-isogeny, nor any cyclic isogeny of higher 2-power degree; there are no rational cyclic odd-prime isogenies. Consequently the only rational cyclic isogenies starting from J have degree1 or2.

For any rational isogeny out of J, its geometric kernel has abstract structure Z/m x Z/n, m|n; it contains J[m], and factors through [m] followed by a cyclic isogeny. By the preceding paragraph n/m is1 or2. Dualizing proves that every rational isogeny into J, up to source isomorphism, is of one of the forms
    [m]:J->J, degree m²,
    [m] o phi:J'->J, degree 2m²,
where phi is the archived degree-two dual isogeny with phi(R)=P. A genus-one curve with a rational point mapping to [n0]P can be made an elliptic curve with this point as origin, and its nonconstant morphism into J is such an isogeny followed by translation by [n0]P. Thus these are all genus-one covers of J that lift original orbit points. In particular there are no degree-three, degree-five, degree-six etc such covers, and the first possible new cover beyond the completely resolved degrees1 and2 is degree4, the multiplication-by-two cover. Degree9, degree18 etc are NOT excluded by absence of cyclic odd isogenies: multiplication by odd integers is a valid noncyclic isogeny. No rank computation for higher multiplication covers done here.

### 67.4 If a fixed algebraic multisection supplies infinitely many forced rank jumps, it also forces rank jumps on the other real arc

Work on the elliptic surface V over J. Suppose H^- holds, and there is a fixed integral algebraic curve on this surface containing rational points independent of Q_* in infinitely many fibres on the negative-d_* arc of the n=1 mod M progression (independent here means rank2 together with Q_*, not merely not an integral multiple). It cannot be vertical. Its smooth normalization C maps nonconstantly to J, so g>=1. Infinite rational points imply g<=1 by Faltings, hence g=1. At a rational point above [n0]P on the specified progression choose the origin. The map is one of the forms in 67.3 with translation n0P. The tautological section on this cover is generically independent of Q_*: a dependence would specialize to dependence at every smooth fibre except finitely many, contrary to hypothesis. Degrees1 and2 impossible by the certified group equality of section66. On the isogeny cover there are rational preimages of every [n0+mk]P, taking [k]P on J or [k]R on J'. Silverman's specialization theorem preserves the two independent sections except finitely many rational base points. Consequently every sufficiently large index in n=n0 mod m has rank>=2 on V. Intersect with n=1 mod M, nonempty by choice of n0, giving a fixed progression of modulus lcm(M,m). The real elliptic orbit is equidistributed on that progression. On the positive-d_* arc, which has positive real Haar measure, H^- and the exact identity imply W(V_tn)=-1. The unconditional 2-parity theorem then forces corank Sel_(2^infty)>=3 there, since actual rank>=2. If rank parity is assumed, rank>=3 on this entire positive-density subsector. Thus under H^- plus the hypothesis that specialized rank>=3 has density zero on this orbit (not established), NO fixed algebraic curve on the surface can account for infinitely many independent points in the forced negative-arc rank-jump population. More generally replace the density-zero hypothesis by the density of corank>=3. This conditional rigidity does not bound nonuniform specialization jumps: independent rational points can lie on infinitely many different curves without any fixed multisection containing infinitely many of them. In particular do not infer finiteness of rank jumps from a genus bound on each individual multisection. Without the density hypothesis the result is a necessary propagation to a positive-density corank>=3 sector if a fixed multisection explains infinitely many forced jumps.

Literature context: results about infinitely many nonjumping fibres, e.g. arXiv:2502.01026, concern particular elliptic surfaces over P1; they do not transfer to the exponentially sparse fixed original orbit. Likewise rank-jump results for K3 surfaces with multiple fibrations are not upper-density bounds on this genus-one base. No general theorem located that excludes the forced jump population.

### 67.5 Executed exact checks

Actual container Python/SymPy:
~~~python
import sympy as s
t,z=s.symbols('t z');a=1-t*t;b=1+t*t;N=144*a-12*t
F=s.Poly((b*N**3+4*a**3*N-16*t*a**3)/64,t)
D=s.Poly(t**6-30*t**4-24*t*t-1,t)
H=s.Poly((1-t)*b,t)
assert F.is_irreducible and s.gcd(F,F.diff()).degree()==0
assert s.gcd(F,D*H*s.Poly(a*b,t)).degree()==0
assert s.gcd(D,D.diff()).degree()==0 and s.gcd(D,H).degree()==0
psi=s.Poly(3*z**4-8*z**3+12*z*z-4,z)
assert all(psi.eval(x)%5 for x in range(5))
ells=[3,5,7,11,13,17,19,37,43,67,163]
for p in [3,5,7]:
    ap=-sum(int(s.legendre_symbol(x**3-2*x*x+2*x,p)) for x in range(p))
    disc=ap*ap-4*p
    done=[ell for ell in ells if ell!=p and s.legendre_symbol(disc,ell)==-1]
    print(p,ap,disc,done)
    ells=[ell for ell in ells if ell not in done]
assert not ells
~~~
Executed outputs F,D degrees 8,6 and disjointness PASS; psi3 factorization irreducible with no root mod5; the Frobenius outputs exactly as in 67.3. The displayed replay combines the separate executed checks. No numerical specialization Selmer computations, no full CI or independent human review. The target remains infinitely many negative signs of V on the negative-d_* arc, or the equivalent sufficient Selmer-dimension-one certificate there; arithmetic control of the new specialized classes is still required.


## 68. Specialized cubic-field descent: exact ramified valuation images and the unit/class-group kernel

Status: local valuation-image theorem for odd ramified twists of good reduction, specialization-specific separation of F, a, b and D populations, exact global valuation/class-group sequence and sufficient rank-one Selmer criterion derived. Symbolic identities, resultants and six local factorization examples actually executed PASS in container. No specialized class-group or full Selmer calculation, no infinitude assertion. Independent review pending. Main and PR83 unchanged.

### 68.1 Notation and disjoint moving supports

For a finite original parameter t=u/v in lowest terms, v>0, use a=v²-u², b=v²+u², N=144a-12uv,
    F=(bN³+4a³N-16uv a³)/64,
    D=u⁶-30u⁴v²-24u²v⁴-v⁶.
These are the homogeneous versions of section61 (F integral); distinguish this F of degree8 from the degree6 discriminant numerator denoted F in early sections. Then d_*=64F/(b a³), x_*=N/a. On the nP branch b is a square. The polynomial f_t(x) has discriminant 256 D/b³. The homogeneous a,b,D supports are disjoint at p>=5 (primitivity and evaluation at t=+/-1,+/-i); executed exact resultants of the univariate primitive degree8 F with D and a*b give
    Res(F,D)=2^8 3^42 767397887²,
    Res(F,a*b)=-2^8 3^6 5² 13.
No common root at infinity as a,b,D have leading coefficients units. On the section41 progression n=1 mod M, t=0 mod5,13,767397887; a,b,D are units at these primes (F can still be divisible by5, e.g. t=0). Thus all four populations a,b,D,F are pairwise disjoint at p>=5 on this progression. The twist d_* is locally square at 2 and3 by section41; E_t has good reduction at3. At p>=5 dividing D, d_* is a square unit by the nodal identity in section41. No full factorization assumption is used in these structural statements.

By section67, outside finitely many n, K=Q(theta) with f_t(theta)=0 is cubic and eta=d_*(x_*-theta) is a nonzero Selmer class. Write H=ker(N:K*/K*²->Q*/Q*²), and v(alpha)=(v_q(alpha) mod2)_q over all finite primes q of K (finite support). Norm square imposes sum_(q|p) f(q/p) v_q(alpha)=0 mod2 at every rational p. These valuations are intrinsic to K, independent of model scaling by a square in the Kummer map.

### 68.2 Exact local theorem: odd ramified twist of good reduction

Let p be odd, f a monic integral cubic separable modulo p, E:y²=f(x), V its twist by d with odd valuation. Choose representative d'=p times a unit in its squareclass. Let K_p=Q_p[x]/f, unramified etale cubic algebra, with residue degrees f_i, and let L_p be the image of the local 2-Kummer map for V inside the norm-square kernel. Then the valuation map
    L_p -> { (e_i) in F2^s : sum f_i e_i=0 }
is an isomorphism. In particular L_p intersects the all-even-valuation subspace trivially, not just in a subspace of small dimension. Proof: V has I0*; the group of local points reducing to the identity component is uniquely 2-divisible (formal group and additive residue group). The rational 2-torsion injects into the component group. The dimension of V(Q_p)/2 is dim V(Q_p)[2], since the quotient by the open 2-divisible subgroup is finite. For each rational root r_i of f, the associated 2-torsion point has Kummer coordinates d'(r_i-r_j) for j!=i, with the exceptional i-coordinate f'(r_i) up to square (standard torsion Kummer formula; d'^2 is a square). The former have odd valuation at all other factors and the latter even. For splitting type (3), there is no rational 2-torsion and L_p=0; for (1,2) the vector (0,1) spans the valuation kernel; for (1,1,1) the three complementary pairs span its two-dimensional kernel. Thus the torsion images supply the full valuation kernel and prove injectivity by dimension. They also specify the unit residues of each local class uniquely: use products of the displayed torsion Kummer classes. This proof is elementary and consistent with the known transversality of ramified-twist and good-reduction local Kummer images (Mazur-Rubin literature). For unramified twist of good reduction at odd p, all Kummer valuations are even, by good-reduction Kummer condition or integral separable cubic.

### 68.3 Apply at the moving supports

At p>=5 dividing F to odd order, a,b,D are units and f_t is integral separable, with the known simple rational residue root x_* mod p. Thus its splitting type is (1,2) or (1,1,1), determined by the sign of (D/p) because disc(f)=256D/b³ and b is a square. The dimensions of the valuation images are respectively1,2. The known eta has valuation vector the complement of its matched root x_*: d odd gives odd valuations at the other factors, and norm-square forces even valuation at the matched linear factor. By 68.2 eta equals the corresponding local torsion Kummer class. At a (1,2) prime this is the unique nonzero allowed local class. A new global class can still choose different subsets of such primes; this is NOT a global exclusion.

At p>=5 dividing a, write k=v_p(a). Then x_* has valuation -k and d has valuation -3k. If k is odd, use the ramified-twist model with d' of valuation1; the section has X=d' x_* of valuation1-k, which is zero or negative and hence reduces to the identity component of the additive fibre. Its local Kummer class is zero. The valuation image for all points is nevertheless dimension1 or2, by 68.2, since f_t mod p is x³-8B with B=+/-1 and splits according to (-3/p). These are moving directions which are absent in the known eta. On the nP branch 1-t=z is a square (the rational 2-isogeny descent, or the explicit J' projection); the denominator v is a square because z has square denominator. Thus v-u is square. For odd p, odd valuations of a can only arise from v+u (the t=-1 side). If k is even the twist is unramified and all local Kummer valuations even.

At p>=5 dividing b, write v_p(b)=2k. Here a,F are units and d has even valuation -2k. Substitute theta'=p^k theta, giving a good integral cubic with coefficient of x a unit and constant term of valuation k. V is locally a twist of this good model by d/p^k, of parity k. When k is even all Kummer valuations are even. When k is odd 68.2 applies, with residue cubic x(x²+c) for a nonzero c. The known point has good-model pre-twist x-coordinate p^k x_* reducing to the simple root 0 (x_* integral); its valuation vector is the complement of that root. The Kummer coordinate is unchanged modulo squares under this scaling: d'(p^k x_*-p^k theta) differs from eta by a square. Local image dimension is1 or2 according to splitting of x²+c. This population must be retained even though b itself is square.

At p>=5 dividing D, d is a square unit, and E_t has multiplicative reduction. The local cubic has a simple linear root and a quadratic double-root cluster. For an integral X, away from the cluster both its valuations are zero, except that approaching the simple root can give only an even valuation by the norm-square equation; approaching the cluster gives a unit at the simple factor. If X has negative valuation all the resulting squareclass valuations are even (v_p(X) even by the cubic equation). If v_p(D) is odd the quadratic cluster is a ramified quadratic field, residue degree1, so the norm condition forces its valuation parity to vanish. If v_p(D) is even the cluster is split or unramified quadratic; the valuation image has dimension at most1 (both split coordinates must have the same parity, or the unramified quadratic coordinate can be odd). No claim this upper bound is attained in every case. Thus odd discriminant valuations are removed from the moving valuation space; even ones remain, exactly the type of residual support encountered in the root-number work. At3 good reduction gives no odd valuation. At2, t in 512 Z2, the cubic after x=2r is r³+Ar-B. Its even Hensel root r0 satisfies v2(r0)=v2(B)>=10 (t=0 gives r0=0); the quadratic factor has discriminant -3r0²-4A, with /4 congruent -1 mod8. Hence local algebra Q2 x Q2(i) and the norm parity kernel has dimension1. Only a valuation upper bound at2, not a complete dyadic Kummer calculation.

These results give an explicitly bounded finite valuation image I=v(Sel2 V): it lies in the direct sum of the above norm-compatible spaces at odd F valuations, odd a valuations, b valuations congruent2 mod4, positive even D valuations, and the at-most-one-dimensional dyadic space. All other valuations vanish. In particular this decomposition does NOT say the valuation image is the entire direct sum. The local unit conditions and global reciprocity are essential.

### 68.4 Exact global valuation kernel and a test to remove it

Restrict to the negative real interval -101/100<t<-1 on the fixed progression. D<0 there, so K has signature (1,1). Define U=ker(v:H->direct sum F2). Every element of U has a principal fractional ideal equal to an ideal square. There is an exact sequence
    0 -> O_K^{*,N=1}/(O_K^{*,N=1})² -> U -> Cl(K)[2] -> 0.
Here the units have norm +1; they give a dimension-one vector space by Dirichlet, since the cubic has exactly one real place, torsion +/-1 and norm(-1)=-1. The map sends alpha with (alpha)=c² to [c]. Surjectivity follows by choosing a generator of an ideal square and changing its sign to positive norm if necessary (odd cubic degree). Thus dim U=1+r2 Cl(K). This is an everywhere-even-valuation squareclass group, not necessarily the group of everywhere-unramified quadratic extensions (dyadic condition can differ).

Let R be the odd ramified-good places identified in 68.3 (odd F, odd a and b valuation2 mod4). For a Selmer class with all valuations even, the local restriction at each p in R is ZERO by 68.2. Set Lambda:U -> direct sum_(p in R) K_p*/K_p*² to be the localization map. Then
    ker(v|Sel2 V) is contained in ker Lambda,
    dim ker(v|Sel2 V)<=1+r2 Cl(K)-rank Lambda.
In particular, if Cl(K) has odd order then U is generated by the norm-one fundamental unit class; one nonsquare localization of this class at any p in R eliminates the entire even-valuation Selmer kernel. This is a concrete certificate to test on a specialized field, not a claim it occurs infinitely often.

For any finite proposed valuation vector e=(e_q), let a(e)=product q^(e_q). The vector admits a global norm-square lift if and only if its norm parities hold and
    [a(e)]=0 in Cl(K)/2 Cl(K).
Necessity follows from (alpha)=a(e)c²; sufficiency follows by choosing c to make this ideal principal and changing sign of a generator to make its norm positive. Every lift differs from a chosen lift by U. Thus one can form an exact finite linear system: first impose the above class-group relations; then impose at p in R equality of the localized lift to the unique torsion product from 68.2 with vector e_p, and impose the remaining local Kummer conditions (including 2 and D-even). At good primes outside the support even valuations already suffice. The real norm-one condition on this complex cubic is automatic locally. This is more precise than an S-unit count. No such system has been solved on an infinite original subsequence.

Let I=v(Sel2 V) and U_S=Sel2 V intersect U. Exactly dim Sel2 V=dim I+dim U_S. If eta has nonzero valuation vector and one can show I=span(v(eta)) and Lambda injective (or simply U_S=0), then Sel2 V=span(eta) and W(V)=-1 by 2-parity with the known nontorsion section. By section41 this gives W(E_t)=+1 on the chosen negative arc. If eta instead lies in U, the sufficient conditions become I=0 and U_S=span(eta). Neither global image control nor uniform class-group control has been proved. The task under H^- is now exactly that at least one extra independent ramified vector or one extra even-valuation class must survive this system for every sufficiently large index on the negative arc. A generic function-field rank or a local dimension count does not exclude this.

### 68.5 Executed checks and scope

Python/SymPy actual calculations: symbolic disc(f)=256 D/b³ and d=64F/(ba³); integer resultant factorizations in 68.1; exact early nP parameters t=0,3/4,-40/9,-561/400; selected odd F-prime factorizations of the reduced f_t:
    t          p       x_* mod p     factor degrees
    0          17          8             1,1,1
    3/4        19          4             1,2
    3/4        1259        663           1,1,1
    3/4        3511        625           1,1,1
    -40/9      5           4             1,1,1
    -561/400   4073        1845          1,2
These are sanity examples, NOT samples of the prescribed progression (except n=1), and do not establish specialized Selmer ranks. For each, F had valuation1, the known residue root was verified and the reduced cubic was squarefree. Reproducible exact check:
~~~python
import sympy as s
x,t=s.symbols('x t');a=1-t*t;b=1+t*t;N=144*a-12*t
F=s.Poly((b*N**3+4*a**3*N-16*t*a**3)/64,t)
D=t**6-30*t**4-24*t*t-1
f=x**3+4*a/b*x-16*t/b
assert s.cancel(s.discriminant(f,x)-256*D/b**3)==0
assert s.cancel(f.subs(x,N/a)-64*F.as_expr()/(b*a**3))==0
print(s.factorint(s.resultant(F,D,t)),s.factorint(s.resultant(F,a*b,t)))
for u,v,p in [(0,1,17),(3,4,19),(3,4,1259),(3,4,3511),(-40,9,5),(-561,400,4073)]:
    aa=v*v-u*u;bb=v*v+u*u;nn=144*aa-12*u*v
    ff=(bb*nn**3+4*aa**3*nn-16*u*v*aa**3)//64
    assert ff%p==0 and (ff//p)%p!=0
    g=s.Poly(x**3+4*aa*pow(bb,-1,p)*x-16*u*v*pow(bb,-1,p),x,modulus=p)
    r=nn*pow(aa,-1,p)%p
    assert g.eval(r)%p==0 and s.gcd(g,g.diff()).degree()==0
    print(u,v,p,r,sorted(q.degree() for q,e in s.factor_list(g)[1]))
~~~
Literature context (web search abstracts/snippets, no full PDF analysis): Schaefer, How to do a p-descent on an elliptic curve, https://eref.uni-bayreuth.de/id/eprint/6228/; Klagsbrun-Mazur-Rubin, Disparity in Selmer ranks of quadratic twists of elliptic curves, https://annals.math.princeton.edu/2013/178-1/p05. Fixed-curve twist distribution results do not give a rank-one Selmer density on our thin varying-cubic-field orbit. Next target is the rank of the finite valuation/unit localization system, especially whether the shared F-prime class eta is the only globally compatible nonzero valuation vector on infinitely many negative-arc indices. No Magma specialized descent or class group run, full CI, or independent review. H remains open.


## 69. Cross-family Hilbert reciprocity: explicit global valuation row and an infinite partially split prime certificate

Status: necessary global compatibility equation on the ramified valuation image of section68, and a nonzero-row certificate on an explicit infinite original subprogression. Exact modular orbit and polynomial arithmetic actually executed. The equation is independent of the choice of everywhere-even-valuation lift; it does not prove that the surviving valuation image has dimension one or that the even-valuation kernel vanishes. H remains open. Independent review pending. Main and PR83 unchanged.

### 69.1 Use the original section as a second global test class

Retain notation of section68: a=v²-u², b=v²+u² (square on nP), N=144a-12uv, F=(bN³+4a³N-16uv a³)/64, D=u⁶-30u⁴v²-24u²v⁴-v⁶, d=64F/(ba³), xs=N/a. V:d y²=f_t(x). Work on the fixed n=1 mod M progression (M=13814060544), away from the finite exceptional specializations of section67, and within the negative arc -101/100<t<-1 so K=Q(theta) is a complex cubic. The original section x=2 has Kummer squareclass beta=2-theta, norm f_t(2)=16(1-t)/(1+t²) a rational square. It belongs to Sel2(E_t) under the common 2-torsion identification. The known V class is eta=d(xs-theta).

For any alpha in Sel2(V), Hilbert reciprocity in K gives product over all places q of K of (alpha,beta)_q=1. On the norm-square kernel of the cubic algebra the product of Hilbert symbols over q|p is the local Tate pairing (identify E[2] with kernel of product on the three copies of mu2; the Weil pairing is the restriction of the coordinatewise dot product in additive F2 notation). Each local Kummer image is isotropic for this pairing. Thus any p at which the two local Kummer images coincide contributes 1. In particular this includes 2,3 and p|D, where d is locally square, and ordinary odd good places with an unramified twist (both Kummer images are the unramified subgroup). At the real place both norm-square restrictions are trivial because K has signature (1,1). Standard local Tate isotropy reference: Hasse principle for Kummer varieties in the case of generic 2-torsion, https://londmathsoc.onlinelibrary.wiley.com/doi/10.1112/plms.70066 (web search excerpt verified, not a full article reading).

### 69.2 Explicit coefficient at each type of moving prime

For each finite prime q of K set e_q=v_q(alpha) mod2. Write chi_q(c) for the quadratic character of a residue unit. At p>=5 dividing F to odd order, E has good reduction, so beta has even valuations. Let b_q be the quadratic character of its unit part (remove an even uniformizer power before reducing; independent of uniformizer). Then the local product is
    H_p(alpha,beta)=product_(q|p) b_q^(e_q).
This follows from the odd-residue-characteristic Hilbert symbol formula. For a local vector given by the torsion class at a rational root r, its complement vector has H_p=b_qr by the norm-square condition on beta. In particular at a partially split F-prime, the unique nonzero vector e=(0,1) has H_p=b_qr, r=xs mod p. When 2-r is nonzero modulo p, b_qr=( (2-r)/p ). If 2-r=0 one must use the normalized unit character, not a zero Legendre symbol; possible at denominator primes (e.g. p71) so do not omit this qualification. At completely split primes all three coefficients b_q are given by the same normalized rule. A nontrivial character vector gives one nonzero linear functional on the two-dimensional local valuation space.

At p>=5 dividing a to odd order, only t=-1 side is possible on nP (1-t and v squares). The original curve has good reduction and residue cubic x³+8. If p=2 mod3 the roots form type(1,2), beta is locally square: at the simple root -2 beta=4, and at the quadratic pair its residue norm is4. Thus H_p=1. If p=1 mod3, the three roots are -2,-2zeta,-2zeta². The characters of 2-r are 1,(-2/p),(-2/p) since zeta is a cube root of unity and a square. Norm-compatible valuations have even total parity. Therefore H_p=(-2/p)^(e_{-2}). The known eta has zero local Kummer class at these a-primes by section68.

At p>=5 with v_p(b)=2k and k odd, let c=sqrt(b) in Z and take the common good model by scaling roots theta'=c theta. Its polynomial is x³+4a x-16uv c. The original E and V are both ramified twists of that good model, with twist ratio d of even valuation. Their distinguished original and modified sections have good-model x-coordinates 2c and c xs, reducing to the simple root0. Thus beta is the torsion Kummer class associated to root0 for the original ramified twist, by section68. The analogous V local torsion class has the same valuation vector (complement of 0), and differs from beta by the squareclass of d on the other factors, and no change at the 0 factor (torsion Kummer formula). Since V local Kummer classes are isotropic, the desired pairing is with that difference. The norm-square valuation relation gives the exact expression
    H_p=( (9a-uv)/p )^(e_0).
Indeed b*d mod p =4a xs-16uv=64(9a-uv), b is a rational square, and the displayed residue is a unit on the fixed progression by the disjointness checks of section68. The quadratic character of a base-field unit in a residue extension of degree f is its base-field character to the power f. Therefore sum of f_i e_i over the complement of 0 equals e_0 mod2. At a partially split b-prime e_0=0, so H_p=1 automatically. If k even both twists have good reduction and no contribution. The known eta also has e_0=0.

Assemble all contributions:
    product_(p>=5, v_p(F) odd) product_(q|p) b_q^(e_q)
    * product_(p>=5, v_p(a) odd, p=1 mod3) (-2/p)^(e_{-2})
    * product_(p>=5, v_p(b)=2 mod4) ( (9a-uv)/p )^(e_0)
    = 1.
Only positive valuations of the indicated integers are included. This is a linear equation over F2 on the allowed valuation space, independent of the even-valuation lift chosen. At p|D the pairing is trivial even when the local valuation image is nonzero. All local differences have been accounted for under the fixed progression conditions. No claim that this single equation suffices for global Selmer membership.

### 69.3 Specialization to eta: exact product law at odd F-primes

For alpha=eta, the a-prime contribution is trivial, the b-prime contribution is trivial, and the F-prime valuation vector is the complement of the matched root xs. Therefore the preceding row gives
    product_(p>=5, v_p(F) odd) b_(q_xs) = 1.
When 2-xs is a unit use b_(q_xs)=( (2-xs)/p ); otherwise use its normalized unit character as in 69.2. In particular the number of negative matched-root characters at the odd F-valuation primes is even. This is a derived reciprocity law, not an independence assumption. It also shows why this row cannot eliminate the known section. It does not assert that other vectors in its kernel are valid Selmer classes.

### 69.4 Nonzero-row certificate on an infinite subprogression

Actually executed exact rational addition on J and modular point enumeration gave:
    p=109, ord_p(P)=52,
    [5]P=(88,72) mod109,
    [13]P=(26,97) mod109, [26]P=(34,0) mod109, [52]P=O.
The exact rational fifth parameter is t5=34440/34969. For this parameter F mod109²=6431=59*109, so v_109(F)=1. Mod109 t=22, xs=87, and the reduced original cubic is
    x³+54x-45=(x+22)(x²-22x-7) mod109,
with irreducible quadratic. The character ( (2-87)/109 )=-1. In good reduction, [109*52]P is in formal depth at least2, so t_n congruent t5 mod109² for all n=5 mod5668, with denominators units. Thus v_109(F)=1, splitting type(1,2), and the negative coefficient persist on that residue class. Chinese remaindering with n=1 mod M gives
    n=12184001399809 mod19574523790848.
The class is nonempty, and real elliptic equidistribution on it gives infinitely many indices on the specified negative arc. On every such index the 109-coordinate has coefficient 1 in the F2 reciprocity row. Hence the ambient local valuation space of section68 has a proper hyperplane containing the global image. In particular the vector supported ONLY at109 with its unique nonzero partially split coordinate is impossible, even allowing arbitrary everywhere-even-valuation lifts. The known eta has e_109=1, so its other moving F-prime contributions must compensate it. It follows that at least one OTHER odd F-prime with negative matched-root character exists at every such index. This is a forced simultaneous prime-support statement without factoring these enormous orbit terms, not a bound on the total support or a second independent class. It does not show that the corresponding single-prime vector satisfies the ideal-class condition before reciprocity; the proper hyperplane is a restriction of the ambient space, not a certified rank drop after all other global conditions.

Executed scan of p<2500 located the candidate109 and exact replay verified all the preceding certificate data. Minimal reproducible check:
~~~python
import sympy as s
from fractions import Fraction as Q
from sympy.ntheory.modular import solve_congruence
P=(Q(1),Q(1)); S=P
for n in range(2,6):
    x,y=S;X,Y=P
    m=(3*x*x-4*x+2)/(2*y) if x==X else (Y-y)/(X-x)
    z=m*m+2-x-X; S=(z,m*(x-z)-y)
t=1-S[0];u,v=t.numerator,t.denominator
a=v*v-u*u;b=v*v+u*u;N=144*a-12*u*v
F=(b*N**3+4*a**3*N-16*u*v*a**3)//64
p=109;x=s.symbols('x')
assert t==Q(34440,34969) and F%(p*p)==6431
assert N*pow(a,-1,p)%p==87
g=s.Poly(x**3+4*a*pow(b,-1,p)*x-16*u*v*pow(b,-1,p),x,modulus=p)
assert sorted(q.degree() for q,e in s.factor_list(g)[1])==[1,2]
assert s.legendre_symbol(2-87,p)==-1
assert solve_congruence((1,13814060544),(5,52*109))==(12184001399809,19574523790848)
~~~
In addition to this replay, modular enumeration gave exact order52 with proper divisor checks as above. No specialized number-field Selmer/class group computations, no full CI or independent review.

### 69.5 Next target and limitation

Every class in Sel2(E_t), not just beta, can supply a similar reciprocity row; use the local pairing on L_V modulo L_E intersect L_V. It is legitimate to test all such rows, but their independence requires proof (generic rank1 gives only the known beta, not an unbounded supply). The global row derived here shows nonlocal coupling and produces a concrete forced companion-prime law. It does not establish that only eta survives: increasing moving support may leave a large hyperplane, and the cubic class-group and remaining local conditions are still essential. For H one would need rank control of the full reciprocity/localization system or another mechanism proving Sel2(V)=<eta> infinitely often. Avoid claiming that the single nonzero row eliminates the second Selmer class.


## 70. Arbitrary-coordinate reciprocity detectors, the new-prime compensation obstruction, and exact two-Selmer comparison

Status: local detection theorem and new-prime compensation theorem proved, with actual finite-field exhaustive checks through31 and the accessible109 certificate checked. Exact local comparison defect and Poitou–Tate reduction of the remaining rank problem derived. No new specialized Selmer group or class-group calculation; no uniform control of new-prime contributions or infinitude result. H remains open. Independent review pending. Main and PR83 unchanged.

### 70.1 Arbitrary-coordinate detectors

Fix a smooth rational specialization on the progression and negative arc of sections68–69, outside the finite exceptions, and use K=Q(theta), f=f_t, d=d_*, V:d y²=f(x), eta=d(xs-theta). For any rational X with f(X)!=0, beta_X=f(X)(X-theta) lies in the common norm-square kernel, because its norm is f(X)^4. It is the Kummer class of (X,1) on the twist f(X)y²=f(x), NOT generally a class in Sel2(E_t) or Sel2(V). For X=xs it is eta; for X=2 it equals beta of section69 because f(2) is square. For every alpha in Sel2(V), Hilbert reciprocity gives product_q (alpha,beta_X)_q=1.

Let p>=5 be a ramified-good place of V (with respect to the common good integral cubic after any necessary coordinate scaling). Work in those good-model coordinates; the class beta_X is invariant under rational rescaling x'=c*x, f'=c³*f, since f'(X')(X'-theta')=c^4*f(X)(X-theta). At an odd p with f(X) a unit, beta_X is unramified and pairing with the local V class depends only on its valuation vector e. For splitting type(1,2), write f(x)=(x-r)g(x) mod p with g irreducible quadratic. The unique nonzero valuation vector (0,1) has pairing coefficient chi_p(g(X)) for X!=r mod p, by norm-square and the simple-root coordinate. A monic nondegenerate quadratic has character sum -1, so for irreducible g the positive and negative counts on F_p are (p-1)/2 and (p+1)/2; both remain positive after excluding r for p>=5. For splitting type(1,1,1) and nonzero vector e with two ones at roots r_i,r_j, the coefficient is chi_p((X-r_i)(X-r_j)) when X avoids all three roots. This split quadratic has (p-1)/2 negative values before exclusion of the third root, so at least (p-3)/2 remain. Thus for each nonzero local valuation vector there is a test X with f(X) a unit and nontrivial pairing. Equivalently the F2-linear span of these test functionals is the full dual of the local valuation space (annihilator zero). This assertion is about span, not that one single coordinate X realizes every functional. An inert prime has zero valuation space.

For p109 of section69 (f=x³+54x-45, r=87, g=x²-22x-7 mod109), actual exhaustive evaluation of f(X)(X-r) gave 55 negative and53 positive values among108 admissible residues; X=2 negative, X=0 positive. Also tested all triples of distinct roots and all three nonzero vectors at every prime 5<=p<=31, with no failures. Actual Python:
~~~python
import sympy as s
from itertools import combinations
p=109;r=87
f=lambda x:(x**3+54*x-45)%p
xs=[x for x in range(p) if f(x)]
neg=[x for x in xs if s.legendre_symbol(f(x)*(x-r)%p,p)==-1]
pos=[x for x in xs if s.legendre_symbol(f(x)*(x-r)%p,p)==1]
assert len(neg)==55 and len(pos)==53 and 2 in neg and 0 in pos
for p in list(s.primerange(5,32)):
    chi=[int(s.legendre_symbol(i,p)) for i in range(p)]
    for roots in combinations(range(p),3):
        for i,j in combinations(roots,2):
            assert any(chi[((x-i)*(x-j))%p]==-1 for x in range(p) if x not in roots)
print('PASS')
~~~
The character sum proof, not the finite enumeration, supplies the all-p theorem.

### 70.2 Local row independence does NOT give global homogeneous row independence

By weak approximation on Q we can choose a rational X with the selected residue at any target p, and sufficiently close to xs at all other primes in a prescribed finite set S, including 2,3, the bad primes of the original E and V, all poles of xs, and any additional primes to exclude. At primes where X is close to xs, beta_X=eta in the local squareclass algebra (nonzero entries of eta and local squareclasses are open). At target p we may use the good-coordinate scaling as above. We may take X in Z[S^-1], using denominator supported on S and CRT for numerators; choose denominators to meet the local approximations, and avoid the finitely many roots f(X)=0. Thus on the finite old support these test functionals, in span, independently detect each moving valuation direction, with pairing zero at all other prescribed places. At a complex cubic real place the norm-square kernel is trivial locally.

However beta_X need not be unramified outside S. At any q outside S, both E,V have good reduction, alpha has even valuations, X is integral, and f is integral separable mod q. If v_q(f(X)) even, beta_X has all even valuations by separability and the norm-square relation, and the pairing is trivial. If v_q(f(X)) odd, f has a distinguished simple residue root X, beta_X is the torsion Kummer class at this root for the odd ramified twist, by section68; its valuation vector is the complement of the distinguished root. The local pairing is then the quadratic character of the normalized unit of alpha at the matched degree-one prime of K. This proves the exact compensation statement: for any alpha in Sel2(V) having a nonzero valuation vector at a ramified-good p, choose X as above detecting it and matching eta at S minus p. There MUST be some q outside S where v_q(f(X)) is odd and alpha is nonsquare at the distinguished residue root X. Indeed the finite old product is -1 and Hilbert reciprocity forces the outside product to be -1. Enlarge S by all previously found q and repeat. Therefore for this fixed specialization and fixed alpha there are infinitely many distinct possible companion primes, realized through varying coordinates X. This does not say that a fixed X has infinitely many prime factors, nor force an infinite family of original n. No independence or prime-value conjecture is needed for this necessity statement.

In particular an arbitrary-coordinate test introduces additional unknown evaluations of alpha at new primes. Treating the local detector rows as homogeneous equations in the old valuation variables would incorrectly force eta itself to vanish (eta has the nonzero109 vector on the progression of section69). The new-prime terms are essential. This identifies a concrete obstruction to the proposed independent-row method, not a proof that all reciprocity methods are impossible.

### 70.3 Exact local comparison defect for the ORIGINAL and modified families

Let A_p and B_p be the local Kummer subspaces for E_t and V in the common H^1(Q_p,E[2]); write C_p=A_p intersect B_p. Set delta_p=dim(A_p/C_p)=dim(B_p/C_p), equal because both are self-dual under the local Tate pairing. At all places with identical conditions delta_p=0. Use section68 and the common good model at b:
* At p>=5 with v_p(F) odd or v_p(a) odd, the original has good reduction and V an odd ramified twist. A_p is the unramified norm-square space, and B_p projects isomorphically to the valuation space. They are transverse, so delta_p=1 for type(1,2),2 for type(1,1,1). Here there is always a simple linear residue root. For even valuations the local spaces coincide.
* At p>=5 with v_p(b)=2k, k even, both have good reduction after square scaling, so delta_p=0. For k odd, both are ramified twists of the same good integral model with twist ratio d a base-field unit squareclass. If d is locally square they coincide. Otherwise, compare their torsion Kummer generators as in section68: the difference on the factors complementary to the chosen root is the nonsquare base unit, and it is zero on the chosen factor. For type(1,2) that unit is square in the quadratic residue field, so the two lines coincide, delta_p=0. For type(1,1,1) the difference on any common valuation vector e is the nonsquare-unit vector with coordinates e; it is nonzero for every e!=0. Since both local spaces project isomorphically to the valuation space, their intersection is zero, delta_p=2. By section69 the character of the unit ratio is ((9a-uv)/p). Thus delta_p=2 precisely in the completely split, nonsquare-ratio case with k odd.
* At p|D, and at2,3 the twist is locally square on our fixed progression; delta_p=0. At the real place on the negative arc the common cohomology space is trivial, so delta_infty=0. All other odd places are unramified twists of good reduction and delta_p=0.

Hence delta=sum_p delta_p is an exact computable sum, using only the indicated prime populations; the even-D population does not enter the comparison defect, though it still matters for the common Selmer condition.

### 70.4 Global duality reduces the rank-one target to a precise projection deficiency

Define S_- and S_+ to be the Selmer structures given by C_p and A_p+B_p respectively, at all places. Write S_E=Sel2(E), S_V=Sel2(V), c=dim S_-, and delta as above. Then S_-=S_E intersect S_V. Local Tate duality gives C_p^perp=A_p+B_p. The quotient W=direct sum_p (A_p+B_p)/C_p is nondegenerate of dimension2delta, decomposed into the two complementary isotropic spaces A=direct sum A_p/C_p, B=direct sum B_p/C_p. Global duality (Poitou–Tate / Greenberg–Wiles dimension formula for dual Selmer structures) gives dim S_+-dim S_-=delta, and global reciprocity makes the localization image G of S_+/S_- isotropic, hence self-annihilating of dimension delta in W. This also follows directly from the usual self-duality of the image in the restricted local cohomology quotient. References consulted in web search: Mazur–Rubin, Ranks of twists of elliptic curves and Hilbert's tenth problem, Invent Math181 (2010), 541–575, https://link.springer.com/article/10.1007/s00222-010-0252-0 ; On 2-Selmer groups of twists after quadratic extension, https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/jlms.12533 (Greenberg–Wiles duality). No PDF analysis.

In this notation
    dim S_E = c+dim(G intersect A),
    dim S_V = c+dim(G intersect B)
            = c+delta-rank(pr_A|G),
where pr_A is projection parallel to B. Consequently
    dim S_E+dim S_V <= 2c+delta.
These are exact for each specialization. On the infinite subprogression of section69 the known beta and eta have nonzero localization in A and B respectively at109 (the negative pairing proves this); hence G intersects each of A,B nontrivially. In particular dim(G intersect B)>=1 and rank(pr_A|G)<=delta-1. The target dim S_V=1 on this subprogression is now EXACTLY
    c=0 AND rank(pr_A|G)=delta-1.
If H^- holds then on the negative arc dim S_V>=2 by section67, so necessarily c>=1 or rank(pr_A|G)<=delta-2. This is an explicit alternative: a common Selmer class, or an extra projection deficiency. Neither is excluded by the generic rank-one certificates. Note c is NOT just the everywhere-even-valuation kernel of section68, since common conditions at b and D may allow some odd valuations. Nor can the relaxed global G be replaced by the full local direct sum W. The duality formula supplies its dimension but not its position. A useful concrete next step is to control S_- and the projection rank, e.g. by solving the specialized cubic-field localization system of section68 with the additional common local restrictions. No specialized Magma calculation or theorem forcing these conditions infinitely often; no full CI or independent review. H remains open.


## 71. Transfer of original disjointness laws to synchronized reflection, and the new twist-support collision law

Status: deductions from canonical paper F.25 and F.57, section41 local identity, and new exact geometric fixed-gap theorem for the degree-eight twist numerator. Executed resultant/norm and modular collision checks PASS. Strict consecutive disjointness fails for the new twist-prime population on the full nP orbit. No uniform gap bound or H conclusion. Independent review pending. Main and PR83 unchanged.

### 71.1 What transfers unchanged

Consulted canonical paper main F.25 and F.57(a,e,f,g). For synchronized reflected parameters s_n=-t_n, D(s_n)=D(t_n) since D=t^6-30t^4-24t²-1 is even. All arithmetic assertions about the homogeneous degree-six discriminant numerator alone, including F.25 exact coprimality between nP and nP+T branches, fixed-gap resultant bounds and finite exceptional prime sets, transfer unchanged for both reflected branches. No assertion that the reflected parameters lie on the original C2 over Q. The modified reflected family V=E_-t^(-d_*) has the same multiplicative discriminant support on section41 progression: at p>=5 dividing D the square-unit identity for d_* makes V locally isomorphic to E_t. Thus eligibility, as the sign of the original multiplicative root factor, is unchanged there for V. The original discriminant-prime disjointness laws apply verbatim on that progression, including every original fixed-gap theorem whenever both indices lie on the progression. For the untwisted E_-t, the eligibility character is multiplied by (-1/p). F.57(a) gives only four possible consecutive common discriminant primes 7,103,113,13085561; the first three are inaccessible on either branch, and the last is ineligible at both ends of each actual collision. Since 13085561=1 mod4, reflection does not change this. Consecutive qualifying sets for the untwisted synchronized reflection are therefore disjoint as well. Other precise gap-specific eligibility exclusions involving p=3 mod4 require rechecking; finite-exception bounds on underlying support transfer regardless. This relies on the archived F.25/F.57 certificates, not a repeat of their full orbit computations. The new twist family is not asserted to have identical total bad-prime support.

### 71.2 Fixed-gap geometry for the new degree-eight support

Use F=(bN³+4a³N-16ta³)/64, a=1-t²,b=1+t²,N=144a-12t, as section68. Let Z_F and Z_D be the geometric point sets on J above the roots of F and D. Both are single rational Galois orbits, with respective sizes16 and12. Indeed the polynomials are irreducible and squarefree over Q, coprime to h=(1-t)(1+t²), and h is nonsquare in their root fields. Executed exact norm computations using the leading coefficient:
    Norm_(Q[t]/D)(h)=-3456,
    Norm_(Q[t]/F)(h)=41600/3759303514149
                    =2^7*5²*13/(3³*71³*73³).
Both are nonsquares. In particular the F-point set is one orbit, not two orbits of size8. For any nonzero integer k, Z_F intersect (Z_F-kP) is Galois stable; if nonempty, transitivity makes the finite sets equal. Translation by the infinite-order point kP cannot preserve a finite set. Thus they are disjoint. For mixed F and D, Z_F intersect (Z_D-kP) is empty for EVERY integer k, including zero, because both are transitive Galois sets of different sizes and a nonempty intersection would be both full sets. The same proof applies to translation by kP+T for mixed supports. For same-F translation by nonzero kP+T it also works for k!=0; translation by T alone is finite-order and needs a separate test. Pullback via J'->J preserves disjointness for the synchronized translation by kR since the maps commute. This proves fixed-gap finite exceptional-prime overlap for F/F and F/D by reduction of disjoint finite subschemes of the proper integral elliptic curve outside finitely many primes (or exact addition correspondences/resultants). Homogeneous numerator evaluation at O is treated via the point at infinity of P1; for p dividing leading coefficient of F, include these finitely many primes in the exception set. For each fixed k, outside the finite exceptional set the supports are disjoint on the original orbit and its isogenous parameterization. No uniform exception set in k claimed. On the fixed section41 progression use k=M*j for a fixed gap j in the progression counter; the theorem applies, but the exceptional sets may be enormous.

Actually executed exact gap1 resultants via Psi(t,u)=t²u²-2tu+4(t+u)-3:
    Res_t(F(t),Res_u(Psi(t,u),F(u))) is nonzero, negative, 175 digits;
    Res_t(F(t),Res_u(Psi(t,u),D(u))) is nonzero, negative, 97 digits.
The reverse mixed resultant is the same. Partial factorization with SymPy factorint limit10000 yielded known factors 2^28*3^35*17*73*379*35899 for first, and 2^10*3^30*173*1362995393 for second. Remaining cofactors NOT certified prime or fully factored. These resultants are reproducible with section71.4 code. They bound common prime powers at integral t-values by Bezout, subject to the usual denominator issues and exact unscaled equations. Not necessary to factor these integers to prove finite exceptions.

### 71.3 Counterexample to transferring strict consecutive disjointness to the new twist support

A direct modular orbit walk at p=379 gives ord(P)=189, n=94 and95 have t=260 mod379 and F(t)=0 mod379. The odd valuation matters for the ramified twist. Executed repeated exact group addition modulo379² (denominators in the steps are invertible) gives:
    n    point (z,v) mod379²     t mod379²  F(t) mod379²
    94   (112304,78072)             31338        280*379
    95   (33851,78076)             109791        113*379
At both indices a=242,b=139,D=17 mod379; all units. Thus v_379(F(t_n))=1 at both indices, so v_379(d_*)=1 and V is the odd ramified twist of good reduction at 379. The same holds for homogeneous F because v_n is a unit. In particular its new bad-prime supports, even restricted to odd twist valuations with nontrivial good-reduction twist sign (-1/379)=-1, are not strictly disjoint at consecutive n on the full nP orbit. This counterexample is NOT on the fixed section41 progression (gcd(M,189)=27 and 94,95 are not 1 mod27); it cannot be used to disprove any specific disjointness statement about consecutive terms of that much sparser progression. Also executed small-factor scans at p17,73,379,35899,173: at73 on the T-branch F/F hit pair7,8 mod15; at35899 on the T-branch F/F hit pair3011,3012 mod6023; at173 on T-branch mixed hits41,42 and54,55 mod96. These last examples are mod-p support checks only, not exact odd-valuation certificates.

### 71.4 Reproducible checks

Actually executed Python/SymPy exact irreducibility, squarefreeness, norm, resultants and modular collision arithmetic:
~~~python
import sympy as s
t,u=s.symbols('t u')
a=1-t*t;b=1+t*t;N=144*a-12*t
F=s.Poly((b*N**3+4*a**3*N-16*t*a**3)/64,t)
D=s.Poly(t**6-30*t**4-24*t*t-1,t)
h=(1-t)*b
for g in [D,F]:
    assert g.is_irreducible and s.gcd(g,g.diff()).degree()==0
    print(g.degree(),s.resultant(g,h,t)/g.LC()**3)
psi=t*t*u*u-2*t*u+4*(t+u)-3
for G,H in [(F,F),(F,D)]:
    R=s.resultant(G,s.resultant(psi,H.as_expr().subs(t,u),u),t)
    print(G.degree(),H.degree(),R)
    assert R!=0
p=379;m=p*p;P=(1,1);Q=P
for n in range(1,96):
    if n in (94,95):
        T=(1-Q[0])%m
        aa=1-T*T;bb=1+T*T;nn=144*aa-12*T
        ff=((bb*nn**3+4*aa**3*nn-16*T*aa**3)*pow(64,-1,m))%m
        assert ff%p==0 and ff!=0
        assert (aa%p,bb%p,D.eval(T)%p)==(242,139,17)
        print(n,Q,T,ff)
    x,y=Q;X,Y=P
    lam=((3*x*x-4*x+2)*pow(2*y,-1,m) if Q==P
         else (Y-y)*pow(X-x,-1,m))%m
    z=(lam*lam+2-x-X)%m;Q=(z,(lam*(x-z)-y)%m)
~~~
Separate exact walk over F379 verified order189 and the indicated consecutive hits. No new full Magma computation or independent review.

### 71.5 Field-disjointness interpretation and limitation

If by disjointness one means the original auxiliary Kummer division-field laws rather than the shifted prime-support laws, distinguish the base from the modified elliptic family. For any odd m, the rational degree-two isogeny phi:J'->J with phi(R)=P induces bijections on m-torsion and on the m-division fibres of R and P, equivariant for Gal(Qbar/Q) (kernel order2 is coprime to m; dual isogeny and Bezout give inverse on torsion, and the marked fibres have the same degree). Thus the fields Q(J'[m],[m]^-1 R) and Q(J[m],[m]^-1 P) are equal for odd m, and original P-only odd-level disjointness statements with the SAME other field transfer exactly. This does not automatically transfer dyadic disjointness or joint division-field disjointness for new marked target points, which require their own field comparisons. Nor are the original and reflected fibre 2-division fields disjoint from each other: they are identical under quadratic twisting. The new F support defines additional targets, not present in the old signed sextic field, and no disjointness of their Galois splitting fields with the old Kummer tower is claimed. The fixed-gap support theorem above is not statistical independence of root numbers and does not solve H.


## 72. From fixed-gap support separation to joint specialized Selmer-field disjointness and a Frobenius exclusion for common classes

Status: new unconditional fixed-window squareclass independence, joint linear disjointness of the specialized 2-descent fields, independence of the actual quadratic twists from these fields, and exact Frobenius restrictions imposed by the common Selmer space. No effective bound on exceptional indices, no Selmer density or H conclusion. Executed independent polynomial checks PASS. Independent review pending. Main and PR83 unchanged.

### 72.1 Private odd-valuation primes in any fixed window

Use notation of section71, evaluating rational functions on J=C2 at [n]P. Fix distinct integer shifts k_1,...,k_r, independent of n, taking n sufficiently positive. Homogeneous D and F have even degrees, hence their values and their rational-function evaluations at t have the same squareclasses. By F.57(g) and section71.2 there is a fixed finite prime set S outside which all 2r supports of D(t_(n+k_i)) and F(t_(n+k_i)) are pairwise disjoint. Include 2,3, leading coefficient primes and bad reduction of the finite geometric subschemes and their translates. Rational-function poles have even valuation (or equivalently use the homogeneous forms); only the odd support is needed.

For every rational nonzero constant c, the smooth projective normalization of w²=cD(t) over J is geometrically connected with exactly12 branch points, since the six simple roots of D are disjoint from the branch locus of J->P1 and poles have even order. Riemann-Hurwitz gives genus7. Likewise w²=cF(t) has 16 branch points and genus9. By Faltings, each fixed rational squareclass of either value occurs at only finitely many rational points of J, hence finitely many positive orbit indices (ignore poles and zeros). In particular there are only finitely many indices for which the odd valuation support is contained in any given finite set S, as there are only finitely many such rational squareclasses. It follows that for all sufficiently large n, EACH of the 2r values has a private odd-valuation prime outside S, with zero valuation in every other homogeneous value of this list. Consequently
    dim_F2 span{ [D(t_(n+k_i))], [F(t_(n+k_i))] : 1<=i<=r } = 2r.
This is an eventual assertion in a FIXED window, not a uniform statement in growing r or gaps. The threshold is ineffective in this proof.

A similar strengthened statement applies to d_i=d_*(t_(n+k_i)), whose squareclass is F_i*a_i on the nP branch, since b_i is square. The supports of a=1-t² and b=1+t² on J have Galois orbits of sizes at most2: t=1 is T; t=-1 gives (2,+/-2); t=+/-i gives the other two 2-torsion points. Neither their rational translates nor the rational pole O can meet the transitive 16-point set Z_F. By reducing these disjoint sets, after enlarging S for the finitely many fixed differences of shifts, each private odd F_i prime can be chosen outside every a_j,b_j support and every D_j support. Therefore the 2r classes [D_i],[d_i] are also independent: use the private F_i primes first to eliminate all d_i coefficients, then the private D_i primes. No requirement that all indices in the block are on the section41 progression for this field statement; to use the special local comparison conditions of sections68-70, choose shifts congruent mod M and n in the appropriate progression.

Independent container checks executed this turn:
~~~python
import sympy as s
x,t=s.symbols('x t')
a=1-t*t;b=1+t*t;N=144*a-12*t;h=(1-t)*b
F=s.Poly((b*N**3+4*a**3*N-16*t*a**3)/64,t)
D=s.Poly(t**6-30*t**4-24*t*t-1,t)
f=x**3+4*a/b*x-16*t/b
assert s.cancel(s.discriminant(f,x)-256*D.as_expr()/b**3)==0
for g in (D,F):
    assert g.is_irreducible and s.gcd(g,g.diff()).degree()==0
    assert s.gcd(g,s.Poly(a*b,t)).degree()==0
    print(g.degree(),s.resultant(g,h,t)/g.LC()**3,g.LC())
~~~
Output: degree6, norm h=-3456, LC=1; degree8, norm h=41600/3759303514149, LC=-46647. PASS. The all-window result follows from the proof, not an orbit scan.

### 72.2 All specialized Selmer fields in the window are jointly linearly disjoint

For each large index i in the fixed window, the cubic f_t(X) is irreducible over Q by section67.2, and its discriminant squareclass is [D_i] since b_i is a square. By 72.1 it is nonsquare. Thus its splitting field L_i has Galois group S3, with unique quadratic subfield Q(sqrt(D_i)).

For a fixed such specialization let U_i be ANY finite-dimensional subspace of the common norm-square kernel H_i=ker(N:K_i*/K_i*² -> Q*/Q*²), including the sum of the full two Selmer groups, or the common Selmer space alone. Here K_i=Q(theta_i). Define M_i by adjoining to L_i square roots of all three conjugates of a set of representatives of a basis of U_i. This definition does not depend on the representatives. M_i is Galois over Q. Its kernel over L_i is an elementary abelian 2-group, equivariantly embedded in a direct sum of the two-dimensional sum-zero sign modules over F2 (the product of the three conjugates of each norm-square class is square in Q). An element of order3 in S3 acts without nonzero fixed vectors on these modules, and hence on the kernel. In particular every homomorphism Gal(M_i/Q)->C2 kills the kernel: conjugation invariance and the invertibility of g-1 on the kernel force this. The group is solvable (2-group by S3), and its unique quadratic subfield is Q(sqrt(D_i)), independently of U_i and its dimension. For U_i=0 simply take M_i=L_i.

Induct over the fixed window. If M_i has nontrivial intersection with the compositum of the previously proved linearly disjoint M_j, the intersection has a nontrivial solvable Galois group that is a quotient of Gal(M_i/Q). A nontrivial solvable group has nontrivial abelianization; because the abelianization of Gal(M_i/Q) is C2 (its kernel is killed also in the full abelianization by the same order-three argument), the intersection must contain the unique quadratic subfield Q(sqrt(D_i)). The quadratic subfields of the product of the previous groups are precisely the squareclasses generated by the previous D_j. This contradicts 72.1. Hence all M_i are jointly linearly disjoint, not merely pairwise. This works for the compositum of the fields of EVERY class of BOTH Selmer groups at each index (finite groups), or any selected subspaces. It does not assert disjointness between E and V at the same index: they share L_i.

Furthermore all actual twist quadratic fields Q(sqrt(d_i)) are jointly linearly disjoint from each other and from the compositum of the M_i: its quadratic subfields are generated by the D_i, and the enlarged 2r squareclass set was proved independent in 72.1. This is an arithmetic field statement for each sufficiently large fixed window; it is not independence in distribution as n varies.

### 72.3 Exact Galois field size and Frobenius exclusions for common Selmer classes

For one fixed specialization, let c=dim S_- with S_-=Sel2(E) intersect Sel2(V). If c>=1, the field M_- constructed above from S_- has order [M_-:Q]=6*4^c, and group the fibre product of c copies of S4 over their common S3 quotient. Proof: restriction K*/K*² -> L*/L*² is injective on the norm-square kernel, since the kernel of restriction to L=K(sqrt(D)) is {1,[D]}, and N_K/Q(D)=D³ is nonsquare. Each nonzero norm-square class thus generates, together with its conjugates, the irreducible two-dimensional F2[S3] module (three conjugate classes sum to zero and the map from the simple sum-zero permutation module is nonzero). For c independent classes, the map from a direct sum of c such modules to the space generated by their conjugates is injective: any nonzero kernel, a submodule of a semisimple module, contains a simple submodule with a nonzero vector fixed by the C2 stabilizer of theta. But the fixed subspace of the source is exactly the span of the c original classes, and these remain independent on restriction to L. This is impossible. Kummer theory gives degree4^c over L. Each individual extension has group S4 by its faithful action on the four compatible sign choices of square roots (translation kernel V4 and S3 permutation quotient). The combined extension embeds in the fibre product of the individual S4 groups over S3, and has exactly its order. This proves the claim without assuming semisimplicity of arbitrary representations in characteristic two (only direct sums of the specific simple modules are used).

On the fixed section41 progression, at an odd F_i-valuation prime p>=5 the original has good reduction and V is an odd ramified twist. The common local Kummer condition is zero by sections68 and70. Thus every alpha in S_- is square in each factor of K_i tensor Q_p. The M_- field is unramified at p, and its Frobenius must have the following properties:
    cubic fully split (1,1,1): Frobenius in M_- is the identity;
    cubic partially split (1,2): all c individual S4 Frobenius images are transpositions, NOT 4-cycles.
Indeed for split primes the three degree-one local square conditions require all conjugates square; for type(1,2), the square conditions on the degree-two factor imply Frobenius² is identity on its two roots' square roots, and the norm-square condition supplies the degree-one factor. Equivalently the lift of the order2 S3 Frobenius has order2, rather than4, in every S4 factor. For inert primes (3), every unramified norm-square class is locally trivial, as the residue degree3 is odd, but odd F primes always have a rational root and are never inert.

For a FIXED specialized field M_-, Chebotarev counts these allowable patterns. Conditional on completely split cubic Frobenius, exactly 1/4^c of the lifts meet all common-class restrictions. Conditional on partially split cubic Frobenius, exactly 1/2^c meet them: over each order2 element of S3 there are two transpositions and two 4-cycles among the four S4 lifts, independently in the c factors. Among all unramified primes having a rational cubic root (density2/3), the exact allowable fraction is
    A(c)= (1/4)*4^(-c) + (3/4)*2^(-c).
For c=1 this is 7/16, leaving a forbidden fraction9/16. For c=2 it is13/64, and for c=3 it is25/256. The common class space is zero if at least one chosen prime detects each possible nonzero class; the above formula describes why the support condition becomes increasingly restrictive for large c. These are Chebotarev densities over unrestricted rational primes in a fixed field, not densities among the divisors of F_i. The joint disjointness theorem of 72.2 also gives product Chebotarev densities for separately specified Frobenius patterns in different fixed-window fields, for primes unramified in all of them. No assertion of distribution for the primes dividing the moving numerators, which are arithmetically dependent on the fields themselves.

### 72.4 Precise remaining obstacle

This proves genuine field independence between nearby specializations, and shows that the extra odd F-support primes must avoid explicit Frobenius classes for any surviving common Selmer space. But none of this proves that a private odd F_i prime falls in a forbidden Frobenius class for a candidate common Selmer element. In fact for an existing common Selmer element every such prime necessarily satisfies the allowable condition. To eliminate S_- infinitely often we need a theorem about the prime divisors of these moving degree-eight values relative to the specialized cubic/S4 fields, or an independent uniform common-Selmer bound. Chebotarev for fixed fields cannot be substituted for this moving-field prime-divisor assertion. Likewise Faltings gives one private odd prime per fixed field, not a supply of primes with prescribed Frobenius. No new specialized Magma calculations, full CI or independent review. Problem H and the additional projection deficiency of section70 remain open even if the common space is eliminated.


## 73. Transfer of archived early root numbers to the modified reflection: exact local corrections and partial table

Status: actual Python Fraction computations of local squareclasses and exceptional prime tests for n=1..9 on both branches, using original signs in canonical F.31 and the endpoint t=0. Complete first-branch transfer and two second-branch values proved relative to archived original signs and local tables. Six second-branch values await Magma local-root-number evaluation. No new factorization, no new global root-number engine run. The second-branch n=1 modified model is undefined (pole), not assigned a sign. Independent review pending. Main and PR83 unchanged.

### 73.1 Exact correction formula on both branches

For any rational t with d_*=f_t(144-6B/A) nonzero and finite, write E=E_t, V=E_t^(d_*) isomorphic to the modified reflection E_-t^(-d_*). Let S={2,3,5,13,767397887}. For both original branches, the primitive hypotenuse has even valuation at every odd prime (the homogeneous c0 is a square on nP and twice a square on nP+T). The nodal-square identity and exceptional resultant of section41 therefore give
    W(V)=W(E) sign(d_*) product_(p in S) C_p,
    C_p = w_p(V)/w_p(E) * (-1,d_*)_p.
Proof: outside S, if p divides D the twist is square; if p divides c0, its valuation is even and conductor exponent is even; otherwise E has good reduction and its twist factor equals (-1,d_*)_p. At infinity both elliptic signs are -1 and Hilbert reciprocity gives sign(d_*). This generalization is valid for both branches; it does not assert C_p=1 on all indices.

Actual computations at all 17 defined early specializations found no p in {5,13,767397887} dividing D, and p=767397887 never divides c0. At p=5,13, any hypotenuse prime has even c0 valuation. By the local scaling in section68, the original and twist are good or ramified twists of good reduction, so at these p=1 mod4 both root numbers are +1 and the Hilbert symbol is +1. At the large exceptional prime E is good and the Hilbert correction cancels automatically. Hence ALL three odd exceptional corrections are +1 in these samples, including n=4 on nP and n=6 on nP+T where d_* has odd valuation at hypotenuse primes. No need to factor any new numerator.

At p=3 on nP, E has good reduction by canonical table, so C_3=1 for every n. At p=2, nP with odd n in this range has d_* square; even n has normalized unit 3 or7 and even valuation. These are respectively the squareclasses -5 and -1 over Q2. Unramified twisting by 5 multiplies the local root number by (-1)^f2=+1 since f2=6 on the even nP branch (canonical section3). Twisting by -1 is the ordinary reflection, whose local w2 is unchanged for (A,B) mod16=(15,8) or (15,0), by the canonical w2 table. The Hilbert symbol (-1,d_*)_2=-1 for unit3 or7. Thus C2=-1 at all four even nP indices; C2=+1 at odd nP indices. The only negative d_* among the 17 defined early parameters is n=5 on nP.

On nP+T, the canonical f2 is6. If the local squareclass d_* is 1 or5, the ratio of local root numbers at2 is +1 by the unramified twist formula and the Hilbert symbol is +1. At n=9 the d_* class is3=-5, and the local w2 of the ordinary reflection has opposite sign; the additional unramified twist is neutral since f2=6, and the Hilbert symbol is -1, giving C2=+1. Only n=3,5 on this branch have odd v2(d_*), and require new local w2. C3=1 at n=2,7 since d_* locally square. Other six branch indices need their local C3. No local calculation at the pole n=1 on nP+T.

### 73.2 Actual arithmetic output and transferred table

Here (e,u)_2 gives valuation and normalized unit mod8; (e,u)_3 gives valuation and normalized unit mod3. Original signs from F.31 (n>=2), t=0 endpoint W=+1 (E0 is 2-isogenous to y²=x³-x of rank0 and known root number+1); t'=-1 pole excluded from modified model. The archival original factor data are used with their original primality certification status, not a new factorization or new proof of those original signs.
    n    branch    (e,u)_2    (e,u)_3   sign d   C2 C3    W(E)  W(V)
    1    P          (6,1)       (2,1)      +      +  +      +     +
    2    P          (6,3)       (1,2)      +      -  +      -     +
    3    P          (6,1)       (3,2)      +      +  +      -     -
    4    P          (6,7)       (1,1)      +      -  +      -     +
    5    P          (6,1)       (1,1)      -      +  +      -     +
    6    P          (6,3)       (5,2)      +      -  +      +     -
    7    P          (6,1)       (1,2)      +      +  +      +     +
    8    P          (6,7)       (3,2)      +      -  +      -     +
    9    P          (6,1)       (2,2)      +      +  +      +     +
    1    P+T        pole
    2    P+T       (-6,1)       (0,1)      +      +  +      +     +
    3    P+T       (-9,7)      (-3,2)      +      ?  ?      -     ?
    4    P+T      (-12,5)       (1,2)      +      +  ?      -     ?
    5    P+T       (-9,5)       (1,2)      +      ?  ?      -     ?
    6    P+T       (-6,1)      (-3,2)      +      +  ?      -     ?
    7    P+T      (-12,5)       (0,1)      +      +  +      +     +
    8    P+T      (-18,5)      (-3,2)      +      +  ?      -     ?
    9    P+T      (-12,3)      (-9,2)      +      +  ?      +     ?
First branch signs +,+,-,+,+,-,+,+,+. These are derived from previously computed original W, not new independent global root-number calculations.

Executed exact replay core (Python Fraction):
~~~python
from fractions import Fraction as Q
from math import isqrt
P=(Q(1),Q(1)); S=P
def loc(x,p):
    a,b=x.numerator,x.denominator; e=0
    while a%p==0: a//=p;e+=1
    while b%p==0: b//=p;e-=1
    m=8 if p==2 else p
    return e,a*pow(b,-1,m)%m
for n in range(1,10):
    z,y=S
    for j,t in enumerate([1-z,1-2/z]):
        U,V=t.numerator,t.denominator; c=U*U+V*V
        assert c%(1+j)==0 and isqrt(c//(1+j))**2==c//(1+j)
        if t in (1,-1): continue
        A=(1-t*t)/(1+t*t);B=2*t/(1+t*t)
        x=144-6*B/A;d=x**3+4*A*x-8*B
        DD=U**6-30*U**4*V**2-24*U**2*V**4-V**6
        assert all(DD%p for p in (5,13,767397887))
        assert c%767397887
        print(n,j,loc(d,2),loc(d,3),1 if d>0 else -1)
    m=(3*z*z-4*z+2)/(2*y) if S==P else (P[1]-y)/(P[0]-z)
    zz=m*m+2-z-P[0];S=(zz,m*(z-zz)-y)
~~~
The local squareclasses and prime support checks were actually executed; this replay combines the two executed runs. The remaining local roots can be obtained by RootNumber(E,p) on E and the twist by the small local squareclass representative at p=2,3, using Magma V2.30-1 documented syntax https://docs.magma-maths.org/ArithmeticGeometry/EllipticCurvesOverQAndNumberFields/intro-2.html . No call to global RootNumber(E), Conductor(E), or Factorization of any new value is needed. Script supplied to owner, not executed by agent. No density or H conclusion from this finite table.


## 74. Completed early modified-reflection sign table: user Magma local certificate

Status: user Magma V2.30-1 local-root-number results complete section73. Agent independently replayed rational arithmetic, odd-exception tests and sign multiplication in Python, extending the arithmetic checks through n=12. No new global root-number engine or full factorization, and no asymptotic sign claim. Independent review pending.

Actual user output (wall59.5s CPU58.779s memory32.09MB seed2497566505):
    branch n  W(E) sign(d) C2 C3 W(V)
    1      1   1     1      1  1  1
    1      2  -1     1     -1  1  1
    1      3  -1     1      1  1 -1
    1      4  -1     1     -1  1  1
    1      5  -1    -1      1  1  1
    1      6   1     1     -1  1 -1
    1      7   1     1      1  1  1
    1      8  -1     1     -1  1  1
    1      9   1     1      1  1  1
    2      1   POLE (no elliptic specialization assigned)
    2      2   1     1      1  1  1
    2      3  -1     1      1 -1  1
    2      4  -1     1      1  1 -1
    2      5  -1     1     -1  1  1
    2      6  -1     1      1 -1  1
    2      7   1     1      1  1  1
    2      8  -1     1      1 -1  1
    2      9   1     1      1 -1 -1
FINAL ROOT NUMBERS branch1 [1,1,-1,1,1,-1,1,1,1]; branch2 [0,1,1,-1,1,1,1,1,-1], where 0 is the script's pole sentinel, NOT a root number.

All nine first-branch predictions and all previously evaluated partial corrections agree. The 17 comparable original signs have 7 positives; the modified signs have 13 (7/9 and 6/8 by branch). These are finite sample proportions, not density estimates. The original signs are inherited from the archived original computation with its certification status. No new full factorization of the degree-eight numerator.

Actual independent Python Fraction replay in this turn checked square/twice-square hypotenuse and absence of exceptional odd discriminant primes 5,13,767397887 and absence of 767397887 in the hypotenuse for every defined specialization through12, using the code in section73.2 extended to range(1,13). All pass. Multiplying the user-supplied C2,C3 by the known original signs and exact rational sign(d) reproduces both arrays and the count13. New outputs for n=10..12 (branch,n,sign(d),v2+unit mod8,v3+unit mod3):
    1 10 + (6,3)   (2,2)
    2 10 + (-6,1)  (-3,1)
    1 11 + (6,1)   (1,2)
    2 11 + (-9,1)  (0,1)
    1 12 + (6,7)   (3,1)
    2 12 + (-12,5) (-3,2)
All three odd exceptional corrections are neutral by section73.1 for these six as well. First-branch (A,B) mod16 at10,11,12 are (15,8),(1,0),(15,0), and B divisible by3 in each. Thus first-branch C2*C3=-1,+1,-1 respectively by the proved tables, with sign(d)=+. In particular the already archived W(E_(t12))=-1 in F.38 gives the additional modified sign W(V_(t12))=+1 without another Magma call or factorization. For branch2 at10,11,12 the remaining local evaluation, where original signs are known, can use the same script; no sign assigned here without it. Do not infer unknown original signs at10P,11P or12P+T from these corrections. No new original factor data queried in this turn. The pole is not counted, and no claim that the finite positive proportions hold asymptotically. Main and PR83 untouched.


## 75. Universal first-branch parity transfer with exactly one exceptional prime

Status: all-index 2-adic correction proved, all odd primes except one removed, exact accessible exceptional classes and depth-two counterexample to the uncorrected universal formula certified. Executed SymPy and modular affine/Jacobian arithmetic PASS. The corrected transfer formula holds for every positive nP index; the simpler formula holds on all odd indices and outside two even residue classes. No new absolute root-number computation or H conclusion. Independent review pending.

### 75.1 All-index local parity law

Use t=t_n, A=(1-t²)/(1+t²), B=2t/(1+t²), xs=144-6B/A, d=xs³+4Axs-8B. The original branch has no t=+/-1 (z=0 or2 gives T or +/- (P+T), incompatible with a positive multiple of nontorsion P); the irreducibility of F gives d!=0. Use the proved canonical paper period-six theorem Lemmas A,B,D: odd n has t in8 Z2 (including t=0); even n has s=1/t in4 Z2, v2(s)=2v2(n). In both cases xs is divisible by16 in Z2, by direct substitution of t or s in xs. The exact identity
    d/64 = xs³/64 + 9A - B/2
gives v2(d)=6 for every n and
    d/64 mod8 = 1 for odd n;
                3 for n=2 mod4;
                7 for n=0 mod4.
For odd n, A=1 mod8 and B/2=t/(1+t²)=0 mod8. For even n, A=(s²-1)/(s²+1)=-1 mod8 and B/2=s/(1+s²)=s mod8, where s=4 mod8 for n=2 mod4 and s=0 mod8 for n=0 mod4. This is an exact proof, not extrapolation of the user Magma table.

For odd n, d is locally square at2. For even n, d has squareclass -5 or -1; twisting by -1 is ordinary reflection of E_t, which leaves w2 unchanged since (A,B) mod16 is (15,8) or (15,0) and the canonical w2 table is unchanged under B->-B at those pairs. The additional unramified twist by5 leaves w2 unchanged since the original (and its reflection) has conductor exponent6 at2. Hence C2=w2(V)w2(E)(-1,d)_2=(-1)^(n+1) for every n. At3 the original always has good reduction on nP, so C3=1 by the good-reduction quadratic twist formula, regardless of d.

At any odd hypotenuse prime, b=U²+V² is a square and the common good model after local coordinate scaling exists as in section68.3. Both E and V are twists of good reduction, and p=1 mod4, so their local signs and (-1,d)_p are all +1 even when d has odd valuation. In particular 5 and13 are no longer exceptions. At any other odd good place the corrected factor is +1. At multiplicative primes p>=5 dividing D the nodal-square formula d=144(144-9B/A)² modp shows d is a square unit unless p=p*=767397887 and t is a common root of D(t) and 8t²+t-8. Thus the full formula of section73 reduces to
    W(V_tn)=(-1)^(n+1) sign(d_n) C_*(n) W(E_tn),
where C_*=1 except at the exceptional common root.

### 75.2 Exact exceptional accessibility and a counterexample

Executed SymPy gcd over F_p*:
    gcd(D(t),8t²+t-8)=t+47990124.
Unique parameter t0=719407763; z0=47990125, ordinate squares=342540701, with roots +/-225811493. Executed modular group addition, exact order check [r]P=O and [r/q]P!=O for every prime q|r, r=47965488. BSGS found
    [12930364]P=(47990125,225811493) modp*;
    [35035124]P=negative of that point modp*.
These are exactly the two index classes modulo r, both even. At the exceptional parameter A=-1728, B=-27648 modp*, and the split multiplicative character (-c6/p*)=(-6912 B/p*)=+1; w_p*(E)=-1. p*=3 mod4. If e=v_p*(d)>0 and u=d/p*^e, then at these two classes
    C_*(n)=-1 if e odd;
           (u/p*) if e even.
Indeed an odd ramified twist of multiplicative reduction has local sign (-1/p*)=-1 and the Hilbert factor is also -1, while an even valuation is an unramified unit twist of multiplicative reduction. All other indices have C_*=1. This gives an exact corrected all-index formula, requiring only local arithmetic at a single explicit prime, never any factorization.

At n=12930364 executed two independent mod p*² computations (Jacobian short-Weierstrass and affine binary multiplication with all denominators invertible for this index):
    t modp*² = 529169109296010628;
    D(t)/p* modp* = 744655571;
    d(t)/p* modp* = 352088650.
Both valuations are exactly1. Thus C_*=-1, a rigorous counterexample to the uncorrected identity at this index, independent of the unknown absolute original root number. No full enormous rational orbit term constructed. Further executed Jacobian computations:
    n          t modp*²             D/p* modp*   d/p* modp*
    35035124   559679698953698015    525680132     603535077
    60895852   498658519638323241    196233123     100642223
    83000612   1290771639320633      306704693      87583617
All valuations exactly1. Exact derivatives at t0: D'=621985921, F'=451848170, d'=17266164 modulo p* (nonzero). In particular the nonzero change of d/p* between first and third rows proves formal depth of [r]P is exactly1: depth>=2 would leave t and d unchanged modulo p*². The local t-coordinate is etale at the exceptional points since their ordinates are units. Formal logarithm at the odd good prime, followed by the local analytic t and d functions with unit derivative, shows d(t_(h+rk))/p* is an isometry of Z_p* onto Z_p* for each h in the two classes (linear coefficient unit modulo p*, higher coefficients divisible by p*). Thus there is a unique kappa in Z_p* with e=1+v_p*(k-kappa), with uniform first nonzero unit digits for Haar-distributed k. In each exceptional class the natural density of C_*=-1 is p*/(p*+1)+1/(2(p*+1))=1-1/(2(p*+1)), by counting cylinders and bounding the remaining deepest cylinder, and the complementary density is 1/(2(p*+1)). Consequently the exact global natural density of failure of the simpler transfer formula is
    (2/r)*(1-1/(2(p*+1))),
less than 2/r=4.16966465555401e-8. No assumption on original root-number distribution enters this computation.

### 75.3 Reproducible arithmetic

Actual independent Python affine check, using the original integral model:
~~~python
import sympy as s
p=767397887;r=47965488;h=12930364
t=s.symbols('t')
D=t**6-30*t**4-24*t*t-1
assert s.gcd(s.Poly(D,t,modulus=p),s.Poly(8*t*t+t-8,t,modulus=p)).monic()==s.Poly(t+47990124,t,modulus=p)
def add(U,V,m):
    if U is None:return V
    if V is None:return U
    x,y=U;z,w=V
    if x==z:
        if (y+w)%m==0:return None
        l=(3*x*x-4*x+2)*pow(2*y,-1,m)%m
    else:l=(w-y)*pow(z-x,-1,m)%m
    a=(l*l+2-x-z)%m
    return a,(l*(x-a)-y)%m
def mul(n,Q,m):
    U=None
    for bit in bin(n)[2:]:
        U=add(U,U,m)
        if bit=='1':U=add(U,Q,m)
    return U
P=(1,1)
assert mul(r,P,p) is None and all(mul(r//q,P,p) is not None for q in s.factorint(r))
assert mul(h,P,p)==(47990125,225811493)
assert mul(r-h,P,p)==(47990125,541586394)
m=p*p
Q=mul(h,P,m);tt=(1-Q[0])%m
A=(1-tt*tt)*pow(1+tt*tt,-1,m)%m
B=2*tt*pow(1+tt*tt,-1,m)%m
xs=(144-6*B*pow(A,-1,m))%m
d=(xs**3+4*A*xs-8*B)%m
DD=int(D.subs(t,tt))%m
assert (tt,DD,d)==(529169109296010628,744655571*p,352088650*p)
assert s.legendre_symbol(-6912*B,p)==1
print('PASS')
~~~
The displayed replay combines actual separately executed gcd, order, BSGS and affine tests. The extra three modp² rows were executed with standard Jacobian doubling/addition on short model X=z-2/3, a4=2/3, a6=20/27. No global factorization, no Magma rerun. The direct order and point checks suffice to reproduce the discrete-log certificate without BSGS search.

### 75.4 Consequence and scope

The original conjectured simpler identity is proved on every odd n and every even n outside the two exceptional residue classes, so the earlier huge modulus M is unnecessary for those relative signs. In particular on all odd n with d<0, and on all nonexceptional even n with d>0, the pair has opposite signs; these are positive-density sectors by real elliptic equidistribution along fixed progressions. This strengthens the relative-sign theorem, but does not select which member has positive root number. The even-index positive arc is much larger than the earlier negative arc; still no absolute sign distribution or H proof. No all-index formula for the T branch claimed here. Independent review pending; main and PR83 untouched.


## 76. Multiplication-index disjointness for the reflected twist and obstruction to algebraic sign transport

Status: unconditional geometric and eventual arithmetic squareclass separation for any fixed finite set of distinct positive multipliers, relative to the archived rank-seven certificate for D. Exact independent doubling/tripling polynomial checks and non-torsion reduction certificate for F executed PASS. No new cross-index root-number relation proved. Main and PR83 unchanged; independent review pending.

### 76.1 Executed checks at multipliers 1,2,3

Let J have coordinate z and g(z)=z³-2z²+2z, t=1-z. Write R_m(z)=z([m]Q). The rational functions for m=1,2,3 are R_1=z, R_2=(z²-2)²/(4g(z)), and
    R_3=(z^9-24z^7+32z^6+120z^5-384z^4+544z³-384z²+144z) /
        (9z^8-48z^7+136z^6-192z^5+120z^4+64z³-96z²+16).
For G=D,F (degrees6,8), homogenize G(1-R_m) with the denominator of R_m to the power deg(G). Executed SymPy calculations give degrees 6,24,54 for D and 8,32,72 for F, all squarefree and all 15 pairwise gcds equal to1. The denominator powers are even and therefore irrelevant to squareclasses. These results extend the D-only multiplication obstruction in canonical F.41 to the new twist numerator. For general D-target pairs use the later rank-seven certificate, not F.41's elimination formula with a single R_alpha when the two roots might differ.

Actual replay:
~~~python
import sympy as s
z,t=s.symbols('z t');a=1-t*t;b=1+t*t;N=144*a-12*t
F=s.Poly((b*N**3+4*a**3*N-16*t*a**3)/64,t)
D=s.Poly(t**6-30*t**4-24*t*t-1,t)
g=z**3-2*z*z+2*z
R2=(z*z-2)**2/(4*g)
y2_y=s.cancel((3*z*z-4*z+2)*(z-R2)/(2*g)-1)
R3=s.cancel(g*(y2_y-1)**2/(R2-z)**2+2-R2-z)
polys=[]
for G in [D,F]:
    for m,R in [(1,z),(2,R2),(3,R3)]:
        U,V=s.fraction(R)
        H=s.Poly(s.expand(sum(c*(V-U)**i*V**(G.degree()-i)
                             for (i,),c in G.terms())),z)
        assert H.degree()==G.degree()*m*m
        assert s.gcd(H,H.diff()).degree()==0
        polys.append(H)
for i in range(len(polys)):
    for j in range(i):
        assert s.gcd(polys[i],polys[j]).degree()==0
print('PASS')
~~~

### 76.2 All fixed positive multipliers: geometric disjointness

Retain the transitive Galois sets Z_D of size12 and Z_F of size16 (section71). For any m>=1 let Z_(G,m)=[m]^-1 Z_G. These sets are reduced with sizes12m² and16m² since [m] is etale in characteristic zero. For D versus D, the rank-seven theorem (section25.3, elliptic_circle_zeta_literature.md section12.1) proves there is no relation k A=m B with A,B in Z_D and distinct positive k,m: different unsigned marked targets are independent modulo torsion, and same unsigned target forces m=k with the same sign. It also shows [k] is injective on Z_D for every k>=1. For F versus F, all points in Z_F have the same canonical height by Galois transitivity, and that height is positive. For the latter assertion a new small-prime certificate suffices:
    p=17: t=0, z=1, y=1, order5; F'(t)=14 mod17.
    p=19: t=15, z=5, y=3, order11; F'(t)=12 mod19.
Both roots are simple and ordinates nonzero; they lift by Hensel to Q_p embeddings of the degree16 point field, because that field is generated by t,y and is irreducible as shown in section71.2. If the target were torsion, the first reduction forces its order divisible by5, and prime-to-19 torsion injects at the second place, impossible since the reduced order is11. Hence the target is nontorsion. Actual finite-field addition and derivative evaluations gave the listed outputs. If [k]A=[m]B for A,B in Z_F, taking canonical heights gives k² h=m² h, hence k=m. Consequently different multipliers have disjoint F pullbacks. No claim of pairwise independence of all F targets or affine-offset extension for distinct slopes.

For the mixed case, suppose [m]Q=A in Z_D and [k]Q=B in Z_F. Then [k]A=[m]B. The image [k]Z_D is a single Galois orbit of size12 by injectivity; [m]Z_F is a single orbit whose size divides16 (fibres of the equivariant image have equal cardinality). Their nonempty intersection would make the two Galois orbits equal, impossible since12 does not divide16. Thus mixed pullbacks are disjoint for ALL m,k>=1 including equal multipliers. This argument does not require F targets to be mutually independent modulo torsion.

### 76.3 Eventual arithmetic squareclass and field independence at n,2n,3n,... (fixed multipliers)

For a fixed finite set of distinct positive multipliers m_1,...,m_r, the geometric separation proved in 76.2 implies that outside one fixed finite prime set S the rational-prime numerator supports of D(t_(m_i n)) and F(t_(m_i n)) are pairwise disjoint. Include bad reduction, leading-coefficient primes, primes dividing the multipliers, and primes where disjoint geometric pullbacks collide on reduction. Poles in the rational functions have even order; homogeneous numerators or primitive t-coordinates give the stated arithmetic interpretation. For any fixed squareclass c, the quadratic covers of J defined by w²=c G(t([m]Q)) have genus 1+6m² for D and 1+8m² for F (simple pullback zero points, even poles). By Faltings each such squareclass occurs only finitely often. Therefore for all sufficiently large n every member of the 2r list has a private odd-valuation prime outside S. The 2r squareclasses are independent. This is stronger than the translated-window result of section72.1 for this particular class of index patterns, not an effective bound nor a growing-multiplier result. In particular the specialized Selmer fields at these distinct multiples are jointly linearly disjoint eventually by section72.2 (their unique quadratic subfields have independent D squareclasses). No claim for the actual twist quadratic fields at every multiplier is needed here: d squareclass also involves a=1-t², which would require an additional mixed-support check.

### 76.4 Why generic isogenies and the relative signs cannot solve the cross-index problem

Over Qbar(J) the original and modified families at multiplier m have exactly the same j function
    j_m=-1728*(1-t([m]Q)^2)^3/D(t([m]Q)).
The j poles are precisely Z_(D,m), all simple (D is squarefree, coprime to 1-t², and degrees agree at t=infinity). Elliptic curves isogenous over an algebraic closure of this function field must have the same potentially multiplicative places, equivalently the same poles of j, by the local criterion for potential good reduction and isogeny invariance of potential good reduction. The pole sets for distinct multipliers even have different cardinalities12m². Thus no generic fibre isogeny between either original or modified family at distinct positive multipliers, including 1 vs2 and 1 vs3. This does NOT exclude isolated isogenous specializations or all possible arithmetic root-number relations.

Writing R_n=(-1)^(n+1) sign(d_n) C_*(n), section75 gives W(V_n)=R_n W(E_n). Consequently
    W(V_n)W(V_(2n))=R_n R_(2n) W(E_n)W(E_(2n)),
    W(V_n)W(V_(2n))W(V_(3n))
      =R_n R_(2n)R_(3n) W(E_n)W(E_(2n))W(E_(3n)).
Every R is computable without factoring, but no new information about the original cross-index products has appeared. All equations comparing twists at one fixed index are invariant under simultaneous reversal of all signs at that index; adding more same-index twists cannot remove that free bit. The distinct-multiplier squareclass theorem rules out simple shared-ramification cancellation by square identities but is NOT a no-go theorem for arbitrary arithmetic relations between root numbers. In particular an arithmetic parity relation does not require any rational function to be square.

Next meaningful target: cross-index arithmetic relation controlling the private-prime contributions, not repeating a rational-function squareclass search or a generic-isogeny search. Alternatively a certified absolute sign on an independently identifiable infinite subsequence of the modified family would combine with section75's transfer factors. The new theorem does not supply such a certificate. No new factorization, Magma calculation, full CI or independent review this turn.


## 77. Even-index truncated-sign reversal on the positive nodal-twist arc

Status: exact new regular prime clock at149 certified by executed modular group arithmetic; growing hybrid reversal and transfer to the modified reflected family derived from the archived weighted torus identity, rare lifting/height bounds, and the elliptic-logarithm estimate of section59. Full tail transfer and Problem H remain open. No new factorization or Magma run. Independent review pending; main and PR83 unchanged.

### 77.1 A new even seed compatible with the universal reflection formula

Consulted PR92 notes/TORUS_HYBRID_DIRECT_PROBLEM_H_BRIDGE_2026-12-07.md and TORUS_SMOOTH_ORDER_HYBRID_PRIME_BURDEN_2026-12-07.md, on research/geometric-sidon-20261125. Their explicit clock at599 has odd indices n=9 mod306. Use their weighted identity W(E_n)=A(n)K(n), where A=prod_(p|F_n) (-(3/p)), K=prod B_p, and B_p=(-2t_n/p) at positive even valuation of the original primitive sextic and +1 otherwise. Use their exact baseline/rare decomposition B_p=C_p R_p (C_p periodic mod r_p; R_p nontrivial only on at most twelve first-extra-lift classes mod p r_p). These are the PR92 torus masks, not the exceptional correction C_* of section75 and not the degree-eight F_*.

Executed finite-prime search for a simple accessible hit with k_p=(-2t/p)=-1, even index compatible with n=0 mod10, and regular formal depth. First candidate p=149, r=84, h=16:
    [16]P=(130,24) mod149; t=20; D'(20)=99 mod149; (-40/149)=-1.
    t16 mod149²=14920; D(t16)/149=83 mod149.
    t100 mod149²=15814; D(t100)/149=81 mod149.
Order84 confirmed by [84]P=O and proper divisor checks at primes2,3,7. Nonzero change of D/p proves depth of [84]P is1. The simple-root regular lifting law therefore gives unique root index alpha in Z_149 on the residue branch n=16 mod84, with v_149(F_n)=1+v_149(n-alpha). The first extra lift is n=9760 mod12516 (=84*149). Actual modular binary multiplication at depth3: t9760 mod149³=296232, D(t9760) mod149³=466221=21*149², so valuation exactly2; at16 and100 valuation exactly1. Since 149 is regular, C_149=1; R_149 alternates with the parity of v_149(F_n). The normalized denominator sixth power is a unit here.

Impose n=520 mod840 (equivalent to n=16 mod84 and n=0 mod40). This avoids 23 (n=0 mod10), makes n divisible by8, and avoids both exceptional classes in section75 (each is 4 mod8). Therefore whenever d_*>0 on this seed, the full relative sign of the modified reflected V and original E is exactly -1. The seed involves no unknown large-prime condition.

Actually executed check:
~~~python
import sympy as s
p=149;P=(1,1)
def add(A,B,m):
    if A is None:return B
    if B is None:return A
    x,y=A;z,w=B
    if x==z and (y+w)%m==0:return None
    l=((3*x*x-4*x+2)*pow(2*y,-1,m) if x==z else (w-y)*pow(z-x,-1,m))%m
    X=(l*l+2-x-z)%m
    return X,(l*(x-X)-y)%m
def mul(n,A,m):
    R=None
    for bit in bin(n)[2:]:
        R=add(R,R,m)
        if bit=='1':R=add(R,A,m)
    return R
D=lambda t:t**6-30*t**4-24*t*t-1
assert mul(84,P,p) is None and all(mul(84//q,P,p) is not None for q in (2,3,7))
assert mul(16,P,p)==(130,24) and D(20)%p==0
assert (6*20**5-120*20**3-48*20)%p==99
assert pow(-40%p,(p-1)//2,p)==p-1
for n,tt,c in [(16,14920,83),(100,15814,81)]:
    t=(1-mul(n,P,p*p)[0])%(p*p)
    assert t==tt and D(t)%(p*p)==c*p
t=(1-mul(9760,P,p**3)[0])%(p**3)
assert t==296232 and D(t)%(p**3)==21*p*p
assert 520%84==16 and 520%40==0
assert 12930364%8==35035124%8==4 and 47965488%8==0
~~~
The actual scan used modular orbit addition for primes below2500 and stopped on the first qualifying candidate; the displayed replay checks the reported certificate.

### 77.2 Growing hybrid with both endpoints on the positive real twist arc

This is a modification, not a repetition, of the archived 599 reversal argument. For sufficiently large N set
    T=floor(log N/(log log N)^4), L_T=lcm(1,...,T),
    Y=N*(log log N)^2, U=sqrt(N)*log log N.
Write
    W_hyb=A_sm * C_sm * R_inc,
where A_sm and C_sm include all support/baseline factors with r_p|L_T, and R_inc includes rare factors with p<=Y OR r_p<=U; the prime23 is included in its exact prescribed factor. As in PR92 this hybrid is not an ordinary prime-cutoff product of local root numbers.

Let ell=149, q=ell^h least power exceeding 2T; define E_p=max(1,ceil(4 log T/log p)) for p<=T other than ell,23 and p=2,3. Take
    M=lcm(L_T,840,ell^(h+2),{r_p*p^E_p}).
For large T, Hasse and rational 2-torsion give r_p<2T, and no prime factor of r_p exceeds T; thus M is T-smooth and log M=O(T), by the elementary Chebyshev estimate used in section58. The ell-part is exactly ell^(h+2). Choose a positive shift L<M with L=0 mod M/ell^(h+2), L=q mod ell^(h+2). Then L is a multiple of L_T and840, freezes all smooth-order A and C factors, and preserves the small-prime moduli r_p*p^E_p. Seed n=520 mod840, v_ell(n-alpha)=h+1. The shift reduces this depth to h, reversing R_ell. The seed residue fraction modulo M is s=(1-1/ell)/(840 ell q) >>1/T. Discard the ambiguity classes of the other small primes (total fraction O(pi(T)/T^4)=o(1/T)); then their rare factors agree at both endpoints. 23 is absent from the discriminant by the seed. Starts and ends are disjoint (different ell-depths); each surviving start in [1,N-L] gives one disjoint pair.

New real constraint: let B be the real subset where d_*>0. The bound gamma_0<1/12 in section50 gives mu(B)>11/12. For any translation by [L]P the joint region B intersect (B-[L]P) has Haar mass >5/6, uniformly, by the union bound. It is a union of boundedly many arcs, since d_* is a fixed rational function. Thus no real-near-return condition on L is needed. Uniform real equidistribution in each seed class, even after bounded sieve intersections, follows from section59's David estimate: log M=O(T) satisfies log M*(log log M)^3=o(log N), and multiplying the modulus by any fixed power of T does not change this. The geometric-series Fourier bound is N^(-1+o(1)) for any fixed nonzero mode, uniformly in residues and these moduli. Standard interval discrepancy via fixed Fourier approximants gives o(1) relative discrepancy uniformly for every interval and hence the moving bounded-union joint arc.

For intermediate T<p<=T³ discard the at most24 residues modulo p for the two endpoint rare events, ignoring reduction-order requirements (as in PR92). The primes are coprime to M; in each seed class the forbidden density sum is bounded by 24 sum_(T<p<=T³)1/p=O(1). Their independent CRT avoidance product is bounded below by a positive constant. A fixed sufficiently high odd Bonferroni truncation of the exclusion sieve has a positive lower main term uniformly in the seed class: the absolute symmetric tail is bounded by sum_{j>J} S^j/j! with S bounded, and choose J odd sufficiently large. Impose simultaneously the real joint arc indicator. Each CRT term has real factor equal to its Haar mass (>5/6) up to uniform discrepancy o(1), with modulus at most M*T^(3J). The sum of the absolute main density weights is bounded by exp(S); there are only T^O(J) CRT terms, each with O(1) interval endpoint error, negligible compared to X=N/M+O(1)=N^(1-o(1)). Thus the Bonferroni lower bound still gives >>X starts per surviving seed class, with both d_*>0. This step uses uniform real discrepancy, not a heuristic assumption of independence for a growing modulus.

Remove the remaining included rare interference globally: the archived estimate sum_(p>Z)1/(p r_p)<<Z^(-1/3)/log Z with Z=T³, the first-lift count <=12(N/(p r_p)+1), and the rank-two bound sum_(accessible p:r_p<=U) log p<<U² give total affected indices
    O(N/(T log T)+pi(Y)+U²/log Y)=o(N/T).
Indeed pi(Y),U²/log Y are O(N*(log log N)^2/log N), while N/T has four log-log powers. Removing each affected index destroys at most two pairs. The surviving disjoint pairs have count >>N/T and satisfy:
    n,n+L both divisible by8, d_*(t)>0 at BOTH endpoints,
    W_hyb(n+L)=-W_hyb(n),
    W(V_m)=-W(E_m) at BOTH endpoints m.
In particular the corresponding modified hybrid V_hyb=-W_hyb reverses too. This yields a lower count >>N*(log log N)^4/log N of each hybrid sign on the certified transfer sector, with both cutoffs Y,U larger than the archived Dec7 choice. Constants ineffective/unspecified; no claim of a positive natural density of these growing-hybrid signs. This uses the same archived rank-two and regular/exceptional lifting bounds; no new proof of those inputs.

### 77.3 Exact remaining criterion; no tail closure claimed

Write W(E_n)=W_hyb(n) Z_N(n), with
    Z_N=prod_(r_p not dividing L_T) (A_p C_p) * prod_(p>Y AND r_p>U) R_p.
On the retained even/positive sector W(V_n)=-W_hyb(n) Z_N(n). Thus if at any retained reversal pair Z_N(n)=Z_N(n+L), the original root numbers at the two endpoints are opposite, and one has W(E)=+1 (equivalently one modified root number is negative). It suffices for H that such pairs occur with unbounded starting indices; a positive fraction of pairs infinitely often is stronger than necessary. Under H^- all sufficiently late pairs must have opposite tail signs, and the tail must be negative on the endpoint having W_hyb=+1. The total forced negative-tail incidence is >>N/T. The same necessary burden as in the PR92 bridge, now on n divisible by8 and d_*>0, holds at the larger N/T scale and with the larger rare cutoffs. It is enough to show actual tail-sign discrepancy count on the retained positive-hybrid endpoints smaller than their count, or to prove equal tail at infinitely many escaping pairs. No proof of either. The full rough support factor A_p C_p may already be nontrivial at valuation1, so rare/square-divisor estimates alone cannot resolve the criterion. In particular the absolute k=0 truncated signs of section47 cannot be substituted for W(V) of k=12: their multiplicative contributions differ. This is a rigorous growing truncated contribution statement and exact transfer condition, not an infinite untruncated product claim or an absolute sign theorem. No full CI or independent review this turn.


## 78. Exact geometric recursion for the relative root-number transfer and a finite-memory obstruction

Status: direct identities and unconditional non-eventual-periodicity of the relative sign sequence, deduced from section75 and irrational real elliptic rotation. Exact rational replay through n=12 PASS. No new absolute root-number recursion or tail bound. Independent review pending. Main and PR83 unchanged.

On J:y²=z³-2z²+2z, write Q_n=nP=(z_n,y_n), t_n=1-z_n. For n>=2 (t_n nonzero), chord addition with +/-P gives
    t_(n+1)=(t_n-2+2y_n)/t_n²,
    t_(n-1)=(t_n-2-2y_n)/t_n².
Using y_n²=(1-t_n)(1+t_n²), their sum and product give
    t_(n+1)=2/t_n-4/t_n²-t_(n-1),
    t_(n+1)*t_(n-1)=(4t_n-3)/t_n².
Use additive recurrence with initial values t1=0,t2=3/4 (the product alone cannot be solved by division by t1 at n=2). Next terms -40/9,-561/400. It is valid for every n>=2 since a second zero t_n would imply nP=+/-P. The signed relative transfer R_n=W(V_n)/W(E_n)=(-1)^(n+1) sign(d_n) C_*(n) from section75 satisfies
    R_(n+1)=-R_n sign(d_n*d_(n+1))*C_*(n)*C_*(n+1).
All factors are rational geometry, parity and one fixed-prime local computation; no integer factorization. This is a closed recursion on the augmented state (t_(n-1),t_n,parity) with C_* evaluated from t_n and the exceptional local formula of section75; not a closed recursion on the binary signs alone. Evaluating exact rational parameters can still have substantial height cost.

In fact R_n is NOT eventually periodic. For odd n, section75 gives C_*=1 and R_n=sign(d_n). The real elliptic group J(R) is connected and P is nontorsion, so nP on every infinite fixed arithmetic progression is dense and Haar equidistributed. The continuous parameter d(t) is positive on a neighborhood of t=0 (d(0)=144³+576), negative for t approaching 1 from below (xs=144-12t/(1-t²) tends to minus infinity); both are nonempty open arcs away from singularities. If R were eventually periodic of period h, choose any fixed odd index residue modulo 2h; on this progression the sign would be eventually constant, contrary to both real arcs being visited infinitely often. In particular no autonomous deterministic finite-order recursion R_(n+1)=G(R_n,...,R_(n-k+1)) on a fixed number of binary signs, nor such a recursion with finitely periodic coefficients, can describe the entire eventual sequence: a finite deterministic state space necessarily yields eventual periodicity. This rules out a finite-memory SIGN-ONLY recurrence, not a recurrence involving the continuous/rational orbit state.

Executed exact replay:
~~~python
from fractions import Fraction as Q
P=(Q(1),Q(1)); S=P; ts=[]; rs=[]
for n in range(1,13):
    z,y=S;t=1-z;ts.append(t)
    A=(1-t*t)/(1+t*t);B=2*t/(1+t*t)
    x=144-6*B/A;d=x**3+4*A*x-8*B
    rs.append((-1)**(n+1)*(1 if d>0 else -1))
    m=(3*z*z-4*z+2)/(2*y) if S==P else (1-y)/(1-z)
    zz=m*m+1-z;S=(zz,m*(z-zz)-y)
for i in range(1,11):
    assert ts[i+1]+ts[i-1]==2/ts[i]-4/ts[i]**2
    assert ts[i+1]*ts[i-1]==(4*ts[i]-3)/ts[i]**2
print(ts[:4],rs)
~~~
Output relative signs [1,-1,1,-1,-1,-1,1,-1,1,-1,1,-1]; no exceptional indices here. The all-index theorem is proved by the chord identities, not finite fitting. The section77 hybrid pairs do provide an independent *truncated* cross-index sign recurrence on their retained pairs; writing W(E_n)=H_N(n)Z_N(n) with H_N the controlled hybrid, their actual cross-index product is -Z_N(n)Z_N(n+L). Consequently the missing binary factor is exactly the tail-sign change, not R_n. If the tail agrees at infinitely many escaping pairs then H follows as stated in section77. Neither that agreement nor a recursive law for it is obtained by the geometric recurrence. No full CI or independent review.


## 79. Growing-gap common-support envelope and private high-order tail on the reversal pairs

Status: unconditional resultant/height bound for common discriminant support uniformly in a growing gap, and a new actual-integer high-order private-support reduction on the section77 reversal pairs. Exact Python Fraction/SymPy checks of 157 pairs PASS, no new factorization. No assertion of independence of private signs, no absolute-sign recursion or H closure. Independent review pending; main and PR83 unchanged.

### 79.1 A uniform common-prime envelope

Let D_n denote the primitive homogeneous sextic of t_n=u_n/v_n, with the sign retained if desired. Put g(z)=z^3-2z^2+2z and G(z)=D(1-z), where D(t)=t^6-30t^4-24t^2-1. For a positive integer gap L put [L]P=(a,b). Translation on J, away from its chord denominator, is
    z' = (y-b)^2/(z-a)^2 + 2-z-a.
Set H(z)=(z-a)^2 and N(z,y)=(z+a-1)H(z)-g(z)-b^2+2by, so t'=1-z'=N/H. Reduce
    N^6 -30N^4 H^2 -24N^2 H^4 - H^6
modulo y^2=g(z), giving U(z)+y V(z), with coefficients rational in a,b. Choose positive integer c clearing all their denominators and set U_0=cU, V_0=cV in Z[z]. Define the explicit positive integer
    B_L = |Res_z(G,U_0^2-g V_0^2)| * c * den(a) * den(b).
Here den is the positive reduced denominator. The resultant is nonzero: a common algebraic root would give a geometric discriminant target (z,y) mapped by [L]P to another target, since z=a is impossible at a root of the irreducible G. The 12-point discriminant target set is one transitive rational Galois orbit (section71). Translation by [L]P is defined over Q, so intersection with its translate would force equality of the finite sets, impossible for the nontorsion point [L]P. Thus no common geometric root.

If p divides both primitive D_n and D_(n+L), t_n and t_(n+L) are p-integral: the homogeneous sextic is monic with constant -1 and coprime primitive coordinates. Hence z_n,y_n are p-integral. If p divides any excluded denominator or c it is already in B_L. Otherwise the cleared translation identity implies
    G(z_n)=0 mod p, U_0(z_n)+y_n V_0(z_n)=0 mod p.
This remains true if H(z_n)=0 mod p by clearing denominators before reduction; at the exact chord coincidence n=L the polynomial numerator N and H both vanish, giving the same conclusion. Taking the y-norm gives the resultant divisibility. Therefore every common prime divides B_L. No claim of divisibility of the full gcd by B_L with all multiplicities is required.

Uniform size: the degrees of the polynomials in z,y and of their coefficient expressions in a,b are bounded independently of L; rational heights h(a),h(b) are O(L^2+1) by the canonical-height comparison on the fixed J. Clearing the bounded list of denominators gives log c=O(L^2+1); all integer coefficients then have logarithmic size O(L^2+1). The fixed-size Sylvester determinant yields
    log B_L << L^2+1.
The implied constant is independent of n,L. This strengthens the fixed-gap finite exceptional-prime result by making the envelope uniform for growing L. It does not bound the individual D_n primes or their parity.

### 79.2 Exact arithmetic execution

Actually executed the following code, not merely proposed:
~~~python
from fractions import Fraction as Q
import sympy as s
from math import gcd, lcm
z,y=s.symbols('z y');g=z**3-2*z*z+2*z
D=lambda t:t**6-30*t**4-24*t*t-1
G=s.Poly(D(1-z),z)
P=(Q(1),Q(1));pts=[None,P]
for n in range(2,31):
    x,v=pts[-1]
    m=(3*x*x-4*x+2)/(2*v) if n==2 else (1-v)/(1-x)
    xx=m*m+1-x;pts.append((xx,m*(x-xx)-v))
def envelope(L):
    a,b=map(s.Rational,pts[L]);H=(z-a)**2
    N=(z+a-1)*H-g-b*b+2*b*y
    expr=s.Poly(s.expand(N**6-30*N**4*H**2-24*N**2*H**4-H**6),y).rem(s.Poly(y*y-g,y)).as_expr()
    den=lcm(*[int(c.q) for c in s.Poly(expr,z,y).coeffs()])
    expr=s.expand(den*expr)
    u=expr.coeff(y,0);v=expr.coeff(y,1)
    res=int(s.resultant(G.as_expr(),u*u-g*v*v,z));assert res
    return abs(res)*den*int(a.q)*int(b.q)
vals=[]
for a,b in pts[1:]:
    t=1-a;u,v=t.numerator,t.denominator
    vals.append(u**6-30*u**4*v*v-24*u*u*v**4-v**6)
for L in [1,2,3,4,5,8]:
    B=envelope(L);checks=0
    for n in range(1,31-L):
        rad=gcd(vals[n-1],vals[n+L-1])
        while (h:=gcd(rad,B))>1:rad//=h
        assert rad==1
        checks+=1
    print(L,B.bit_length(),checks,'PASS')
~~~
Output (gap, envelope bit length, pair count): (1,143,29), (2,491,28), (3,924,27), (4,1652,26), (5,2589,25), (8,6417,22). All 157 checks PASS. Repeated GCD stripping verifies support containment without factoring D or the resultant. The asymptotic bound is proved algebraically rather than inferred from these samples.

### 79.3 Actual-integer consequence for the growing-gap reversal construction

Let R>=2 be an order cutoff. A prime p>=5 with r_p=ord(P mod p)>R has p>R/2 by Hasse and rational 2-torsion (for p=5 check order8). Thus there are O((L^2+1)/log(2R)) candidate common primes of order>R, since they all divide B_L. Each prime outside the fixed bad set has at most 12 discriminant-hit residue classes modulo r_p. For n<=N the number of hits is at most12(N/r_p+1); requiring a second hit only decreases this. Consequently the number of starts with ANY common discriminant prime of order>R at both endpoints is
    << (L^2+1)/log(2R) * (N/R+1).
This is an actual integer incidence bound, no equidistribution or independence assumption, and it includes r_p>N. Fixed small bad primes are absent for sufficiently large R.

In section77 T=floor(log N/(log log N)^4), L<M=exp(O(T))=N^o(1), and there are >>N/T disjoint hybrid-reversal pairs. Take
    R=(L^2+1) T^2.
This is N^o(1), tends to infinity and exceeds T for large N. The bound above is
    O(N/(T^2 log(2R)) + (L^2+1)/log(2R)) = o(N/T).
One may instead take R=N^delta for any fixed 0<delta<1, or the existing rare-order cutoff U. Removing o(N/T) starts preserves >>N/T reversal pairs, and on every retained pair the high-order discriminant supports (r_p>R) at the endpoints are disjoint. All tail masks A_p,C_p,R_p of section77 are supported on discriminant hits, so this also separates the high-order tail prime supports. This estimate is for a threshold R depending on the actual gap; it does not eliminate the intermediate-order range T<r_p<=R.

### 79.4 What recurrence this does and does not provide

Write Z_N(n)=Z_lo(n) Z_hi(n) by separating the omitted masks of section77 according to r_p<=R and r_p>R. On the new retained pairs,
    W(E_(n+L))=-W(E_n) Z_lo(n)Z_lo(n+L) Z_hi(n)Z_hi(n+L).
The last product can now be written as the product of the local tail masks on the DISJOINT union of the two private high-order supports. Shared high-order-prime cancellation cannot account for the recurrence; any required compensation must come from the parity of the two private populations, or the intermediate-order product. Under eventual negativity of the original signs, every sufficiently late retained pair forces
    Z_hi(n)Z_hi(n+L) = -Z_lo(n)Z_lo(n+L).
The condition sufficient for H is equality of the full tail signs on infinitely many escaping reversal pairs, equivalently failure of this forced compensation. The private-support reduction does not prove it. Ordinary valuation-one support factors A_p=-(3/p) remain in the tail, and disjointness of their prime supports is not statistical independence or cancellation of their parity. For a squarefree private product K in a valuation-one sector, its A-product is mu(K)*(3/K); the Jacobi part is factorization-free, but the Mobius sign remains unknown. No claim that the entire tail admits a closed binary recurrence or that independent prime fields imply independent integer sign distributions. No full CI or independent review this turn.


## 80. Single-integer Liouville reduction of the paired tail correlation

Status: exact parity reduction of the section77/79 paired correlation, factorization-free extraction of the remaining integer by gcd stripping, and executed arithmetic checks at the new 149 clock. No statistical independence, positive correlation estimate, or H proof. Independent review pending. Read PR92 TORUS_HYBRID_DIRECT_PROBLEM_H_BRIDGE_2026-12-07.md and sections55,59,77-79. Main and PR83 unchanged.

### 80.1 Remove included primes without factoring the discriminant

Use section77 notation T,L_T,Y,U and its pairs (n,m=n+L), avoiding 23. Let D_n^+ be the positive absolute primitive homogeneous discriminant numerator with the 2- and 3-parts removed. A prime is called included here if p<=Y OR r_p<=U. This is not the same as the smooth-order support r_p|L_T, but the latter implies included for all large N since L_T=N^o(1)<U.

For any fixed cutoff B>=1 put b_B=den(z([B]P)), the reduced positive x-coordinate denominator. For good p (all p>=5 here), p|b_B iff r_p|B, by reduction to O. Thus repeated gcd stripping from D_n^+ by b_(L_T) exactly removes every prime with smooth order r_p|L_T, to its full multiplicity, without factoring D_n^+ or b_(L_T). Likewise let
    J_N = (product_(5<=p<=Y) p) * product_(1<=j<=floor U) b_j.
The first product is over primes. At every p>=5 the support of J_N is exactly the included primes. Put M_n equal to D_n^+ after repeatedly dividing by gcd with J_N until coprime. Then
    M_n=product_(p>Y AND r_p>U) p^(v_p(D_n^+)).
This is an exact construction of the remaining high-high integer without factoring D_n^+. J_N is extremely large, and the extraction is an algebraic algorithm rather than a practical complexity claim. One could instead use any known integer having the same support. The extraction does not identify the individual included prime factors or their signs: evaluation of the finite included support can still be costly, e.g. enumerating the fixed denominator primes. Do not describe the entire absolute root-number algorithm as factorization-free.

### 80.2 Exact Liouville/Jacobi/even-valuation split

For each hit p, A_p=-(3/p), k_p=(-2t_n/p), B_p=k_p on positive even valuation and1 otherwise, and B_p=C_p R_p as in section77. On a far prime all three A_p,C_p,R_p appear in Z_N because smooth order implies included. Its full contribution is A_p B_p. For odd e this equals A_p^e. For positive even e it equals A_p^e A_p k_p. Consequently
    Z_N(n)=I_N(n) lambda(M_n) (3/M_n) E_N(n),                  (80.1)
where lambda is the ordinary Liouville function,
    I_N(n)=product_(included p, r_p not dividing L_T) A_p(n) C_p(n),
    E_N(n)=product_(p>Y, r_p>U, e_p>0 even) [-(-6t_n/p)].
Jacobi symbols at composite M have their usual meaning, with M=1 giving1. I_N uses only the specified included prime set (its R_p factors already occur in H_N). Equation (80.1) is exact and follows prime-by-prime from section77, not from a squarefree approximation. The far even-valuation correction can be negative only at positive even exponents with (-6t_n/p)=+1. In the squarefree far sector E_N=1; the general correction remains necessary. No claim that this sector has sufficiently many integer indices.

### 80.3 A single integer for each correlation

Apply section79.3 with R=U=sqrt(N) log log N. Since L=N^o(1), common far primes occur on at most N^(1/2+o(1)) starts, hence o(N/T). Discard these starts from the section77 disjoint reversal pairs. There are still >>N/T pairs, with gcd(M_n,M_m)=1. Define
    Q_(n,m)=M_n M_m,
    w_(n,m)=I_N(n) I_N(m) (3/Q_(n,m)),
    e_(n,m)=E_N(n) E_N(m).
Then exactly
    Z_N(n) Z_N(m)=w_(n,m) lambda(Q_(n,m)) e_(n,m).           (80.2)
Even without discarding any pairs, one can replace Q by M_n M_m/gcd(M_n,M_m)^2, since lambda and (3/.) are invariant upon removing a coprime-to-6 square. The coprime private-support case makes Q literally the product of disjoint prime populations. The entire Jacobi part is computable by Euclidean arithmetic without factoring Q. Under eventual negativity of W(E), the RHS of (80.2) is forced to be -1 on every sufficiently late retained pair.

For a finite pair collection P_N define C_N=mean_P Z_N(n)Z_N(m), B_N=mean_P w_(n,m) lambda(Q_(n,m)), and delta_N=fraction of pairs with e_(n,m)=-1. Then |C_N-B_N|<=2delta_N. The exact fraction of opposite original root numbers is (1+C_N)/2. In particular a sufficient new two-part criterion is
    limsup_N (B_N - 2delta_N)>-1.
The uncorrected signed Liouville correlation B_N alone does not suffice if the far even-valuation correction can compensate. This criterion locates the standard parity problem in a specific explicit coprime product of orbit values, with all the small/low-order contributions separated. It does not make the Liouville signs random. Standard Chowla statements for ordinary integer shifts cannot simply be applied to the elliptic-orbit integers Q_(n,m), which grow exponentially in n² and depend on moving cutoffs. No actual lower bound on B_N or upper bound on delta_N established here. For any model of two fair marginal tails, three equally weighted unordered outcomes correspond to C_N=1/3, not independence; the hypothesis needed is only limsup C_N>-1, not any of these models.

### 80.4 Actual arithmetic checks

Executed exact Python Fraction binary multiplication of J points, gcd stripping, Jacobi evaluation and exhaustive local sign algebra for e=1..8, A,k,C in {+1,-1}, setting B=k if e even else1, R=B*C. All checks PASS. Use a small illustrative smooth-order modulus B=84 (not the growing cutoffs), at the two 149-hit indices16,100; b_84 is divisible by149. Gcd stripping removes exactly149 at both, with output:
    n   bitlen D_n^+  bitlen removed   bitlen remaining  Jacobi(3,remaining)  gcd iterations
    16     955              8                 948             +1                 1
    100  37426              8               37419             +1                 1
Remaining pair gcd=1 and product bit length38366, Jacobi(3,product)=+1. No factorization of either discriminant or b_84 performed. These are illustrations of extraction, NOT sign-reversal pairs (both have v149=1), and no absolute sign or Liouville value for them inferred.

Replay core:
~~~python
from fractions import Fraction as Q
from math import gcd
from sympy import jacobi_symbol
P=(Q(1),Q(1))
def add(A,B):
    if A is None:return B
    if B is None:return A
    x,y=A;z,w=B
    if x==z and y==-w:return None
    m=(3*x*x-4*x+2)/(2*y) if A==B else (w-y)/(z-x)
    X=m*m+2-x-z
    return X,m*(x-X)-y
def mul(n):
    S=None
    for b in bin(n)[2:]:
        S=add(S,S)
        if b=='1':S=add(S,P)
    return S
def D(n):
    t=1-mul(n)[0];u,v=t.numerator,t.denominator
    a=abs(u**6-30*u**4*v*v-24*u*u*v**4-v**6)
    for p in [2,3]:
        while a%p==0:a//=p
    return a
B=mul(84)[0].denominator
assert B%149==0
ms=[]
for n in [16,100]:
    a=D(n);m=a
    while (g:=gcd(m,B))>1:m//=g
    assert gcd(m,B)==1 and a//m==149
    ms.append(m)
    print(n,a.bit_length(),m.bit_length(),jacobi_symbol(3,m))
assert gcd(*ms)==1
assert jacobi_symbol(3,ms[0]*ms[1])==1
for e in range(1,9):
    for A in [-1,1]:
        for k in [-1,1]:
            for C in [-1,1]:
                b=k if e%2==0 else 1;R=b*C
                assert A*C*R==A**e*(A*k)**(e%2==0)
~~~
Actual runs used bit lengths and gcd checks, with additional local algebra checks. No full CI, independent review, or absolute sign computation.


## 81. Target-order elimination of ordinary far support and rare valuation effects at the reversal-pair scale

Status: unconditional actual-integer sector bounds on ALL ordinary far support, and on rare and regular square-divisor contributions, at o(N/T) rather than merely o(N) scale. Uses the archived fixed-target height bound and regular/exceptional lifting laws; no new prime scan, CAS execution, Liouville correlation estimate or Problem H closure. Independent review pending. Consulted section59, sections77-80, and PR92 TORUS_PRIMARY_AWARE_TARGET_ORDER_TAIL_2026-12-07.md and TORUS_PRIMARY_PHASE_AND_TARGET_RARE_TAIL_2026-12-07.md at head 6e4ad161d3d333ff71b695426bc921a94c93b124. The earlier notes concern exceptional baselines or rare masks, with Haar summability or o(N) integer incidence. The new statement controls full far support in the specified sectors at the sparse pair scale. Main and PR83 unchanged.

### 81.1 Height bound for all target orders, including valuation-one hits

Keep T=floor(log N/(log log N)^4), Y=N(log log N)^2, U=sqrt(N) log log N, as in section77. A far prime satisfies p>Y and r_p>U. On any hit h mod r_p, set m=r_p/gcd(r_p,h); at any actual n in the hit class this equals r_p/gcd(r_p,n). The target point A of the fixed twelve-point discriminant locus has order m on reduction. Every such p divides the norm of the denominator ideal of x([m]A) in its fixed number field. The target points are nontorsion by the archived rank-seven certificate. Summing over the finite target set, canonical-height comparison gives O(m²) for the sum of log p over prime-hit incidences of target order m; including a fixed factor12 for the number of residues per prime is harmless. This uses depth ONE and applies to every hit, not just exceptional baseline or rare hits. In particular, restricting p>Y>N yields
    # {(p,h): p>Y, h a hit of target order m} << m²/log N.
No reduction-order distribution, valuation parity, or GRH assumption is used.

### 81.2 Full-support removal at the required sparse scale

Fix 0<=beta<4 and write H=(log log N)^beta. Define two sectors of far prime hits:
    (I) U<r<=N and m³ <= r H/log N;
    (II) r>N and m³ <= N H.
For sector I a hit class contributes at most N/r+1<=2N/r indices. Since r>=m³ log N/H, summing the bound of 81.1 over m<=N gives
    # affected indices in I
    << (NH/log² N) sum_(1<=m<=N) 1/m
    << NH/log N.
For sector II each hit class contributes at most one actual index. With m<=(NH)^(1/3), summing the same bound gives
    # affected indices in II
    << (1/log N) sum_(m<=(NH)^(1/3)) m²
    << NH/log N.
The constants may depend on the fixed beta and J/targets but not N. The inequalities count incidence unions by an upper bound on the total of all incidences, including all ordinary valuation-one primes, without requiring cancellation. Because beta<4, the sum is o(N/T). Choose beta=3 for an explicit convenient sector:
    U<r<=N: remove all m <= (r (log log N)^3/log N)^(1/3);
    r>N: remove all m <= N^(1/3) log log N.
At most O(N(log log N)^3/log N) indices are affected. Removing them destroys at most that many disjoint section77/80 reversal pairs (or twice as many without disjointness). Thus >>N/T pairs remain, and no far prime divisor at either endpoint belongs to either removed sector. For example I includes a near-cubic r versus m threshold, not the fourth-power threshold of section59.3. The previous fourth-power bound concerned exceptional baselines without the large-prime cutoff; it is not contradicted or globally replaced here. II includes the fourth-power-type region r>=m^4/(log log(3m))^beta up to constants: since r/m<=n<=N, this implies m³<=N(log log(3m))^beta and m=O((N(log log N)^beta)^(1/3)). Fixed constant multiples of the stated thresholds obey the same asymptotic bound. No effective constants or finite-index guarantees.

### 81.3 Rare/even-valuation separation in the remaining small-target region

In addition, for every far prime p>Y, a nontrivial R_p factor is confined to at most12 first-extra-lift classes modulo p r_p by the archived local laws. This modulus exceeds N, so each class hits at most one index. For a regular prime s_p=1, every v_p(D_n)>=2 is likewise confined to such first-extra-lift classes, whether or not the ultimate rare character is negative. Summing over m<=(NH)^(1/3) proves that all negative rare factors of such small target order, and all regular far square-divisor events of such small target order, affect at most O(NH/log N)=o(N/T) indices. This is the refinement of the older o(N) target-order rare estimate to the reversal-pair scale; no change to the regularity hypotheses. After discarding these indices as well, all surviving far primes with m<=N^(1/3) log log N are necessarily in the remaining middle-order region U<r<=N with m³>r(log log N)^3/log N. Every such regular prime has valuation exactly1, so its contribution to E_N of section80 is trivial and its entire sign comes from the Liouville/Jacobi factor. No analogous square-divisor exclusion at exceptional s_p>=2 is proved: their positive even baseline can occur without first-extra-lift rarity.

### 81.4 Consequence for the one-integer correlation

Retain the section80 coprime high-high products M_n M_(n+L), additionally restricting to the pairs outside the incidence sets above. Still >>N/T such pairs. The actual tail equation Z_N(n)Z_N(n+L)=w lambda(M_n M_(n+L)) e holds with the same definitions and with the new exclusions on every factor of M. Alternatively one can omit the local factors in the eliminated sectors on the original pair set: the normalized correlation changes by at most twice the affected-pair fraction, which is o(1), since these are signs and the count is o(N/T). This is valid even under H^- and does not assume independent or random prime populations.

The far support now has r and m constrained by either U<r<=N with m³>r(log log N)^3/log N, or r>N with m>N^(1/3) log log N. The regular even-valuation part also has m>N^(1/3) log log N. The generic region m comparable to r survives, as do possible exceptional baselines, the included rough-order multiplier I_N, and the unknown signed Liouville parity of the private product. In particular no bound away from -1 on the residual weighted correlation, nor a full bound on delta_N of section80, is obtained. This is an unconditional removal of two arithmetic sectors, not an asymptotic randomness theorem. Proof uses existing height/lifting inputs only; no new numerical experiments or independent review.


## 82. Comparable-order far support: rectangular relation-lattice elimination at the sparse-pair scale

Status: actual-integer elimination of a short-relation sector for ALL far support, including m=r and valuation-one primes, at o(N/T) scale. Also a directional improvement with bounded second coefficient. Exact finite-field orbit and shortest-vector checks at p=307 executed PASS. The generic balanced single-target lattice sector and the signed correlation remain open. Independent review pending. Consulted PR92 KUMMER_RELATION_LATTICE_BALANCE_2026-12-01.md, KUMMER_LATTICE_SHAPE_CONTROL_2026-12-01.md, TORUS_APPROXIMATION_LITERATURE_AND_HIGHER_RANK_TAIL_2026-12-07.md, TORUS_LIFTED_LATTICE_GCD_COLLISION_REPULSION_2026-12-07.md, TORUS_HIGHER_MULTIPLICITY_GAP_REPULSION_2026-12-07.md and sections77-81. The existing short-vector prime budget is an input, not a new claim of that budget. The new application is to the actual integer-index full-support incidence at the smaller reversal-pair scale, with anisotropic rectangles and no upper prime or order ceiling. Main and PR83 unchanged.

### 82.1 The lattice does not become simple solely because m is small

At a good discriminant hit h mod r=r_p, let A be the corresponding oriented algebraic target in its fixed point field and a degree-one place over p. Its reduction is [h]P. The ordinary relation lattice
    Lambda(r,h)={(a,b) in Z²: a+b h=0 mod r}
has index r, and target order m=r/gcd(r,h). It exists even when m=r. By the archived independence of P and A every nonzero vector defines a nontorsion point [a]P+[b]A, whose denominator ideal has logarithmic norm O(a²+b²+1) by canonical height. A prime supporting the relation must divide that ideal at the specified place. Consequently the total log p over prime-hit incidences admitting a relation with |a|<=X, 1<=|b|<=Z is
    << (X+1) Z (X²+Z²+1)                                      (82.1)
for X,Z>=1. This counts all target choices (finite), each with at most12 hit classes per prime, using a union bound over the integer vectors and target fields. A shortest vector may have b=0 only if its length is >=r; all thresholds used below are less than r in the applicable ranges. The symmetric length bound O(K^4) is the prior short-vector argument with X=Z=K; the rectangular form exploits a small second coefficient. No valuation depth, Frobenius equidistribution or primality assumption beyond good primes is used.

### 82.2 Uniform removal of short-relation incidences

Use T,L_T,Y,U of section77, and put H=(log log N)^3. For each far prime p>Y, r>U, define the shortest Euclidean lattice length ell(r,h). For U<r<=N, discard hits satisfying
    ell(r,h)^4 <= r H/log N.
Partition these r into dyadic bands R<=r<2R, clipping at U,N. All relation coefficients in the band are bounded by K=(2R H/log N)^(1/4) (round up for counting); (82.1) bounds the total log p by O(R H/log N). Because p>Y>N, the number of prime-hit incidences is O(R H/log² N). Each class hits at most N/r+1<=2N/r actual indices. Thus the affected indices per band are O(NH/log² N); summing O(log N) bands gives O(NH/log N).

For r>N discard hits satisfying
    ell(r,h)^4 <= NH.
Apply the symmetric bound with K=(NH)^(1/4), over all these r at once, without a prime ceiling. Each residue class hits at most one index. The bound on affected indices is again O(NH/log N). The sum of the two bounds is o(N/T); removing the affected indices preserves >>N/T disjoint reversal pairs.

Thus on retained pairs every far prime hit, independently of target order, obeys
    ell(r,h) > (r H/log N)^(1/4) for U<r<=N;
    ell(r,h) > (NH)^(1/4) for r>N.
These are new necessary arithmetic restrictions on all factors of the private high-high products, even when m/r=1. They are not lower bounds of order sqrt(r), and do not remove generic balanced lattices. In particular the earlier empirical normalized-shape results cannot be used as a theorem about how much residual integer incidence is captured.

### 82.3 Stronger directional exclusion for bounded coefficient of the target

Fix a positive integer B independent of N. In (82.1) with Z=B the budget is O_B((X+1)^3). Repeat the dyadic calculation using
    |a|³ <= r H/log N, 1<=|b|<=B, for U<r<=N;
    |a|³ <= NH,        1<=|b|<=B, for r>N.
The per-band count and the large-order count are exactly as in 82.2; again O_B(NH/log N) indices suffice to eliminate the entire sector. In particular on retained pairs no far prime can satisfy
    |b n-k r| <= (r H/log N)^(1/3)  (U<r<=N)
or
    |b n-k r| <= (NH)^(1/3)        (r>N)
for any integer k and any 1<=b<=B. This includes full-order targets near a bounded-denominator rational fraction of the reduction order. It excludes a thicker directional neighborhood than the isotropic fourth-root cutoff, while allowing r>N without an upper bound. B is fixed here; do not infer the same uniform bound for arbitrary growing B. More generally for rectangular cutoffs X,Z varying dyadically with r, the exact sufficient budget is sum_R (N/R+1)(X_R+1)Z_R(X_R²+Z_R²+1)/log N=o(N/T), together with the analogous no-period-weight budget for r>N. This can be used for nonconstant directional bounds with explicit uniform accounting.

### 82.4 Actual finite arithmetic replay and scope

Executed finite-field scan for p<6000 finding full-order targets with distinct relation shapes, followed by complete orbit walk and exhaustive shortest-vector enumeration at p=307. Here r=163 is prime and h=3,23,37,53 are the positive representatives up to sign. Output:
    h    t    oriented (z,y)    shortest(a,b)    ell²    ell²/r
    3    132  (176,285)         (-3,1)          10      0.0613496933
    23   175  (133,17)          (2,7)           53      0.3251533742
    37   268  (40,44)           (-7,9)          130     0.7975460123
    53   39   (269,164)         (4,3)           25      0.1533742331
All m=163. Enumeration minimized a²+b² over b=1,...,r and nearest centered a=-b h mod r, together with (r,0). This is exhaustive since (r,0) already gives a candidate of length r, and any |b|>r cannot improve it; reverse sign handles negative b. Executed code:
~~~python
from math import gcd
p=307;P=(1,1)
def add(A,B):
    if A is None:return B
    if B is None:return A
    x,y=A;z,w=B
    if x==z and (y+w)%p==0:return None
    l=((3*x*x-4*x+2)*pow(2*y,-1,p) if x==z else (w-y)*pow(z-x,-1,p))%p
    X=(l*l+2-x-z)%p;return X,(l*(x-X)-y)%p
Q=P;r=1;hits=[]
while Q is not None:
    t=(1-Q[0])%p
    if (t**6-30*t**4-24*t*t-1)%p==0:hits.append((r,t,Q))
    Q=add(Q,P);r+=1
assert r==163
for h,t,A in hits:
    if h>r//2:continue
    assert gcd(h,r)==1
    cand=[(r*r,r,0)]
    for b in range(1,r+1):
        a=(-b*h+r//2)%r-r//2
        cand.append((a*a+b*b,a,b))
    s,a,b=min(cand)
    assert (a+b*h)%r==0
    print(h,t,A,a,b,s,s/r)
~~~
These examples illustrate that full order does not imply one lattice shape; they are not statistical evidence about the moving far cutoffs. After all the removals from sections79-82, there are still >>N/T hybrid reversal pairs and the exact tail correlation equation holds on them. The remaining Liouville parity is not constrained merely by the absence of these short relations. Neither a correlation lower bound >-1, nor a bound eliminating the comparable-order balanced lattice population, has been proved. No full CI or independent review.


## 83. Certified seed negative-arc density below 1/13 and exact density-gap criterion

Status: rigorous numerical enclosure of the seed's geometric density, new two-sided density-gap inequality, and exact prime-83 one-clock predictor density. No independent full reflected positive-sign density bound proved. Independent review pending. Read sections43,45,47,49-53,75,77. Main and PR83 unchanged.

On progression n=1 mod M=13814060544 let G=sign(d_*), w=W(E_t), v=W(V_t)=G w. All densities below are relative to this progression. Write gamma=mu(G=-1). The earlier coarse bound gamma<1/12 can be sharpened by exact arithmetic.

### 83.1 Executed rigorous real quadrature

The primitive degree-eight F_* of section73 has exactly two real roots (SymPy exact Sturm count), isolated in intervals
    0.958646949744 < t_plus < 0.958646949745,
    -1.041932114578 < t_minus < -1.041932114577.
Together with the sign at zero, the poles and the sign near t=1 from below and t=-1 from below, the negative set on t<1 is precisely (t_plus,1) union (t_minus,-1). In z=1-t coordinates the two intervals are (0,1-t_plus) and (2,1-t_minus). As in section47, write g1(u)=u^4-2u²+2, g2(w)=2w^4-2w²+1, and I=2*(integral_0^1 g1^(-1/2)+integral_0^1 g2^(-1/2)). The numerator of gamma is twice the sum of integrals of g1^(-1/2) over (0,sqrt(1-t_plus)) and g2^(-1/2) over (1/sqrt(1-t_minus),1/sqrt(2)).

Executed exact rational/integer code (the first assertion used an unnecessarily tight lower rounded decimal and was corrected to the valid rounded-down bound below, then rerun PASS):
~~~python
from fractions import Fraction as Q
from math import isqrt
import sympy as s
x=s.symbols('x')
F=s.Poly(-46647*x**8-11663*x**7+92304*x**6+11634*x**5+54*x**4+11640*x**3-92376*x*x-11665*x+46665,x)
S=10**12
l1,h1=Q(958646949744,S),Q(958646949745,S)
l2,h2=Q(-1041932114578,S),Q(-1041932114577,S)
assert F.count_roots(-s.oo,s.oo)==2
for l,h in [(l1,h1),(l2,h2)]:assert F.eval(l)*F.eval(h)<0
M=1000000; Qs=10**10; den=M**4
uf=isqrt(int((1-h1)*M*M)); uc=isqrt(int((1-l1)*M*M))+1
vf=isqrt(int(M*M/(1-l2))); vc=isqrt(int(M*M/(1-h2)))+1
wf=isqrt(M*M//2); wc=wf+1
assert Q(uf,M)**2<=1-h1 and Q(uc,M)**2>=1-l1
assert Q(vf,M)**2*(1-l2)<=1 and Q(vc,M)**2*(1-h2)>=1
assert 2*wf*wf<=M*M<=2*wc*wc
def g1(i):return i**4-2*i*i*M*M+2*den
def g2(i):return 2*i**4-2*i*i*M*M+den
def bounds(g,a,b):
    lo=hi=0; A=g(a)
    for i in range(a,b):
        B=g(i+1);mn,mx=min(A,B),max(A,B)
        if g==g2 and 2*i*i<=M*M<=2*(i+1)**2:mn=den//2
        lo+=isqrt(Qs*Qs*den//mx)
        hi+=isqrt(Qs*Qs*den//mn)+1; A=B
    return lo,hi
A=bounds(g1,0,M);B=bounds(g2,0,M)
lo=bounds(g1,0,uf)[0]+bounds(g2,vc,wf)[0]
hi=bounds(g1,0,uc)[1]+bounds(g2,vf,wc)[1]
glo=Q(lo,A[1]+B[1]); ghi=Q(hi,A[0]+B[0])
assert Q(76853,10**6)<glo<ghi<Q(76856,10**6)<Q(1,13)
print(float(glo),float(ghi))
~~~
Endpoint mesh indices (203354,203355,699808,699809,707106,707107).
A=(8247302091407410,8247305021339599), B=(11935000570548172,11935008855819418), lo=1551088675091769, hi=1551124326007914. The actual enclosure is approximately (0.07685385751765493,0.0768556666693857), and the numerical midpoint-quality quadrature estimate is 0.07685480232922586 (not used in proof). Monotonicity of g1 on [0,1], the sole minimum 1/2 of g2 at 1/sqrt(2), and directed integer square-root bounds certify all mesh sums. Thus gamma<1/13 strictly, not just gamma<1/12.

### 83.2 Density gap in either direction

For finite prefixes of the progression denote fractions by d_N. The pointwise binary identity v=Gw implies
    d_N(v=+1)-d_N(G=-1)
      =d_N(w=+1,G=+1)-d_N(w=+1,G=-1).
Hence d_N(w=+1)>=|d_N(v=+1)-d_N(G=-1)|. Since d_N(G=-1)->gamma, any independent upper or lower limit point of the reflected positive-sign frequency different from gamma proves positive upper density of w=+1. In particular a reflected upper density >=1/13 gives original upper positive density >=1/13-gamma>1/13-0.076856>0.000067. A reflected limiting density below gamma works as well, not only one above gamma. If the reflected positive density exists and is rational (or algebraic), section51's certified transcendence of gamma_0 implies it cannot equal gamma; this is sufficient for H but not an independent rationality theorem. The density comparison uses the full reflected sign, and does not require computing it at every index. Under zero upper original positive density the reflected natural density is precisely gamma, and the two-sided inequality is saturated at zero. This also clarifies why mere positive density on this progression (section43), even for all finite deformations (section50), is not a contradiction.

### 83.3 Explicit 83-clock predictor and remaining obstacle

Let l=w_83(E_t) from section53. On this fixed progression l=-1 exactly for j=12 mod13, relative density 1/13. Real equidistribution in each congruence class gives exact independence of l and G. The simple predictor vhat=-G l is the reflected sign obtained by replacing the complementary original product w/l by -1, not the actual full sign nor a claimed full growing hybrid. Its positive density is
    gamma*(12/13)+(1-gamma)/13
      =1/13+(11/13)*gamma,
which by the exact enclosure above is between 0.1419532 and 0.1419549. The density gap from gamma is (1-2gamma)/13, about 0.0651. The predictor with opposite orientation has the complementary density, even larger. Therefore a sufficient independent approximation estimate is limsup d_N(v != vhat)<(1-2gamma)/13. Under H^- (eventual w=-1), the discrepancy is exactly the prime-83 hit class up to finitely many exceptions, hence tends to 1/13, too large. No bound on the actual discrepancy of this predictor has been proved. In particular a local density 1/13>gamma cannot be substituted for a density of full v=+1: other local signs may reverse it. The >38.6% bound of section47 concerns the hybrid of the different k=0 discriminant-absorbing twist, not this seed's absolute root numbers. The investigation sharpens the sufficient threshold and makes an explicit one-clock comparison but does not close the full arithmetic gap. No full CI or independent review.


## 84. Eight independent local root-number clocks and uniform coprime-period predictor margin

Status: exact finite-field scan and CRT certificate for eight independent actual local multiplicative signs, uniform finite/growing coprime-period predictor bound and quantitative sufficient discrepancy criterion. No bound on actual omitted arithmetic factors or proof of H. Independent review pending. Read sections53,55,59,75,83. These clocks are local root numbers, not the rare even-valuation vector of section55. Main and PR83 unchanged.

### 84.1 Executed finite-field scan

Fix M=13814060544, n=1+Mj, and G=sign(d_*). For p=3 mod4, p>=5, p!=23, the canonical original local formula on nP is l_p=-1 exactly at D(t)=0 with gamma(t)=2t(1-t²) a nonzero square mod p, and +1 otherwise. The hypotenuse cannot vanish at such p, and the t pole has good reduction. The local multiplicative sign is independent of the positive valuation at a D-hit. On the progression l_p has period dividing d_p=r_p/gcd(M,r_p). A scan below6000 for nonconstant local signs, sorted by negative density and then greedily choosing pairwise coprime periods, supplied the following eight (restricting the selected list to p=3 mod4):
    p     r_p   d_p  negative j residues
    83     39    13   12
    547    51    17   5
    307   163   163   13,71,79,137
    823   426    71   68
    1319  654   109   39
    4639  566   283   59,173
    4463  547   547   33,172
    1483  761   761   440,577
The periods are pairwise coprime (indeed prime). Their product Q=32841511989291317. The actual Python scan enumerated finite-field orbits with exact affine addition, computed every negative residue, and used gcd to select independent periods. Replaying the selected rows:
~~~python
from sympy import primerange
from math import gcd,prod
from fractions import Fraction as F
M=13814060544
rows=[]
for p in primerange(5,6000):
    if p==23:continue
    x=y=1; hits=[];r=1
    while True:
        t=(1-x)%p
        if (t**6-30*t**4-24*t*t-1)%p==0 and pow(2*t*(1-t*t)%p,(p-1)//2,p)==1:
            hits.append(r)
        if x==1:
            if (y+1)%p==0:break
            l=(3*x*x-4*x+2)*pow(2*y,-1,p)%p
        else:l=(y-1)*pow(x-1,-1,p)%p
        z=(l*l+1-x)%p;y=(l*(x-z)-y)%p;x=z;r+=1
    r+=1
    d=r//gcd(M,r)
    js=[j for j in range(d) if (1+M*j)%r in hits]
    if 0<len(js)<d:rows.append((F(len(js),d),p,r,d,js))
rows.sort(reverse=True)
sel=[];mod=1
for a in rows:
    if gcd(mod,a[3])==1:
        sel.append(a);mod*=a[3]
    if len(sel)==12:break
sel=[a for a in sel if a[1]%4==3]
Q=prod(a[3] for a in sel)
delta=(1-prod(1-2*a[0] for a in sel))/2
assert Q==32841511989291317
assert delta==F(5593499442892396,32841511989291317)
print(sel,Q,delta,float(delta))
~~~
The executed scan used float for sorting (no near ties in the selected rows); the exact Fraction arithmetic above reproduces its selected density calculation. The combined local sign L=product l_p has exact relative negative density delta=0.170317963579639, by CRT on the eight periods. This computation involves no orbit discriminant factorization. This is not a claim that L is independent of the full complementary product.

### 84.2 Uniform lower bound for ANY coprime-period multiplier

Write actual w=W(E_t)=L B, where B is the full complementary local product. For an arbitrary binary periodic multiplier B_0(j) of period K with gcd(K,Q)=1, put what=L B_0 and vhat=G L B_0. By CRT, L and B_0 have independent natural densities, and real equidistribution on each fixed congruence class gives independence of G from the pair. Hence if b is the density of B_0=+1,
    dens(what=+1)=delta+(1-2delta)b >=delta,
    dens(vhat=+1)=gamma+(1-2gamma)(delta+(1-2delta)b)
                >=gamma+(1-2gamma)delta.
The analogous inequalities hold for the negative signs of what and vhat. For vhat use gamma in the exact section83 enclosure: the lower bound is >0.22099 (about22.0993%), and its excess above gamma is about14.4139 percentage points. This holds for any finite product of local factors with periods coprime to Q and any constant multiplier. It also holds asymptotically for a changing periodic B_(0,N) with gcd(K_N,Q)=1 and log(3 K_N)(log log(10 K_N))^3=o(log N): uniform residue count and the real discrepancy estimate from section59 on modulus M Q K_N prove the same inequalities with o(1), regardless of the choice of signs on the K_N residues. For instance K_N can be the prime-to-Q part of lcm(1,...,floor(log N/(log log N)^4)). This absorbs arbitrary coprime-period local masks whose j periods divide that modulus, without having to know their individual sign densities. No independence of moving actual integer tail from the CRT state follows.

### 84.3 Exact sufficient discrepancy bound and remaining interacting sector

Let e_N be the relative fraction of j<N with B(j)!=B_(0,N)(j). The transfer identity gives equal discrepancy fractions for w versus what and v versus vhat. In particular
    lower positive frequency of w >= delta-e_N-o(1)
pointwise in N in the asymptotic inequality sense. Thus the sufficient condition liminf e_N<delta=0.1703179635... proves positive upper density of original positive signs. If limsup e_N<delta, it gives positive lower density. This improves on using the unconditioned reflected density gap alone, which requires e_N below (1-2gamma)delta=0.144138...; directly comparing the original predictor is stronger. One can also restrict the discrepancy to predictor-positive cells; a smaller error there than their known mass suffices, with no restriction elsewhere.

An eligible periodic B_0 may contain arbitrary coprime-period factors, not merely the constant -1 used in section83. However actual B also contains primes with reduction periods sharing a divisor of Q, and primes of large periods not captured by the chosen approximation. The former can potentially reproduce the L clock; the latter cannot be dismissed by CRT alone. Under H^- B=-L eventually, and every independent coprime-period predictor necessarily disagrees with B on at least delta-o(1) of all indices. This precisely identifies what a successful approximation estimate must beat. Finite-clock independence is not independence from the complement; the choice of eight primes does not prove an estimate on e_N. No actual full reflected density >gamma, absolute root-number evaluation, full CI or independent review.


## 85. A conductor obstruction to transferring the negative-arc auxiliary rank to ANY original rational parameter by a Q-isogeny

Status: unconditional local obstruction at all negative-d points of the certified progression, including the negative member of the two modified families on the section42 opposite-sign arc. No rank-transfer theorem by a different mechanism, and no H proof. Independent review pending. Read sections41–43,50,61–70,75–76. No new numerical execution or factorization. Main and PR83 unchanged.

### 85.1 A local restriction on the entire original circle family

For any s=u/v in Q in lowest terms put a=v²-u², b=u²+v². At every p>=5 with p=3 mod4, b is a unit: otherwise the nonsquareness of -1 in F_p and primitivity would contradict b=0 mod p. Thus the original model E_s has p-integral coefficients A=a/b, B=2uv/b and satisfies A²+B²=1. If its discriminant is nonzero modulo p it has good reduction. If it vanishes, then 4A³+27B²=0 mod p and A must be a unit (otherwise B²=1 and p>=5). Hence c4=-192A is a unit, giving multiplicative reduction on a minimal model. In particular
    v_p(N(E_s)) in {0,1} for EVERY s in Q and every p>=5 with p=3 mod4.
The same holds at the parameter infinity (A=-1,B=0), if included. This restriction is not limited to the original nP branch, to a fixed progression, or to any bounded collection of candidate destination parameters.

### 85.2 Negative seed twist has a forbidden additive prime

On the progression n=1 mod 13814060544 of section41, take d=d_*(t_n)<0. The archived local proof gives d square in Q_2 and Q_3 and square units at all p>=5 of multiplicative reduction of E_t; the exceptional prime is avoided. Since d is negative and its 2-adic squareclass is trivial, the squarefree integer representative d_sf of its rational squareclass is odd and satisfies d_sf=1 mod4. Writing d_sf as minus a positive odd squarefree integer, its positive absolute value is 3 mod4. Thus at least one odd prime p=3 mod4 divides d_sf, equivalently v_p(d) is odd. The 3-adic square condition excludes p=3, so p>=7. The argument needs no factorization algorithm to prove existence. Equivalently the Hilbert reciprocity product for (-1,d) forces a negative odd local symbol.

By 85.1, E_t has good or multiplicative reduction at this p. The latter is impossible because d is square locally at its multiplicative primes. Thus E_t has GOOD reduction and V=E_t^(d) is its ramified quadratic twist at p. After replacing d locally by a square-equivalent element of valuation1, its short integral twist model has v_p(Delta)=6, with v_p(c4)>=2, and is minimal (a nonminimal discriminant would have valuation at least12). It has additive potentially good reduction (I0* at p>=5) and conductor exponent2. Alternatively the l-adic representation of E_t is unramified at p, whereas its twist by the tamely ramified quadratic character has a zero-dimensional inertia-fixed subspace and Swan conductor0, giving Artin conductor2 immediately. Consequently
    v_p(N(V))=2, whereas v_p(N(E_s))<=1 for all rational s.
Q-isogenous elliptic curves have isomorphic rational l-adic representations for l not p (the inverse isogeny exists up to multiplication), hence identical Artin conductors at p. Therefore V is not Q-isogenous to ANY E_s on the original rational unit-circle family. This is a specialization-by-specialization obstruction on the entire negative arc, stronger than the generic fixed-multiplier pole obstruction of section76. It also excludes any nonconstant Q-morphism of smooth projective elliptic curves from V to an original E_s, since after translating the image of O such a morphism is an isogeny.

The argument applies without change to each fixed k of section43 on its certified progression wherever d_k<0, and each fixed finite deformation of section50 on its common progression wherever e_m<0. In particular in section42 on the common progression and the specified interval with d_12<0<d_24, the negative member C_12 has the conductor obstruction. If original signs are eventually -1, this is precisely the member with positive sign throughout that interval. It does not follow that the positive-d member C_24 always has such a forbidden prime; the argument is explicitly for negative twists with the local-square hypotheses.

### 85.3 Why the quadratic-field rank does not descend automatically

For a nontrivial rational squareclass d and L=Q(sqrt(d)), E^(d)(Q) identifies with the subgroup of E(L) on which sigma in Gal(L/Q) acts by negation, up to the usual 2-torsion ambiguity in decomposition. On tensoring with Q the plus and minus eigenspaces have dimensions rank E(Q) and rank E^(d)(Q), respectively. Thus
    rank E(L)=rank E(Q)+rank E^(d)(Q).
A twist point (x,y) in d y²=f_t(x) maps to (x,sqrt(d)*y) in E(L), whose trace P+sigma(P) is O. Two independent twist points therefore supply no independent rational point by trace, even when E already has its rational section. On the negative arc the quadratic extension is imaginary and nontrivial. Under rank parity the positive twist sign, together with the nontorsion section, supplies rank>=2 on the twist, giving rank>=3 of E over this quadratic field; without rank parity, use the 2-primary Selmer-corank version and its usual Sha qualification. It does not imply rank>=2 over Q.

For the two auxiliary parameter-base curves J,J' an isogeny of bases synchronizes the parameters; it is not an isogeny of the specialized fibres E_t and V_t, and the archived rank profile of section66 does not supply specialization rank transfer. The conductor obstruction rules out the straightforward route of mapping the positive negative-arc auxiliary fibres to any member of the original family by isogenies over Q, even allowing the destination parameter to vary arbitrarily. It does not exclude a more complicated correspondence producing rank jumps at other rational parameters, or an independent descent theorem relating the ranks. No such construction is established here. The original H remains open; the opposite-sign theorem proves an infinitude in the enlarged union, not necessarily in the original family. No full CI, independent review or new arithmetic simulation.


## 86. Beyond isogenies: product-to-K3 Hodge obstruction and explicit ramified two-elliptic correspondence

Status: unconditional obstruction to dominant single-valued rational maps from arbitrary finite products of elliptic curves to the original K3, and to any rational map into the orbit-lifted family from products of the negative-arc auxiliary fibres. Explicit genus-four common cover and Jacobian decomposition; actual rational seed and finite exact square-test replay PASS. No rank or sign transfer theorem from the ramified cover. Independent review pending. Consulted canonical paper (definition of H, geometric Picard rank16, constant-x covers), sections61–72,76,85. Main and PR83 unchanged. Strict Problem H is positive-root-number infinitude on nP, not just rank>=2 at arbitrary rational t; even an infinite rank>=2 result alone need not imply H because odd rank>=3 is possible.

### 86.1 Hodge obstruction, including variable destination parameter

Let S denote the original smooth projective elliptic K3 surface, with geometric Picard number16 as established in the canonical paper. Its rational transcendental Hodge structure T(S) has dimension22-16=6 and is simple. Indeed any nonzero proper sub-Hodge structure not containing H^(2,0) would be of type(1,1), hence algebraic by the Lefschetz (1,1) theorem, impossible in T(S). If it contains H^(2,0), take its polarizable Hodge orthogonal complement, which would likewise be algebraic, hence zero. This is the usual simplicity argument for the transcendental part of a projective K3.

For a product A=E_1 x ... x E_r of any finite list of complex elliptic curves, Kunneth gives H²(A,Q) as the direct sum of H²(E_i,Q) of dimension1 and H¹(E_i,Q) tensor H¹(E_j,Q) of dimension4. No nonzero Hodge homomorphism from the simple dimension6 T(S) to any of these summands exists (nonzero would be injective). Thus Hom_Hdg(T(S),H²(A,Q))=0. This holds whether the curves are mutually isogenous or not. In the two copies of V_t case the simpler dimension argument uses b2(A)=6 and rho(A)>=3.

If a dominant rational map A -> S existed, resolve its indeterminacy by smooth blowups of A in characteristic0. On H² these add only divisor classes of type(1,1), to which T(S) likewise has no nonzero Hodge map. The resulting morphism has nonzero pullback of the holomorphic two-form of S since it is dominant in characteristic0. This contradicts the preceding Hodge calculation. Therefore no such dominant rational map exists, even over C. This is for fixed source elliptic fibres, not for total spaces in which the input parameter itself moves, and does not rule out rational maps with curve image. An arbitrary multivalued algebraic correspondence can still be dominant in both directions; its induced H² trace from T(S) into H²(A) must vanish, but its individual branches need not be constant. Do not infer nonexistence of multivalued correspondences from vanishing of that cohomological map.

For the standard rational-map rigidity input below see Milne, Abelian Varieties, rigidity theorem and extension of rational maps, also the HTML exposition https://alexjbest.github.io/buntes/sec-rational-maps-avs.html (search excerpt checked). The Hodge calculation above is independent of any Kummer classification theorem.

### 86.2 Stronger constancy when the destination explicitly lifts to the original orbit base

Let X be a smooth projective model of the original surface pulled back to J via t=1-z. Fix a source negative-arc specialization V on the certified progression of section85. Its conductor has a prime p>=7, p=3 mod4, of exponent2, whereas J has discriminant -256 and good reduction there. Thus Hom_Q(V,J)=0. By section85 Hom_Q(V,E_s)=0 for every smooth original rational parameter s. For any r>=1 a Q-rational map V^r -> X with image meeting the smooth elliptic-fibre locus gives a rational map V^r -> J by projection. A rational map between abelian varieties extends and is a homomorphism plus translation. Since Hom_Q(V^r,J)=0, its projection is constant at a rational point of J. The remaining rational map to the fixed smooth E_s is also constant by Hom_Q(V^r,E_s)=0. The argument includes products of several different negative-arc auxiliary fibres having the same conductor obstruction. It does not require a dominant map or preservation of source parameter. If a formula outputs only s in P1 and provides no rational lift to J, this second theorem does not automatically apply; the Hodge non-dominance result still applies to its map into S. Singular fibre images give no smooth rank-jump specialization.

Thus a rational formula in arbitrarily many independent points on those fixed auxiliary fibres cannot nontrivially output a point together with its orbit lift. In particular no new rational Mordell-Weil directions are created in this way. A finite etale cover of an abelian product over C is, componentwise, another abelian variety isogenous to the product (after choosing an origin). Its rational Hodge H² is unchanged up to isomorphism, so the dominance obstruction survives such covers. A connected generically finite cover that evades this route by dominating S must not be etale after resolving the rational-map setup; no general obstruction to ramified covers asserted.

### 86.3 An explicit ramified correspondence that DOES vary the lifted parameter

Fix an actual t=t_n on the first branch for which f_t is irreducible (all but finitely many by section67), d=d_*(t) nonzero, and x_*=144-6B/A. Let z0=1-t, w0=y(nP), c=x_*-z0. Define the normalization of the fibre product
    C_t: d u²=f_t(z+c),  w²=g(z)=z³-2z²+2z.
There are rational morphisms
    C_t -> V_t, (z,u,w) -> (z+c,u)
    C_t -> J,   (z,u,w) -> (z,w).
The curve has the explicit rational seed (z0,1,w0). The finite branch loci of the two cubic double covers are disjoint: f_t(z+c) is irreducible cubic, whereas g is a product of a rational linear and an irreducible quadratic. Both are squarefree and both branch at infinity. Their squareclasses are independent over Qbar(z), since each has private simple zeros. The connected biquadratic cover has exactly seven branch points on P1 (six finite and infinity), with inertia2 at each, including the shared infinity. Riemann-Hurwitz gives 2g(C_t)-2=4*(-2)+7*2=6, hence genus4.

The third quadratic quotient is
    H_t: d h²=f_t(z+c) g(z)
with h=u w, smooth genus2 (squarefree degree6). Pullbacks from the three quotient curves identify their holomorphic one-form spaces with the three nontrivial character eigenspaces of the Klein-four action, of dimensions1,1,2. They span all four holomorphic differentials, so the induced homomorphism from the product of their Jacobians to Jac(C_t) is an isogeny over Q:
    Jac(C_t) ~_Q V_t x J x Jac(H_t).
Thus if V_t has rank>=2 the common cover has Jacobian rank>=3, not rank>=2 on an original fibre. Faltings gives only finitely many C_t(Q) for each fixed t, and the construction does not convert the MW rank of Jac(C_t) into infinitely many rational points of C_t.

More generally replace z+c by a z+b with a!=0 rational. The same irreducibility/disjointness/genus argument holds. Given two rational auxiliary points with distinct x-coordinates x1,x2, and two chosen rational points of J with distinct coordinates z1,z2, take a=(x2-x1)/(z2-z1) and b=x1-a z1. Then both pairs lie on this ramified correspondence, so it really can match auxiliary points to different original orbit parameters. But the matching parameters were prescribed rather than generated by the extra rank. This transports the base coordinate only, not a rational point on E_(1-z). For example if one wants to use the transported auxiliary x as a coordinate on the original fibre, another square condition f_(1-z)(a z+b) in Q² must still be imposed; the two displayed equations do not imply it. Another possible output coordinate can be considered, but an explicit rational point independent of the known x=2 section must be certified separately. A freely varying affine correspondence is not itself a rank-transfer theorem.

### 86.4 Executed exact checks

Python Fraction arithmetic on J, with SymPy for the first polynomial check. At n=5, t=34440/34969, z0=529/34969, w0=1128863/6539203, x_*=-9164688336/36717361, c=-320499409905553/1283969396809. The computed d is negative. SymPy confirmed f_t(z+c) irreducible, gcd(f_t(z+c),g)=1, and the degree-six product squarefree. Substituting (z0,1,w0) verifies both equations exactly. This small example is NOT claimed to lie on the huge certified local-square progression of section85.

Also executed the following square-test scan, using the default shift c anchored at the known section (not a freely chosen affine shift).
~~~python
from fractions import Fraction as F
from math import isqrt
P=(F(1),F(1))
def add(A,B):
    if A is None:return B
    if B is None:return A
    x,y=A;z,w=B
    if x==z and y==-w:return None
    l=(3*x*x-4*x+2)/(2*y) if A==B else (w-y)/(z-x)
    X=l*l+2-x-z
    return X,l*(x-X)-y
def sq(q):
    return q>=0 and isqrt(q.numerator)**2==q.numerator and isqrt(q.denominator)**2==q.denominator
R=None;pts={}
for n in range(1,26):
    R=add(R,P);pts[n]=R
for n in range(2,10):
    z0,w0=pts[n];t=1-z0;A=(1-t*t)/(1+t*t);B=2*t/(1+t*t)
    xs=144-6*B/A;d=xs**3+4*A*xs-8*B;c=xs-z0
    hits=[]
    for m,(z,w) in pts.items():
        x=z+c;q=(x**3+4*A*x-8*B)/d
        if sq(q):hits.append(m)
    print(n,hits)
~~~
Output: 2 [2], 3 [3], 4 [4], 5 [5], 6 [6], 7 [7], 8 [8], 9 [9]. All 200 tests performed, only the eight diagonal seeds passed. This is a finite check, not evidence of an effective uniform bound on C_t(Q) or a theorem ruling out additional rational points.

The concrete next route must use a ramified, genuinely arithmetic correspondence, potentially varying with input t or involving a higher-dimensional non-product source; the Hodge and rigidity results exclude the single-valued formula shortcut. Existence of the common genus-four cover and its rank decomposition do not settle the extra square condition or independence in an original fibre. Strict H additionally requires a sign conclusion (or, e.g., an even Selmer-corank certificate), not merely an unrestricted rank jump. No full CI, new Selmer calculation, or independent review.


## 87. Whole-first-branch joint-sign density, parity-conditioned gap, and an all-odd-index clock predictor

Status: exact full relative-sign densities and deterministic joint-positive inequalities; new actual finite-field scan p<10000 on all three odd classes modulo6 and rigorous >8.9% whole-index joint-positive predictor margin. Full joint-positive density lower bound remains open: the predictor discrepancy is NOT controlled. Independent review pending. Read canonical H definition, sections53,58,75,77,83,84,86. Main and PR83 unchanged.

### 87.1 Exact relative-sign density and a simple two-marginal criterion

Write w_n=W(E_tn), v_n=W(V_tn), R_n=w_n v_n=(-1)^(n+1)G_n C_*(n), G_n=sign(d_*). Re-executed the entire section83.1 Sturm and directed integer-square-root quadrature in the local Python container: exactly two real F roots and certified gamma=mu(G=-1) enclosure
    0.07685385751765493 < gamma < 0.0768556666693857
where decimals are rounded displays of rational bounds; safe outward bounds 0.0768538575 and 0.0768556667. All assertions passed. This real density applies on EVERY fixed progression, including both parities, by real elliptic equidistribution. Let epsilon be the global density of C_*=-1 from section75.2:
    epsilon=(2/47965488)*(1-1/(2*(767397887+1))).
The exceptional event lies entirely among even indices, and is approximable in density by finite congruence cylinders by the section75 isometry. Thus it is independent of the real sign in the density sense: the density of its intersection with G=-1 is epsilon*gamma. The odd indices have R=+1 at G=+1, hence global mass (1-gamma)/2. The even indices have R=+1 at G=-1 except that the exceptional correction exchanges the real conditions, giving global mass gamma/2+(1-2gamma)epsilon. Therefore the exact global relative-sign densities are
    D_+=1/2+(1-2gamma)epsilon,    D_-=1/2-(1-2gamma)epsilon.
In particular they differ from 1/2 by <4.17e-8. This formula accounts for the exceptional correction rather than ignoring it. No absolute-sign independence is used.

Let a_N,b_N,c_N be finite fractions over all n<=N of w=+1,v=+1,and (w,v)=(+1,+1). The exact pointwise counting identity is
    2 c_N=a_N+b_N-d_N(R=-1).
It gives liminf c_N >= (liminf a_N+liminf b_N-D_-)/2. In particular lower positive densities >=1/3 for BOTH full families would give lower joint-positive density >=1/12+(1-2gamma)epsilon/2. Lower densities >=1/4 for both would already suffice by the strictly positive exceptional correction (tiny margin); a strict sum >1/2 suffices without using the correction. Neither marginal bound is proved here. Unconditionally the union of positive member events has lower density at least D_- and at least one family has upper positive density >=D_-/2, not necessarily both families. The relative identity is compatible with w=-1 everywhere and v=-R, in which case c_N=0.

### 87.2 Use the entire odd-index population, not the huge seed progression

Among odd indices, R=G with no exception, so the equal-sign density is 1-gamma>0.9231443333. If b_o(N) is the fraction of odd n<=N with v_n=+1, the conditional joint-positive fraction among those odd indices is >= b_o(N)-d_o(G=-1). Hence global lower joint-positive density is >= (liminf b_o(N)-gamma)/2 (or zero if RHS negative). This makes the sufficient reflected lower-density threshold about7.6855% on ALL odd indices, with absolute index density 1/2 rather than 1/13814060544. The corresponding limsup criterion yields positive upper density. On even indices R=+1 has conditional density gamma+2(1-2gamma)epsilon; under H^- the reflected positive density there is 1-gamma-2(1-2gamma)epsilon. Thus if reflected parity-conditioned positive frequencies have limits b_o,b_e, the exact discrepancy inequality from section83 gives
    lower original positive density >= (|b_o-gamma|+|b_e-(1-gamma-2(1-2gamma)epsilon)|)/2.
Under zero original upper positive density the two reflected frequencies must equal the respective prescribed values; the contrast b_e-b_o then equals (1-2gamma)(1-2epsilon), about0.84629. This is another sufficient density-gap test, not a proof of parity mixing. The odd conditional criterion directly targets joint-positive signs, not just H.

### 87.3 Executed expanded local-clock scan and an unconditional predictor margin on all odd indices

Partition odd indices into n=h+6j, h=1,3,5. For every p<10000 with p=3 mod4, p>=7, p!=23, enumerated the complete finite-field orbit of P, using the exact local sign formula of section84.1. On each class keep nonconstant local clocks, sort by decreasing exact negative duty cycle, and greedily keep pairwise coprime j-periods. This is a reproducible selection, not an optimality assertion. The replay below was executed in the local Python container, with exact Fraction arithmetic and no factorization of orbit discriminants:
~~~python
from sympy import primerange
from fractions import Fraction as F
from math import gcd,prod
pool=[]
for p in primerange(7,10000):
    if p%4!=3 or p==23:continue
    x=y=1;r=1;hits=[]
    while True:
        t=(1-x)%p
        if (t**6-30*t**4-24*t*t-1)%p==0 and pow(2*t*(1-t*t)%p,(p-1)//2,p)==1:
            hits.append(r)
        if x==1:
            if (y+1)%p==0:break
            l=(3*x*x-4*x+2)*pow(2*y,-1,p)%p
        else:l=(y-1)*pow(x-1,-1,p)%p
        z=(l*l+1-x)%p;y=(l*(x-z)-y)%p;x=z;r+=1
    r+=1
    if hits:pool.append((p,r,hits))
deltas=[]
for h in [1,3,5]:
    rows=[]
    for p,r,hits in pool:
        d=r//gcd(r,6);js=[j for j in range(d) if (h+6*j)%r in hits]
        if 0<len(js)<d:rows.append((F(len(js),d),p,r,d,js))
    rows.sort(reverse=True);sel=[];q=1
    for a in rows:
        if gcd(q,a[3])==1:
            sel.append(a);q*=a[3]
    delta=(1-prod(1-2*a[0] for a in sel))/2;deltas.append(delta)
    print(h,[(a[1],a[3],len(a[4])) for a in sel],delta)
Ghi=F(768556667,10**10)
assert (1-Ghi)*sum(deltas)/6>F(89,1000)
~~~
Actual selected triples (p, period, negative class count), h=1 and5 identical in these triples (residues differ):
    (83,13,1),(547,17,1),(307,163,4),(823,71,1),(1319,109,1),(9283,139,1),(4639,283,2),(9391,385,2),(6247,509,2),(4463,547,2),(1483,761,2),(3539,1787,4),(1747,899,2),(2131,1031,2),(6907,1151,2),(2851,1451,2),(3347,1679,2),(4987,843,1),(4003,2003,2),(9767,2479,2),(5227,2633,2),(5779,2903,2),(7907,3967,2),(9787,4897,2).
h=3:
    (83,13,2),(307,163,4),(4639,283,2),(9391,385,2),(6247,509,2),(4463,547,2),(4219,703,2),(1483,761,2),(3539,1787,4),(1747,899,2),(2131,1031,2),(6907,1151,2),(6803,1153,2),(2851,1451,2),(3347,1679,2),(4003,2003,2),(5227,2633,2),(5779,2903,2),(7907,3967,2),(9787,4897,2).
Thus the exact negative densities of the CRT products L_h, using the product formula of section84, are
    delta_1=delta_5=0.19106609697220178...,
    delta_3=0.19691479032390505....
Mean delta over the odd classes is 0.19301566142276952....
For each h, let B_h be the actual complementary product w/L_h. For ANY periodic B0_h with period coprime to the product of the selected j-periods, define what=L_h B0_h, vhat=G what. CRT gives both signs of what conditional density >=delta_h. The real sign is independent of these periodic factors, so the simultaneous positive PREDICTOR event G=+1, what=+1 has conditional density >=(1-gamma)delta_h. Taking the three classes (each global density1/6), the global predictor joint-positive density from odd indices alone is >=(1-gamma)(delta_1+delta_3+delta_5)/6 >0.0890906570 using the safe rational gamma upper bound. Equivalently >17.8181% conditional on odd indices. The guarantee is uniform over all fixed coprime-period B0_h, including constant signs. No requirement that the actual complementary product be independent, periodic or approximable is assumed in this predictor calculation.

Let e_N be the fraction of ALL n<=N that are odd, G=+1 and have B_h != B0_h in their class. Actual global joint-positive count divided by N is >=0.0890906570-e_N-o(1). In particular limsup e_N<0.08909 would establish positive lower joint-positive density, and liminf e_N<0.08909 suffices for positive upper density. Only discrepancy on equal-sign odd indices matters, and it is enough to control it on the predictor-positive subset alone. Under absence of any positive upper joint-positive density the actual complement must equal -L_h on the equal-sign odd population outside a density-zero set, forcing at least the stated discrepancy for any chosen coprime-period predictor. The scan proves an explicit available margin on a much larger index set than section84, NOT a bound on e_N. Other local factors may share clock periods or reproduce the clocks through their full arithmetic dependence. No full global root-number computation or tail estimate in this turn, and no proof of actual positive joint density. No full CI or independent review.


## 88. Complete finite clock-interaction absorption and a phase-resampling tail criterion

Status: actual Python finite-field scan of ALL primes 5<=p<10000 except23, exact CRT phase-state calculation and rational Bonferroni optimization executed. Every interacting local factor in that finite range is incorporated rather than discarded. Uniform finite-product joint-positive density >7.3954% of all indices, and a new sufficient comparison bound on tail changes (not tail signs). Full untruncated simultaneous positive density remains open. Independent review pending. Read sections53,75,77,83,84,87 and canonical local formula. Main and PR83 unchanged.

### 88.1 Full interacting set for the period-13 coordinate

On n=h+6j, h=1,3,5, enumerate local multiplicative negative hits at every p<10000, p>=5,p!=23 (not just p=3 mod4 as in section87). The formula is -1 precisely when D(t)=0 and gamma(t)=2t(1-t²) is a square unit; at odd hypotenuse primes the local sign is +1 by the square-hypotenuse first-branch law, and at a pole t the original has good reduction. The local factors at2,3 and23 can be treated separately as period-coprime to the coordinates selected below; at23 the multiplicative local sign has period dividing10 in n (eligibility depends on t mod23, not on positive valuation). Constant factors can always be absorbed in an arbitrary multiplier.

For the prime coordinate q=13, write each nonconstant j-period d=q^a k, gcd(k,q)=1. The COMPLETE list with a>0 and nonempty negative hit sets from the scan is:
    h=1:
     (p,d,hits)=(83,13,[9]),(631,169,[11,45]),(1187,611,[95,312]),(5639,481,[61]),(7867,3913,[546,758])
    h=3:
     (83,13,[4,8]),(631,169,[67,101]),(1187,611,[108,502]),(7867,3913,[1850,2062])
    h=5:
     (83,13,[3]),(631,169,[123,157]),(1187,611,[298,515]),(5639,481,[419]),(7867,3913,[3154,3366]).
All k=1,47,37,301 are pairwise coprime apart from repeated1. Conditional on j modulo the prime-to-13 part of the complete period, the 169 possible 13-phases are uniform. For each p, its negative phases are determined by the hits agreeing with the conditioned j mod k. Take their symmetric difference over p. The exact distribution of the number Z of negative phases is:
    h=1,5: Z=2,15,28,41 with probabilities (13457,485140,24770,72)/523439.
    h=3: Z=2,15,28 with probabilities 2/14147,16/329,13457/14147.
In particular Z<169/2 on EVERY conditioned phase fibre, and Z>0 on every fibre. Multiplying by any sign of period coprime to13, irrespective of its dependence on all k coordinates, cannot reduce the positive fraction below Z/169 in that fibre. The exact averaged worst-case positive densities are 8000526/88461191=0.09044108393250097 for h=1,5 and 387120/2390843=0.16191778381098215 for h=3. Both exceed the respective single-clock margins 1/13,2/13. This includes all other local factors below the cutoff, rather than neglecting the shared-period ones. It is not a claim of independence from every actual local factor of arbitrarily large prime.

### 88.2 Multiple-coordinate bound that absorbs ALL finite interactions

For any finite set Q of prime coordinates, write d=a k for each local j-period, with a supported on Q and k coprime to all Q. Retain the entire collection I_Q of nonconstant local factors with a>1 below the cutoff, not just a selected independent subcollection. Condition on j modulo the Q-free part K of their common period, enlarged to incorporate any desired Q-free multiplier. The Q-primary part A of the common period is coprime to K. CRT makes the A phases uniform. For each p let c_p be the maximum, over residues v mod k, of the number of its negative hit residues that reduce to v. Its conditional negative duty is at most c_p/a. For the product L of ALL interacting signs, its conditional negative fraction f satisfies
    0<=f<=C=sum_(p in I_Q)c_p/a.
If C<=1/2, the minority phase density is exactly f in each fibre. Multiplication by any Q-free periodic sign cannot decrease the positive (or negative) fraction below f. Let b_p be the marginal negative frequency #hits/d and b_pq the exact joint negative frequency, obtained by summing 1/lcm(d_p,d_q) over compatible pairs of hit residues (compatibility mod gcd). The elementary pointwise inequality 1_(number of negative factors odd)>=k-2*binom(k,2) for every nonnegative integer k gives
    E f >= D=sum b_p-2 sum_(p<q)b_pq.
This is an exact second Bonferroni bound; no independence of the interacting factors is required.

Executed search over every nonempty subset of {13,17,163,71,109,139,283,509,547,761}, retaining only C<=1/2 and maximizing this lower bound D on each odd class. Actual best certificates in this restricted search:
 h=1,5: Q={13,163,71,109,139,283,509,547,761};
 I_Q={83,307,631,823,1187,1319,1483,4463,4639,5639,6247,7867,9283};
 D=134708098564243374437879231/930071281379272265585882257=0.14483631659336332;
 C=696169575810131043799/1776847505400385270463=0.39180040700975066.
 h=3: Q={13,17,163,283,509,547,761};
 I_Q={83,307,631,1187,1483,2393,4463,4639,6247,7517,7867};
 D=64572820854805625191/338085012196797178040=0.1909958102999792;
 C=13450234911154900/28080150514684151=0.4789944022601045.
These are lower bounds for every product of the interacting factors times any Q-free multiplier. In particular the ENTIRE finite local root-number product below10000 has both signs at these lower densities. By real equidistribution on every fixed congruence cylinder, the predictor joint-positive density on all odd indices with G=+1 is at least (1-gamma)(2D_1+D_3)/6 >0.07395439 of ALL indices. The new margin is smaller than the section87 independent-clock predictor (0.08909) but does not omit interacting factors within the finite cutoff. The geometric gamma upper bound is inherited from section83/87; not recomputed this turn. The same proof allows any finite further multiplier with Q-free period, but not arbitrary full infinite q-free pointwise products unless approximation in density is established.

### 88.3 A different sufficient comparison: tail PHASE changes instead of its absolute sign

For each class choose fixed A,K as above for the ENTIRE finite local product T_h (including any fixed extra Q-free periodic multiplier), and consider shifts j->j+sK for s=0,...,A-1. In the average over s these shifts resample the Q-primary phase uniformly, preserving the complementary residue. The exact averaged density of pairs on which T_h reverses is 2 E[f(1-f)]>=2(1-C)D, since the Q-free multiplier is unchanged. Denote this lower bound by M_h. For each fixed s, both endpoint real signs G=+1 have joint Haar mass at least1-2gamma by the union bound, regardless of the real rotation displacement of 6sK. Real equidistribution on each congruence class makes this joint arc independent of the finite sign-reversal event. Therefore the average density of pairs with both G=+1 and T_h reversed is at least (1-2gamma) M_h, measured within class h.

Write full w=T_h Z_h, where Z_h is the actual complementary product. On such a pair, if Z_h agrees at both endpoints then the full original signs are opposite, and since both endpoints have R=G=+1 one of the two has simultaneous positive original/reflected signs. Let e_h(N) be the average over s of the fraction of class-h starts j<N (in that class's coordinate, with finitely many shifted endpoints outside the prefix harmless) satisfying G_j=G_(j+sK)=+1, T_h(j)!=T_h(j+sK) and Z_h(j)!=Z_h(j+sK). Counting pairs by the at-most-two endpoint incidences of a fixed shift and averaging yields the finite-prefix lower bound, after o(1) boundary and equidistribution errors,
    d_h(joint positive) >= ((1-2gamma)M_h - e_h)/2-o(1).
For common original-index prefixes define e=(e_1+e_3+e_5)/6 with each e_h evaluated at its corresponding class prefix length. The resulting global lower bound from odd indices is
    d(joint positive) >= (1-2gamma)(2 M_1+M_3)/12 - e/2 - o(1).
Actual exact Fraction calculation with the safe gamma upper bound gives M_1>=0.17617877760458095, M_3>=0.1990197726223127 (decimal displays), and global margin >0.03888536. Thus limsup e<0.07777073 suffices for positive lower simultaneous-positive density, and liminf e below the same threshold suffices for positive upper density. Only tail changes on finite-product reversal pairs with both real signs positive matter; neither the full tail mean nor its absolute sign needs approximation. The phase family is finite, though potentially very large; all shifts and moduli are fixed before taking N to infinity. Under zero upper joint-positive density the tail must compensate essentially every such pair. This is not a proved bound on e. In particular disjoint prime supports, or the finite calculation alone, do not imply e small. Compared with section53 the test averages all phases and does not require a near-real-return shift; compared with section77 it is on a fixed positive-density equal-sign sector, but its finite cutoff is fixed rather than growing.

### 88.4 Reproducible executed scan and arithmetic

The following core was executed in Python with exact modular and Fraction arithmetic. It reproduces the selected sets and lower bounds (the single-coordinate phase distribution above was separately computed by enumerating the small prime-to-13 residue-state choices and XORing 169-bit masks).
~~~python
from sympy import primerange
from fractions import Fraction as F
from math import gcd
from itertools import combinations
pool=[]
for p in primerange(5,10000):
    if p==23:continue
    x=y=1;r=1;hits=[]
    while True:
        t=(1-x)%p
        if (t**6-30*t**4-24*t*t-1)%p==0 and pow(2*t*(1-t*t)%p,(p-1)//2,p)==1:hits.append(r)
        if x==1:
            if (y+1)%p==0:break
            l=(3*x*x-4*x+2)*pow(2*y,-1,p)%p
        else:l=(y-1)*pow(x-1,-1,p)%p
        z=(l*l+1-x)%p;y=(l*(x-z)-y)%p;x=z;r+=1
    r+=1
    if hits:pool.append((p,r,hits))
qs=[13,17,163,71,109,139,283,509,547,761]
for h in [1,3,5]:
    rr=[]
    for p,r,hs in pool:
        d=r//gcd(r,6);js=[j for j in range(d) if (h+6*j)%r in hs]
        if 0<len(js)<d:rr.append((p,d,js))
    pairs={}
    for i,(p,d,js) in enumerate(rr):
        for pp,dd,jjs in rr[i+1:]:
            g=gcd(d,dd);v=F(sum((j-jj)%g==0 for j in js for jj in jjs),d*dd//g)
            if v:pairs[p,pp]=v
    best=None
    for l in range(1,len(qs)+1):
        for Q in combinations(qs,l):
            inc=[];cap=F(0)
            for p,d,js in rr:
                k=d
                for q in Q:
                    while k%q==0:k//=q
                a=d//k
                if a==1:continue
                by={}
                for j in js:by[j%k]=by.get(j%k,0)+1
                cap+=F(max(by.values()),a);inc.append((p,d,js))
            if cap>F(1,2):continue
            D=sum(F(len(js),d) for p,d,js in inc)-2*sum(pairs.get((p,pp),F(0)) for i,(p,d,js) in enumerate(inc) for pp,dd,jjs in inc[i+1:])
            if best is None or D>best[0]:best=(D,Q,cap,inc)
    print(h,best[0],best[1],best[2],[p for p,d,js in best[3]])
~~~
No full global root-number calculation, full CI, proof of the complementary phase-change inequality, or independent review.


## 89. Positive-density disjoint phase matching with growing smooth-order absorption and private far support

Status: exact finite-clock parity probabilities (all intersections) independently executed; unconditional asymptotic density of disjoint matched reversal pairs with moving shifts, simultaneous positive real signs, and ALL growing Q-free smooth-order factors frozen. Improved far-sector removal at positive-density scale. Full tail agreement on these pairs remains open. Read sections59,75,77,79–82,87–88. No main or PR83 changes, no full CI or independent human review.

### 89.1 Exact finite parity probabilities, not only Bonferroni bounds

Re-executed the complete finite-field scan of 5<=p<10000 except23 in the local Python container (74 primes with at least one negative hit), using the code of section88.4, and independently checked its selected interacting sets and C bounds for the Q choices in section88.2. For every nonempty subset I of the interacting primes compute its joint negative-event density b_I by iterative CRT, counting compatible residues modulo the lcm. The exact parity identity, obtained by expanding the product of the local signs, is
    fbar=E f=sum_(I nonempty) (-2)^(|I|-1) b_I.
Here f is the conditional negative fraction in the Q-primary phase fibre. The C<1/2 bounds hold pointwise, so the exact mean minority fraction is fbar, not merely D of section88.2. Actual output:
    h=1,5: C=0.39180040700975066;
      order 2 truncation=0.14483631659336332,
      order 4 truncation=0.14630311952625552,
      order 6 truncation=0.14630464433988766,
      exact D1=136073748256270954582246991/930071281379272265585882257
              =0.14630464458001222.
    h=3: C=0.4789944022601045;
      order 2 truncation=0.1909958102999792,
      order 4 truncation=0.1922348951046626,
      order 6 truncation=0.19223551431421562,
      exact D3=610924294447627675093/3177999114649893473576
              =0.192235514362291.
All higher intersections were evaluated, not extrapolated. Replay core after generating inc=[(p,d,js)] for the selected Q as in section88:
~~~python
from fractions import Fraction as F
from itertools import combinations
from math import gcd
def merge(m,rs,d,js):
    g=gcd(m,d);u=d//g;new=m*u
    inv=pow(m//g,-1,u) if u>1 else 0
    return new,[(r+m*(((j-r)//g*inv)%u))%new
                for r in rs for j in js if (j-r)%g==0]
S=[]
for k in range(1,len(inc)+1):
    tot=F(0)
    for rows in combinations(inc,k):
        m=1;rs=[0]
        for p,d,js in rows:
            m,rs=merge(m,rs,d,js)
            if not rs:break
        if rs:tot+=F(len(rs),m)
    S.append(tot)
D=sum((-2)**i*s for i,s in enumerate(S))
print(D,float(D))
~~~
Every combined CRT residue has unique reductions to the input residues, so no duplicate-count correction is required. The full inclusion-exclusion sum is exact for odd parity by expanding (1-product(1-2 1_hit))/2. Also actually reran the section83.1 Sturm and directed-square-root quadrature; output gamma interval 0.07685385751765493,0.0768556666693857, with rational assertions using outward rounded bounds 768538575/10^10<gamma<768556667/10^10. All passed.

### 89.2 Match phases, rather than resampling pairs

Work separately on each n=h+6j, h=1,3,5 with its section88.2 Q. Write the common finite sign period P0=A K, where A is supported on Q and gcd(K,A)=1. Include in K the periods of the noninteracting factors, or their Q-free parts in the common lcm; constants have period1. The local factors at2,3 and23 have Q-free period here, as in section88.1. In each residue v mod K, the product L of all interacting finite factors has exactly a_v<=C A< A/2 negative A-phases. Match each negative phase to a distinct positive phase, for example the two lexicographically sorted phase lists, using the first a_v positive phases. The endpoints then have opposite full finite signs T (any Q-free multiplier is unchanged at the matching residues). Each of the fixed residue cells mod P0 is used at most once as either source or target. The density of source cells within h is exactly D_h=sum_v a_v/(AK), by 89.1. This is a finite existence construction; the huge list of P0 cells was NOT enumerated computationally.

We can realize these phase pairs with moving integer shifts while freezing a growing collection of Q-free factors. Set T_*(N)=floor(log N/(log log N)^4) (at least1 for small N), L_*=lcm(1,...,T_*), and K_N=lcm(K, Q-free part of L_*). The Q-free part is obtained by removing every power of every q in Q. Then gcd(K_N,A)=1, K|K_N, log K_N=O(T_*)+O(1). For each matched source/target residue pair, choose the least positive shift s0 in the j-coordinate satisfying
    s0=target_phase-source_phase mod A,    s0=0 mod K_N.
The two phases differ, so 0<s0<A K_N. All shifts s=s0+b A K_N, b>=0, preserve the desired finite matching and all factors whose j-period divides K_N.

Use the archived elliptic-logarithm lower bound (59.2) for the fixed irrational theta=theta(P). Take H_N=floor(exp(log N/sqrt(log log N))) for sufficiently large N. For any fixed nonzero Fourier mode k the average of exp(2 pi i k 6(s0+b A K_N)theta), 0<=b<H_N, is bounded uniformly in s0 by
    O(1/(H_N ||6k A K_N theta||))
      <= exp(-log N/sqrt(log log N)+O(log N/log log N))=o(1).
Thus the available shifts are equidistributed on the real circle in the limit, uniformly over the finite residue-difference choices (A,K fixed). We may select one s=s(N) for each required difference with ||6s theta||=o(1). Existence follows by choosing a minimizing b in this finite interval and using equidistribution in any fixed neighborhood of zero. No effective David constant or explicit enormous shift values computed. All chosen shifts satisfy s<= A K_N H_N=N^o(1).

For every index in a fixed source residue cell j mod P0 pair it with j+s(N); its target residue is the matched cell. Distinct sources yield distinct endpoints because translations are injective within cells and different source cells have disjoint matched target cells. No target is itself a source, so the whole matching is disjoint. Remove endpoints beyond the index prefix, at cost O(max s) per cell, hence o(N) in total (P0 fixed). Retain only pairs with G_n=G_(n+6s)=+1. Since the real shift tends to0 and G is a binary coding with finitely many boundaries, the Haar mass of this joint arc tends to 1-gamma. On each fixed residue cell, equidistribution gives actual frequency of the joint arc with o(1) discrepancy even as its endpoints move (uniform interval discrepancy on a fixed rotation progression). There are finitely many cells; thus the resulting count of disjoint pairs P_N satisfies
    #P_N/N -> (1-gamma)*(2 D1+D3)/6.
The exact rational computations in 89.1 give
    0.07459695548 < (1-gamma)*(2 D1+D3)/6 < 0.07459710169.
Without using near-real-return shifts the same construction works with lower bound (1-2gamma)*(2D1+D3)/6>0.06838644 by the union bound. This improves the previous averaged comparison's geometry/counting loss; it does not assert a new untruncated sign distribution.

### 89.3 Exact cancellation of increasing Q-free local support

For any p>=5 on the first branch, the local sign is periodic with period dividing r_p, by the canonical local law (multiplicative sign determined by reduction, hypotenuse sign +1, pole good); in h+6j its period divides d_p=r_p/gcd(r_p,6). Include ALL primes with d_p|K_N in a growing product, in addition to the fixed cutoff p<10000 (without double counting). This set is finite for every N because r_p|6K_N implies p divides the denominator of x([6K_N]P) at good auxiliary reduction; finitely many bad auxiliary primes are handled separately. Every newly included factor is identical at the two endpoints, exactly, with no density approximation. In particular all Q-free d_p whose largest prime power is <=T_* are included, including primes of arbitrarily large size for which this order condition holds. Every fixed prime with Q-free d_p is eventually included. No need to compute or factor the denominator to prove this cancellation.

Call the enlarged local product T_N and write w_n=T_N(n)Z_N(n) for the actual full sign. On every retained pair the enlarged product reverses because the original finite phase product reverses and all newly included factors agree. Both relative signs are exactly +1 since n,m odd and G=+1. If the residual tail Z_N agrees, exactly one endpoint has (w,v)=(+1,+1). For e_N=# pairs with Z_N disagreement divided by N, disjointness gives
    # {n<=N: (w_n,v_n)=(+1,+1)}/N >= #P_N/N - e_N.
Thus limsup e_N<0.07459695 suffices for positive lower joint density; liminf below that constant suffices for positive upper joint density. Equivalently any fixed positive fraction of matching pairs with agreeing residual tails for infinitely many N suffices for positive upper density. Under zero upper joint-positive density, essentially ALL these disjoint matched pairs must suffer a residual reversal. Unlike section88's fixed cutoff the residual no longer includes any Q-free smooth-order factors. It consists only of primes outside the fixed cutoff for which d_p has a Q divisor or has a prime power >T_* (more precisely d_p not dividing K_N). Q varies with h as in section88.2. No claim that the residual p population, especially those with low Q-primary component and large Q-free order, is negligible.

### 89.4 Far shared-prime support and enlarged target-order/short-relation sectors

The shifts are N^o(1), in finitely many types. Apply section79's nonzero resultant B_L at L=6s(N), log B_L=O(1+L²). For every high-order common prime r_p>U=sqrt(N) log log N, p>Y=N(log log N)^2, the number of hit indices for that prime is <=12(N/r_p+1). Thus for each shift the number of pair starts affected by a common far prime is
    O((1+L²)/log Y * (N/U+1))=N^(1/2+o(1))=o(N).
Discarding all such pairs changes the density limit by zero. This is disjointness of far prime supports, not statistical independence of their parity signs.

We may now use the O(N) rather than sparse N/T matching scale to enlarge the removable sectors in sections81–82. Put J_N=log log N (positive for large N; notation here not the denominator extractor in section80). For target order m_p=r_p/gcd(r_p,n), far hits with U<r_p<=N and
    m_p³<=r_p/J_N
affect O(N/J_N) indices: for each m use the fixed-target height budget O(m²/log N) of prime-hit incidences, each repeated <=2N/r<=2N/(m³ J_N), and sum 1/m through N. For r_p>N remove m_p³<=N log N/J_N by summing m²/log N up to the corresponding cube root, again O(N/J_N). The same calculation using section82's total short relation budget O(K^4) and dyadic r gives O(N/J_N) for
    ell_p^4<=r_p/J_N   (U<r_p<=N);
    ell_p^4<=N log N/J_N   (r_p>N).
For a bounded nonzero target coefficient b the rectangle budget O_B((X+1)^3) gives identical conclusions with |a|³ in place of ell_p^4. These are genuine stronger thresholds than sections81–82 on the now fixed-positive-density pair population. For regular far primes, first-extra-lift square-divisor events (and all rare negative events under the archived local law) with m_p³<=N log N/J_N likewise affect O(N/J_N) indices because p*r_p>N gives at most one actual index per first-lift class; use the same target-order height bound. These uses of p>Y apply to all ordinary hit support in the stated order/relation sectors, and to rare/regular square hits in the stated valuation sector; no exceptional baseline square-divisor bound inferred. All discards remove o(N) disjoint pairs, preserving the exact 89.2 density and 89.3 sufficient tail test. The included-smooth signs may remain unknown absolutely but are frozen pairwise.

The generic residual private support, especially Q-interacting or rough-order primes with m comparable to r and balanced relation lattice, remains. There is no new bound on e_N and no proof of actual positive joint-positive density or Problem H. Main and PR83 unchanged. Independent review pending.


## 90. All-prime summable ordinary-support exclusions, sparse target orders, and moving-gap private support

Status: unconditional all-prime ordinary-support incidence estimates in specified small-target and short-relation sectors at the positive-density matching scale of section89. Extends the previously archived exceptional-baseline Haar estimate to full ordinary hit support and actual integer indices with r<=N, and joins it to separate r>N bounds. No new finite-field computation, no full tail agreement bound, no Problem H proof. Independent review pending. Read sections59,79,81,82,89, PR92 TORUS_PRIMARY_AWARE_TARGET_ORDER_TAIL_2026-12-07, TORUS_LIFTED_LATTICE_GCD_COLLISION_REPULSION_2026-12-07 and TORUS_HIGHER_MULTIPLICITY_GAP_REPULSION_2026-12-07. The former already proves near-cubic Haar summability for a restricted exceptional-baseline population; do not claim the underlying fixed-target height budget or that Haar argument as new. Main and PR83 unchanged.

### 90.1 No prime cutoff in the small-target ordinary sector

Let p be a good prime of the auxiliary curve outside the fixed simple-target exceptions, r=ord(P mod p), h a discriminant-hit residue and m=r/gcd(r,h) the target order. Hasse and the rational 2-torsion (with small primes treated separately) give r<2p. As in sections59/81, for ALL ordinary hit incidences of a fixed m, sum log p << m^2, since the target is one of twelve fixed nontorsion algebraic points A and [m]A reduces to O. This holds at depth one and hence also for all negative multiplicative signs. No eligibility condition is needed. Let
    L(x)=(1+log log(3x))^(1+eta), eta>0 fixed.
For the incidence sector r>=m^3 L(m), m>=2, one has
    sum_(p,h in sector, target order m) 1/r
      << m^2/(m^3 L(m) log(2m))
      = O(1/(m log(2m) L(m))).
Indeed 1/(r log p) is bounded by the reciprocal of the lower r threshold times O(1/log(2m)). The right side sums over all m. For each fixed m only finitely many primes/hits occur, by the fixed nonzero denominator-ideal norms. Hence by dominated convergence, the sum of 1/r in this sector restricted to r>R tends to zero as R->infty, with no prime ceiling.

For actual indices n<=N, if r<=N a hit class occurs at most N/r+1<=2N/r times. For ANY R(N)->infty, the number of indices hit by an incidence in the sector with R(N)<r<=N is therefore o(N). In particular one can use the growing smooth-order scale T_* of section89 as R(N), without any assumption p>Y or r>U. This does not assert uniform tail removal for r>N by Haar summability: the +1 in the residue count cannot then be discarded.

For r>N use a separate argument. Now p>N/2 and each class has at most one occurrence. For J_N=log log N, the total number of affected indices in
    r>N, m^3<=N log N/J_N
is << (1/log N) sum_(m<=(N log N/J_N)^(1/3)) m^2
    << N/J_N=o(N).
This is the large-order conclusion of section89 with no large-prime cutoff, since Hasse supplies the needed log p. In particular all these two sectors of ordinary support can be deleted from the section89 pair endpoint population at o(N) cost, regardless of whether their local factors are already frozen, Q-interacting, or rough-order. Fixed small exceptions can be left in the finite product. Neither sector controls generic m comparable to r. The near-cubic bound for r<=N is not uniformly stronger than section89 on all far primes; it supplies a different, all-prime domain and smaller log-log multiplier for sufficiently slowly growing m, with both exclusions usable together.

### 90.2 Sparse target orders enlarge the exponent window

If target orders are restricted to a set M with sum_(m in M) 1/(m log(2m)) finite, the proof for r<=N works with L=1. Examples are prime powers (including primes, using the standard Chebyshev bound pi(X)<<X/log X and partial summation for primes; powers of exponent>=2 give an absolutely convergent sum), and integers supported on any fixed finite set S of primes (sum_(m S-smooth) 1/m is a finite Euler product). Therefore all ordinary hits of those target orders in the sector
    R(N)<r<=N, r>=m^3
affect o(N) actual indices, regardless of p.

For r>N the fixed-target height proof gives, for any restricted set M and cutoff X,
    # affected indices << (1/log N) sum_(m<=X, m in M) m^2.
For prime-power target orders the sum is O(X^3/log(2X)): the prime contribution uses Chebyshev and the higher powers count O(sqrt(X) log X). Thus X=(N (log N)^2/J_N)^(1/3) yields O(N/J_N) incidence (log X comparable to log N). For fixed S with k>=1 prime coordinates, the number of S-smooth m in any dyadic interval [X,2X] is O_S((1+log X)^(k-1)): fix the exponents of k-1 primes, each O(log X), and the exponent of the last prime lies in an interval of bounded length. Summing the dyadic bands with weights m^2 gives sum_(m<=X,S-smooth) m^2 <<_S X^2(1+log X)^(k-1). Consequently the choice
    X_S=(N (log N)^(2-k)/J_N)^(1/2)
removes all such target-order hits with r>N and m<=X_S at O_S(N/J_N) cost. For one fixed primary prime q this becomes m<=sqrt(N log N/J_N) for target orders that are pure powers of q. This enlarges the exponent in the restricted primary-smooth sector from 1/3 to 1/2 (up to logs), but target orders generally need not be smooth even if r shares a selected clock prime. No claim about their proportion.

### 90.3 All-prime ordinary short-relation exclusion

Let ell be the shortest length in Lambda(r,h)={(a,b):a+bh=0 mod r}. Use the archived section82 budget: for all prime-hit incidences admitting a relation with |a|<=X, 1<=|b|<=Z, sum log p << (X+1) Z (X^2+Z^2+1). This follows from the independence of P and every fixed algebraic target A and the height of [a]P+[b]A. For dyadic r in [R,2R), require ell^4 <= r/L(r). Such a shortest vector cannot have b=0 for sufficiently large r, since that would require |a|>=r. Taking X=Z=O((R/L(R))^(1/4)) in the budget gives total log p O(R/L(R)); Hasse gives log p >> log R. Thus
    sum_(hits with R<=r<2R, ell^4<=r/L(r)) 1/r
        << 1/(log R L(R)).
With R=2^k, summation over k converges because L(2^k) is comparable to (log(2k))^(1+eta). The tail beyond R0 is O_eta((log log R0)^(-eta)) for large R0 by the integral test. Counting actual indices with r<=N by 2N/r proves that the sector
    R(N)<r<=N, ell^4<=r/L(r)
affects O_eta(N/(log log R(N))^eta)=o(N) for every growing order cutoff R(N) (clip at N if necessary). For a fixed bound 1<=|b|<=B use the budget O_B((X+1)^3) instead, to obtain the same conclusion for |a|^3<=r/L(r). These are all-prime bounds for ordinary valuation-one as well as higher-valuation contributions. For r>N and ell^4<=N log N/J_N, Hasse again supplies log p >> log N, so the unweighted short-relation budget gives O(N/J_N) actual indices, without p>Y. The analogous directional estimate holds for |a|^3<=N log N/J_N with B fixed. These proofs make no balanced-lattice saving.

### 90.4 All-prime common-support separation and implications

The matched shifts of section89 are positive and at most L_max(N)=N^o(1) in the original index, with a fixed finite number of types. Set R_c(N)=(1+L_max(N)^2) J_N. The section79 resultant envelope gives, for each shift L, common-support starts with r_p>R_c at most
    O((1+L^2)/log(2R_c) * (N/R_c+1))=o(N).
Here no p>Y is necessary (again r<2p). Thus after removing o(N) matched pairs, all shared discriminant primes have order at most R_c=N^o(1). This strengthens the high-order shared-support separation of section89 (which used both the far-prime and high-order conditions). Apply the removals in 90.1--90.3 simultaneously, e.g. taking R(N)=T_*(N), and also the existing far-sector deletions from section89. The limiting matched-pair density remains (1-gamma)(2D1+D3)/6. The omitted ordinary signs now have no contributions in the removed sectors; large-order support is private to the endpoints. The unresolved tail still contains fixed/intermediate Q-dependent factors not included in the finite clock product, and generic large target orders and balanced lattices. In particular disjointness of primes is not independence of their signs. No lower bound on agreeing tail fraction (or upper bound on e_N) is obtained. These are analytic consequences of the prior certified height and resultant inputs; no numerical tests newly executed. No full CI or independent human review.


## 91. Unconditional simultaneous-positive lower density on the full rational unit circle

Status: proved for height-ordered unrestricted rational t, not for the nP orbit or intermediate square-hypotenuse conic. Extends section27's original reflection-pair density to simultaneous positive signs of the specific section41 nodal-square modified family and the original family. Exact symbolic checks executed. Independent review pending. Read canonical paper, sections27–28,37,41,75,87–90. Main and PR83 unchanged.

### 91.1 Full-circle transfer on a fixed rational congruence cylinder

Use the same f_t, A,B,x_*=144-6B/A, d_*=f_t(x_*), V_t=E_t^(d_*), and D=t^6-30t^4-24t^2-1. Fix the integer
    M=512*27*767397887=10608508389888.
Consider primitive pairs u,v, v>0, u=0 mod M, v=1 mod M, with t=u/v. The congruence applies to both t and -t. The nodal twist is defined away from t=+/-1 and its zeros; our sector below avoids them. At 2 and3 the local-square seed d_*(0)=2986560, v2=6, d_*(0)/64=46665=1 mod8, v3=2, d_*(0)/9=331840=1 mod3, and integrality of the rational function near zero give local square d_*(t), as in section41. No assumption that 1+t^2 is a rational square.

At an odd p>=5 dividing the primitive sextic F(u,v), all of A,B,1+t^2,1-t^2 are p-units, and the original has multiplicative reduction. The exact nodal identity is d_*=144(144-9B/A)^2 mod p. The possible common zero occurs only at p*=767397887, from the exact resultant
    Res_t(D,8t^2+t-8)=767397887.
That prime does not divide F on the cylinder. Hence at all multiplicative primes the twist is locally trivial. At p>=5 not dividing F or u^2+v^2 the original has good reduction (including primes dividing v, by using 1/t). Local twist ratio is 1 for even valuation and (-1/p) for odd valuation of d_*. This includes primes dividing 1-t^2 if d_* has a pole.

Crucial extension beyond the square-hypotenuse orbit: at an odd p|u^2+v^2, primitivity implies p=1 mod4 and both u,v are units. Set k=v_p(1+t^2)>0. A,B have valuation -k and the original short model discriminant has valuation -3k since D=-8 mod p at t^2=-1. Scale x,y by p^(2j),p^(3j), respectively, where j=ceil(k/4), obtaining coefficient valuations 4j-k,6j-k and discriminant valuation 12j-3k in {0,3,6,9}. The model is minimal because the discriminant valuation is <12. The tame Kodaira types are respectively I0,III,I0*,III*. An unramified quadratic twist preserves the local root number (conductor exponent even); a ramified twist interchanges discriminant valuations 0 and6, or3 and9 modulo12, preserving the local signs because (-1/p)=+1 and III and III* both have sign (-2/p). See Dokchitser, Root numbers and parity phenomena, Bull. Lond. Math. Soc., Theorem 2.3, https://doi.org/10.1112/blms.12931 (HTML formula verified). Thus for EVERY quadratic twist at those hypotenuse primes the ratio is +1, equal to (-1,d_*)_p. This argument does not require k even or a particular valuation of d_*, so no separate exclusion of 5,13 is necessary. The archimedean ratio is +1. Hilbert reciprocity, using d_* local square at2,3, proves
    W(V_t)=sign(d_*(t)) W(E_t)
on the cylinder for all defined smooth specializations. The same formula holds for -t. This is a full rational-circle congruence-certificate, not a claim of the all-index section75 formula for arbitrary rational t.

### 91.2 Match two ORIGINAL fibres without losing the modified transfer

Choose the positive-area sector 6<t<7. Then D(t)>0: t^4(t^2-30)>6*6^4 and 24t^2+1<24*49+1, so the difference is positive. Also both x_*(t),x_*(-t)>141 since |12t/(1-t^2)|<3. Since |A|,|B|<=1, both d_*(t),d_*(-t)>0. Therefore on the entire chosen sector/cylinder the 91.1 identity gives W(V_t)=W(E_t), W(V_-t)=W(E_-t).

The ordinary reflection E_-t=E_t^(-1) has local root ratio (-1/p) at every p>=5 dividing F and +1 elsewhere at odd primes (at hypotenuse primes -1 is square). At2 the two normalized models near t=0 have the same local sign by the canonical table (A,B)=(1,0) mod16; at3 both have good reduction. The archimedean signs agree. Thus if F(u,v) is squarefree,
    W(E_t) W(E_-t) = Jacobi(-1,F(u,v)) = -1,
since F>0, F= -1 mod4, and F prime to6 on the cylinder. This is a different real sector and congruence from section27 (where F<0 and u odd, v divisible by4). The crucial combination is now
    W(E_t)=W(V_t)=-W(E_-t)=-W(V_-t).
Exactly one of t,-t has BOTH original and modified signs positive, and the other has BOTH signs negative. This is an unconditional absolute joint-sign counting certificate, not an estimate of an unknown tail or a claim of pointwise identification of which member is positive.

### 91.3 Positive lower density by height

F is a separable integral binary sextic, and F(0,1)=-1 proves that the specified congruence class has no fixed square divisor. The fixed-congruence positive-area form of Greaves's squarefree theorem, as stated in Lemma 6.2 of Rank Growth of Elliptic Curves in Non-Abelian Extensions, https://academic.oup.com/imrn/article/2021/24/18411/5673238 (actual HTML lemma and proof checked), supplies asymptotic c_F vol(Omega) H^2 + O(H^2/(log H)^(1/3)) with c_F>0 for squarefree pairs in H*Omega. Take a fixed smooth positive-area domain Omega inside 0<v<u<1, 6v<u<7v. Squarefree F implies gcd(u,v)=1 since any common prime contributes a sixth power. Hence distinct pairs are distinct positive rational parameters of height <=H. Each reflected pair contributes exactly one joint-positive parameter of the same height and one joint-negative parameter. Since the total count of rationals of height <=H is O(H^2), both joint signs have positive lower height density on the full rational unit circle. No Chowla hypothesis, no degree-eight squarefree sieve for the twist numerator, and no rank/order lattice cutoff are required. The positive lower bound may be tiny because the chosen modulus is large; no numerical density constant evaluated. The usual rank-parity qualification on the rank-bearing V family gives infinitely many rank>=2 modified fibres (or infinite 2-primary Sha). Unlike on J, E_t itself has no guaranteed non-torsion section at unrestricted t. In particular an original positive root number may have rank zero. The full-circle sign theorem is not a rank>=2 theorem for the original family.

### 91.4 Executed verification and exact boundary of application

Actual Python/SymPy check (initial execution had a syntax error in an extraneous test line; corrected and rerun PASS):
~~~python
import sympy as s
t=s.symbols('t');a=1-t*t;b=1+t*t;A=a/b;B=2*t/b
x=144-6*B/A;d=x**3+4*A*x-8*B
D=t**6-30*t**4-24*t*t-1
assert s.resultant(D,8*t*t+t-8,t)==767397887
assert s.cancel(d-(x**3+(4*a*144-32*2*t)/b))==0
assert s.cancel(4*A**3+27*B**2+4*D/b**3)==0
assert s.cancel(-16*(4*(4*A)**3+27*(-8*B)**2)-4096*D/b**3)==0
assert s.rem(s.together(d-144*(144-9*B/A)**2).as_numer_denom()[0],D,t)==0
assert d.subs(t,0)==2986560
assert int(d.subs(t,0)/64)%8==1 and int(d.subs(t,0)/9)%3==1
u,v=s.symbols('u v');F=u**6-30*u**4*v*v-24*u*u*v**4-v**6
assert F.subs({u:0,v:1})==-1
for k in range(1,9):
    j=(k+3)//4; val=12*j-3*k
    assert 0<=val<12
    print(k,4*j-k,6*j-k,val,(val+6)%12)
~~~
The actual resultant is exactly the exceptional prime, D(6)=6911, the eight local valuation rows repeat mod4, and all assertions passed. These checks are symbolic and congruence checks, not direct global root-number computations or an executed squarefree sieve through large H.

Restriction to original orbit remains a separate obstruction. The height of t_n grows exponentially in n^2, hence only O(sqrt(log H)) indices have rational height <=H, versus order H^2 rational points on the full circle. Moreover section28's Fermat argument excludes reflection of any nonzero first-branch point back to J(Q). The positive-t sector (6,7) used here itself lies outside the real range t_n<1; its negative reflection need not have a rational lift. The intermediate conic 1+t^2 square is reflection invariant but thin and pulls the degree-six discriminant back to degree12, outside the direct Greaves theorem used above. Accordingly no inference to H, no claim of a positive density on the conic, and no assertion that an arbitrary positive-density circle population intersects the orbit infinitely. No full CI or independent review.


## 92. Rigidity of fixed elliptic-parameter correspondences preserving the full-circle discriminant squareclass

Status: unconditional fixed-map and fixed-curve correspondence obstructions, extending section36 from P1 to the full function field Q(J) and from a single-valued transformation to arbitrary fixed algebraic curves linking two J-lifts. Actual independent SymPy and finite-field verification executed PASS. No proof of positive-sign infinitude on J, no exclusion of parity-only or genuinely moving correspondences. Independent review pending. Read sections27–28,36–39,60,67,71,76,91 and canonical F.57. Main and PR83 unchanged.

### 92.1 Fixed rational functions of both elliptic coordinates

Let J:y²=z³-2z²+2z, t=1-z (degree2), D=t^6-30t^4-24t²-1, and Z the geometric divisor consisting of the 12 discriminant points on J. The canonical F.57 transitivity certificate was independently checked as follows: D is irreducible over Q, has precisely two real roots +/-alpha, alpha>1; the norm of (1-t)(1+t²) in Q[t]/(D) is Res(D,(1-t)(1+t²))=-3456, not a rational square. Thus adjoining its square root gives a field of degree12, and Z is a single rational Galois orbit of distinct points. In particular there is a real point of Z above t=-alpha (in fact two), because (1+alpha)(1+alpha²)>0. These assertions hold over the actual J, not only its x-line.

Let s in Q(J) be a nonconstant rational function, degree d=[Q(J):Q(s)]>=2, and Z_s the set of points at which D(s) has odd valuation. Poles of D(s) have even order. Each of the six root fibers of s has total local degree d, and an index e contributes e-1_(e odd)<=2(e-1) to the loss in the odd support. Riemann-Hurwitz for s:J->P1 gives total ramification 2d, hence |Z_s|>=6d-4d=2d.

If the preimage of the D-root set under s meets Z at ANY point, the intersection is rational Galois stable and contains all Z by transitivity. At a real point above -alpha, s is finite and real and is one of +/-alpha. Thus s=t or s=-t at that point and the SAME corresponding difference s-t or s+t vanishes at all 12 points by Galois transitivity. If the difference is nonzero, its total pole degree is at most d+2, impossible when d<=9. It follows that for s!=+/-t of degree <=9, the full preimage of D-roots under s is disjoint from Z (not just the odd support).

If D(s)/D(t) is a constant times a square in Q(J), equality of odd supports requires 2d<=12, so d<=6. The preceding argument forces s=+/-t. This is an exact all-function-degree obstruction, not a bounded-coefficient search.

Stronger specialization result: for any fixed c in Q*, the normalized double cover
    W²=c D(s)/D(t)
is geometrically connected and ramified whenever s!=+/-t. For 2<=d<=9 the odd branch count is >=12+2d, hence genus>=d+7>=9. For d>=10 the odd branch count is >=2d-12, hence genus>=d-5>=5. The bounds use the symmetric difference of the odd support sets and Riemann-Hurwitz over genus1. Therefore Faltings yields only finitely many rational points Q of J with D(s(Q))/D(t(Q)) in c Q*². Poles or zeros excluded in the formula add at most finitely many points. A constant s in Q (D(s)!=0) likewise yields genus7 and finitely many such points. For any fixed finite rational prime set S the same holds if the ratio is only required to have even valuation outside S, since there are finitely many signed rational squareclasses supported on S. For 2<=d<=9 and s!=+/-t, disjointness of the full zero loci also implies that common discriminant numerator primes (using homogeneous D for the rational t and s) belong to a fixed finite set by properness and spreading out; no quantitative uniformity in s asserted. This extends section36's fixed rational self-maps of P1 to functions of both z and y on J.

### 92.2 Arbitrary fixed algebraic correspondences between two lifted original parameters

Let C/Q be a geometrically integral smooth projective curve, with two nonconstant Q-morphisms phi,psi:C->J. This covers any fixed irreducible algebraic relation between the two circle parameters once both elliptic lift equations are imposed and the resulting curve components normalized. Assume infinitely many rational points of C satisfy
    D(t(psi(Q)))/D(t(phi(Q))) in c Q*²
for one fixed c in Q*. If genus C>=2, Faltings already excludes infinitely many rational points; genus0 cannot map nonconstantly to J by Riemann-Hurwitz. Thus C has genus1 and a rational point, so choose it as origin. Every nonconstant morphism C->J is an isogeny followed by a rational translation; both maps are etale in characteristic zero. If the two pullbacks of Z differ, the normalized double cover imposing the squareclass condition is geometrically connected and ramified above the symmetric difference, hence genus>=2. This again gives finiteness by Faltings. Thus infinitely many rational points imply equality phi^*Z=psi^*Z of the reduced pullback divisors, and taking degrees yields deg phi=deg psi.

The Q-homomorphism group Hom_Q(C,J) has rank1: compose with the dual of any fixed Q-isogeny C->J to inject it into End_Q(J), and End_Q(J)=Z (the differential of a rational endomorphism acts on the rational invariant differential by a rational algebraic integer, hence an integer; the differential map is injective in characteristic0). Equivalently their rational homomorphism spaces are one-dimensional. Since degree scales by the square of a rational multiple, the equal-degree isogeny parts differ only by sign. Thus psi=+/-phi+R for some R in J(Q). Because Z is invariant under elliptic negation, the equality of pullback divisors implies Z+R=Z (up to sign of R, which is immaterial). A translation preserving a nonempty finite set has finite order, so R is torsion.

Independent direct finite-field point counts gave #J(F_3)=6 and #J(F_5)=8, both good reduction. Prime-to-p torsion reduction injections rule out 3-primary and 5-primary torsion using the other prime and bound the remaining torsion order by gcd(6,8)=2. With the known T=(0,0) this proves J(Q)_tors={O,T}. Translation by T changes t to (t+1)/(t-1), since z->2/z. The homogenized numerator of D((t+1)/(t-1)) is
    -54t^6+54t^4+64t^3+54t²-54.
Its gcd with D is1, and its resultant with D is 25506531517000712192 (actually computed). Thus T does NOT preserve Z, and R=O. It follows that psi=+/-phi and hence
    t(psi)=t(phi).
This is the only possible infinite fixed-curve correspondence with two rational J lifts and constant discriminant squareclass ratio. A finite set of allowed exceptional primes makes no difference, by the finite squareclass pigeonhole argument. If an initially reducible relation is used, pass to one of its finitely many irreducible components with infinitely many rational points; rational points on a non-geometrically-integral Q-component not lying in its intersections are absent, so such components do not affect the conclusion. Singular points add only finitely many exceptions.

In particular no fixed algebraic relation between two DISTINCT lifted parameters, with finitely many choices per source parameter, can reproduce the full-circle section91 squareclass-matching mechanism on infinitely many rational pairs. This is not a theorem of finiteness over ALL pairs in J(Q)xJ(Q): allowing the pair to vary freely gives a surface after imposing the ratio-square condition, not a fixed curve, and Faltings for curves alone does not decide its rational points. Also the theorem does not say squareclass matching is necessary for equal/opposite root numbers; much weaker sign-only correlations remain possible.

### 92.3 Executed replay and implications

Actual local Python/SymPy computations:
~~~python
import sympy as s
t=s.symbols('t');D=t**6-30*t**4-24*t*t-1
assert s.Poly(D,t).is_irreducible
assert s.Poly(D,t).count_roots(-s.oo,s.oo)==2
assert s.resultant(D,(1-t)*(1+t*t),t)==-3456
N=s.Poly(s.expand((t+1)**6-30*(t+1)**4*(t-1)**2
    -24*(t+1)**2*(t-1)**4-(t-1)**6),t)
assert s.gcd(s.Poly(D,t),N).degree()==0
assert s.resultant(D,N.as_expr(),t)==25506531517000712192
for p in [3,5,7]:
    n=1+sum(1 if (a:=(z**3-2*z*z+2*z)%p)==0
            else 2 if pow(a,(p-1)//2,p)==1 else 0 for z in range(p))
    print(p,n)
~~~
Output 3 6; 5 8; 7 12. In addition independently verified section91 resultant 767397887, modulus 10608508389888, D(6)=6911, D(7)=44442 and discriminant 2^6*3^18*23². No new root-number engine computation. These finite checks verify polynomial and torsion inputs; the genus argument is exact.

The user's desired arithmetic parametrization must therefore either preserve the elliptic lift but abandon fixed full discriminant squareclass transport in favor of a weaker parity-only mechanism, or use a genuinely moving/higher-dimensional correspondence. Exact reflection on the first branch is already excluded by section28's Fermat argument, and same-t matching yields no opposite sign between two original curves. The already proved full-circle density in section91 cannot be transported by any of these fixed-curve mechanisms. A precise alternative surface target is the normalization of the double cover of J x J defined by w²=c D(t(Q2))/D(t(Q1)), with Q1,Q2 rational, distinct parameters and appropriate local/real conditions; even infinitely many off-diagonal points there would only reproduce the shared squareclass, not by itself the local sign opposition or positive-sign infinitude. No claim of its rational-point distribution. No proof of H, no full CI, independent review pending.


## 93. Return to the reflected family: odd near-return agreement criterion with a certified shift 301

Status: unconditional deterministic density inequalities and exact numerical bound for a fixed odd shift, not a proof of reflected agreement or H. Distinct from section53's comparison of original complementary prime clocks with a near-return on a fixed progression: here compare the FULL reflected signs across opposite index parities on the entire first branch, using section75's universal relative identity. Read sections53,75,83,87–90,92. Owner requests returning to reflected family rather than repeating geometric correspondences. Independent review pending. Main and PR83 unchanged.

Let w_n=W(E_tn), v_n=W(V_tn), R_n=w_n v_n=(-1)^(n+1) G_n C_*(n). The density epsilon of C_*=-1 is <2/47965488. For every fixed positive ODD k, R_n=R_(n+k) implies either G_n!=G_(n+k) or C_*(n)!=C_*(n+k). The latter has upper density <=2 epsilon. The real negative set of G consists, by section83, of the points over 0<z<1-t_plus and 2<z<1-t_minus. On the connected real circle J(R) the first interval gives two arcs joined at T (one boundary point at T can be ignored since the rational function has a pole there and no orbit index equals T), the second gives two arcs. Thus there are six effective boundary points up to a finite measure-zero set, and a translation by normalized circle distance e changes its sign on mass <=6 e. Equidistribution gives
    upper dens {n: R_n=R_(n+k)} <= min(1,6||k theta||+2 epsilon).
For each n with R_n=-R_(n+k) and v_n=v_(n+k), one original endpoint is positive. If v_n=v_(n+k)=+1, one endpoint is moreover jointly positive for E and V. For a fixed k each endpoint belongs to at most two of the pairs (n,n+k), and boundary effects are O(k/N). Therefore, writing a_k(N)=N^-1 # {n<=N:v_n=v_(n+k)} and b_k(N)=N^-1 # {n<=N:v_n=v_(n+k)=+1},
    d_N(w=+1) >= (a_k(N)-6||k theta||-2 epsilon)/2-o(1),
    d_N(w=v=+1) >= (b_k(N)-6||k theta||-2 epsilon)/2-o(1).
Take limsup or liminf with k FIXED. In particular no upper joint-positive density forces the positive-pair frequency b_k to be at most this geometric error in upper density. No upper original positive density forces the same for a_k, an almost perfect reflected anti-correlation at odd near-returns. These are necessary conditions, not evidence that the reflected sequence actually mixes. Odd k can have real distance arbitrarily small by irrational rotation on odd multiples, but the exceptional floor 2 epsilon remains in this bound.

Actual local Python/multiprecision and independently directed integer quadrature were executed. With A=int_0^1( u^4-2u²+2)^(-1/2) du and B=int_0^1(2u^4-2u²+1)^(-1/2) du, normalized theta=+/- B/(2(A+B)), since x(P)=1 and the total real loop has twice the full integral from z=0 to infinity. The sign convention has no effect on the distance. Using the section83 integer mesh procedure for these two integrals (M=10^6, scale=10^10), actual output:
    A lower,upper numerator = 8247302091407410,8247305021339599;
    B lower,upper numerator = 11935000570548172,11935008855819418.
The common denominator is M*scale. The rigorous bounds on the positive choice of theta are
    5967500285274086/20182305591887771
       <= theta <=
    5967504427909709/20182310947226828.
Consequently ||301 theta|| <= max(|301 theta_lo-89|,|301 theta_hi-89|) < 0.000377153. The certified upper bound 6||301 theta||+2 epsilon < 0.002264 follows. Actual mpmath 60-digit exploration of odd k<=100000 suggested even smaller distances at k=2523,...,80993, but those were NOT certified with the mesh enclosure at this precision and are not used. The certified single-shift sufficient thresholds are:
    upper dens {n:v_n=v_(n+301)} > 0.002264 implies positive upper original density (H);
    upper dens {n:v_n=v_(n+301)=+1} > 0.002264 implies positive upper joint-positive density.
The analogous lower-density assertions follow as well. Equivalently a lower/upper Cesaro reflected sign correlation exceeding -0.995472 suffices for the respective original lower/upper positive density. No full global root-number computation or shifted reflected correlation bound was made in this turn. This targets a very weak non-antiperiodicity property of the reflected family directly; the arithmetic difficulty remains proving it, and the near-return calculation alone does not close it. No full CI or independent review.


## 94. Certified high-precision odd near-returns and a reflected power-spectrum exclusion criterion

Status: exact rational integration and continued-fraction computation actually executed in the local container; improved deterministic comparison without exceptional-prime floor; new subsequential spectral-mass criterion for the full corrected reflected signs. No bound on the actual reflected agreement frequencies or spectral mass proved. Read sections52–53,75,83,87,93 and checked prior spectral terminology in this note. Main and PR83 unchanged. Independent review pending.

### 94.1 Exact logarithm enclosure without fine-mesh quadrature

Let A=int_0^1 (u^4-2u²+2)^(-1/2)du and B=int_0^1 (2u^4-2u²+1)^(-1/2)du, as in section93. Put x1=u²-u^4/2 and x2=2u²-2u^4. Both lie in [0,1/2] for u in [0,1]. The binomial expansion of (1-x)^(-1/2) has coefficients c_k=binom(2k,k)/4^k in (0,1]. Truncating after k=K makes the omitted positive tail at most sum_(k>K) 2^-k=2^-K uniformly. Integrate the finite polynomials exactly:
    S(a,b)=sum_(k=0)^K c_k sum_(j=0)^k binom(k,j) a^(k-j)b^j/(2k+2j+1).
Then sqrt(2) A is between S(1,-1/2) and S(1,-1/2)+2^-K, while B is between S(2,-2) and S(2,-2)+2^-K. Bound sqrt(2) by consecutive rational numbers of denominator 10^50 using integer isqrt. By monotonicity of B/(2(A+B)) in A and B, this gives certified rational lower and upper bounds on the positive choice of theta(P). With K=120 actual exact Python Fraction arithmetic gave raw enclosure width 1.541e-37 (rounded for display), and the following outward-rounded enclosure:
    295679873525343671087845236259204206 / 10^36
       <= theta <=
    295679873525343671087845236259204208 / 10^36.
No floating-point quadrature error assumption.

Executed replay:
~~~python
from fractions import Fraction as F
from math import comb,isqrt
K=120
def S(a,b):
    return sum(F(comb(2*k,k),4**k)*sum(
        F(comb(k,j),2*k+2*j+1)*a**(k-j)*b**j
        for j in range(k+1)) for k in range(K+1))
L=10**50;q=isqrt(2*L*L)
A0=S(F(1),F(-1,2));B0=S(F(2),F(-2));err=F(1,2**K)
Al,Ah=A0/F(q+1,L),(A0+err)/F(q,L)
Bl,Bh=B0,B0+err
lo=Bl/(2*(Ah+Bl));hi=Bh/(2*(Al+Bh))
scale=10**36;l=lo*scale;u=hi*scale
l=l.numerator//l.denominator;u=-(-u.numerator//u.denominator)
print(l,u)
lo,hi=F(l,scale),F(u,scale)
x=(lo+hi)/2;p0,p1,q0,q1=0,1,1,0
for i in range(60):
    a=x.numerator//x.denominator;p=a*p1+p0;q=a*q1+q0
    if q>10**15:break
    if q%2:
        d=max(abs(q*lo-p),abs(q*hi-p))
        print(q,p,float(d),float(6*d))
    p0,p1,q0,q1=p1,p,q1,q
    if x==a:break
    x=1/(x-a)
~~~
Odd convergent candidates of the midpoint, independently certified by their displayed integer numerator p and the exact theta interval (it is not necessary to certify that these are actual continued fraction convergents):
    k         p          upper bound for 6||k theta|| (rounded UP)
    301       89         0.002148414
    2523      746        0.001925427
    25115     7426       0.000141535
    27939     8261       0.000081453
    80993     23948      0.000021372
    296033    87531      0.000004032
    4493549   1328652    0.000000393
    14879819  4399663    0.000000034432
    3833692647 1133545757 0.000000000015248
These are rigorous upper bounds from 6 max(|k lo-p|,|k hi-p|). No root numbers at these large indices computed; very large shifts are asymptotic criteria, not efficient direct factorization experiments.

### 94.2 Remove the exceptional correction before comparison

Set vtilde_n=C_*(n) v_n. By section75 this is computable given v_n with only the single exceptional local calculation, without discriminant factorization for the correction. The exact identity becomes
    vtilde_n=(-1)^(n+1) G_n w_n.
For odd fixed k the corrected relative signs are equal exactly when G_n != G_(n+k), which has natural density at most 6||k theta|| by section93. At each corrected reflected agreement with opposite corrected relative signs, one original endpoint has w=+1. As in section93 at most two pairs count any endpoint, and O(k/N) boundary loss is harmless. Thus for upper or lower densities with the same choice on each side,
    dens(w=+1) >= (dens(vtilde_n=vtilde_(n+k))-6||k theta||)/2.
There is no exceptional floor. For k=80993 a corrected agreement density >0.00002138 suffices; at k=3833692647 the sufficient threshold is <1.525e-11. These tests concern vtilde, not the uncorrected v, and prove H if the additional agreement lower bound is shown. For joint-positive signs of actual E,V, use pairs where both corrected vtilde signs are positive AND C_*(n)=C_*(n+k)=1, so they are actual positive reflected signs. The same counting inequality holds with this restricted pair density in place of general agreement. One must not identify a corrected positive sign at an exceptional index with an actual positive sign. Alternatively, on the explicit set where both indices avoid the two exceptional congruence classes, compare the original uncorrected v directly. The threshold for the joint-positive pair test on this restricted event is still the geometric bound, not 2 epsilon larger. Irrational rotation gives arbitrarily small odd near-returns; the numerical search illustrates this but cannot alone prove ANY agreement lower bound. The exact countermodel w_n=-1, vtilde_n=(-1)^n G_n obeys every relative formula and every possible near-return anti-correlation restriction.

### 94.3 Reflected power spectrum: any mass outside a prescribed countable frequency set suffices

This is a subsequential autocorrelation/spectral criterion, not a claim that autocorrelations exist without subsequences. Let b_n=(-1)^n G_n, so vtilde_n=-b_n w_n and |vtilde_n-b_n|²=4 1_(w_n=+1). For any diverging integer prefix lengths choose a further subsequence N_j along which original positive frequencies have a limit d and all pairwise inner products of integer translates of vtilde and b have limits (boundedness and countable diagonal extraction; arbitrary values at nonpositive indices affect no limit). On their linear span define the positive semidefinite inner product by these limiting Cesaro averages, quotient out null vectors, and complete. The shift U is unitary because shifting a bounded sequence changes the finite averages by O(1/N_j) for fixed shifts. Denote the unit vectors represented by vtilde,b as V,B. Then
    ||V-B||²=4d.
Use the spectral theorem for a unitary operator, with spectral projections E_U(S) for Borel subsets S of R/Z. Write sigma_v(S)=||E_U(S)V||² and sigma_b(S)=||E_U(S)B||². The autocorrelations along N_j are their Fourier coefficients (with conjugation convention consistently chosen; the set of frequencies below is symmetric under negation).

B is pure point with spectral measure
    sigma_b=sum_(m in Z)|g_hat(m)|² delta_(1/2+m theta mod 1),
where g is the real binary coding G on J(R) in normalized coordinate, and g_hat its usual circle Fourier coefficients. To justify this within the constructed Hilbert space, for each fixed shift k, Weyl equidistribution and piecewise continuity give
    <U^k B,B>=(-1)^k int_0^1 g(x+k theta)g(x)dx.
L² Fourier expansion of g gives the displayed discrete measure, whose Fourier coefficients uniquely determine it. In particular this formula holds for EVERY subsequence. The total mass is1 by Parseval. The initial elliptic phase has no effect on the spectral weights. For Lambda={1/2+m theta mod1:m in Z}, we have E_U(Lambda^c)B=0. Orthogonal projection contraction therefore proves the exact inequality
    sigma_v(Lambda^c) <= 4d.
More generally for every Borel S the reverse triangle inequality gives
    |sqrt(sigma_v(S))-sqrt(sigma_b(S))| <= 2 sqrt(d).
Thus finding ANY positive spectral mass of the corrected reflected sequence outside Lambda, along any subsequence of integer prefixes with limiting autocorrelations, proves positive UPPER original root-number density (at least that mass divided by4). A nonzero continuous component, singular or absolutely continuous, is sufficient since Lambda is countable. A nonzero atom at any rational frequency other than 1/2 is sufficient because theta is irrational. A discrepancy from the explicitly known spectral mass at any set S is also sufficient. At frequency 1/2 the reference mass is (1-2gamma)^2, about0.716207 (approximate display), where gamma is section83's negative real-arc density. This generalizes the older single-frequency or periodic-approximation tests of section52 on a particular fixed progression to a full first-branch reflected autocorrelation measure; the input is a spectral POWER statement rather than a pointwise Fourier coefficient or an absolute sign distribution. A uniform positive lower bound on this mass along every subsequential limit would give positive LOWER density. It does not follow from finite-field clocks, private prime supports, the irrational real rotation, or the exact computation of theta.

Under H^- (indeed under zero upper original positive density) every subsequential reflected measure is exactly the above pure point reference. There is no proven violation for the actual reflected sequence. This theorem supplies a precise arithmetic target; it does not assume or assert that its continuous spectrum is nonzero. No new global-root-number evaluation, no full CI, independent review pending.


## 95. Finite Fourier certificates and short-window spectral filters for the corrected reflected signs

Status: actual local Python Fraction/SymPy computation of the reference spectrum through |m|<=32 and exact reference block moments for lengths 2,4,8,16,32,64; rigorous finite-frequency and finite-lag sufficient tests. Archived nine-sign sample replayed, not a new absolute root-number computation. No arithmetic asymptotic bound on any reflected coefficient or block moment. Read sections52,74,75,83,93–94. Independent review pending. Main and PR83 unchanged.

### 95.1 Certified arc endpoints and reference Fourier coefficients

Use section94's normalization theta(O)=0, positive elliptic logarithm theta(P), and G_n=g(n theta). The negative real set of g, up to measure-zero endpoints, is the union of three disjoint intervals
    [1/2-a,1/2+a], [b,c], [1-c,1-b].
In z=1-t coordinates these are the section83 two negative intervals, the first joined at T. Let A(u)=int_0^u (v^4-2v²+2)^(-1/2)dv and B(u)=int_0^u (2v^4-2v²+1)^(-1/2)dv; I0=A(1)+B(1).
Then a=A(sqrt(1-t_plus))/(2 I0), b=B(1/sqrt(1-t_minus))/(2 I0), c=B(1/sqrt(2))/(2 I0). The root isolations of section83 were rechecked by exact Sturm and endpoint sign tests. The real negative mass gamma=2(a+c-b). Use the section94 binomial expansion with K=40, now integrated on each partial interval, with uniform truncation error <=2^-40 and rational square-root enclosures of mesh 10^-14. Direct exact Fraction output (outward rounded intervals):
    a in [0.03587063493298,0.03587063493362]
    b in [0.20176336024287,0.20176336024333]
    c in [0.20432012647449,0.20432012647489]
    gamma in [0.07685480232828,0.07685480233128].
By integrating the three negative intervals explicitly, g_hat(0)=1-2 gamma, and for nonzero integer m,
    g_hat(m)=-2/(pi m)*[(-1)^m sin(2 pi m a)+sin(2 pi m c)-sin(2 pi m b)].
These coefficients are real and even in m. The reference b_n=(-1)^n G_n has frequencies lambda_m=1/2+m theta mod1 with these coherent coefficients when theta(O)=0. The power weights are g_hat(m)^2. Use Machin's formula for pi with rational alternating arctan bounds, and rational sine Taylor remainders after reduction of the phase to [-pi,pi]. Actual cumulative power enclosures:
    K    lower                         upper
    0    0.7162074332404005            0.716207433250556
    2    0.7889060788752589            0.7889060788919088
    6    0.9059152321067586            0.905915232134959
    8    0.935743017792308             0.9357430178246021
    12   0.9524149289873844            0.952414929023665
    16   0.9544466775165688            0.9544466775542767
    32   0.9693574245780766            0.969357424622864.
Decimal endpoints here are float displays of exact rational intervals; round outwards at fewer decimal places for inequalities. E.g. omitted power tau_6<0.094084768, tau_12<0.047585072, tau_32<0.030642576. This is the reference spectrum, not the actual reflected spectrum. A universal weaker bound also follows from six jumps of magnitude2, |g_hat(m)|<=6/(pi|m|), hence tau_K<=72/(pi² K) for K>=1.

### 95.2 Coherent finite coefficients: rigorous control of the unknown omitted modes

Write V_n=C_*(n)W(V_tn) and w_n=W(E_tn). Then V_n=-b_n w_n and |V_n-b_n|²=4*1_(w_n=+1). Fix any subsequence of prefix lengths along which d_N(w=+1) and all the finitely many desired coherent Fourier coefficients
    a_m(N)=N^-1 sum_(n<=N) V_n exp(-2 pi i n lambda_m)
converge, with limits d,a_m. Such a subsequence can always be extracted from any divergent prefix sequence by boundedness. Irrationality of theta gives asymptotic orthonormality of these exponentials by geometric sums. Bessel's inequality in the limiting Cesaro Hilbert space gives
    sum_(|m|<=K)|a_m|²<=1,
    d >= (1/4) sum_(|m|<=K)|a_m-g_hat(m)|².
A second useful bound comes from projecting BOTH V and B onto the finite exponential span. With A_K=sum |a_m|² and tau_K=1-sum |g_hat(m)|², Cauchy-Schwarz on the orthogonal complements yields
    | (1-2d) - Re sum_(|m|<=K) a_m conj(g_hat(m)) |
       <= sqrt((1-A_K) tau_K).
Thus d is enclosed within explicit error (1/2)sqrt((1-A_K)tau_K) of (1-Re sum a_m conj(g_hat(m)))/2. In particular one can certify a positive d by a finite-dimensional inequality, without deciding whether the residual spectrum is atomic or continuous. Coherent coefficients at specified frequencies are not automatically equal to square roots of spectral atoms; no such identification is needed. If a limit of even the central coefficient differs from g_hat(0)=0.84629039534... it excludes zero upper density. The stronger direct L1 inequality |a_m-g_hat(m)|<=2d holds for each individual coefficient because the pointwise difference is twice an indicator in absolute value. No arithmetic bound on these actual coefficients is proved. Finite field clocks can be masked by the unknown tail; the reference calculation does not establish the needed discrepancy.

### 95.3 Finite-lag spectral filter, with exact reference values

For any fixed integer L>=1 define
    A_L(N)=N^-1 sum_(n<=N) |L^-1 sum_(j=0)^(L-1) (-1)^j V_(n+j)|².
For a subsequential autocorrelation measure this is the integral of the nonnegative trigonometric polynomial |sum_(j<L) exp(2 pi i j (xi-1/2))/L|². The kernel is <=1, so this test needs at most L-1 fixed autocorrelation lags; no limit exchange or exact atom estimation is required. Let B_L denote the analogous limiting reference block moment. It exists by real equidistribution and equals
    B_L=1/L+2/L² sum_(k=1)^(L-1) (L-k) rho_g(k),
    rho_g(k)=1-4 gamma+4 mu(Aneg intersect (Aneg-k theta)).
Here Aneg is the three-interval negative set in 95.1. The exact rational interval overlap computation below uses the midpoint endpoints, the section94 theta enclosure, and the following rigorous error bound: if E is the sum of the three endpoint interval widths, the symmetric-difference measure between the true negative set and the midpoint set is <=E. Changing a binary sign coding on measure E affects the autocorrelation by <=4E. Changing the rotation distance by delta affects the autocorrelation by <=12|delta| since the coding has six boundaries. Using the midpoint of theta's enclosure, a safe bound for each k is 4E+6k(theta_hi-theta_lo). Exact outputs (decimal displays):
    L     B_L lower                B_L upper
    2     0.8565174602638           0.8565174602698
    4     0.7771058917009973        0.7771058917099973
    8     0.7357303021445023        0.7357303021550023
    16    0.7201001917068128        0.7201001917180628
    32    0.7177636985565183        0.7177636985681434
    64    0.7167574697221502        0.7167574697339627.
These approximate B_L to <10^-8 safely. For each start, the two block averages x,y are real in [-1,1]; |x²-y²|<=2|x-y|<=4/L times the number of original-positive indices in the block. Summation and division by N give
    |A_L(N)-B_L| <=4 d_N(w=+1)+o(1)
for fixed L (boundary error O(L/N) and reference equidistribution error). Hence
    upper dens(w=+1) >= (1/4) limsup_N |A_L(N)-B_L|.
If limsup A_8<=0.70, for example, this yields even lower original positive density >0.00893. This is hypothetical, not a measured asymptotic bound. There is also a square-root bound from the triangle inequality and contraction of the block-average operator:
    |sqrt(A_L(N))-sqrt(B_L)| <=2 sqrt(d_N(w=+1))+o(1).
For any fixed L, a persistent discrepancy suffices, so it is unnecessary to prove the stronger nonzero continuous-spectrum assertion of section94. The block statistic is computed from the full corrected reflected signs; evaluating only truncated signs does not establish the asymptotic claim. For L=2 this statistic is exactly the adjacent corrected-reflected disagreement fraction; it is a short-gap alternative to the very large near-return shifts, with a larger threshold.

### 95.4 Actual replay and finite sample

Local environment has no Magma, Sage, PARI/gp or cypari2. No new full root-number engine or factorization run. Read the actual archived user Magma table of section74: V at n=1..9 is [1,1,-1,1,1,-1,1,1,1]; none of these indices is exceptional, so these are the corrected signs as well. Actual Python replay: central coherent parity coefficient on this nine-index sample = -1/9, original positive count 4/9; block averages using ONLY windows wholly inside this sample are 1/2 for L=2 (8 windows), 5/24 for L=4 (6 windows), and 0 for L=8 (2 windows). These are small, overlapping finite samples, NOT estimates with statistical confidence or evidence of an asymptotic discrepancy; in particular the 2 windows at L=8 give no density theorem. They check how to compute the statistic from genuine available signs. No claim that the prefix extends to an arbitrary large index.

Executed reference replay (same code with printing compressed):
~~~python
from fractions import Fraction as F
from math import comb,isqrt,factorial
from functools import lru_cache
import sympy as s
K=40;err=F(1,2**K);S=10**14
@lru_cache(None)
def poly(a,b):
    c=[F(0)]*(2*K+1)
    for k in range(K+1):
        for j in range(k+1):
            c[k+j]+=F(comb(2*k,k)*comb(k,j),4**k*(2*k+2*j+1))*a**(k-j)*b**j
    return c
def integ(a,b,v):
    q=F(0)
    for c in reversed(poly(a,b)):q=q*v*v+c
    return q*v
def sqrt_bounds(x):
    l=isqrt(x.numerator*S*S//x.denominator);return F(l,S),F(l+1,S)
r2l,r2h=sqrt_bounds(F(2))
def ib(a,b,l,h,root2=False):
    ll=integ(a,b,l);hh=integ(a,b,h)+err
    return (ll/r2h,hh/r2l) if root2 else (ll,hh)
def div(a,b):return a[0]/b[1],a[1]/b[0]
A=ib(F(1),F(-1,2),F(1),F(1),True);B=ib(F(2),F(-2),F(1),F(1))
den=(2*(A[0]+B[0]),2*(A[1]+B[1]))
t=s.symbols('t');P=s.Poly(-46647*t**8-11663*t**7+92304*t**6+11634*t**5+54*t**4+11640*t**3-92376*t*t-11665*t+46665,t)
pl,ph=F(958646949744,10**12),F(958646949745,10**12)
ml,mh=F(-1041932114578,10**12),F(-1041932114577,10**12)
assert P.count_roots(-s.oo,s.oo)==2
for l,h in [(pl,ph),(ml,mh)]:assert P.eval(l)*P.eval(h)<0
al,ah=sqrt_bounds(1-ph)[0],sqrt_bounds(1-pl)[1]
bl,bh=sqrt_bounds(1/(1-ml))[0],sqrt_bounds(1/(1-mh))[1]
cl,ch=sqrt_bounds(F(1,2))
def rnd(x):
    l=x[0]*S;h=x[1]*S
    return F(l.numerator//l.denominator,S),F(-(-h.numerator//h.denominator),S)
a=rnd(div(ib(F(1),F(-1,2),al,ah,True),den))
b=rnd(div(ib(F(2),F(-2),bl,bh),den))
c=rnd(div(ib(F(2),F(-2),cl,ch),den))
gamma=(2*(a[0]+c[0]-b[1]),2*(a[1]+c[1]-b[0]))
def atan_iv(q):
    l=sum(F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(32))
    return l,l+F(1,65*q**65)
u,v=atan_iv(5),atan_iv(239);pi=rnd((16*u[0]-4*v[1],16*u[1]-4*v[0]))
def sin2(m,x):
    z=(x[0]+x[1])*m/2; j=(z+F(1,2)).numerator//(z+F(1,2)).denominator
    cand=[2*p*z for p in pi for z in [m*x[0]-j,m*x[1]-j]]
    lo,hi=min(cand),max(cand);mid=(lo+hi)/2
    assert abs(mid)<4
    val=sum((-1)**j*mid**(2*j+1)/factorial(2*j+1) for j in range(24))
    e=F(4**49,factorial(49))+(hi-lo)/2
    return rnd((val-e,val+e))
def sq(x):
    l,h=x;return (0 if l<=0<=h else min(l*l,h*h),max(l*l,h*h))
mass=sq((1-2*gamma[1],1-2*gamma[0]))
for m in range(1,33):
    aa,bb,cc=sin2(m,a),sin2(m,b),sin2(m,c)
    if m%2:aa=(-aa[1],-aa[0])
    x=(aa[0]+cc[0]-bb[1],aa[1]+cc[1]-bb[0])
    vals=[-2*q/(p*m) for q in x for p in pi]
    g=rnd((min(vals),max(vals)));sl,sh=sq(g)
    mass=(mass[0]+2*sl,mass[1]+2*sh)
    if m<=8 or m in [12,16,32]:print(m,*map(float,g),*map(float,mass))
assert 0<mass[0]<=mass[1]<1
mid=lambda z:sum(z)/2
am,bm,cm=map(mid,[a,b,c])
arcs=[(bm,cm),(F(1,2)-am,F(1,2)+am),(1-cm,1-bm)]
tl=F(295679873525343671087845236259204206,10**36)
th=F(295679873525343671087845236259204208,10**36)
theta=(tl+th)/2
E=sum(h-l for l,h in [a,b,c]);gam=2*(am+cm-bm)
def corr(k):
    z=k*theta;z-=z.numerator//z.denominator
    ov=sum(max(F(0),min(y,v+z+j)-max(x,u+z+j))
           for x,y in arcs for u,v in arcs for j in [-1,0,1])
    val=1-4*gam+4*ov;er=4*E+6*k*(th-tl)
    return val-er,val+er
for L in [2,4,8,16,32,64]:
    ll=hh=F(1,L)
    for k in range(1,L):
        l,h=corr(k);ll+=F(2*(L-k),L*L)*l;hh+=F(2*(L-k),L*L)*h
    print(L,float(ll),float(hh))
~~~
The remaining challenge is an arithmetic theorem for at least one finite coherent coefficient or short-window full-reflected block moment, not another precision improvement in the reference spectrum. No full CI, no independent review, no H closure.


## 96. Finite-algebra eight-block contraction robust to arbitrary noninteracting periodic multipliers

Status: actual new finite-field scan of every p<10000, exact conditional CRT seven-lag calculation, exact optimization over 1023 subsets of ten primary coordinates, and rigorous finite/growing-period predictor bound <0.563693. The full-reflected inequality of section95 is not proved: remaining tail comparison is an explicit quantitative condition. Read sections55,59,75,79,87–90,94–95 and canonical F.28. Independent review pending. Main and PR83 unchanged.

### 96.1 Conditional seven-lag algebra

Write w_n=W(E_tn), V_n=C_*(n) W(V_tn) and u_n=(-1)^n V_n=-G_n w_n. Then the section95 statistic is the mean square of the ordinary eight-index block average of u, since the two block averages differ only by the global (-1)^n. For any bounded binary sequence z,
    A8(z;N)=1/8+(1/32) sum_(k=1)^7 (8-k) (1/N)sum_(n<=N) z_n z_(n+k)+O(1/N).
Use the canonical first-branch local factors l_p(n)=-1 precisely at a discriminant-hit residue h with gamma(t)=2t(1-t²) a nonzero square, and +1 elsewhere, at p>=5 outside the fixed small exceptional set. This is the proved multiplicative formula, independent of valuation; first-branch square hypotenuse and the canonical 2,3 factors allow the remaining finite factors to be absorbed into the multiplier. The p=23 factor has period dividing10, coprime to all selected coordinates.

Actually enumerated the full affine orbit at each prime 5<=p<10000 except23. There were 74 primes with a nonempty negative hit list. Use the following ten (p,r,negative residues h mod r), where r=q b with distinct q and b|6:
    83,39,[12,16,23,27]                      q=13
    547,51,[10,41]                           q=17
    307,163,[3,37,126,160]                   q=163
    823,426,[22,211,215,404]                 q=71
    1319,654,[245,409]                       q=109
    9283,417,[83,334]                        q=139
    4639,566,[81,485]                        q=283
    6247,1018,[447,571]                      q=509
    4463,547,[18,529]                        q=547
    1483,761,[50,711]                        q=761.
Let Q be the set of ten q, L the product of these ten local signs. Condition on n=h mod6. For each q define S_(q,h)={a mod q:a is the reduction of a negative r-residue congruent to h mod b}. For the second index n+k the negative phases of n mod q are S_(q,h+k)-k. The conditional pair expectation is exactly
    c_(q,h,k)=1-2 |S_(q,h) triangle (S_(q,h+k)-k)|/q.
Actual exact arithmetic verifies c_(q,h,k)>=0 for all 420 choices q,h,k. Independent primary coordinates by CRT then give
    c_(h,k)=prod_(q in Q)c_(q,h,k)>=0.
Let M(n) be ANY binary periodic function of period coprime to prod Q. Enlarge its period to a multiple of6, still Q-free. On each residue of this period the ten q phases remain uniform. Also allow multiplication by the real coding -G_n (indeed any fixed binary Riemann-integrable real elliptic coding). For fixed k the two real factors are independent of the finite residue phases by equidistribution, after conditioning on the Q-free residue. Thus the pair mean of -G_n L(n)M(n) is at most (1/6)sum_h c_(h,k): the arbitrary multiplier pair sign, including real coding, has absolute value1 and c_(h,k)>=0. This is not an assumption that the full remaining arithmetic product is independent. It is a uniform bound over every FINITE Q-free periodic multiplier. The same argument works for growing periods K_N prime to all Q and with log(3K_N)(log log(10K_N))^3=o(log N), by section59's uniform real equidistribution on residues modulo 6K_N prod Q (fixed prod Q). The relative number of each residue is its uniform weight plus a total O(K_N/N) boundary error. The equidistribution error for the fixed finite-lag real coding is uniform, so arbitrary choices of multiplier on the residue cells cause no additional loss.

Actual seven upper bounds c_k=(1/6)sum c_(h,k), rounded:
    1  0.39509470659991225
    2  0.39524966647879
    3  0.3833690322420667
    4  0.5469470234476042
    5  0.39509470659991225
    6  0.39396227420964286
    7  0.4557844595144473.
Consequently the exact limiting upper eight-block bound for -G L M is
    B=1/8+sum_(k=1)^7 (8-k)c_k/32
     =9103042102081451353397/18588558518034799752536
     =0.4897121039939483... .
No full global sign assumption enters this calculation.

### 96.2 Include every finite interacting factor

The complete scan found exactly these additional p<10000 with a nonconstant negative local factor and period r divisible by a member of Q:
    631,338,[67,271]
    1187,611,[40,571]
    2393,595,[216,379]
    2549,416,[202,214]
    4933,2516,[432,624,1892,2084]
    5639,2886,[367,2519]
    7517,3808,[407,3401]
    7867,3913,[636,3277]
    8669,4360,[886,3474].
Let H be their product, with negative density <=D=sum #hits/r by union bound. Exact
    D=51972159896/2458778803845=0.021137387313867658... .
All other local factors in this finite range have Q-free periods and can be absorbed into M. This does not ignore the nine interacting signs: their influence is rigorously bounded by a Lipschitz inequality for the eight-block energy.

If one binary entry of an 8-block is flipped, the squared normalized sum changes by at most 28/64=7/16, since the integer sum changes by2 and its maximum absolute value is8. Changing any number of entries by telescoping proves
    |A8(z;N)-A8(z';N)| <= (7/2) d_N(z!=z')+O(1/N).
Each altered index is counted in at most eight windows. This improves the section95 constant4 for L=8. In particular for ANY allowed M, the complete finite predictor z=-G L H M satisfies
    limsup A8(z;N) <= U=B+(7/2)D
      =152788607399231458857783516007/271049344859102203113599972040
      =0.5636929595924851... <0.563693.
This remains valid for the growing Q-free periodic multipliers just described. We can therefore include all primes with Q-free reduction periods dividing the Q-free part of lcm(1,...,T_*(N)), with T_* from section89, without changing the bound. Include their periods and the fixed finite Q-free factors in K_N. Every fixed Q-free factor is eventually included; the finite prime set at each N follows from divisibility of the denominator of the appropriate multiple of P. This is an unconditional bound on a genuinely growing truncated product, not a bound on its discrepancy from the actual global signs.

The executed subset optimization tested every nonempty subset of the ten listed q with its associated base primes, computed B by the above CRT formula and D by summing all other interacting p<10000, and minimized U. The full ten-coordinate choice was best in this restricted search. No global optimality asserted.

### 96.3 Exact remaining arithmetic inequality

For an allowed predictor z_N as above, let e_N=d_N(u!=z_N), the actual discrepancy, which is the fraction of indices where the omitted product differs from the chosen multiplier (no control on it proved). From the Lipschitz bound,
    A8(u;N) <= U+(7/2)e_N+o(1).
The rigorous lower reference endpoint from section95 is B8>0.73573030214. Thus
    limsup e_N < 0.04915352
suffices for the requested strict upper block inequality limsup A8(u)<B8. It gives positive LOWER original density. Indeed apply the sharper same Lipschitz bound between u=-G w and G: their disagreement fraction is precisely d_N(w=+1), and A8(G;N)->B8. Consequently
    d_N(w=+1) >= (B8-U)/(7/2)-e_N-o(1)
                 > 0.04915352-e_N-o(1).
A liminf discrepancy below that threshold suffices for positive UPPER density. Equivalently under zero upper original positive density the actual omitted product must disagree with EVERY such allowed predictor on at least 4.915352% of indices in the lower limit. This quantifies how much of the finite contraction must be erased. It does not show this is impossible.

Only pair-product discrepancy is needed for the spectral inequality itself: if e_k(N)=d_N(u_n u_(n+k) != z_N(n) z_N(n+k)), then
    A8(u;N)<=U+(1/16)sum_(k=1)^7(8-k)e_k(N)+o(1).
Thus weighted mean (divide the sum by28) limsup <0.09830704 also suffices, even when the individual unknown tail signs are predominantly negative or fail a sign approximation. This is a short-lag comparison, not a bound on the actual e_k. For growing predictors boundary counts over seven lags remain O(1/N).

The finite algebra alone cannot bound the full moment: the assignment u_n=G_n (equivalently w_n=-1, V_n=(-1)^n G_n) satisfies the all-index relative identity and gives A8=B8, while for every chosen predictor the complementary signs u_n/z_N(n) are well-defined binary signs. This is a logical countermodel to inference from the relative identity and finite-period information alone, not a construction of actual arithmetic primes with these signs. Private discriminant support for fixed gaps in sections71–72 does not supply cancellation of the parity of the number of private split primes. No use of unproved stochastic independence or Chebotarev passage from finite to full products.

### 96.4 Actual executed reproducible finite algebra

The complete local scan and the following core rational calculations were executed in the Python container. The subset search and full candidate results were printed and independently recomputed in the same run.
~~~python
from sympy import primerange
from fractions import Fraction as F
from math import prod
from itertools import combinations
pool=[]
for p in primerange(5,10000):
    if p==23:continue
    x=y=1;r=1;hs=[]
    while True:
        t=(1-x)%p;t2=t*t%p
        if (t2**3-30*t2*t2-24*t2-1)%p==0 and pow(2*t*(1-t2)%p,(p-1)//2,p)==1:hs.append(r)
        if x==1:
            if (y+1)%p==0:break
            l=(3*x*x-4*x+2)*pow(2*y,-1,p)%p
        else:l=(y-1)*pow(x-1,-1,p)%p
        z=(l*l+1-x)%p;y=(l*(x-z)-y)%p;x=z;r+=1
    r+=1
    if hs:pool.append((p,r,hs))
assert len(pool)==74
qs=[13,17,163,71,109,139,283,509,547,761]
ps=[83,547,307,823,1319,9283,4639,6247,4463,1483]
rows=[next(row for row in pool if row[0]==p) for p in ps]
cs={}
for q,(p,r,hs) in zip(qs,rows):
    assert r%q==0 and 6%(r//q)==0
    for h in range(6):
        for k in range(1,8):
            b=r//q
            s={j%q for j in hs if (j-h)%b==0}
            t={(j-k)%q for j in hs if (j-h-k)%b==0}
            cs[q,h,k]=1-2*F(len(s^t),q)
            assert cs[q,h,k]>=0
best=None
for i in range(1,len(qs)+1):
    for idx in combinations(range(len(qs)),i):
        Q=[qs[j] for j in idx];selected=[ps[j] for j in idx]
        B=F(1,8)+sum(F(8-k,192)*sum(prod(cs[q,h,k] for q in Q) for h in range(6)) for k in range(1,8))
        extra=[(p,r,hs) for p,r,hs in pool if p not in selected and any(r%q==0 for q in Q)]
        D=sum(F(len(hs),r) for p,r,hs in extra)
        U=B+F(7,2)*D
        if best is None or U<best[0]:best=(U,Q,selected,B,D,extra)
print(best)
~~~
The actual scan also verified the smaller choices: Q={13} gives U=0.723079816789376, Q={13,163} gives U=0.6704999835346962, Q={13,17,163} gives U=0.6075461678043557. These illustrate genuine improvement from adding independently conditioned clocks, even after bounding all finite interacting factors. The exact reference B8 was inherited from section95 (not recalculated here). No new absolute root-number evaluation, no estimate of e_N or e_k, no full CI or independent review. The requested actual A8 inequality and Problem H remain open.


## 97. Exact nineteen-clock contraction, all-prime order-260 exclusion, and centered-tail covariance criterion

Status: executed exact conditional CRT computation, independently reran section96 finite-field scan, and executed exact integer gcd certificates for all 41 interacting orders <=260 (2791 checks). Improved eight-block predictor bound <0.360247902 and discrepancy tolerance >0.10728068. A weaker signed centered-tail covariance condition avoids requiring sign approximation or periodicity of the full tail. No estimate of that full arithmetic covariance or proof of actual eight-block inequality. Read sections55,59,90,95–96 and canonical F.28. Main and PR83 unchanged. Independent review pending.

### 97.1 Integrate every interacting factor, including higher intersections

Use the ten selected base rows and nine extra rows of section96, with Q the same ten primary primes. The section96 full finite-field scan was actually re-executed and returned the same 74 nonempty negative-hit rows, the same 19 interacting rows, and the same previous exact bounds. All 19 periods r have exactly ONE prime q in Q dividing r (possibly to power >1). Write r=a b where a is a q-power and b is Q-free. Let A_q=lcm of the a's in group q and K=lcm of all b's. Actual output K=251250720=124320*43*47. For each lag k=1,...,7 and cofactor residue h mod K, define a bitmask on the A_q phases. For each row with period r and negative residue j, XOR the mask for n=j mod r and for n=j-k mod r, conditioning on n=h mod b. XOR over the rows in the q-group. Its popcount d_q(h,k) is precisely the number of q-primary phases with negative pair sign. The conditional mean c_q(h,k)=1-2d_q(h,k)/A_q. Given h all q-phases are independent by CRT. Thus c(h,k)=prod_q c_q(h,k) is the exact conditional pair mean of the complete 19-factor product L(n).

The following exact computation averages |c(h,k)|, not just marginal sign probabilities. It integrates the private 43 and 47 coordinates by sparse mask distributions; all other cofactor coordinates are enumerated over 124320 residues. Actual output (exact fractions):
    k=1 1657834374072114789860946483/4517489080985036718559999534
    k=2 16466341793178694084823814813/45174890809850367185599995340
    k=3 3216201778686739552504514181/9034978161970073437119999068
    k=4 22673322512568024771991146399/45174890809850367185599995340
    k=5 1665479851674929986454148159/4517489080985036718559999534
    k=6 512147866425241941288625/1419701156814907831099937
    k=7 522356739075190513986723/1249996978689827536956281.
All c_q nonnegative in every conditional state tested (no negative-state output); the algorithm takes absolute values regardless. Let C_k be these seven mean absolute bounds. Then
    U0=1/8+sum_(k=1)^7 (8-k) C_k/32
      =51390754847745379873453790243/111199731224247057687630757760
      =0.46214819300336263... .
This already accounts exactly for the interactions that section96 bounded by union loss.

For any periodic multiplier M of Q-free period, enlarge the conditioning modulus to include its period. The q-phases remain uniform, and the real arc pair G_n G_(n+k) is independent of these fixed congruence phases. Hence the pair mean for z=-G L M is bounded above by C_k |rho_g(k)|, not merely C_k. The same uniform growing-modulus argument of section96 applies provided log(3K_N)(log log(10K_N))^3=o(log N); the real pair functions for k<=7 are fixed Riemann-integrable functions and uniform discrepancy is available by section59.

Using section95's certified arc endpoint enclosures and section94's theta interval, the midpoint real pair correlations are, rounded:
    [0.7130349205336,0.6925807906811494,0.69258079068088,
     0.69258079068088,0.69258079068088,0.69258079068088,
     0.7005094114376572].
The error per correlation is <10^-10 by section95's symmetric-difference bound; the actual computation added the rational 10^-10 to each absolute midpoint value. Exact rational output for the resulting upper bound:
    U=2034269951165050941060885691337291713740673456770069360430482183/
      5646861351231295898199999417500000000000000000000000000000000000
     =0.36024790138002577... .
Thus U<0.360247902, a margin >0.375482400 against B8>0.73573030214. With the section96 Lipschitz constant 7/2, the sufficient upper discrepancy threshold increases to 0.10728068 (strict inequality), and the sufficient weighted mean pair-product discrepancy threshold increases to 0.21456137. These are conditional transfer thresholds, NOT estimates of the full tail. Every Q-free finite clock below the cutoff can be incorporated, and every growing Q-free smooth-order clock as in section96.

Replay core (rows and Q are exactly the two tables of section96; no input factorization beyond extracting the ten known q-powers):
~~~python
from fractions import Fraction as F
from math import gcd,lcm,prod
from collections import Counter
from itertools import product
groups={q:[] for q in Q}
for p,r,hs in rows:
    qs=[q for q in Q if r%q==0];assert len(qs)==1
    q=qs[0];b=r
    while b%q==0:b//=q
    groups[q].append((r//b,b,hs))
K=lcm(*(b for g in groups.values() for a,b,hs in g))
S=K//(43*47);assert S==124320 and gcd(S,43*47)==1
def masks(a,b,hs,A,k):
    out=[0]*b
    for h in hs:
        for shift in [0,k]:
            rr=(h-shift)%(a*b)
            out[rr%b]^=sum(1<<x for x in range(rr%a,A,a))
    return out
cs=[]
for k in range(1,8):
    group_tables=[];den=1
    for q,g in groups.items():
        A=lcm(*(a for a,b,hs in g))
        B=lcm(*(b for a,b,hs in g));Sg=gcd(B,S);priv=B//Sg
        tables=[]
        for a,b,hs in g:
            m=masks(a,b,hs,A,k);s=gcd(b,S);p=b//s
            assert gcd(s,p)==1
            dist=[Counter(m[j] for j in range(h,b,s)) for h in range(s)]
            tables.append((s,p,dist))
        assert prod(p for s,p,d in tables)==priv
        vals=[]
        for h in range(Sg):
            fixed=0;ds=[]
            for s,p,d in tables:
                ct=d[h%s]
                if p==1:fixed^=next(iter(ct))
                else:ds.append(ct.items())
            v=0
            for states in product(*ds):
                m=fixed;wt=1
                for x,c in states:m^=x;wt*=c
                v+=wt*abs(A-2*m.bit_count())
            vals.append(v)
        group_tables.append((Sg,vals));den*=A*priv
    cs.append(F(sum(prod(v[h%s] for s,v in group_tables)
                    for h in range(S)),S*den))
U0=F(1,8)+sum(F(8-k,32)*c for k,c in enumerate(cs,1))
arcs=[(F('0.20176336024310'),F('0.20432012647469')),
      (F('.5')-F('0.03587063493330'),F('.5')+F('0.03587063493330')),
      (1-F('0.20432012647469'),1-F('0.20176336024310'))]
th=F('0.295679873525343671087845236259204207')
gam=sum(v-u for u,v in arcs)
def rho(k):
    z=k*th%1
    ov=sum(max(F(0),min(y,v+z+j)-max(x,u+z+j))
           for x,y in arcs for u,v in arcs for j in [-1,0,1])
    return 1-4*gam+4*ov
U=F(1,8)+sum(F(8-k,32)*c*(abs(rho(k))+F(1,10**10))
              for k,c in enumerate(cs,1))
print(U0,U)
~~~

### 97.2 Exact all-prime exclusion of small interacting orders

For any p>10000 with exact auxiliary reduction order r, p divides the reduced denominator of x(rP) but no denominator of x((r/l)P) for l prime dividing r. From the former integer remove all common prime supports with the latter denominators by repeated gcd division; then strip all primes below10000. Call the remainder B_r. Every p>10000 of exact order r divides B_r. If p divides a primitive homogeneous F_n, then n mod r is nonzero, and by the evenness of x under elliptic negation, there is h with 1<=h<=floor(r/2) and F_h divisible by p. Hence a gcd certificate gcd(B_r,F_h)=1 for all such h excludes ALL such primes of order r, regardless of their magnitude, without factoring B_r or F_h.

Executed this certificate with exact rational elliptic addition and exact integer gcds, first through160, then through260. Actual tested orders:
    13,17,26,34,39,51,52,65,68,71,78,85,91,102,104,109,
    117,119,130,136,139,142,143,153,156,163,169,170,182,187,
    195,204,208,213,218,221,234,238,247,255,260.
These are ALL 41 r<=260 divisible by some q in Q. All 2791 gcds equal1. The largest B_r bit length is 37719 (r247). No nontrivial gcd needed factorization. Therefore every p>10000 with r_p<=260 and Q-interacting period is inactive at every integer index, even for nonnegative local sign events (all D hits excluded). This removes a genuine all-prime sector from the possible interfering tail, rather than merely expanding the prime cutoff. It does not exclude p>10000 with r_p>260 or bound their aggregate density. Q-free factors can be absorbed into the allowed growing product if their periods satisfy the smooth-order condition.

Executed replay:
~~~python
from fractions import Fraction as F
from math import gcd
from sympy import primerange,factorint
P=(F(1),F(1));pts={1:P};R=260
def add(U,V):
    x,y=U;z,w=V
    l=(3*x*x-4*x+2)/(2*y) if U==V else (w-y)/(z-x)
    t=l*l+2-x-z
    return t,l*(x-t)-y
def point(n):
    if n not in pts:
        a=n//2;pts[n]=add(point(a),point(n-a))
    return pts[n]
Ds={}
for n in range(1,R//2+1):
    t=1-point(n)[0];u,v=t.numerator,t.denominator;U,V=u*u,v*v
    Ds[n]=abs(U**3-30*U*U*V-24*U*V*V-V**3)
small=list(primerange(2,10000));count=0
rs=[r for r in range(2,R+1) if any(r%q==0 for q in Q)]
for r in rs:
    B=point(r)[0].denominator
    for ell in factorint(r):
        den=point(r//ell)[0].denominator
        while (d:=gcd(B,den))>1:B//=d
    for p in small:
        while B%p==0:B//=p
    for n in range(1,r//2+1):
        assert gcd(B,Ds[n])==1
        count+=1
assert len(rs)==41 and count==2791
~~~

### 97.3 Signed centered-tail covariance: weaker than approximation

Use L as the exact 19-factor product and T(n)=w_n/L(n) as the entire actual complement, including all other local factors, with no periodicity, small-discrepancy or independence assumption. Then u_n=-G_n L(n) T(n). For k<=7 set
    a_{n,k}=L(n)L(n+k),
    t_{n,k}=T(n)T(n+k),
    g_{n,k}=G_n G_(n+k),
    c_{n,k}=c(n mod K,k).
The last is the exact conditional mean over the Q phases of a at the fixed cofactor residue. In particular a-c has zero mean in each such conditional fibre. Exact pointwise decomposition:
    u_n u_(n+k)=g_{n,k} c_{n,k} t_{n,k}
                +g_{n,k}(a_{n,k}-c_{n,k}) t_{n,k}.
The first term has upper average <=C_k+o(1), EVEN when T is arbitrary, since |g t|=1 and the periodic |c| has mean C_k. No independence from real coding required for this bound. Define the centered signed compensation statistic
    D_N=(1/28) sum_(k=1)^7 (8-k) (1/N) sum_(n<=N)
                        g_{n,k}(a_{n,k}-c_{n,k}) t_{n,k}.
Then exactly
    A8(u;N) <= U0+(28/32) D_N+o(1).
Actual exact Fraction computation of the sufficient threshold gives
    (B8_lower-U0)*32/28=0.3126652675847284... .
Thus limsup D_N<0.31266526 suffices for the full strict eight-block inequality and positive lower original density. A liminf version yields positive upper density. This is not a bound on the fraction of negative tail signs or even the fraction of tail reversals: the tail may reverse frequently and still meet this signed covariance test. It requires only that its short-lag products do not correlate too strongly with the CENTERED finite primary-phase pair signs, with the known real weight. For instance conditional orthogonality to these seven centered observables would make D_N->0, without requiring the full complement to be approximable by any periodic product. Under zero upper original positive density the compensation statistic must have liminf at least 0.31266526; the identity w=-1 would give T=-L and demonstrates why mere finite-local contraction is not sufficient. This criterion does not presume such a compensation impossible.

The exact arithmetic target is therefore one weighted signed covariance bound for the complete tail. Sections89–90 remove their stated sectors at o(N) incidence and 97.2 removes all omitted interacting orders<=260, so none of those sectors is the source of the unresolved generic parity. Neither private prime support nor CRT on a finite family proves the required decorrelation. No full CI, new global root-number evaluations, or independent review. H and the actual A8 inequality remain open.


## 98. Orthogonal interaction decomposition and a single-primary centered-covariance criterion

Status: exact new ANOVA/CRT calculations actually executed in local Python, including all interaction degrees and the single-coordinate q=13 conditional first and second moments. New C++/GMP exact gcd certificate for ALL forty reduction orders divisible by13 up to520, 5320 gcds, all1. No upper bound on the actual infinite-tail conditional phase response proved; actual A8 contraction and H remain open. Read sections55,59,88–90,95–97. Main and PR83 unchanged. Independent review pending.

### 98.1 Decompose the centered pair sign by its primary-coordinate interaction degree

Use the nineteen rows and ten primary coordinates Q of sections96–97, with local factors partitioned by their unique Q-primary coordinate. For lag k, put a_q=L_q(n)L_q(n+k) and c_q=E(a_q | h), where h is the Q-free cofactor residue of section97. Over the primary phases conditional on h, these a_q are independent binary functions (finite CRT, not an assertion about the actual full tail). Write b_q=a_q-c_q, a=prod a_q, c=prod c_q. For S subset Q define
    f_S = prod_(q in S) b_q * prod_(q outside S) c_q.
Then a=sum_S f_S, f_empty=c. The f_S are pairwise orthogonal within each conditional phase fibre, since if S!=S' there is a centered factor appearing exactly once in the product and its conditional mean vanishes. Their squared norms are
    E(f_S² | h)=prod_(q in S)(1-c_q²) prod_(q outside S)c_q².
Thus the conditional squared-norm generating polynomial by interaction degree is prod_q(c_q²+(1-c_q²)X). This is an orthogonal decomposition of the known finite sign observable, not of the unknown tail.

Define the weighted mean inner product over indices and lags with weights w_k=(8-k)/28. Actual exact rational arithmetic, integrating the private 43 and47 cofactor coordinates by the sparse mask distribution of section97 and enumerating the other 124320 cofactor residues, gave the following weighted energies (decimal displays):
 degree 0 0.15515355517909793
 degree 1 0.4449706677963493
 degree 2 0.29957911642124185
 degree 3 0.08635705528794002
 degree 4 0.012788023431668552
 degree 5 0.001092131309579251
 degree 6 0.00005749808791302408
 degree 7 0.000001912768326251569
 degree 8 0.000000039263028252858885
 degree 9 0.00000000045262526029525865
 degree10 0.0000000000022302936728343744.
Their exact rational sum is1. Degree>=3 energy is exactly
    5029675963395761493978242073010078340531760450940408 /
    50147990303375330166258008597281073860472615416601895
    =0.1002966606033109... .
The degree1+2 energy is about88.13% of the nonconstant energy. A naive Cauchy bound on the degree>=3 contribution is sqrt(0.10029666...) about0.3167, JUST above the section97 covariance threshold. However condition first on the common cofactor residue modulo124320, then apply Cauchy in the remaining phases and average. Integer-isqrt upper bounds with scale10^10 on each conditional square root give the rigorous weighted bound 0.30742832745472876...<0.307429. This is a bound on the absolute signed contribution from degree>=3 against ANY bounded tail pair observable (including the known real weight). Thus those degrees alone cannot reach the required 0.31266526. The constant component plus all degree>=3 terms can be bounded jointly by the same conditional square-root method; exact output 178079732826731/355200000000000<0.501350600. If D12 is the weighted signed correlation of the actual real-weighted tail pair with the sum of degree1 and2 terms, then
    A8 <= 1/8+(7/8)(0.501350600+D12)+o(1).
So limsup D12<0.19662688 (a safe downward threshold) suffices. In particular the higher-degree contribution has been bounded without assuming a tail distribution.

For a more focused variant, exact subset energies show the four terms S={13},{13,17},{17},{13,163} have respective weighted squared norms 0.2954428333623021, 0.11887464337063625, 0.0770757242293078, 0.06620504188163233. Total energy >0.5575982428. Orthogonality and Cauchy bound the untested complement (including degree0) by sqrt(1-0.5575982428). Hence a weighted signed correlation with the sum of just these FOUR known terms <0.03284460 is sufficient. This is a low-complexity alternative, not an actual estimate of that correlation.

### 98.2 The single q=13 criterion, allowing every other coordinate to be arbitrary

There is an even simpler independent test, using only SIX of the nineteen factors. Let L13 be the product of local signs at p=83,631,1187,2549,5639,7867. These are ALL negative-hit factors with 13 dividing their period among p<10000. Their (period, negative residues) are the section96 rows. Let T13=w/L13 be the ENTIRE complementary actual product, including all remaining primes. Set a13(n,k)=L13(n)L13(n+k), c13(h,k)=its conditional average on the 169 primary phases given n=h mod K13, where K13=50250144 is the lcm of the Q-free (here 13-free) parts of these six periods. This cofactor is prime to13. The modulus of a13 is A13 K13 with A13=169. Let Y(n,k)=G_n G_(n+k) T13(n)T13(n+k), a binary observable with no independence or periodicity assumption. Then
    u_n u_(n+k)=c13(n,k) Y(n,k)+(a13(n,k)-c13(n,k))Y(n,k).
For the first term, regardless of Y, its upper mean is <=E|c13|. Actual exact conditional bitmask calculation returned for k=1,...,7:
    E|c13|= 198355225/353844764, 15910127/28690116,
      593311447/1061534292, 56747849/75823878,
      198342423/353844764, 146270482/265383573, 4669018/7172529.
All conditional c13 are nonnegative (actual smallest numerator9 out of169 across the seven lags). Weighted mean
    C13=5829401675/9907653392=0.5883735981021488...
and weighted centered squared norm
    V13=E(1-c13²)=1596799099615/2511590134872=0.6357721657862694... .
Define D13(N)=sum_k w_k mean_(n<=N)((a13-c13)Y). The exact eight-block inequality is
    A8(N) <= 7244780731/11323032448 + (7/8) D13(N)+o(1)
          =0.6398268983393802...+(7/8) D13(N)+o(1).
The sufficient signed covariance threshold using B8_lower=0.73573030214 is exactly 424186466057837437/3870177106250000000=0.10960389005785114... . Thus limsup D13<0.10960389 suffices for the strict A8 contraction and positive LOWER original density. No control of the other nine primary coordinates is required; they are part of arbitrary T13. This directly sharpens the qualitative target to one chosen primary coordinate, though the numerical covariance tolerance differs from the ten-coordinate threshold. It is NOT a proof of that upper bound.

For any subsequential limit of the empirical conditional means of Y(n,k), write m_k(h,x) for the mean on n=h mod K13 and n=x mod169 (CRT cells, all have fixed positive density), and mbar_k(h)=average_x m_k(h,x). Finite diagonal extraction suffices. The centered observable a13-c13 is orthogonal to functions of h, so the limiting D13 pairs only with m_k(h,x)-mbar_k(h). With
    R13=sum_k w_k E_(h,x)|m_k(h,x)-mbar_k(h)|²
one gets by exact Cauchy
    |D13|<=sqrt(V13 R13).
Actual computation gives threshold²/V13=0.01889515358219062... . Therefore an upper bound R13<0.01889515 along all subsequential conditional-mean limits suffices. A single subsequence with strict bound gives a positive upper original density. This is a condition on CONDITIONAL SHORT-LAG MEANS, not on frequency of individual tail flips. For any finite 13-free periodic complement, including arbitrary dependence on all other primary coordinates, CRT and real equidistribution give R13=0. This is not established for the actual pointwise finite but globally unbounded prime product. The key remaining task is ruling out its required phase sensitivity, including possible leakage from 13-free periods because the finite-to-infinite integer-density passage is not uniform.

### 98.3 Exact all-prime 13-interacting order certificate through520

To make an actual arithmetic exclusion for this reduced target, independently executed the section97.2 denominator stripping and sextic gcd method using C++ GMP rational/integer arithmetic, for EVERY r divisible by13 in 13<=r<=520. The exact method strips all prime supports from denominators of x((r/l)P), l prime dividing r, and all primes below10000, then checks gcd with F_h for h=1,...,floor(r/2). Actual results: forty orders, 5320 gcds, all1. (The twenty r<=260 had 1360 checks, so the twenty new orders contribute3960 checks.) Largest stripped denominator had143351 bits at r=481; r=520 had120714 bits. This proves there is NO p>10000 of exact reduction order divisible by13 and <=520 which divides ANY primitive orbit discriminant F_n. The C++ code was compiled with g++ -O2 -lgmpxx -lgmp and actually run. No factorization of the large numbers or prime-size cutoff above10000. This extends the all-prime exclusion on the one necessary primary coordinate to double the preceding order limit. The arbitrary high-order portion remains open.

Replay of exact C++ computation:
~~~cpp
#include <gmpxx.h>
#include <iostream>
#include <map>
#include <vector>
#include <cstdlib>
using namespace std;
struct Pt {mpq_class x,y;};map<int,Pt> pts{{1,{1,1}}};
Pt add(const Pt &a,const Pt &b){
    mpq_class l;
    if(a.x==b.x&&a.y==b.y)l=(3*a.x*a.x-4*a.x+2)/(2*a.y);
    else l=(b.y-a.y)/(b.x-a.x);
    mpq_class x=l*l+2-a.x-b.x,y=l*(a.x-x)-a.y;return {x,y};
}
const Pt& point(int n){
    auto it=pts.find(n);if(it!=pts.end())return it->second;
    return pts.emplace(n,add(point(n/2),point(n-n/2))).first->second;
}
mpz_class strip(mpz_class B,const mpz_class &D){
    mpz_class g;while(true){
        mpz_gcd(g.get_mpz_t(),B.get_mpz_t(),D.get_mpz_t());if(g==1)break;
        mpz_divexact(B.get_mpz_t(),B.get_mpz_t(),g.get_mpz_t());
    }return B;
}
int main(){
    int R=520;vector<bool> is(10000,true);mpz_class small=1;
    for(int p=2;p<10000;p++)if(is[p]){
        small*=p;for(int j=2*p;j<10000;j+=p)is[j]=false;
    }
    vector<mpz_class> Ds(R/2+1);
    for(int n=1;n<=R/2;n++){
        mpq_class t=1-point(n).x;
        mpz_class u=t.get_num(),v=t.get_den(),U=u*u,V=v*v;
        Ds[n]=abs(U*U*U-30*U*U*V-24*U*V*V-V*V*V);
    }
    int count=0,non=0;
    for(int r=13;r<=R;r+=13){
        mpz_class B=point(r).x.get_den();
        for(int ell=2,m=r;ell<=m;ell++)if(m%ell==0){
            B=strip(B,point(r/ell).x.get_den());while(m%ell==0)m/=ell;
        }
        B=strip(B,small);mpz_class g;
        for(int h=1;h<=r/2;h++){
            mpz_gcd(g.get_mpz_t(),B.get_mpz_t(),Ds[h].get_mpz_t());
            count++;if(g!=1){cout<<"HIT "<<r<<" "<<h<<" "<<g<<endl;non++;}
        }
        cout<<r<<" bits "<<mpz_sizeinbase(B.get_mpz_t(),2)<<endl;
    }
    cout<<"TOTAL "<<count<<" "<<non<<endl;
}
~~~

### 98.4 Replay of exact interaction calculations

Use rows,Q,groups,K,S and masks from section97.1, with S=124320. The following is the executed arithmetic core (printing abbreviated). It derives the joint squared-energy polynomial and individual subset energies by averaging independent private 43/47 coordinates exactly, then counting common-cofactor table states. The q13 histogram also gives C13 and V13. Integer square roots use a strict upper endpoint; no floating-point square-root bounds used in inequalities.
~~~python
from fractions import Fraction as F
from math import gcd,lcm,prod,isqrt
from collections import Counter
from itertools import product,combinations
W=[F(8-k,28) for k in range(1,8)]
mean=[F(0)]*11;scale=10**10;high=F(0);rest=F(0)
subsets=[(i,) for i in range(10)]+list(combinations(range(10),2))
ener={t:F(0) for t in subsets}
C13=V13=F(0)
for k in range(1,8):
    group_tables=[];denoms=[]
    for q,g in groups.items():
        A=lcm(*(a for a,b,hs in g))
        B=lcm(*(b for a,b,hs in g));Sg=gcd(B,S);priv=B//Sg
        tables=[]
        for a,b,hs in g:
            m=masks(a,b,hs,A,k);s=gcd(b,S);p=b//s
            assert gcd(s,p)==1
            dist=[Counter(m[j] for j in range(h,b,s)) for h in range(s)]
            tables.append((s,p,dist))
        assert prod(p for s,p,d in tables)==priv
        vals=[];hist=Counter()
        for h in range(Sg):
            fixed=0;ds=[]
            for s,p,d in tables:
                ct=d[h%s]
                if p==1:fixed^=next(iter(ct))
                else:ds.append(ct.items())
            v=0
            for states in product(*ds):
                m=fixed;wt=1
                for x,c in states:m^=x;wt*=c
                z=A-2*m.bit_count();v+=wt*z*z;hist[z]+=wt
            vals.append(v)
        if q==13:
            assert sum(hist.values())==B
            C13+=W[k-1]*F(sum(abs(z)*v for z,v in hist.items()),A*B)
            V13+=W[k-1]*(1-F(sum(z*z*v for z,v in hist.items()),A*A*B))
        group_tables.append((Sg,vals));denoms.append(A*A*priv)
    den=prod(denoms)
    hist=Counter(tuple(v[h%s] for s,v in group_tables) for h in range(S))
    totals=[0]*11;hu=ru=0;subnums={t:0 for t in subsets}
    for vals,wt in hist.items():
        p=[1]
        for v,d in zip(vals,denoms):
            z=[0]*(len(p)+1)
            for j,x in enumerate(p):
                z[j]+=x*v;z[j+1]+=x*(d-v)
            p=z
        for j,x in enumerate(p):totals[j]+=wt*x
        for t in subsets:
            subnums[t]+=wt*prod((d-v if i in t else v)
                                  for i,(d,v) in enumerate(zip(denoms,vals)))
        hu+=wt*(isqrt(sum(p[3:])*scale*scale//den)+1)
        ru+=wt*(isqrt((p[0]+sum(p[3:]))*scale*scale//den)+1)
    assert sum(totals)==S*den
    for j,x in enumerate(totals):mean[j]+=W[k-1]*F(x,S*den)
    for t,v in subnums.items():ener[t]+=W[k-1]*F(v,S*den)
    high+=W[k-1]*F(hu,S*scale);rest+=W[k-1]*F(ru,S*scale)
assert sum(mean)==1
assert high<F('0.307429') and rest<F('0.501350600')
assert C13==F(5829401675,9907653392)
assert V13==F(1596799099615,2511590134872)
~~~
The exact covariance bound for the actual signs is still open. We have controlled higher-order interactions, found a single-primary sufficient condition and excluded all small 13-interacting omitted orders through520. These results do not justify claiming the tail has no phase sensitivity: the countermodel w=-1, T13=-L13 has the compensating dependence, and the arithmetic task is to show that actual remaining primes cannot collectively do so. No new absolute root-number computations, no full CI or independent review.


## 99. Kramer–Tunnell paired discriminant extension: exact local Hilbert cancellation and norm-index transfer of short-lag products

Status: exact deduction from the Kramer–Tunnell theorem and the canonical local reduction formula, with fixed-gap support separation of sections71–72. Literature theorem verified from extracted text of Dokchitser–Dokchitser, Root numbers and parity of ranks of elliptic curves, arXiv:0906.1815, Theorem1.5 and §4 (https://arxiv.org/abs/0906.1815); PDF screenshot retrieval failed, so no page-image verification claimed. No new CAS computation or estimate of norm parity/covariance. Independent review pending. Owner proposes elliptic-curve norm-index transfer instead of field multinorm or prime-support counting. Main and PR83 unchanged.

### 99.1 Correct formulation and the already-established nodal twist

For a local field K of characteristic zero and a quadratic extension L=K(sqrt(d)), define
    delta_K(E,d)=dim_F2 E(K)/N E(L).
Use delta=0 and the sum norm from two copies of E(K) in the split case. The Kramer–Tunnell theorem in the above paper gives
    w(E/K) w(E^d/K) = (-Delta_E,d)_K (-1)^delta.
The nonsplit local BASE CHANGE root number has an extra induction factor (-1,d)_K relative to the displayed product, giving the formulation with (Delta_E,d)_K. Globally Hilbert reciprocity removes the symbols and Artin formalism identifies the product with W(E/L).

For the established nodal-square d_* of section75, the quadratic algebra is split at every multiplicative prime except the known exceptional prime. Hence its norm quotient there is zero. This explains at the group level why this particular norm transfer gives the already-known relative sign G_n times the dyadic and exceptional corrections, not the absolute w_n. In particular merely invoking Kramer–Tunnell with d_* cannot decide which member of a same-sign pair is positive.

### 99.2 Choose ONE quadratic algebra for two original fibres

Fix k=1,...,7, let i=n, j=n+k, E_i,E_j the original fibres, and Delta_i,Delta_j their nonzero discriminants in any rational models. On the original nP branch the hypotenuse is a rational square, so the squareclasses of these discriminants equal those of F_i,F_j, the signed primitive sextic values (Delta=4096 D/(1+t²)^3). Put
    d=-Delta_i Delta_j  (equivalently -F_i F_j modulo rational squares),
    L=Q(sqrt(d)),
    A=E_i x E_j.
For every place v, the norm quotient of A is the direct sum of the two elliptic norm quotients. Write delta_v(A,d)=delta_v(E_i,d)+delta_v(E_j,d). The two Kramer–Tunnell Hilbert factors cancel PLACE BY PLACE:
    (-Delta_i,d)_v (-Delta_j,d)_v
        =(Delta_i Delta_j,-Delta_i Delta_j)_v=1.
Here (a,-a)=1 identically. Thus
    w_v(E_i) w_v(E_j) w_v(E_i^d) w_v(E_j^d)
        =(-1)^delta_v(A,d).
This is not just an application of the global product formula; no local Hilbert correction remains at all. The fields vary with the pair; section72's private odd prime theorem ensures d is nonsquare for all sufficiently large n at each fixed k. For exceptional square d use the split algebra, which causes no problem for the exact identity.

### 99.3 Full cancellation of the pair of twisted root numbers on private odd-valuation primes

For each fixed k let S_k be a finite rational prime set containing 2,3,23 and all primes where the two translated discriminant supports can meet or where either discriminant support meets the other's hypotenuse support. Existence follows by section71–72's Galois-transitive twelve-point discriminant locus and its nonzero translate, and by disjointness from the rational/small-orbit hypotenuse and pole loci under a rational translation. Spread out the disjoint loci on a proper model outside a finite set. No numerical enumeration of S_k in this section.

At p outside S_k dividing F_i (the other case symmetric), E_i has multiplicative reduction and E_j good reduction. Let e=v_p(F_i)>0. The parity of v_p(d) is e.
* If e is odd, the quadratic twist is ramified. For E_i (multiplicative) its twist has additive potentially multiplicative reduction with sign (-1/p). For E_j (good) its ramified twist has type I0* with sign (-1/p). Their product is therefore +1. By the exact local paired identity,
    (-1)^delta_p(A,d) = w_p(E_i) = -(2t_i(1-t_i²)/p).
  The unknown eligible sign is represented by the parity of the dimension of a norm quotient of the PRODUCT of two elliptic curves. The good-fibre part of the dimension is dim E_j(F_p)[2] (reduction of a norm from a ramified quadratic extension at odd p is doubling; the formal group contribution is surjective since multiplication by 2 is invertible). Its parity is the discriminant character (Delta_j/p), since a transposition is the only permutation of the three nonzero 2-torsion points having odd-dimensional invariant subspace. The other norm index parity includes the same cross-character: their product cancels it, as also shown directly by the local Hilbert cancellation. No independence between the two norm indices is asserted.
* If e is even, d is a local unit squareclass; write chi=(d/p) after removing an even uniformizer power. The pair of original and twisted signs has product chi, because the multiplicative sign is multiplied by the unramified twist character and the good sign is unchanged. Thus (-1)^delta_p(A,d)=chi. This even-valuation stratum does not transfer the absolute multiplicative sign: w_p(E_i^d)=chi w_p(E_i).
* At primes outside S_k dividing neither F, the original discriminant has even valuation (the square-hypotenuse property), d is unramified or split, and both original signs are +1 by the canonical first-branch law (at the odd hypotenuse primes p=1 mod4 the only possibilities are good or I0*; the latter sign is +1). The unramified twist preserves them, hence the combined norm dimension has even parity.

Consequently the absolute pair sign has the exact expression
    w_i w_j = C_(k,n)
      * (-1)^(sum_(p outside S_k, v_p(F_i F_j) odd) delta_p(A,d))
      * prod_(p outside S_k, v_p(F_i F_j)>0 even) w_p(E_i) w_p(E_j),
where C_(k,n)=prod_(v in S_k union infinity) w_v(E_i)w_v(E_j) is a finite-local factor. In particular, on indices for which both primitive sextics are squarefree outside S_k, the ENTIRE large-prime pair product is transferred to the elliptic-group norm-index parity. Alternatively W(A^d) is then a finite-local sign, and the global pair product is W(A^d)(-1)^(sum_v delta_v(A,d)). This is an exact criterion, not a proof that such squarefree indices have positive density.

This is a paired analogue of the discriminant-absorbing twist in section45, but with one common field and pointwise cancellation of both Hilbert factors and the two ramified-twist signs. It handles each of the seven fixed lags needed for A8. In the notation of section96, u_i u_j=G_i G_j w_i w_j, so the short-lag correlations can be written using these norm-index parities and the squareful correction instead of the original private eligible-prime product.

### 99.4 Scope and remaining obstacle

The quotient is not a single global norm quotient: the sum ranges over local groups of a varying quadratic field and varying product A. Kramer’s global parity identity relates it to the 2-infinity Selmer corank over the quadratic extension, but does not compute its distribution. Finite-dimensionality at each individual specialization does not bound how often the sum is even, and the odd private-prime calculation explicitly retains the formerly unknown sign. The result therefore provides a different algebraic target (norm-index or Selmer descent with the paired discriminant extension) and simplifies all local correction factors at the generic odd-valuation primes, but supplies no arithmetic bound on D13 or A8. Even assuming squarefreeness does not prove the needed norm parity cancellation. No claim of proof of H, new factorization, full CI or independent review.
