# BSD rank-difference projection: good inert Frobenius and the two orthogonal directions

2026-12-20. Conditional application of the Dec 19 2026 claimed rank-equality preprint, https://github.com/openai/math/tree/main/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026 (Theorem 1.1 and introduction 1.3.1-3). Treat the preprint as a claim pending independent verification; no proof of BSD or of the full rank-jump infinitude is asserted here. Uses full_circle_nodal_transfer.md, original_orbit_nodal_transfer_density.md, nodal_companion_reversible_twist_and_circle_return.md, and the established original family.

## 1. Exact two-direction Gram decomposition

Write E_n=E_{t_n}: y^2=f_t(x)=x^3+4Ax-8B, V_n=E_n^{(d_n)}, x_*=144-6B/A, d=f_t(x_*). For nonzero nonsquare d let K=Q(sqrt d). In E(K), use Q=(2,4v/(1+t^2)) from the base v^2=(1-t)(1+t^2) and R=(x_*,sqrt d). Under the nontrivial Galois involution Q is invariant and R anti-invariant. On the rationalized Mordell-Weil group the two eigenspaces are E(Q) tensor Q and V(Q) tensor Q, via the quadratic twisting isomorphism. The canonical height pairing is Galois invariant, so <Q,R>=<Q,-R>=-<Q,R>, hence zero identically. This gives an orthogonal two-direction Gram matrix where both points are nontorsion.

For completeness, the original section is nontorsion on the base curve: at the smooth specialization (t,v)=(-1,2), the model is y^2=x^3+8, Q=(2,4), whose double has x=-7/4, contrary to integrality of torsion on an integral short model. The companion section is nontorsion at t=0: d=64*46665, take squareclass D=46665, the model y^2=x^3+4D^2 x and companion point (144D,8D^2). Doubling has x=(5183)^2/16, nonintegral. By Mazur's bounded torsion orders and finiteness of zero loci of each nonzero multiple of a nontorsion section on a curve, both specialized points are nontorsion outside finitely many rational base points. The earlier genus-five squareclass argument gives finitely many t with square d; finitely many exceptional t therefore cause only finitely many n on the fixed infinite-order orbit.

Consequently rank(E(K))=rank(E(Q))+rank(V(Q)) >=2 outside finitely many n. This Gram decomposition does NOT reveal the eigenspace of any third direction. The sum of the two ranks or an unprojected rank>=3 is not enough to isolate a rank jump on E.

## 2. A new projected rank-difference criterion

Let Delta_n=r_E(n)-r_V(n). Under rank equality W(E)W(V)=(-1)^{Delta_n}. The preceding exact transfer density gives rho=lim density{R_n=-1} approximately 0.4999999647125285 (quadrature value, not a certified interval; rigorous |rho-1/2|<=2/47965488). If rank jumps on E occur only finitely often, r_E(n)=1 eventually. Then r_V>=1, so Delta<=0, and r_V is even and >=2 on R_n=-1, hence Delta<=-1 there. Thus finite original rank jumps imply

    limsup_N (1/N) sum_{n<=N} Delta_n <= -rho.

Any strict reverse inequality proves infinitely many rank>=2 original specializations, without having to prove positive-root-number infinitude. The criterion applies to analytic ranks before the new BSD claim as well, since a nontorsion rational point rules out analytic rank zero by the classical rank-zero theorem; conversion of general analytic rank jumps to algebraic rank jumps uses the claimed rank equality.

## 3. Exact inert odd-prime projection of the analytic difference

For each fixed n, exclude p=2,3, the finitely many primes at which t is not integral finite, t^2-1 or t^2+1 vanishes, E has bad reduction, or d is not a unit. All remaining primes are good for both curves, with chi=(d/p). For good Frobenius trace A(p^j)=alpha_p^j+beta_p^j, twisting multiplies by chi^j. Thus the logarithmic-derivative difference on Re(s)>3/2 is

    L'_E/L_E - L'_V/L_V
     = -2 sum_{p good retained, chi=-1} sum_{j odd>=1} A(p^j) log(p)/p^(js)
       + finite omitted Euler-factor terms.

The omitted local terms have no pole at 1. The odd prime powers j>=3 converge absolutely and locally normally for Re(s)>5/6 by Hasse; they have no residue at 1. Consequently the exact analytic rank difference is the residue at s=1 of the meromorphic continuation of

    -2 sum_{p good retained, chi=-1} a_p(E) log(p)/p^s.

No discriminant-prime radical or Liouville correction is present in this identity. Split primes and every even prime power on the retained chart cancel exactly. This is a projected spectral route; it does NOT establish that the unregularized prime series converges at the center.

If the triangular prime-weight limit stated in the new preprint is available (or by the standard explicit formula under GRH for the two elliptic L-functions), then for each fixed n the rank difference is also the limit as X->infinity of

    T_X(n) = -2/(log X)^2 sum_{5<=p<X, retained} (log X-log p)
             * (a_p(E_n)-a_p(V_n))*log p/p.

For fixed n deleting the finite extra chart omissions alters the smoothed limit by zero. Higher odd powers contribute O(1/log X) uniformly on the retained chart, by absolute convergence. This statement is pointwise; no uniform error bound in n is inferred from the preprint.

## 4. First exact finite-prime orbit averages

Executed code/verify/pr93_bsd_inert_rank_difference.js. For every prime 5<=p<=1000 walk P in J(F_p), use n modulo its exact order, set contribution zero where the chosen chart is omitted (including O). Count points on E and its short-model twist separately for every distinct retained t; verify a_p(V)=(d/p)a_p(E) directly. The orbit trace mean for each p is the exact rational sum over its cycle divided by its order. The natural mean of T_X is the sum of these rational means times the displayed logarithmic weights; no independence between primes is needed.

| X | primes | total orbit states | mean T_X (numerical evaluation of exact finite mean) |
|---:|---:|---:|---:|
| 50 | 13 | 131 | -0.19564758465991422 |
| 100 | 23 | 401 | -0.22042134217449266 |
| 200 | 44 | 1787 | -0.20370351523108718 |
| 500 | 93 | 7096 | -0.17233853208184732 |
| 1000 | 166 | 25636 | -0.17145042645886557 |

Across these 166 cyclic walks the retained-chart state count is 25194 and inert-state count 12396. The sum of integer trace difference numerators is 5624. All direct twist-trace and base-walk assertions passed.

Compare the finite-cutoff mean -.1714504265 with the eventual rank-one threshold about -.4999999647. A sufficient new condition is

    liminf_N (1/N) sum_{n<=N} (Delta_n - T_1000(n)) > -.3285.

Only a signed mean lower bound is required, rather than an absolute prime-tail bound or an estimate of the parity correction. The finite-cutoff calculation alone provides NO such bound. In particular the chart omissions can vary with n, the conductor grows, and neither pointwise Abel/explicit-formula limits nor the finite CRT average justifies exchanging the orbit-density limit with the prime cutoff. This is the remaining obstacle on the new route. It differs from the earlier BDS tail criterion: it concerns good-prime Frobenius traces and compares analytic ranks, not individual bad-prime sign bits.

Independent review pending; no changes to main or PR83.
