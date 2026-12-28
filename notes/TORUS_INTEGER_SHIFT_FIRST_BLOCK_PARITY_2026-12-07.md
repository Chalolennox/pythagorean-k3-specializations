# Integer-shift transfer of the 599 flip and a localized first-block parity criterion (2026-12-07)

AI-authored proof given, independent mathematical review pending. Continues TORUS_INDEX_WEIGHTED_COLLISIONS_VOJTA_2026-12-07, TORUS_FIRST_BLOCK_LOG_QUOTIENT_2026-12-07, TORUS_EXCEPTIONAL_MASK_AND_RARE_ORDER_TAIL_2026-12-07 and TORUS_REGULAR_SQUARE_DIVISOR_TAIL_2026-12-06. No new numerical execution. Uses the previously established rare-hit summability and 599 local valuation law. No proof of full K variation, first-block sparsity or Problem H.

## 1. Notation and purpose

Let R(n)=product_p R_p(n) be the full rare product on the original nP branch, C(n)=product_p C_p(n) the deterministic exceptional baseline, so K_n=C(n)R(n). The factors and finite products at actual integer indices are those of TORUS_EXCEPTIONAL_MASK_AND_RARE_ORDER_TAIL. In particular these products are finite at every n, since a negative factor requires a sextic hit. The prime 23 is included as a fixed rare factor (C_23=1). Define R_diag(n)=product_(p<=n) R_p(n) and T(n)=product_(p>n) R_p(n). Thus R=R_diag*T. The latter sign is exactly the parity of ACTUAL negative rare first-block corrections at index n, not the number of potential collisions. No exceptional deterministic baseline is included in T.

Write ell=599, q=ell^h, h>=1, and let alpha in Z_ell be the certified root index on the n=9 mod306 disk. Define the explicit set of positive integers
 S_h={n:n=9 mod306, v_ell(n-alpha)=h+1}.
It is a finite union of residue classes mod 306*ell^(h+2). Its natural and logarithmic densities are
 s_h=c/q, c=(1-1/ell)/(306*ell).
For n in S_h the valuation of F_n at ell is h+2. The character k_ell=-1 and the lifting is regular.

## 2. An actual integer shift realizing the primary flip to high relative accuracy

For each h choose Y=q^3 and a fixed integer E sufficiently large that 12Y/5^E <= q^-2. Take M to be the prime-to-ell part of the lcm of 306 and the finitely many periods r_p*p^E for good p<=Y, p!=ell,23. Also include a period for a finite congruence approximation of the fixed factor R_23 with error of upper natural density <=q^-2. Such a period can be chosen of the form 10*23^e: reduction order at 23 is 10, and truncated valuations of the sextic are determined by this period for sufficiently large e. The unbounded-valuation sets have measure tending to zero by the nonconstant analytic map on the finitely many formal-group disks (or the previously archived 23 local law). These periods do not introduce ell into M.

Choose a positive integer L_h by CRT:
 L_h=0 mod M, L_h=q mod ell^(h+2).
This is possible since gcd(M,ell)=1. It can be chosen as the least positive solution. The shift is fixed as the averaging window N tends to infinity; no assertion of a useful numerical upper bound for its size. All choices of E and the 23 approximation satisfying the indicated errors give the result. For n in S_h, n+L_h=9 mod306 and v_ell(n+L_h-alpha)=h. Therefore R_ell(n+L_h)=-R_ell(n) exactly. The sets S_h and S_h+L_h are disjoint.

For every other good p<=Y with v_ell(r_p)<=h, L_h is divisible by r_p*p^E. Hence R_p(n+L_h)=R_p(n) except possibly on hit disks with integral local quotient alpha_p and v_p(n-alpha_p)>=E. Each such exceptional event is contained in one class mod r_p*p^E per hit disk, so the union upper density over these p is <=12Y/5^E. Fixed p with nonintegral quotient has R_p=1 on that disk and causes no error. At 23 use the finite approximation at both endpoints, costing <=2q^-2. At every p<=Y with v_ell(r_p)>h the union of possible flips is bounded by twice the negative rare density (at either argument), so the previous uniform primary estimate gives
  <=24 sum_(p:ell^(h+1)|r_p) 1/(p*r_p) << 1/(q log q).
