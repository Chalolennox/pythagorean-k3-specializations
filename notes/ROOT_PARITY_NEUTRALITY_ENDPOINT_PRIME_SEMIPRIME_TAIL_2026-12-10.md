# Endpoint finite-level weight and prime/semiprime reduction of the negative cyclic tail

AI-derived, independent review pending. Continues 7c8bc54 and c1b92fb. New unconditional weighted denominator bound, GRH endpoint finite-weight estimate, and GRH reduction of all residual negative discrepancy to a small even cofactor times one or two large primes. No full tail transfer, regular-part limit, or exact-neutral infinitude/finitude. Main and PR83 unchanged. Exact local Python checks: 9 lattice expectations, 2408 finite abelian group/cutoff cases, 5849 retained integer-selector cases; no new arithmetic prime scan or Hecke zero computation. Uses prior open joint affine image, fixed eligible degree24 field L, and GRH for the relevant orbit-field Dedekind zetas wherever stated. Both branches apply. Write all prime sums over eligible pairs (or half the degree-one place sum); bounded multiplicity is harmless.

## 1. Unconditional weighted denominator bound for a missing divisor

Let G=J(F_p), D=G/<P>, I=|D|, d=ord(P mod p)=N_p/I, I_m=|D/mD|, w_m=I_m 1_(q in mD), Delta_-=w_m 1_(q!=0). If r|I and gcd(r,m)=1, then r I_m|I, so w_m/N_p<=1/(rd). For each d, the number of primes in (X,2X] with this reduction order is O(d^2/log X), since each divides the denominator of x([d]P), whose logarithm is O(d^2). Consequently for ANY population with some such divisor r>Y, d<<X/Y and
 sum Delta_-/N_p << (1/(Y log X)) sum_(d<<X/Y) d << X^2/(Y^3 log X).
No GRH and no dependence on m. Take Y=X^(2/3)(loglog X)^kappa. This is summable on dyadic X whenever kappa>1/3, improving the previous kappa>2/3. This applies to the entire part of I coprime to m, not merely a single prime. Does not bound positive discrepancy, since w=I on q=0.

## 2. Exact local rank-one quotient expectation and endpoint tail

Let N_r^(1) count index-r lattice quotients of T/((A-I)T+Zu) in ambient affine Haar, as in 93cd25a. For r=l^k, an index-r lattice has invariant factors (l^a,l^(k-a)), 0<=a<=floor(k/2). The number of lattices of this shape is psi(l^(k-2a)), with psi(1)=1 and psi(l^j)=l^j+l^(j-1) for j>=1. Before imposing invertibility of A, the three vector constraints have probability l^(-3k). For a=0, the lattice mod l is a line, so conditional invertibility has probability 1-l^-1; for a>0 the lattice mod l is zero, so invertibility automatic. Therefore exactly
 E_ambient N_(l^k)^(1) = l^(-3k)/(1-l^-2) [ psi(l^k) + (1-l^-1)^-1 sum_(1<=a<=floor(k/2)) psi(l^(k-2a)) ].
In particular <= l^(-2k)(1+C/l) with absolute C, uniformly k>=1. Independence across l and bounded density of true Gamma give E_Gamma N_r^(1) << g(r)/r^2, g(r)=prod_(l|r)(1+C/l). The same bound holds for E_Gamma(w_m N_r^(1)), because conditional ambient E_v w_m=1, and N_r^(1) depends only on A,u. Here the bounded density factor is applied once, not per prime. Expanding g by squarefree divisors shows sum_(r<=T) g(r) <= T prod_l(1+C/l^2) << T. Dyadic summation yields
 sum_(r>=H) E_Gamma(w_m N_r^(1)) << 1/H,
and same unweighted. This removes the epsilon exponent in earlier bounds.

