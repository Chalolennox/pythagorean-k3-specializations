# Quarter-power small-primary mean, full log-loss prime/semiprime reduction, and sparse denominator orders

AI-derived; independent review pending. Continues 3787fe8, 935a845, 18ffdfd, 3c196a7 and f4574fb. New GRH extension of the finite limiting small-primary logarithmic mean from p^(1/6) to p^(1/4)/sqrt(log p)/(loglog p)^eps, including all valuations. Transfers previous prime/semiprime negative-discrepancy reduction to an equivalent criterion for the full weighted mean log index / Abel boundary, with adjustable beta. New unconditional sparse-order denominator bound and a specialization to orders with large square divisors. Generic rank-one cyclic middle population remains unproved; no finite boundary limit, negative or positive full tail, or exact-neutral infinitude/finitude. Main and PR83 unchanged. Actual Python integer selector, prime-power crossing, and square-divisor count checks executed; no fresh reduction-prime scan or numerical zeros.

## 1. Sharp positive prime-power bound

J, P, N_p, d_p, I_p, L, xi as in 3787fe8. Define M_X(f)=(log X)/X sum_(X<p<=2X,xi(p)=-1,good) n_L(p) f(p), for nonnegative f or signed f where stated. Assume preceding Dedekind GRH and open affine image. For r=l^k<=X^c with fixed c<1, the positive rank-one permutation scheme of 93cd25a has normalized degree sigma_1(r)<=2r, Haar mean <<r^-2, and underlying orbit field degrees polynomial in r. For these prime powers ramification is confined to a fixed set and l. The standard local different bound d<=e-1+e*v_p(e), summed at the finitely many ramified rational primes, gives log discriminant <= degree * O(log(2r)). Use the nonnegative smooth explicit formula of 3c196a7: the full prime ideal and prime-power sum dominates the good degree-one prime contribution, and the trivial-zero term has nonpositive sign. With fixed smooth majorizer of [1,2], the GRH zero term is O(sqrt X*(log disc+degree)); sum normalized positive orbit weights, divide by X. Therefore
 M_X(1_(r|I_p)) << r^-2 + r log(2r)/sqrt X.
This is an upper bound only; no uniform sharp asymptotic claimed. Higher powers and higher residue degrees need not be subtracted in this upper-bound argument. For general r use the older O(sigma_1(r) X^-1/2 log^C X) bound of 93cd25a and mean <<g(r)/r², sum_(r>=R)g(r)/r²<<1/R.

## 2. Improved finite limiting small-primary logarithmic mean

Choose eps>0 and Z(p)=p^(1/4)/[sqrt(log p)*(loglog p)^eps] for large p. On a dyadic interval take Z a fixed constant times X^(1/4)/[sqrt(log X)*(loglog X)^eps] dominating Z(p). For prime powers r<=Z,
 sum_(r prime power<=Z) r log(2r) << Z².
For r prime, use sum_(l<=Z) log l=O(Z) and l<=Z; for higher powers there are O(sqrt Z log Z) such terms, each <=Z log(2Z), negligible compared with Z² asymptotically. Including log l weight costs at most another log Z.

For fixed B>=2, sum the quotient bound of section1 with weight log l over B<r=l^k<=Z to get
 M_X(sum_(l<=Z(p),B<l^k<=Z) log l 1_(l^k|I_p))
 << (1+log B)/B + Z² log Z/sqrt X.
The last term is O((loglog X)^(-2eps)). To control all omitted prime powers with l<=Z(p), l^k>Z, take the largest power r of l not exceeding Z. It satisfies sqrt Z<=r<=Z and divides I_p. The normalized number of such primes is << Z^-1/2 + Z²/sqrt X, by the same prime-power summation and union bound. Multiply by log I_p<=log(3X) to bound the omitted logarithmic mass by O(Z^-1/2 log X+(loglog X)^(-2eps)). Thus the full small-primary mean differs from the finite sum r<=B by an error with limsup O((1+log B)/B). The finite sum converges by fixed-level Chebotarev, including xi and all exceptional fixed levels, as in 3787fe8. First let X go to infinity, then B go to infinity. Exactly the same C_small results:
 lim_X M_X(sum_(l<=Z(p)) v_l(I_p) log l)=C_small<infinity.