Translation by a FIXED integer preserves upper natural densities of these finite or congruence-approximable sets. The finite product R_{<=Y} therefore flips on S_h apart from a set of upper natural density O(1/(q log q)).

For the diagonal product, the indices where R_diag differs from R_{<=Y}, outside n<Y, are contained in a rare-hit union with Y<p<=n. The previous actual-index bound gives upper natural density <<Y^(-1/3)/log Y. This holds at both endpoints n,n+L_h: for fixed h, the shift changes the counting interval by at most L_h, negligible as N->infinity. With Y=q^3 this is O(1/(q log q)). Combining all error sets proves the unconditional integer-index estimate
  upper_density {n in S_h: R_diag(n+L_h)=R_diag(n)}
      << 1/(q log q).
Equivalently the relative lower natural density on S_h of a diagonal sign reversal is at least 1-O(1/log q)=1-O(1/h). The same inequality holds for relative logarithmic densities by partial summation of the upper density bound. Relative logarithmic density here divides the harmonic sum by s_h log N, not by log N alone. Constants are independent of h; the limit N->infinity MUST be taken with h,L_h fixed, before h->infinity. The argument is not a uniform short-interval assertion or a bound for moving shifts L_h(N). It does not presume independence of any prime factors.

## 3. Localized signed criterion for full rare variation

For fixed h define
 D_h(T) = limsup_(N->infinity) [1/(s_h log N)] *
          sum_(n<=N, n in S_h, T(n+L_h)!=T(n)) 1/n.
Use actual parity of negative rare factors at p>n at each argument, rather than potential first-block counts; in particular even numbers of corrections at the same index cancel. If R(n) is eventually constant (either sign), then for all sufficiently large n,
 T(n+L_h)T(n)=R_diag(n+L_h)R_diag(n).
Consequently even the relative LOWER logarithmic density of tail disagreement on S_h is >=1-O(1/h). This proves a quantitative necessary synchronization on explicit congruence classes, on actual integer indices and integer shifts rather than merely Haar variables. The same necessary lower bound holds for relative natural density.

A sufficient condition for full R to take both signs infinitely often, and in fact with positive lower logarithmic density, is
   liminf_(h->infinity) D_h(T) < 1.                 (FB-pair)
Indeed choose a sufficiently large fixed h along the liminf subsequence so that the relative upper density of tail disagreement is <=1-epsilon and the relative lower density of diagonal disagreement >=1-epsilon/2. The indices in S_h where the diagonal product flips but the tail does not then have lower logarithmic density >=s_h*epsilon/2. At each such index the full R reverses. Since S_h and its fixed translate are disjoint, these pairs give at least that much lower logarithmic density of each sign individually. For harmonic weights, replacing 1/n by 1/(n+L_h) costs a finite sum at fixed L_h; endpoint effects are negligible. The analogous natural-density version is proved identically. No density of T itself or of its disagreements is assumed to exist. FB-log from the preceding note implies FB-pair: zero logarithmic density of indices with any negative large-prime factor makes T(n)=-1 a log-null set, and a fixed shift preserves log-nullness. FB-pair need not require sparse tail support or a global collision count bound; no strict distinction for the actual sequence is claimed.

This is an estimate for a very specific test: one can ignore all collisions outside S_h and its translate, and all corrections that agree in parity on the pair. It is not a proof of FB-pair. No numerical estimate of D_h(T) supplied, since that would require unrestricted prime factorization or an independent tail estimate.

## 4. Direct consequence for the full variable component

The same argument applies with T replaced by E(n)=C(n)*T(n), because K_n=R_diag(n)*E(n). Thus eventual collective neutrality (or either eventual sign of K) forces E to reverse on relative lower density >=1-O(1/h) of S_h. In particular on almost all such pairs at high h either the large-prime rare parity changes or the deterministic exceptional parity changes (or both; exactly one must change on a diagonal flip if K is constant). A localized sufficient criterion for nonconstancy of K is liminf_h D_h(E)<1, with the same positive lower log-density conclusion. This assertion does not assume summability of the deterministic masks, because C(n) is finite pointwise on the integer orbit. It is a synchronization requirement, not a bound on C or T. A proof controlling just T would not decide K unless deterministic compensation were also controlled. Root number W has the additional distinct constant-radicand factor and is not settled by nonconstancy of K alone.

No new computational claim. Main and PR83 untouched.