Let m=lcm(1,...,floor(c log X)), c sufficiently small so m^(4+eps) X^-1/2 is power-saving. Since I_m|m^2 and r=I_m is an available quotient index,
 w_m 1_(w_m>H) <= sum_(r|m^2,r>H) w_m N_r^(1).
The product permutation count of normalized degree m^2 sigma_1(r) from 93cd25a yields under GRH, uniformly H>=1,
 sum_(X<p<=2X) w_m 1_(w_m>H)/N_p << 1/(H log X)+ X^-eta
for some eta>0. Indeed total error <=m^2 X^-1/2 log^C X sum_(r|m^2) sigma_1(r) <<m^(4+eps) X^-1/2 log^C X. This proves an actual endpoint weak-L2 bound for finite weights: mu_X(w_m>H) <<1/(H^2 log X)+X^-eta/H. For any event A, split at H, optimize H in H mu_X(A)+1/(H log X), using mu_X(A)<<1/log X (fixed degree), to get
 sum_A w_m/N_p << sqrt(mu_X(A)/log X)+X^-eta.
If optimum exceeds m^2 use trivial bound m^2 mu; if mu=0 trivial. Thus a sufficient condition is sum_j sqrt(mu_(2^j)(A_j)/j)<infinity. In particular mu_X(A)<<1/[log X (loglog X)^2 (logloglog X)^(2+eps)] suffices, sharpening the previous fixed-delta Holder criterion. No actual moment of infinite w established.

## 3. Remove intermediate divisors, with two finite-level cutoffs

Fix eps>0, R=(loglog X)(logloglog X)^(1+eps), B'=ceil(2R), m'=lcm(1,...,B'), and m as above. For large X, m'|m, m'=exp(O(R))=X^o(1). The finite weights at the two levels agree unless I_m!=I_m'. Indeed mD subset m'D, and equal cardinalities of their quotients imply equal subgroups. If unequal, some first prime power r=l^(1+floor(log B'/log l)) divides exp D and m but not m'; for l>B' use r=l. Such r<=B=floor(c log X) and r|I. Hence
 |w_m-w_m'| <= sum_(first omitted r<=B) (w_m+w_m') N_r^(1).
From section2, the weighted Haar sum over these r is O(1/(B' log B')): for l>B', sum l^-2; for l<=B' each first omitted power exceeds B', with O(B'/log B') primes; factors 1+C/l uniformly bounded for prime powers. GRH product count error O(m^2 X^-1/2 log^C X sum_(r<=B) sigma_1(r)) is power-saving. Therefore the actual weighted absolute difference is summable over dyadic X, since sum_j 1/[j B'(2^j) log B'(2^j)] converges. This lets us use m' for negative estimates while retaining original m for the previously established finite-level main term and positive estimates.

