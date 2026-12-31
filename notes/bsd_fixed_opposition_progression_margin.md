# Fixed-opposition inert trace margin and a structural obstruction to uniform periodic approximation

2026-12-20. Follow-up to bsd_inert_frobenius_rank_difference.md on PR93. The rank conclusion is still conditional on the claimed Dec 19 BSD rank equality (or an alternative analytic-to-algebraic rank theorem) and a new one-sided signed-mean bound. No assertion of the remaining bound.

## 1. A fixed certified opposition set

On the original nP branch the exact transfer is R_n=(-1)^(n+1) sign(d_n) C_p(n), with exceptional support n=+/-12930364 mod 47965488 (original_orbit_nodal_transfer_density.md). Both exceptional residues are divisible by 4 and the period is divisible by 4. Thus on A={n=2 mod 4}, C_p=1 identically, and R_n=-sign(d_n). Let S={n in A:d_n>0}, so R_n=-1 everywhere on S. The irrational rotation is equidistributed on every fixed congruence progression. The real negative-d mass gamma is approximately .07685480232922644; the certified phase arcs in nodal_companion_million_index_cutoff_model.md bound it between .07685480232828 and .07685480233128 (two outer arcs of length c-b plus central arc length 2a). Hence S has natural density (1-gamma)/4 approximately .2307862994.

Let Delta_n be the analytic rank difference; the parity identity (-1)^Delta_n=R_n is unconditional by the two functional equations. If analytic rank jumps on the original occur finitely often, original analytic rank is eventually one, and the companion has analytic rank at least one (the classical rank-zero theorem and the known nontorsion point). On S it must have positive even analytic rank, so Delta_n<=-1 eventually. A strict limsup conditional mean of Delta on S above -1 gives infinitely many original analytic rank jumps, and under rank equality the desired algebraic rank jumps.

## 2. Exact conditional finite-prime mean

For each fixed X the first-power good-inert observable T_X(n) in the predecessor note is periodic in n, so its mean on S is exactly its mean on A by irrational equidistribution on each residue class of the joint finite period and 4. For p with reduction order r, the trace difference restricted to n=2 mod 4 is the mean on index residues j=2 mod gcd(r,4), each with equal weight; the O state contributes zero under the inherited chart convention. No prime independence is required.

Executed code/verify/pr93_bsd_opposition_progression.js, a new replay of the full p<=1000 finite-field walks, independent direct twisted point counts, and residue-class sums. In addition to the floating values, the code certifies all displayed means by integer interval arithmetic: log x=k log 2 + 2 atanh((x-2^k)/(x+2^k)), with 24 terms, ratio <=1/3, and scaled floor/ceil operations at scale 10^15. The remainder is <10^-15 before scaling. Certified intervals (bounds are inclusive):

| X | lower | upper |
|---:|---:|---:|
| 50 | -.130850276675195 | -.130850276675075 |
| 100 | -.109199772090378 | -.109199772090215 |
| 200 | -.064630078317366 | -.064630078317118 |
| 500 | .015707903133137 | .015707903133516 |
| 1000 | .054361512078803 | .054361512079326 |

In particular the exact cutoff mean on S is positive. A sufficient new condition is

    liminf_N [sum_{n<=N,n in S}(Delta_n-T_1000(n)) / #S(N)] > -1.0543.

This is a much larger one-sided error budget than the unconditioned -.3285. There is no established signed-tail bound of this size. The choice n=2 mod4 removes the exceptional relative-sign factor and preserves a substantial orbit density; the sign restriction isolates the rank-one obstruction. The same finite-prime mean holds on the d<0 portion of A, but the opposition rank threshold does not hold there.

## 3. A genuine structural obstruction (no BSD assumption)

Let U(n) be ANY real-valued periodic function, with arbitrary finite period, and consider the full progression A (both real arcs). Conditional on each residue of the joint modulus, sign(d_n) has distribution gamma negative, 1-gamma positive. On A, Delta_n is an even integer on the negative arc and an odd integer on the positive arc. For a fixed U=u let e(u)=dist(u,2Z) and o(u)=dist(u,2Z+1). Then e+o=1. Thus each residue's lower limit of average |Delta-U|^2 is at least

    gamma e(u)^2+(1-gamma)o(u)^2 >= gamma(1-gamma).

This follows by minimizing a quadratic on e+o=1; it holds even if the rank-difference mean or variance does not exist. At least one of e,o is >=1/2, so the lower-density fraction of |Delta-U|>=1/2 on A is at least min(gamma,1-gamma)=gamma. Numerical certified weaker bounds are mean square >=.07094 and error fraction >=.07685. Similarly the lower mean absolute error is >=gamma.

These bounds apply to every finite cutoff T_X separately, uniformly in X, irrespective of rank equality or the hypothetical rank-one tail. Therefore periodic finite-prime approximants alone cannot converge to the analytic rank difference in orbit density or in Besicovitch L1/L2 on A when the orbit-density limit is taken first. This is stronger than merely observing that the exchange of limits is unproved. The obstruction is exactly the real sign of the relative transfer, not a claim about the sign or magnitude of the signed mean error. Incorporating the real arc (as in S above) removes this binary parity obstruction, but is not a proof of convergence or of the remaining one-sided bound.

The computational result and structural negative theorem are independent of the claimed new BSD proof; the actual original algebraic rank-jump conclusion remains conditional. No changes to main or PR83; independent review pending.