At Z(p)=p^(1/4)/sqrt(log p) (no loglog factor), these estimates prove a bounded mean but not convergence to C_small, since error O(1). No claim of optimality. This strengthens the actual finite logarithmic mean, not just a weighted summability criterion.

## 3. Full weighted Abel criterion reduced to prime or semiprime rough indices

Fix beta>=0, w(x)=(loglog(3x))^beta. Previous theorem 3787fe8 equates finite Abel limit to
 S_beta=sum_(good inert p) n_L(p) w(p) log I_p/(p log p)<infinity.
All reductions below concern this FULL nonnegative weighted sum, not merely Delta_- (which depends on Q). Since log I_p/log p<<1, any event with summable weighted harmonic prime incidence can be discarded.

Choose eta>0, R=(loglog X)^(beta+1+eta), Z0=X^(1/4)/(log X)^D with D sufficiently large, V=X^(1/4)/(loglog X)^a with 2a>beta+1, Y=X^(2/3)(loglog X)^kappa with 3kappa>beta+1. Constants fixed. All thresholds depend on X=2^j; R²<Z0<V and V³>Y eventually.

(a) Discard I_p having any divisor in [R,Z0]. The general rank-one quotient union bound (section1) gives normalized incidence O(1/R+Z0² X^-1/2 log^C X), using sum_(r<=Z0) sigma_1(r)<<Z0². Weighted harmonic mass O(w(X)/(R log X)+log^-B X), where B can be made arbitrarily large by D. Summable on dyadic X. If no such divisor exists, the whole part s of I_p supported on primes <=Z0 is <R: otherwise multiply prime factors with multiplicity until crossing R; every such factor is <R or excluded, and the crossing divisor lies in [R,R²], contradiction.

(b) Discard I_p having any prime factor Z0<l<=V. Sharp prime-level bound of section1 summed over these primes yields weighted harmonic mass
 << w(X)/(Z0 log Z0 log X) + w(X)V²/(sqrt X log X).
First term power-saving, second O(1/[log X*(loglog X)^(2a-beta)]), summable. This is the sharper loglog cutoff for the full weighted mean, even though section2 requires a sqrt(log X) loss to prove a finite unweighted logarithmic mean.

(c) Factor I_p=s*r, with s<R and all prime factors of r>V. The case r=1 contributes a summable amount since log I_p<=log R, hence harmonic weighted log-loss mass O(w(X)log R/(log X)^2). If r>Y then d_p<=N_p/r<<X/Y. Write x([d]P)=A_d/B_d² in lowest terms. For good p of exact order d, p|B_d, so # such p~X <= log B_d/log X << d²/log X by canonical height. Summing d<=CX/Y gives #<<X³/(Y³ log X). Weighted harmonic mass O(w(X)X²/(Y³ log X)), summable by 3kappa>beta+1. This estimate unconditional. Since V³>Y, every retained r>1 has one or two prime factors counting multiplicity.

Therefore S_beta finite iff
 sum_(dyadic X) w(X) * sum_(X<p<=2X,good inert, n_L(p)>0, I_p=s*r as below) n_L(p)/p <infinity,
 where s<R, s even (known rational 2-isogeny condition), r=l or l1*l2, V<all prime factors<=Y and r<=Y.
Indeed on this retained population log I_p/log p is bounded below by a fixed positive constant (eventually >1/5) and above by a fixed constant, so the two weights are comparable. If desired, remove A=I mod l for any large factor by prior full-torsion estimate 93cd25a/3787fe8 (summed complete splitting for l<=X^(5/12), elementary Hasse triples above). Bounded weight w(X) preserves summability. This is not a proof of finiteness; it extends previous negative-only reductions to an equivalent criterion for full mean log index and Abel limit.

