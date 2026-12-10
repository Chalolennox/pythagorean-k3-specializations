# Growing positive-root twists remove the full gamma-bearing sector modulo summable error

AI-derived; independent review pending. Continues 6cfdb2a, b0de139, d701d94, be30046. New theorem: under prior GRH hypotheses the entire weighted relative L(1) criterion is equivalent to a product of pure-reflection, gamma-free virtual factors. The omitted all-positive sector has absolutely summable normalized special values, by rational CRT/Brun–Titchmarsh rather than a growing-family covariance conjecture. This is a reduction, not convergence of the retained product, actual inert negative-tail closure, or exact-neutral infinitude/finitude. Main and PR83 unchanged. Actual Python/SymPy finite checks of 510 sign assignments, four CRT residue enumerations, and 64 twist-product congruences. No arithmetic prime scan, actual class numbers or numerical L-function zeros.

## 1. Arbitrarily many opposite-root controls and the exceptional residue sector

Use the uniform twist law from 6cfdb2a: positive squarefree d prime to3, d even or d=1 mod4, gives W(C_t^(d))=-(d/3) at every rational t. Choose distinct rational primes q_i=5 mod12, omitting any fixed finite bad set for the field L and curve J. Then each q_i twist has constant +1, and every product of them has the same uniform sign law. Write psi_i=(q_i/.), Q_r=prod_(i<=r)q_i. At p not dividing Q_r, quadratic reciprocity (q_i=1 mod4) and CRT show exactly phi(Q_r)/2^r reduced residue classes have all psi_i(p)=+1. Classical Brun–Titchmarsh, https://encyclopediaofmath.org/wiki/Brun-Titchmarsh_theorem , summed over these classes up to 2X, gives
 # {X<p<=2X: all psi_i(p)=+1} << X/(2^r log X)
for Q_r<=X^(1/2). The fixed-modulus PNT in progressions yields q_r=O(r log(2r)), so log Q_r=O(r log(2r)). No independence of elliptic Frobenius across primes used.

Choose r(X)=ceil(3 log_2 loglog X) for sufficiently large X. Then Q_r=X^o(1), 2^-r<= (loglog X)^-3. On the previous GRH-reduced negative residual w_m<=R=(loglog X)(logloglog X)^(1+eps), bounded eligible multiplicity and N_p~X show the all-positive sector has negative mass O(R/[log X (loglog X)^3]), summable over dyadic X. This estimate itself unconditional once those earlier restrictions imposed. Thus the gamma-bearing sector can be dropped in the actual-prime sufficient criterion, without requiring any uniform zero-correlation estimate.

## 2. Single Fourier projector, with bounded coefficient cost

Use projected cyclic character Xi_l=(1-xi)g_l over L, xi=(-3/.), g_l=l H_l-h_l, |g_l|/l<=1 as in fdcf12c. For each subset S of {1,...,r}, let tau_S=prod_(i in S) psi_i and V_(l,S)(s)=L(s,tau_S Xi_l) defined by virtual Artin Euler logarithms. V_(l,empty)=L_l(s). For l large and r=r(l) as below, q_r<l and each q_i outside fixed bad set. L and full affine division field B_l are unramified at these rational primes, since J has good reduction and [l] is finite etale there; xi unramified at finite places over L. Every nontrivial product of the q_i quadratic fields ramifies at at least one such prime, hence is not contained in B_l or B_l K. This ensures full multiquadratic disjointness at these levels; the projection itself would not require it.

Define
 A_(l,r)(s)=prod_S V_(l,S)(s)^(1/2^r),
 G_(l,r)(s)=L_l(s)/A_(l,r)(s).
All powers mean real Euler logs on s>1, or clear rational denominators D_l*2^r with D_l=|GL2(F_l)| to get genuine meromorphic products. At good primes the characters of these two functions are respectively
 Xi_l * P_r, Xi_l*(1-P_r), P_r=prod_(i<=r)(1+psi_i)/2.