Set Z'=X^(1/4)/(m' (log X)^D), and Z=X^(1/4)/(log X)^D, with sufficiently large fixed D. On primes with any divisor r|I in [R,Z'], directly bound w_m' by sum_(R<=r<=Z') w_m' N_r^(1). Section2 yields main O(1/(R log X)); GRH error O(m'^2 (Z')^2 X^-1/2 log^C X)=O(log^(-D1) X) with D1 arbitrarily large (choose D accordingly). This is summable because sum_j 1/(j R(2^j)) converges. Replacing w_m' by w_m costs the summable difference above.

On primes with any divisor r|I in [R^2,Z], unweighted quotient bound similarly gives mu_X(A)<<1/(R^2 log X)+O(log^(-D1) X), since normalized degree sigma_1(r), no m factor. Apply exact endpoint section2 to get weighted mass O(1/(R log X)+log^(-D2) X), summable. As Z'>R^2 eventually, these two sectors cover [R,Z] with no gap. Thus the entire negative discrepancy from I having ANY divisor in [R,Z] (not only a missing prime power, and not only divisors of K) is summably controlled under GRH.

## 4. Prime/semiprime residual theorem

Outside section3, factor I=s r with s the part supported on primes <=Z. Any prime factor of s is <R, or itself lies in forbidden interval [R,Z]. If s>=R, multiply its prime factors until first crossing R; resulting divisor is in [R,R^2], subset [R,Z]. Contradiction. Hence s<R, and every prime factor of r exceeds Z. Since the known rational 2-isogeny forces I even, s is even. Since s<R<B'<B, s divides m' and m, and gcd(r,m)=1. Thus I_m=I_m'=s exactly, and q in mD iff the small-primary component of q vanishes. If r=1 no negative discrepancy. By section1 remove r>Y=X^(2/3)(loglog X)^kappa for kappa>1/3 with summable weight. Since Z^3>Y eventually, r has at most two prime factors counted with multiplicity. We obtain the following precise negative residual, up to an absolutely summable dyadic error under GRH:
 I=s*l or I=s*l1*l2, 2|s, 2<=s<R,
 each l>Z, rough product <=Y, w_m=s if q_s=0, and q_r!=0.
For semiprime case (including l1=l2), smaller prime <=sqrt(Y)=X^(1/3)(loglog X)^(kappa/2) and larger <=Y/Z=X^(5/12)(log X)^D(loglog X)^kappa. All residual A=identity missing components can also be removed by previous full splitting estimate (93cd25a). The semiprime formulation is an upper majorant even if a selected smaller prime is not itself a missing component. No assertion that prime/semiprime populations are rare; this is a rigorous reduction to them, not a tail closure.

## 5. Weaker centered spectral target for semiprime population

Use centered Ztilde from 7c8bc54, not the disproved raw covariance. For semiprime choose smaller l, which lies in (Z,sqrt Y]. When its Frobenius is identity, normalized complete splitting GRH bound summed up to sqrt Y gives power-saving (main sum l^-4, error X^-1/2 sqrt Y), even with w_m<=R. Otherwise apply the centered collective upper bound from 8dfdae0 as corrected by 7c8bc54:
 sum_(l~L,p) H_l/N_p << 1/(L log X)+ X^-1/2 L^(nu/2) log^C X,
assuming centered local mean-square O(L^nu log^C X). Multiply by R and sum O(log X) bands. On L<=X^(1/3)(loglog X)^(kappa/2), any fixed nu<3 suffices for power-saving. Thus to resolve semiprime residual it is enough to improve crude nu=4 to ANY nu<3 in this smaller window; single-prime residual still requires nu<3/2 if using this method uniformly up to Y. These are conditional implications only, not new covariance bounds. The large-prime rank-one problem remains: Akbary, Ghioca, Murty, Reductions of points on elliptic curves (Math Ann 347), Theorem 1.2 and Proposition 5.4 (PDF pages 2,13 inspected) provides high-rank results and short-relation height bound, not a rank-one result for this cyclic window. URL https://personal.math.ubc.ca/~dghioca/papers/lt_revision.pdf . No CM-based squarefree-order theorem transfers to our non-CM curve.

## 6. Verification and limits

Exact Python HNF lattice enumeration modulo l^k for (l,k)=(2,1),(2,2),(2,3),(2,4),(3,1),(3,2),(5,1),(7,1),(11,1), counting invertible A with columns A-I in each lattice and one uniform u constraint, independently matched formula section2. Values respectively 1/2,1/6,3/64,19/1536,1/6,1/48,1/20,1/42,1/110. Checked 2408 finite abelian groups/cutoff cases for quotient divisibility, change-of-cutoff detection, coprime divisor property. Integer selector replay on even I<=20000 and three finite threshold triples yielded 9,5672,168 retained cases with zero,one,two rough prime factors respectively; all passed. These verify finite identities, not GRH or prime density. No new prime scan. The negative tail is now sharply localized to prime or semiprime rough factors with a slowly growing small cofactor, and the extreme upper bound is unconditional. No full negative or positive summability; no exact-neutral infinitude/finitude.