# Discrete Laplace stability of the translated compensation mechanism

2026-12-18. AI-derived; independent review pending. Continues translated_middle_norm_slip_density.md and translated_octic_boundary_large_prime_parity.md, on the fixed progression m=864k+3 only. No absolute-sign infinitude is claimed.

## 1. Required spectrum under eventual original negativity

Write W_k,V_k,R_k for original, companion and relative signs on this progression, R_k=W_k V_k. Let theta_k=theta_0+k delta mod 1 in the normalized real coordinate, delta={864 theta} irrational. Put r=u(1-beta), l=u(2), h=u(1-alpha), with u and alpha,beta as in translated_middle_norm_slip_density.md. The exact R(theta)=2 1_A(theta)-1, A=[-r/2,r/2] union [l/2,h/2] union [-h/2,-l/2], has Fourier coefficients
    Rhat(0)=2(r+h-l)-1,
    Rhat(j)=2[sin(pi j r)+sin(pi j h)-sin(pi j l)]/(pi j), j != 0.
For a bounded sequence f define L_f(s)=sum_{k>=0} f_k exp(-sk) for Re s>0 and Abel amplitude A_nu(f)=lim_{eps downarrow 0}(1-exp(-eps)) L_f(eps+2 pi i nu) when this limit exists. Cesaro Fourier coefficients imply the same Abel amplitudes by summation by parts. Weyl equidistribution gives A_{j delta}(R)=exp(2 pi i j theta_0) Rhat(j). In particular Rhat(1)>0: the sine on [pi l,pi h] decreases by at most pi(h-l), so the first sine term dominates (the integral bounds in the preceding notes give r>.05 and h-l<.008). The numerical values (not certified decimal enclosures) are
    delta=0.467410725896932
    Rhat(0)=-0.846290395341547
    Rhat(1)=0.139297027298295
    1-Rhat(0)^2=0.283792566752648.

If W_k=-1 for all sufficiently large k, V_k=-R_k there, so L_V=-L_R+P(exp(-s)) for a finite polynomial P. In particular A_{j delta}(V)=-A_{j delta}(R) for every j; non-DC mean-square power is 0.28379256675... . Moreover, whenever A_nu(V) exists, the pointwise identity V+R=2R 1_{W=+1} implies
    liminf_{K->infty} [#(k<K:W_k=+1)/K] >= |A_nu(V)+A_nu(R)|/2
if the two Cesaro coefficients exist (Abel existence alone instead yields the bound for Abel lower density; do not infer ordinary lower density from Abel existence alone). A vanishing companion Cesaro coefficient at nu=delta would thus give a positive density >=0.0696485136491... on this progression. This is a conditional target rather than a proved companion spectral bound.

## 2. Exact cutoff-invariant octic spectral power on the balanced region

Use eta=1/200 and B={r-eta<u(z)<r+eta}, on both sheets, of measure 2eta. The previous note proves sigma(H)=-sign(H), and this is -1 on the inner half of B, +1 on the outer half. Write S_X(k)=sigma_{5<=p<=X}(H_m), L_X(k)=sigma_{p>X,p>=5}(H_m) with inert p=3 mod 4 and odd depths only. Then
    f_X(k)=1_B(theta_k) L_X(k) = g(theta_k) S_X(k),
    g(theta)=1_B(theta) sigma(H(theta)).
g is a bounded step function, ghat(0)=0, and, for j !=0,
    ghat(j)=[sin(pi j(r+eta))+sin(pi j(r-eta))-2 sin(pi j r)]/(pi j).
Consequently ghat(1) != 0 and sum_j |ghat(j)|^2=2eta.

For each FIXED X, S_X is in the Cesaro mean-square closure of periodic sequences: approximate the finitely many p-adic valuations by bounded-depth reduction, with discarded density tending to zero by the compact p-adic argument in translated_octic_boundary_large_prime_parity.md. In that Hilbert completion, the periodic exponentials e(q k), q in Q/Z, form an orthonormal basis for the periodic closure. Let c_X(q) be the coefficients of S_X; since |S_X|=1, sum_q |c_X(q)|^2=1. Approximate g by trigonometric polynomials on the real circle in L2, and S_X by periodic approximants bounded by 1. Irrational rotation on every fixed residue class, or equivalently orthogonality of e((j delta+q)k) for distinct pairs (j,q), gives
    A_{j delta+q}(f_X)=exp(2 pi i j theta_0) ghat(j)c_X(q).
For clarity, the product error tends to zero in Cesaro L2: use bounded g for the S_X approximation, and bounded periodic S_X approximants for the g approximation. The finite sums converge to f_X in mean square, so Parseval on their closed span applies. The same coefficients are Abel amplitudes as defined above.

The exact band power is therefore
    sum_{q in Q/Z} |A_{j delta+q}(f_X)|^2 = |ghat(j)|^2
for every fixed X and j. Every j=0 amplitude vanishes, and total power of j!=0 modes is 2eta=0.01, independent of X. The conditional power on B is 1. This proves non-decay of spectral energy under prime cutoff: the cutoff may redistribute amplitude among rational sidebands but cannot eliminate any entire real-frequency band with ghat(j) !=0. It does not assert a single fixed sideband retains its amplitude as X grows. The frequencies can be dense, so nonzero Abel amplitudes give radial 1/eps singular behavior, not necessarily isolated meromorphic poles.

## 3. Noncommuting Laplace limits

The balanced boundary theorem gives mean f_X=0 for EVERY finite X. On the other hand L_X(k)=+1 for X sufficiently large at each fixed k, because H_m is a fixed nonzero integer. Dominated convergence for each eps>0 then gives
    lim_{eps->0+} lim_{X->infty} (1-exp(-eps)) L_{f_X}(eps)=mu(B)=0.01,
    lim_{X->infty} lim_{eps->0+} (1-exp(-eps)) L_{f_X}(eps)=0.
Also the Cesaro mean square distance from f_X to 1_B is always 2 mu(B)=0.02, since half the visits have L_X=-1. So the pointwise cutoff limit is not uniform in orbit mean square or in the Abel boundary limit. This is an exact obstruction to damping by a finite rational-prime approximation.

## 4. Interpretation and limitation

The orbit is an irrational rotation (neutral isometric underlying dynamics), and the bounded compensation sign is an observation, not a proved linear time-invariant feedback recursion. Boundary non-decay rules out damping of these octic tail bands, not every conceivable adaptive synchronized sign state. In particular the inherited eligible sextic factor cancels from R and has no proven absolute Fourier coefficient bound. The eventual-negative hypothesis remains compatible with these exact octic results. To contradict it using spectral stability one needs an independent bound that excludes the required companion coefficient at delta, the DC coefficient, or another forced mode. No new external theorem beyond elementary Fourier approximation, equidistribution, Parseval and Abel summation is required.