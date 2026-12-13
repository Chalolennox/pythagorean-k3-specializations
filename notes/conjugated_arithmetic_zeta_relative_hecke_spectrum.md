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