Thus A selects all-positive twist signs, G their complement; both also select xi=-1. Crucially the sum of absolute Fourier coefficients of P_r is 1; for 1-P_r it is 2-2/2^r<2. The growing number of twists does not multiply the normalized degree norm by 2^r. At ramified places interpret as virtual character inertia averages, not literal evaluation of Dirichlet symbols at ramified primes.

Every V_(l,S) has identical signed archimedean exponent 4(l-1), zero virtual degree and zero signed finite conductor. The latter holds because xi is unramified over L and twisting by xi preserves the conductor of tau_S times every constituent. Functional equation sign +1 after clearing D_l follows from the four-field formula d701d94, and for nontrivial tau from V_(H,tau)=U_(H A_tau)/U_H with A_tau real quadratic, then the same four-field combination. Therefore G has zero signed gamma exponent exactly (coefficients sum zero), zero signed finite conductor, no pole at1, and pure reflection
 G_(l,r)(s)^(D_l*2^r)=G_(l,r)(1-s)^(D_l*2^r).
No trivial zeros/poles, including at0; since nontrivial monomial Hecke factors are nonzero at1 and gamma-free reflection, the meromorphic product is finite nonzero at both 0 and1. The Euler-log convention at1 gives the corresponding positive real root at0 by reflection, so G(1)=G(0) with that convention. No assertion of single-valued rational powers on all C. Under GRH all nontrivial zeros/poles of the cleared product on critical line. This does not mean it is entire or bounded uniformly in l.

## 3. Restore complete factors and uniform fixed-level truncation

Fix beta>=0, w(l)=(loglog(3l))^beta, r_l=ceil((beta+2)log_2(loglog(3l))) for sufficiently large l; put A_l=A_(l,r_l), G_l=G_(l,r_l). Finite small levels immaterial. We prove
 sum_l w(l)/l * |log A_l(1)| < infinity
under prior relevant Dedekind GRH (now including the finite multiquadratic twists used here).

At good rational p outside Q_(r_l) and p!=l, the degree-one Euler coefficient of log A_l divided by l is
 b_l^A(p)=2 n_L(p) 1_(p inert) P_(r_l)(p) (H_l(p)-h_l(p)/l).
For all good p, including those in Q_(r_l), the unramified g_l part implies that nonzero coefficient at rational power p^j requires l|#J(F_(p^j)). Twisting at its ramified prime gives zero inertia-invariant trace for the ramified twist terms since g_l and xi are unramified there; unramified twists have the usual evaluation. The bound on normalized coefficients is a fixed constant (Fourier l1 norm 1). Even exponents vanish at p!=3 from (1-xi), also at twist-ramified primes. In particular for p|Q_(r_l), p is much smaller than l, so p itself cannot contribute; all contributions then fall into j>=3. As in be30046, sum over l of weighted absolute higher-power errors at1 finite: for n=p^j, j>=3, contributing l divide N_n=O(n) and the total of weights over them is O(log n*(loglog(3n))^beta). Sum this divided by p^j, convergent. For fixed bad rational p use previous potential-good-reduction bound of d701d94, with the Fourier l1 bound (twists unramified there by choice of q_i); for p=l use previous O(l^-2) normalized local estimate, since q_i<l and every twist unramified at l. Both remain absolutely summable. Thus no new moving local correction obstructs complete product.

For the degree-one signed sum beyond p=l^8: each tau_S Xi_l remains a rational combination of nontrivial monomial Hecke factors. The normalized absolute degree norm is O(l), log conductor per degree O(log l+log Q_(r_l))=O(log l). The latter follows from the earlier conductor bound for the affine extension, plus twist conductor (quadratic discriminant dividing Q_r, unramified elsewhere), and fixed base degree. Apply the previous sharp GRH explicit formula and partial summation to get O(l^-2) signed tail uniformly in S, hence also for the average with coefficient mass 1. Higher-degree/power correction in the sharp formula bounded by O(sqrt x log^C(xl)) after normalization as before, and the extra removed ramified primes q_i contribute at most polylog terms; constants uniform by degree and conductor bounds. This is the same comfortable l^8 cutoff of d701d94, not a new estimate for middle primes.