The previous second-eigenvalue marked-semiprime estimates f4574fb also transfer directly to this residual: their elementary counts use only V>=X^(1/4)/(log X)^delta, r<=X^(2/3)(loglog X)^kappa and polyloglog weights. For fixed delta=eta0=1/10, K=(log X)^eta0, mark l if l|d or ord_l(p)<=K. Weighted mass from repeated marked l² or distinct both marked factors is summable by the same estimates (replace previous R factor by w(X), any fixed beta), and a single low-order l>sqrt X log^A X with A>2eta0 similarly. This is reuse of previous theorem, not a new count. A generic unmarked single prime and at least one unmarked factor in semiprime remain.

## 4. Sparse exact orders in the primitive denominator budget

Unconditional: let S(D) be any family of positive integers d<=D with #S(D)<<D^theta (0<=theta<=1), uniform in D; logarithmic factors can be absorbed with small slack in theta. For p~X with d_p in S(D), p is a primitive divisor of B_(d_p) at good p. Canonical height gives log B_d<<d², so
 # {p~X:d_p in S(D)} << D^(2+theta)/log X.
In particular on I_p>=X^alpha we may take D=C X^(1-alpha), and discard such sparse orders in S_beta with a power-saving weighted error whenever
 alpha>1-1/(2+theta).
For perfect k-th power orders theta=1/k, threshold is (k+1)/(2k+1): squares 3/5, cubes 4/7, fourth powers 5/9. This does not apply to the generic orders, for which theta=1. It extends the X^(2/3) upper denominator boundary only on the sparse subpopulation.

A less rigid condition: suppose d_p divisible by a square k² with k>=X^gamma, gamma>0. Number of possible d<=D is at most D sum_(k>=ceil X^gamma) k^-2 << D X^-gamma. Consequently on I_p>=X^alpha,
 # such p~X << X^(3(1-alpha)-gamma)/log X.
Thus their weighted mass is summable if 3(1-alpha)-gamma<1, i.e. alpha>(2-gamma)/3. This applies to arbitrary orders having a sufficiently large square divisor, not only perfect powers. More generally a k-th power divisor m^k with m>=X^gamma gives the gain X^(-(k-1)gamma) by summing m^-k. On large-index sectors where the divisor condition is feasible, these remove some population below the generic upper endpoint. No assertion that most remaining orders have such divisors. In particular cannot use this to control squarefree orders.

## 5. Literature and verification

Consulted Everest-Shparlinski, Prime divisors of sequences associated to elliptic curves, Glasgow Math J 47 (2005), 115-122, publisher abstract and arXiv abstract https://arxiv.org/abs/math/0404129 ; and the exposition of primitive divisor definition and Silverman's existence theorem in Perfect powers in elliptic divisibility sequences, https://doi.org/10.1112/blms.13135 (publisher text). Existence or lower bounds for distinct primitive divisors do not bound the number of such divisors in a prescribed dyadic interval sufficiently to replace our upper height budget. Repository KUMMER_ORDER_HEIGHT_BARRIERS already proves a common-multiple covering obstruction and notes primitive height main term remains quadratic in n. No new general upper bound for primitive denominator mass found. Do not infer an upper bound from a primitive-divisor existence theorem.

Executed local Python: tested integer selector for all I<=30000 at three synthetic cutoff tuples; 28056 retained-after-first-tests cases, 2264 with r<=Y, all verified s<R, rough primes>V, and at most two factors on latter cases. Prime-power crossing checks at Z=20,50,100,300 for primes<=Z; 15 exact large-square-divisor counting inequalities at D=1000,10000,100000 and K=2,5,10,20,50. All PASS. Tests verify elementary selector/sparsity, not actual density or special values. No new reduction scan or numerical zeros. The new main result is the near-quarter-power limiting small-primary mean and equivalence of full mean criterion with the sparse-index residual. The central large-primary estimate remains open. Main and PR83 unchanged.