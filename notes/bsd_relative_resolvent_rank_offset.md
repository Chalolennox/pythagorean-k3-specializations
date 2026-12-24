# Exact relative spectral resolvent and constant rank offset

2026-12-20. Follow-up to bsd_fiorilli_relative_zero_statistic.md and bsd_zero_integral_kernel.md. GRH for the two elliptic L-functions is assumed for real zero ordinates. No rank-infinitude proof is claimed. The actual target is now seen to be a central-rank offset, invisible to phase variance.

## 1. Inversion of the relative explicit formula

Let delta_n be r_an(E_n)-r_an(V_n), c_n=log(N_E/N_V),
b_n(p^j)=(A_E(p^j)-A_V(p^j)) log(p)/p^j. For lambda>1/2 define

    Q_{lambda,n}(u) =
      sum_{gamma_E!=0} cos(u gamma_E)/(lambda^2+gamma_E^2)
      - sum_{gamma_V!=0} cos(u gamma_V)/(lambda^2+gamma_V^2)
      - c_n exp(-lambda |u|)/(2 lambda).

Thus Q_{1,n} is the preceding note's statistic before averaging. The following identity holds on the whole real line:

    lambda^2 Q_{lambda,n}(u)
      = -delta_n - (lambda/2) sum_{p,j} b_n(p^j)
          [exp(-lambda |u-j log p|)+exp(-lambda |u+j log p|)].

Proof. Apply lambda^2-d^2/du^2 in distributions. By the even explicit formula, the full (including central) relative cosine transform minus c_n delta_0 is the negative prime comb with b_n(p^j) at both +/-j log p; the identical gamma terms cancel. Removing central ordinates subtracts the constant delta_n. Invert the operator with exp(-lambda |u|)/(2 lambda). Hasse bounds give |b_n(p^j)| <= 4 log(p) p^(-j/2), so the convolution converges absolutely, uniformly in n on any fixed compact u interval. For fixed n the original Q is bounded on R by absolute convergence of the damped zero sums. The convolution has growth O((1+|u|)exp(|u|/2)) by bounding the prime-power sum by the sum over all integers q>=2 with log(q)/sqrt(q). Since lambda>1/2, any homogeneous solution A exp(lambda u)+B exp(-lambda u) consistent with this growth at both ends vanishes. This proves the identity, including its normalization.

In particular

    lambda^2 Q_{lambda,n}(0) =
      -delta_n + lambda [ (L'_E/L_E)(1+lambda) - (L'_V/L_V)(1+lambda) ].

This is in the absolutely convergent Euler-product region. No zero approximation or conductor asymptotic is used.

## 2. Consequence for phase variance and orbit limit

Average on the fixed set S={n=2 mod4,d_n>0}. Write R_{lambda,N}=lambda^2 Mean_{S,N} Q_{lambda,n} and Phi_{lambda,N} for the explicit prime convolution in (1). Then

    R_{lambda,N}(u)=-Mean_{S,N} delta_n+Phi_{lambda,N}(u).

Consequently R(u)-R(v) and the variance about the mean over ANY compact phase interval are independent of delta; they are exactly computable from the prime convolution. Even perfect control of that variance alone cannot control the vertical offset. Uniform bounds on the uncentered R require information about the central ranks.

For each fixed prime power the local score has a limiting conditional orbit mean: restrict first to a finite congruence state, use real equidistribution on its arithmetic progression, then refine p-adic congruences. The local Euler coefficients are locally constant away from a finite set of parameter values (poles and singular fibers); the infinite-order base point gives a non-atomic Haar distribution on its p-adic procyclic orbit closure. Finite exceptional parameter sets have zero measure there. The real condition d>0 has finite boundary and positive measure on the selected progression. This gives convergence for every fixed coefficient. The uniform absolute Hasse majorant on each compact interval of u then shows that Phi_{lambda,N} tends locally uniformly to a deterministic Phi_lambda. Thus a subsequential displacement of R_{lambda,N} can only come from the mean central-rank difference. This is not a proof that this difference converges or has any particular sign.

## 3. A single-point quantitative sufficient target

Take lambda=2. The identity at u=0 is

    R_{2,N}(0)=-Mean delta_n + Mean[2(L'_E/L_E)(3)-2(L'_V/L_V)(3)].

Retain p^j<1000. Replayed the same fixed-point modular cycles and exact lower log intervals as code/verify/pr93_bsd_zero_integral_kernel.js, changing only the positive local weight: replace the body of its localFactory weight loop before the cache by

    w.push([2n*l,BigInt(pj)**3n,2n*h,BigInt(pj)**3n]);

where [l,h]=logi(p) is scaled by SCALE=10^15. Remove the old assertion on the two-scale total and run just run([3,4]); ratio is unused in the new weights. All 166 prime cycles, hypotenuse lifts, and the p=2,3 lower alternatives are retained. The p=3 local lower alternative remains zero. Output at SCALE=10^15:

    known -12100778135192
    hyp       -270185765
    pole      -25541872332
    d0       -2470406827054
    nodal 0
    p3 0
    total -14596997020343

Hence the finite Euler derivative score has limiting lower bound -0.014596997020343.

The omitted prime powers are absolutely bounded, uniformly in n, by sum_{p^j>=1000} 8 log(p)/p^(5j/2), <= sum_{q>=1000} 8 log(q)/q^(5/2) < 8/(999*31)*(14/3+4/9) < 0.001321, using the decreasing integrand, log(999)<7, sqrt(999)>31. Thus the full conditional mean of the Euler derivative score is > -0.015918.

Under eventual original analytic rank 1, the known positive rank on the opposite-sign companion (using the same rank-equality assumption as the predecessor) gives delta_n<=-1 eventually. Consequently

    liminf R_{2,N}(0) > 0.9840.

A sufficient condition for infinitely many original analytic rank jumps on S is therefore

    liminf R_{2,N}(0) < 0.9840.

This is a single damped relative zero value at u=0, not a uniform oscillatory estimate. Algebraic rank jumps additionally require an appropriate algebraic/analytic rank equality (not presumed proved here).

## 4. Why this is not yet closure

This single-point inequality has not been proved. More importantly, the exact identity makes the logical issue transparent: an unconditional upper bound on R_{2,N}(0) is effectively a lower bound on the average relative analytic rank. A bound on the fluctuations R(u)-R(v) or variance around a phase mean cannot supply it. Replacing two central zeros by a symmetric pair at +/-epsilon preserves sign parity and changes the full damped spectral transform (with central zeros included) by O(epsilon^2) uniformly on each fixed compact phase interval. It changes the noncentral-only transform by a nonvanishing offset in the limit. This observation about abstract zero measures is not a claim that such substitutions can be made in actual elliptic-curve L-functions; it identifies the missing low-zero/central-atom separation which fixed-bandwidth estimates cannot establish alone. No application of GRH, the explicit formula, or the Fiorilli variance argument supplies that separation for this sparse moving family by itself.

The next genuinely new input must bound the relative central rank or control the distinction between central atoms and nearby noncentral mass, rather than estimate another centered phase variance. No changes to main or PR83.
