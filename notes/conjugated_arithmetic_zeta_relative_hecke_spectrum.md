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
