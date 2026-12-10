# Integrated inert spectrum and fixed-level L(1) product criterion

AI-derived; independent review pending. Continues fdcf12c, f8221ae, 3c196a7, 88b2628. New exact integrated Mellin formula, GRH sharpening of the cyclic cutoff from log X to loglog X losses, and an equivalence between weighted summability of the integrated cyclic incidence and convergence of an infinite product of fixed-level incomplete relative Artin/Hecke L-values at 1. The product is not proved convergent; no actual inert negative or positive full transfer, no exact-neutral infinitude/finitude. Both branches bounded by same rational rank-one incidence. Main and PR83 unchanged. Actual fresh C++ arithmetic scan through 160000 (7360 inert good rational primes), numerical quadrature-free evaluation of its degree-one prime contribution at six scales; no numerical Hecke zeros, no actual full spectral integral evaluation (higher powers, ramified and trivial terms excluded from table).

## 1. Integrating the explicit formula

Keep the definitions of L, xi, g_l=l H_l-h_l, Xi_l=(1-xi)g_l and normalized signed spectrum S_B from fdcf12c. Set x=X exp(v), eps fixed in (0,log2), I(X)=-int_(|v|<=eps) exp(v/2) S_B(log X+v) dv, Phi(t)=int_(|v|<=eps) phi(t exp(-v)) dv. Then exactly
 Phihat(s)=phihat(s)*2 sinh(eps s)/s.
