# Abel boundary: nonnegative Dirichlet series plus holomorphic remainder

AI-derived; independent review pending. Continues 7ad3b22, 0a71fa0, be30046, d701d94. New GRH theorem: log of the complete gamma-free product equals a nonnegative rational-prime Dirichlet series plus a remainder holomorphic on Re s>5/6. The real Abel limit at1 exists in R union {+infinity} and equals the ordinary level-product log limit, even if infinite. Holomorphic continuation of the LOG through1 would force a stronger power-weighted incidence bound by Landau's theorem. Finiteness NOT proved. No actual negative inert tail closure, positive/split tail or exact-neutral infinitude/finitude. Main and PR83 unchanged. Proof only; no new arithmetic prime scan, class number or zero computations.

## 1. Literature checked and scope

Jones–Pappalardi–Stevenhagen, Locally imprimitive points on elliptic curves, Math. Proc. Cambridge Philos. Soc. 180 (2026), 663–683, DOI 10.1017/S0305004125101795, publisher HTML introduction, https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/locally-imprimitive-points-on-elliptic-curves/FBEB9EA77B0CBC3EF462666C911C7E8E : infinite prime-level splitting conditions in elliptic primitive-root problem remain largely open; distinction from CM or cyclicity alone. Akbary–Ghioca–Murty, Reductions of points on elliptic curves, https://personal.math.ubc.ca/~dghioca/papers/lt_revision.pdf , pp.2–3 screenshots and Theorem1.2/1.4 text checked. Their large-order density-one theorem for non-CM over Q requires subgroup rank >18 under GRH or >10 with AHC; CM result rank >5. Our subgroup <P> has rank1; no application even if eligible field contains additional independent points, since those would change the reduction subgroup. Their Prop5.4 height count gives exponent 1+2/r, consistent with our rank-one denominator bound. Gupta–Murty 1986 CM primitive point theorem does not apply to J (j=128). These results do not settle our narrower eligible/inert weighted tail. No assertion that our sufficient criterion is equivalent to full elliptic Artin conjecture.

## 2. Definitions and positive truncation

Keep all notation and GRH assumptions of 7ad3b22 and d701d94. Let w(l)=(loglog(3l))^beta, beta>=0, r_l as in 7ad3b22, P_l(p)=prod_(i<=r_l)(1+psi_i(p))/2 for p not dividing twist modulus. Write g_l=l H_l-h_l, normalized |g_l|/l<=1. Gamma-free virtual character is Xi_l(1-P_l), Xi_l=(1-xi)g_l. At good degree-one rational p !=l, not dividing twist modulus Q_(r_l), coefficient of p^-s in ell^-1 log G_l is
 b_l(p)=2 n_L(p) 1_(p inert) (1-P_l(p)) (H_l(p)-h_l(p)/l).
Here n_L<=24. All rational primes in fixed bad set and l itself excluded from this expression; treat their Euler factors below.

Choose FIXED truncation p<=l^6 (not l^8), define nonnegative rational prime coefficients
 A_beta(p)=2 n_L(p) 1_(p inert, good) sum_(l prime: p<=l^6, p!=l, p not dividing Q_(r_l)) w(l)(1-P_l(p)) H_l(p),
 sum only sufficiently large l outside fixed exceptional set. If H_l=1 then l|N_p, l<=C p, and l>=p^(1/6). For sufficiently large p at most 6+O(1) distinct such l occur (product divides N_p), so A_beta(p)<< (loglog(3p))^beta. In particular D_beta(s)=sum_p A_beta(p)p^-s converges normally for Re s>1.

We prove exact identity there
 log mathscr G_beta(s)=D_beta(s)+R_beta(s), R_beta holomorphic Re s>5/6.
This is an identity of Euler logarithms, not a single-valued fractional power continuation on the critical strip.

## 3. Holomorphic remainder proof

All relevant virtual factors have monomial constituents and normalized degree-weighted coefficient norm O(l) uniformly in growing twists (Fourier l1 norm <2), log conductor per degree O(log l) because log Q_(r_l)=o(log l). Previous GRH sharp explicit formula, deleting higher powers and fixed/level/twist ramified primes, gives for the good rational degree-one coefficients
 B_l(x)=sum_(p<=x) b_l(p) log p << l sqrt x log^C(2lx)
uniformly for x>=l^6, with fixed C. No main term since every constituent is nontrivial, also after twist. This uses the preceding field/monomial and conductor results, not the desired covariance bound. By partial summation the tail
 F_l(s)=sum_(p>l^6) b_l(p) p^-s
is holomorphic on Re s>1/2, and uniformly on compact subsets with Re s>=sigma0>1/2,
 |F_l(s)| <<_(compact) l*(l^6)^(1/2-sigma0) log^C(2l).
Indeed remove log p from B_l by another partial summation; integral of t^(-sigma0-1/2-1) times powers log t after including sqrt t gives stated endpoint bound. For sigma0>5/6, exponent 1+6*(1/2-sigma0)=4-6*sigma0<-1. Thus sum_l w(l) F_l(s) converges absolutely normally there, even over all integer l. This controls signed large-p contributions collectively, uniformly near1.

For p<=l^6 the subtractive background has absolute aggregate coefficient <= 48 sum_(l|N_p,l>=p^(1/6)) w(l)/l << (loglog(3p))^beta p^-1/6, using bounded number of such l. Its Dirichlet series is absolutely normally convergent Re s>5/6.