The subtractive finite background summed up to l^8 has absolute value O(1/(l sqrt(log l))) by the two Hasse/GRH estimates proved in d701d94; inserting P_r between 0 and1 cannot enlarge it. Its loglog-weighted sum over prime l converges. Combining these estimates proves
 l^-1 log A_l(1) =
 2 sum_(p<=l^8, good inert, p not dividing Q_r,l) n_L(p) P_(r_l)(p) H_l(p)/p + e_l,
 sum_l w(l)|e_l|<infinity.
Here the new positive contribution is all-positive-sector restricted, unlike the original relative function.

## 4. Sum the all-positive special-value contribution

All terms in the remaining double sum nonnegative. Switch the order using Tonelli. At p~X, H_l(p)=1 implies l|N_p and l<=3X for sufficiently large X; p<=l^8 implies l>=X^(1/8). Therefore at most a bounded number of such division primes l occur at a given p (product divides N_p=O(X)). Also w(l)<<w(X). Monotonicity of r_l shows that every counted p satisfies all-positive conditions for at least
 r_min=ceil((beta+2)log_2(loglog(3 X^(1/8)))).
The product of the first r_min twists is X^o(1), and 2^-r_min << (loglog X)^(-beta-2). By section1, at most O(X/[log X*(loglog X)^(beta+2)]) such p in the dyadic interval. Therefore total weighted positive contribution from p~X is
 O(1/[log X*(loglog X)^2]),
summable over dyadic X. Small p finite, with finitely many l divisors. This proves the absolute convergence claimed in section3.

By exact log L_l=log A_l+log G_l, for every beta>=0 under the same GRH,
 prod_l L_l(1)^(w(l)/l) is finite positive iff prod_l G_l(1)^(w(l)/l) is finite positive,
and both diverge to +infinity together otherwise (negative part summable from previous theorem, and A error absolutely summable). For beta>1 this is equivalent to the earlier weighted moving integral sufficient criterion for inert negative summability. No proof of finiteness of either product. The reduction is global in l, not just a statement for a fixed number of sectors.

## 5. Consequence of pure reflection

For each l the gamma-free factor has the exact reflection above; it relates its value at1 to its value at0 without archimedean factors. The complete product of G_l, with weights w(l)/l, is normally convergent in real Euler-log sense on compact subsets Re s>1: at good p^j, nonzero normalized coefficient supported on l|#J(F_(p^j)), bounded by constant, total weighted mass O(log(p^j)*w(C p^j)); sum over p^j with p^-j sigma converges for sigma>1. Fixed bad primes and division-prime factors handled as above (in Re>1 even a crude p=l bound suffices), so logs converge absolutely and normally. Pure reflection defines matching normal convergence on Re s<0 by reflecting the right-hand logs. In particular all negative integer values -k (k>=1) of the reflected product exist and equal the corresponding Euler product values 1+k. This does not imply convergence at s=1 or0, nor meromorphic extension across the critical strip. Boundary convergence remains the actual nonnegative middle-prime incidence problem. No use of fictitious analytic continuation of infinite products.

## 6. Actual verification

Python/SymPy executed exact checks over all 510 assignments of r=1..8 signs: Fourier coefficients sum zero, l1 norm 2-2/2^r, polynomial 1-P_r. Direct CRT enumeration for first 1..4 primes 5,17,29,41 gives moduli 5,85,2465,101065 and reduced all-positive counts 2,16,224,4480 (all satisfy 2^r times count=phi modulus). 64 squarefree product residue checks for first six primes 5,17,29,41,53,89 verified d=1 mod4 and d=(-1)^#factors mod3. All PASS. These finite checks concern the projectors and twist residue law, not actual L-values, unit groups, asymptotics or numerical zeros. Main and PR83 unchanged.