The spectral multiplier decays O_eps(1/(1+|gamma|)) on the critical line. By integrating the previous smoothed explicit formula,
 sqrt X I(X)=2 A(X)-2 B(X)+T(X)+E(X),
 A=sum_(p inert good, l in B) n_L(p) log p Phi(p/X) H_l(p),
 B=sum_(same) n_L(p) log p Phi(p/X) h_l(p)/l,
 T=int T_B(log X+v) dv, |T|<<#B,
 |E|<<(X^(1/3)+#B)log^C X.
All finite bad rational primes and the terms p=l included in E. GRH for the spectral formula written with ordinates on critical line. The positive A term is the main possible obstruction; B<<X/V where V is the lower division cutoff, by bounded multiplicity of polynomially large prime divisors of N_p. In particular the integral has a deterministic lower bound
 I(X)>=-O(sqrt X/V+(X^(1/3)+Y) X^-1/2 log^C X).
Its negative part is summable after weighting by (loglog X)^beta/(sqrt X log X) on dyadic X for any fixed beta, polynomial V and Y<<X^(2/3+o(1)). This does not give an upper bound. Absolute or signed summability of this weighted integral is equivalent to summability of the corresponding weighted nonnegative A term.

## 2. Sharp loglog cutoff under GRH

For the positive rank-one quotient count N_l^(1) the earlier smooth explicit formula gives
 sum_(p~X) N_l^(1)/N_p << 1/(l² log X)+l log(2l)/(sqrt X log X)
uniformly for polynomial l (3c196a7), with bounded eligible multiplicity. On previously reduced negative residual w_m<=R=(loglog X)(logloglog X)^(1+eps0). Retain the old cutoff V0=X^(1/4)/(log X)^D and increase it to
 V=X^(1/4)/(loglog X)^a, for ANY fixed a>1.
Sum the upper bound over prime l in (V0,V]. The main is O(R/(V0 log V0 log X)), error O(R V²/(sqrt X log X)) by Chebyshev. Thus the newly removed mass is O(R/[log X (loglog X)^(2a)]) plus power saving, summable because 2a>2. This improves the old X^(1/4)/(log X)^delta for arbitrarily small fixed delta. It does NOT reach X^(1/4) itself or close a polynomial part of the middle window. Can take upper cutoff Y=X^(2/3)(loglog X)^kappa with any kappa>1/3 as previously.

## 3. Construct a fixed-level incomplete logarithmic L-value

For l outside fixed exceptional set let L_l(s)=L(s,Xi_l) mean the virtual product of monomial Artin factors from fdcf12c (rational powers defined by log branches on real s>1). All factors are nontrivial monomial irreps, also after xi twist, so entire and nonzero at1 by Hecke theory; logs continue along real axis to1. Let L_l^good omit all rational primes in a fixed bad set containing 2,3,23 and the level prime l, at every place over such primes. Deleting own-level factors is essential for an infinite sum, not merely a harmless fixed-level convention.

For rational good p!=l put
 b_l(p)=n_L(p)(1-xi(p)) g_l(p)/l
       =2 n_L(p) 1_(p inert) (H_l(p)-h_l(p)/l).
At s>1 the degree-one prime terms of (1/l)log L_l^good are sum_p b_l(p)/p^s. All remaining rational powers p^k have odd k>=3 (the relative xi cancels split and even powers); at good p each normalized coefficient is bounded by a constant times indicator l|#J(F_(p^k)), up to fixed base field multiplicity. For a fixed n=p^k the sum over l of weights w(l) times the absolute normalized coefficient is O(w(Cn) log n), for w(l)=(loglog(3l))^beta with any fixed beta>=0, because l|#J(F_n) and that order is O(n). The bound sum_(p,k>=3) w(C p^k) log(p^k)/p^k < infinity follows from geometric series or integral comparison. Consequently, summed over ALL l, higher powers contribute an absolutely convergent error at1. This is an improvement specific to bounded projected character; without deletion of bad/own-level terms do not assume their absolute sum converges.

For each fixed l, GRH implies convergence of C_l=sum_good p b_l(p)/p in ordinary prime order: sharp fixed-level prime ideal theorem (or monomial Hecke explicit formula) gives signed prime Chebyshev sum O_l(sqrt x log^C x) without main term. Partial summation then proves convergence and equality
 (1/l) log L_l^good(1)=C_l+e_l,  sum_l w(l)|e_l|<infinity.
No uniform estimate for C_l from its fixed-level convergence alone.

## 4. Weighted product criterion equivalent to integrated incidence summability

Choose explicit test phi on log scale: let h=log 2, S(z)=35z^4-84z^5+70z^6-20z^7 on [0,1]. Set phi(exp t)=0 outside [-2h,3h], S((t+2h)/h) on [-2h,-h], 1 on [-h,2h], S((3h-t)/h) on [2h,3h]. This is compact C^3 (sufficient Mellin decay for all explicit formulas here), nonnegative, and dyadic translates sum exactly to4, since S(z)+S(1-z)=1. For eps=h/4, integrated Phi gives partition psi_j(p)=Phi(p/2^j)/(8 eps); sum over integer j is1. Restrict to j sufficiently large, with finitely supported prime terms handled separately (only finitely many l divide their orders). Write X=2^j. Take w(l)=(loglog(3l))^beta, beta>=0, V=X^(1/4)/(loglog X)^a with 2a>beta+1, Y=X^(2/3)(loglog X)^kappa with 3kappa>beta+1. For beta>1 choose a>1; this is consistent with section2. For example beta=5/4,a=5/4,kappa=1.

For fixed l, C_l=sum_j c_lj, where c_lj=sum_good p b_l(p) psi_j(p)/p. GRH gives the following uniform estimate for l<=V. Apply the smoothed relative explicit formula to the test psi(t)/(t log(Xt)/log X), whose Mellin decay constants are uniform for large X on fixed compact support. The normalized absolute degree norm of Xi_l/l is O(l) by fdcf12c; the logarithmic Artin conductor per degree is O(log(2l)) by fixed bad support plus l and polynomial Galois degree (local different bound). The zero sum is O(l sqrt X log(2l)), with no pole main term. Divide by X log X. The higher powers, ramification and trivial terms are O(X^(1/3)log^C X) per level before division (bounded normalized character). Thus
 |c_lj| << l log(2l)/(sqrt X log X)+X^(-2/3) log^C X.
Chebyshev sum_l<=V l log l << V² proves
 sum_j sum_(l<=V_j) w(l)|c_lj|<infinity,
 since dyadic main upper bound w(X)/(log X (loglog X)^(2a)); all remaining terms power-saving. This justifies summation of the SMALL-LEVEL signed sector, without trying to sum its positive and negative prime terms separately (each fixed level has divergent positive and negative harmonic totals).

For l>V, the background h_l/l is absolutely summable in both j,l: at each p~X at most O(1) such levels divide N_p, each reciprocal <=1/V, w(l)<<w(X), and total prime reciprocal weight O(1/log X). Thus mass O(w(X)/(V log X)). For l>Y with H_l=1, d_p<=N_p/l<<X/Y. The canonical-height denominator count gives O((X/Y)^3/log X) rational primes in the compact dyadic support with such orders; at each p only O(1) levels >Y divide N_p. Hence weighted harmonic mass O(w(X) X²/(Y³ log X)), summable by 3kappa>beta+1. This bound is for the unweighted incidence multiplied by w, not the earlier exact finite-level negative weight. Both ends can therefore be discarded with absolutely summable errors.

The remaining double sum is nonnegative:
 M_beta=sum_j sum_(V_j<l<=Y_j) sum_(p inert good)
         2 w(l)n_L(p) psi_j(p) H_l(p)/p.
Tonelli applies even if infinite. For each l the equality C_l=sum_j c_lj was justified. Decompose into the absolutely summable small-sector signed terms, absolutely summable background/large-sector, and nonnegative middle. Taking partial sums over l and passing to the limit by absolute/monotone convergence gives in extended real sense
 sum_l w(l)/l log L_l^good(1)=M_beta + C_beta,
 C_beta finite real (all discarded contributions and higher powers).
This proves that the weighted fixed-level log series has a finite real limit OR diverges to +infinity, no negative divergence or oscillatory nonconvergence. Equivalently the positive real product prod_l L_l^good(1)^(w(l)/l) has a finite positive limit or tends to +infinity. Here L_l^good is defined by the real virtual log; it need not be an ordinary L-function.

Since p~X on support and V<l<=Y gives w(l) comparable to w(X), M_beta finite iff sum_j w(X_j) A(X_j)/(X_j log X_j)<infinity, where A is section1 with these same windows/test. By section1 deterministic and higher-power errors summable, equivalent to convergence of sum_j w(X_j) I(X_j)/(sqrt X_j log X_j), indeed its absolute convergence as the negative part is summable. For beta>1, w(X) eventually dominates R; under prior reductions, finiteness implies full inert negative summability (not the positive or split sectors). The reverse implication from true weighted negative error to M_beta is NOT established: M_beta is a larger rank-one incidence majorant and may count many irrelevant primes. The equivalence is between integral criterion and fixed-level product, not between product and exact neutrality.

## 5. Actual finite arithmetic replay

C++17 integer scan p<=160000, p=2 mod3, p>=5 excluding23: 7360 primes, 1464 with at least one eligible degree-one root, 2631 (p,l) rows l>=5 with l|N_p and A!=I; one full identity removed. n_L=4 per eligible t root, both nonzero radicands squares. Exact Legendre-table group order and point-order certificate [d]P=O, [d/q]P!=O for all prime q|d. If l²|N and l|p-1, distinguish full rational torsion by testing whether any point has [N/l] nonzero; exhaustive enumeration if necessary. This is exact since l-primary group rank<=2 and a cyclic l-primary group is equivalent to exponent divisible by full l^v_l(N). Higher prime powers and ramified terms not computed.

Illustrative table uses old V=X^1/4/(log X)^.1, Y=X^(2/3) loglog X, eps=log2/4, Phi integrated from explicit C^3 test above. Columns X, projected rows in support, distinct H=1 primes, A/(2 eps X), B/(2 eps X), (A-B)/(eps X):
512,63,4,.23620005,.38559521,-.29879032
1024,130,10,.28200485,.30465390,-.04529811
2048,222,10,.14684718,.17673611,-.05977785
4096,451,18,.11105715,.15616126,-.09020821
8192,748,21,.09282801,.09127360,.00310883
16384,1557,43,.09269655,.09167863,.00203584
Integer incidence exact; smooth weights evaluated by explicit polynomial antiderivative in floating point, not rigorous interval enclosures. These are the degree-one prime contribution to I/(2 eps sqrt X), not full integral values, and include illustrative small l potentially outside asymptotic full-image range. Negative values demonstrate finite background dominance, not proof of eventual cancellation. No claim of asymptotic rate from six overlapping windows. No numerical zeros. The fixed-level product criterion remains open.

## 6. Scope

The exact integrated formula and product criterion show that the difficult part is a nonnegative arithmetic incidence mass, not cancellation obtained automatically from virtual degree zero or high-ordinate Landau waves. The new loglog cutoff is a GRH theorem; the infinite L(1) product convergence is a new equivalent target for the integrated sufficient criterion, not itself proved. Main and PR83 unchanged.