Good higher-degree/power terms, including ramified twists at q_i: at p!=3 with p!=l, xi factor cancels even rational exponents and split primes. Every surviving exponent j>=3 has normalized coefficient bounded by constant, and support requires l|#J(F_(p^j)). This includes twist-ramified primes because g_l unramified there; ramified twists have zero invariants and the remaining trace is bounded. Sum_l w(l) absolute coefficients at n=p^j is O(log(2n)*(loglog(3n))^beta). Summing n^-sigma0 converges for sigma0>1/3. At p=q_i, for sufficiently large l we have q_i=o(l), so the degree-one exponent cannot occur by Hasse; no missing prime term. At p=l previous inertia classification gives normalized degree-one trace O(1/l), all higher exponents bounded; hence local log on compacts Re s>=sigma0>0 is O(l^(-1-sigma0)+l^(-2sigma0)), summable with w(l) for sigma0>1/2. Fixed bad rational p: previous potential-good reduction argument shows at a given place and Euler power k all contributing l divide a fixed group order O(p^(m f k)), and normalized traces bounded; sum_l w(l) absolute logs bounded by constant times sum_k (1+log(k+2))^beta p^(-fk sigma0), finite for sigma0>0. Extra twist chars unramified at fixed bad set. These local arguments extend holomorphically via normally convergent Euler logarithms. Finite exceptional l can be omitted entirely as in preceding notes; if restored, their logs holomorphic near1 under GRH. Thus the only limiting exponents are the signed tail and background, proving R holomorphic Re s>5/6. In general cutoff p<=l^a yields max(1-1/a,1/2+2/a); a=6 balances at 5/6. This is the best threshold from these two crude remainder bounds, not an optimality theorem about the actual function.

## 4. Boundary theorem and equality of two limits

Since A_beta>=0, monotone convergence as sigma decreases to1 gives
 lim_(sigma down1) log mathscr G_beta(sigma)
 = R_beta(1)+sum_p A_beta(p)/p
 in R union {+infinity}. No cancellation or oscillatory nonconvergence possible. Evaluating at1 the normally convergent remainder and applying Tonelli to positive truncated contribution also gives
 lim_(L->infty) sum_(l<=L) w(l)/l log G_l(1)
 = R_beta(1)+sum_p A_beta(p)/p.
Here each fixed-level signed prime sum at1 converges by GRH, and all remainder series converge absolutely across l after taking the signed tail per l, as section3 proved. This establishes equality of the Abel limit and ordinary level limit, including infinite case; previous theorem established criterion for the latter only. All-positive discarded product remains absolutely convergent by 7ad3b22. Thus finiteness is precisely the earlier sufficient inert negative-tail criterion, not an automatic consequence of reflection.

Crude quantitative bound: for 0<h<1/4, Chebyshev/partial summation yields
 D_beta(1+h)<< 1+(log(1/h))^(beta+1).
For proof group p into intervals exp(j)<p<=exp(j+1). Sum p^-1 <=C/j for j>=2 and w(p)<< (log j)^beta. Then sum_j exp(-hj)(log j)^beta/j. Split j<=1/h, estimate integral; tail j>1/h by dyadic grouping gives O((log(1/h))^beta+1). Same argument comparing e^-hj with1 for j<=1/h gives
 log mathscr G_beta(1+h)=sum_(p<=exp(1/h)) A_beta(p)/p + O(1+(log(1/h))^beta).
This is a growth bound, NOT a proof of convergence. For beta=0 comparison error O(1), for desired beta>1 it can grow. No numerical extrapolation.

## 5. Landau consequence: holomorphy would be stronger than finite limit

Landau's classical nonnegative Dirichlet series theorem, e.g. Kedlaya analytic number theory notes https://kskedlaya.org/ant/chapter-3.html (or Montgomery–Vaughan Multiplicative Number Theory I Thm1.7), states finite real abscissa of convergence is a singular point for nonnegative coefficients. If the logarithm log mathscr G_beta has holomorphic continuation through1, then D_beta does too since R is holomorphic there; by Landau its abscissa must be strictly below1 (or -infinity). Hence there exists delta>0 with
 sum_p A_beta(p) p^(-1+delta)<infinity.
Conversely this power-weighted convergence implies holomorphic continuation of the log through1 using R. In particular it implies sum_(X<p<=2X) A_beta(p)<<X^(1-delta). A finite boundary limit alone is strictly weaker in general: positive series with harmonic mass finite can have abscissa1. The pure reflection identity by itself does not establish this power saving, and does not justify gluing normal convergence regions Re s>1 and Re s<0. Even GRH for every constituent is not a bound on the growing-level sum of their logarithms. The signed degree zero does not imply the infinite product is a finite-order meromorphic function.

## 6. Precise missing estimate and a logarithmic-index sufficient condition

The selected limit is finite iff sum_p A_beta(p)/p finite. Sufficient estimate
 sum_(X<p<=2X) A_beta(p) << X/[log X*(loglog X)^(1+eta)]
for any eta>0. Sum over dyadic intervals. Equivalently one may bound unweighted eligible cyclic incidence by X/[log X*(loglog X)^(beta+1+eta)], since w(l) comparable to w(p) in support. This is weaker than pointwise covariance or a power saving. Also A_beta(p)<< w(p)*log I_p/log p: every selected l divides I_p and has log l>= (log p)/6, so count <=6 log I_p/log p. Thus a sufficient rank-one mean logarithmic index estimate on inert eligible primes is
 (log X/X) sum_(X<p<=2X,inert,n_L(p)>0) log I_p
 << log X/(loglog X)^(beta+1+eta).
This does not require full index distribution, but no such rate is established here. Literature in section1 does not supply it at rank1. Earlier bounds remove small and very large l; the remaining middle incidence persists. No claim of proof of finiteness or infinitude; no new scan/zero computation. Main and PR83 unchanged.