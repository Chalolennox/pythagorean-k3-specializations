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
