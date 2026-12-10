# Rank-seven paired twists and a convergent projective Kummer comparison

AI-derived; independent review pending. Continues 7f61291, d1b3ebe, d701d94 and 935a845. Six explicit paired twists give seven independent points available at every good rational prime inert in K=Q(sqrt(-3)). Under preceding rank-one Dedekind GRH, the FULL joint-index logarithmic mean converges; all large joint missing factors have summably small weighted incidence. Exact projective averaging identity and stronger GRH absolute averaged special-value theorem for the corresponding relative Kummer zetas. This closes the collective comparison only, NOT the original rank-one boundary, negative inert tail, or Problem H. Main and PR83 unchanged. Actual exact Python point/reduction certificates, projective identities and joint-index scans through 3000 performed.

## 1. Six pairs of explicit independent points

For J^d:y²=x³-2d x²+2d²x and f(x)=x(x²-2x+2), f(x)=d z² implies point (dx,d²z) on J^d; its image on J over Q(sqrt d) is (x,z sqrt d). Integer x search -2000..2000 found new pairs of squareclasses d and -3d modulo squares. Keep six pairs with explicit points, including two from 7f61291. For each d, list point and two good reduction primes and exact point orders (p,order;q,order):
17: (49/9,1295/27), (5,2;11,7).
-51: (34,578), (5,4;11,5).
10: (5,25), (7,4;11,7).
-30: (405,8775), (7,4;11,5).
15: (45,225), (7,4;11,5).
-5: (200,2900), (7,3;11,14).
58: (5800,437320), (5,2;7,3).
-174: (242208,119287440), (7,6;5,2).
259: (1813,67081), (5,4;11,7).
-777: (32634,6037290), (5,2;19,9).
2031: (54837,12374883), (5,4;41,9).
-677: (16925,2291645), (5,2;59,23).
All exact equations and reduction orders verified. In each certificate a prime factor of first order (2 or3) absent from second order and different from second residue characteristic proves non-torsion via prime-to-residue-characteristic injectivity. Six pairs (17,-51),(10,-30),(15,-5),(58,-174),(259,-777),(2031,-677) have product in squareclass -3. All 12 d distinct nontrivial squareclasses. In common multiquadratic field images S_d lie in distinct nontrivial character eigenspaces of J tensor Q; P invariant, so all 13 independent. Do not need linear independence of the squareclasses in Q*/Q*². At good inert p exactly one member of each pair splits. Fix chosen six d_i and field F=Q(sqrt d_i, i=1..6); p splits completely in F. Use only feasible sectors; if F contains K, there are no such inert p. There are at most64 fixed fields, constants uniform. At any prime over p, images S_di are rational in residue field, signs irrelevant to subgroup. Define K7_p=[J(F_p):<P,S_d1,...,S_d6>], divides original I_p=N_p/ord P. No assumption points individually accessible in <P>.

## 2. Full collective log mean under GRH

For independent seven points over a fixed F, subgroup size <=D forces a nonzero relation with all 7 coefficients O(D^(1/7)) by pigeonhole in a box with >D elements. O(D) relation vectors; canonical heights and denominator log norms O(D^(2/7)) each. Thus summing over finite fields,
 # {X<p<=2X, inert, K7_p>=Y} << (X/Y)^(9/7)/log X
unconditionally for Y<=CX, using Hasse. Choose theta=17/72 strictly between 2/9 and1/4, Z=X^theta. Then normalized count (log X)/X is O(X^(-1/56)) (since (1-theta)*9/7=55/56). Even multiplying log K7<=log(3X) leaves a power saving. For K7<=Z all prime powers dividing K7 are <=Z. For fixed B, contribution from B<r=l^k<=Z to normalized log mean bounded by corresponding rank-one indicator r|I_p since K7 divides I; previous GRH quotient estimate gives
 << sum_(r>B) log r/r² + X^-1/2 log^C X sum_(r<=Z) r log r
 << (1+log B)/B + X^-1/36 log^(C+1) X
since 2theta-1/2=-1/36. This works with bounded eligible weights n_L(p) and on any fixed sector. For fixed r<=B joint divisibility is a finite Frobenius condition over fixed fields (division of 7 fixed points, plus torsion and sector chars), so Chebotarev gives limiting mean. Let X then B tend to infinity. Therefore
 lim_X (log X)/X sum_(X<p<=2X, inert) n_L(p) log K7_p = C7 < infinity,
with C7 sum of local fixed-level densities times log l. Similarly without eligible weights, or in each sector and each degree-one place weight. No actual numerical limiting constant computed. No extra joint open image assumption required for this convergence, because rank-one estimates majorize small factors. In particular for every beta>=0,
 sum_(p inert) n_L(p) w(p) log K7_p/(p log p) < infinity,
 w(p)=(loglog(3p))^beta, by dyadic O(w(X)/(log X)^2). Joint log mean is genuinely controlled, unlike rank-one mean.

## 3. Exact projective Kummer norm

On each feasible sector take H=L F, with L original eligible field. K not in H if any eligible degree-one inert places exist; sectors without such places can be omitted. For p split in F, n_H=[H:L] n_L, outside fixed bad set. Seven points P0=P,P1,...,P6 in J(H). For all sufficiently large l, joint mod-l Kummer group over HK is V^7 semidirect GL2(F_l), V=J[l]. Justification: J non-CM (j=128), Serre gives full linear group at large l over fixed HK. Independence in characteristic zero implies tuple nondegenerate in J^7 (End(J)=Z); Ribet/Hindry/Bertrand bounded-index Kummer theorem applied to J^7 gives full translation group for l beyond fixed index bound. Reference Theorem6.9 of On the distribution of rational points on ramified covers of abelian varieties, https://www.cambridge.org/core/journals/compositio-mathematica/article/on-the-distribution-of-rational-points-on-ramified-covers-of-abelian-varieties/775198D2DDCD37DC7E16DF3406EA70CB (HTML theorem checked). This also shows any nonzero mod-l combination P_c=sum c_i P_i, chosen integer representatives 0..l-1 with first nonzero coordinate1, has full rank-one affine group over HK, uniformly in c. Over H the affine and K characters independent for sufficiently large l. Same after adding the previous real quadratic projectors with twist primes away from fixed bad set and q_i<l (ramification disjointness).

For A!=I with eigenvalue1, let h=1, let v_i be image of Kummer vector u_i in one-dimensional V/im(A-I), identified with F_l. Otherwise h=0 and all projected chars zero. For c in projective space P^6(F_l), set H_c=h*1_(c dot v=0), H7=h*1_(all v_i=0), and g_c=l H_c-h. H7=1 implies l|K7_p at degree-one inert places. Projective size M=(l^7-1)/(l-1); a nonzero v has orthogonal hyperplane containing (l^6-1)/(l-1) lines; zero v has all M. Thus EXACT identity of class functions
 sum_c g_c = l^7 H7-h.
Indeed when v nonzero left=-1; when v=0 left=l^7-1; h=0 both zero. Multiply by 1-xi (and optionally any same real quadratic projector) without changing identity. Let L_(l,H,c) denote the previous rank-one projected relative Artin L-function for P_c over H, constructed as (U_Fc/U_H)(U_M/U_Bc)^(1/D_l) with U_W=zeta_W²/zeta_WK, F_c=H(l^-1 P_c chosen point), M=H(J[l]), B_c=M F_c. Rational powers via Euler logs. Define joint comparison
 Z_(l,H)(s)=prod_(c in P^6) L_(l,H,c)(s)^(1/l^7).
Its normalized first prime-ideal Euler coefficient is exactly (1-xi)(H7-h/l^7). At ALL local prime powers the identity holds as virtual character identity and hence survives inertia averaging, not merely good degree-one primes. Can use same gamma-free twist projection on all factors. No claim of individual equality between L_(l,H,[1:0:...:0]) and original over L at all local places: base field differs. On degree-one inert rational primes sector disjoint, n_H fixed multiple n_L, so normalized sum of sector contributions represents original rank-one incidence up to the previously controlled other terms.

## 4. Stronger absolute average of special values

Assume GRH for all relevant Dedekind factors (including newly constructed finite division fields over H). For fixed l,c the normalized projected char has absolute degree norm O(l) and root log discriminant O(log l), uniformly in c: field degrees polynomial in l, ramification only fixed bad primes and l (good group scheme proper, division finite etale for p!=l, regardless of heights of varying P_c). Thus previous signed degree-one tail estimate gives O(l^-2) after p>l^6, uniformly in c, by zero mean and partial summation. For p<=l^6 good degree-one inert, normalized absolute coefficient <=2 n_H(p)(H_c+h/l). Average H_c over M directions <= H7+1/l by hyperplane count. Consequently
 (1/M)sum_c |log L_(l,H,c)(1)|/l
 <= C sum_(p<=l^6, good inert) n_H(p) [H7+h/l]/p + summable-in-l error
with constant adjustment of h/l (average H_c<=H7+h/l). For the h background switch sums: at p~X, l>=X^(1/6), l|N_p, bounded number of levels per p, so weighted contribution O(w(X)X^(-1/6)/log X), summable. For H7 positive part similarly l|K7_p and log l>=log p/6; weighted sum over levels <=C w(p) log K7_p/log p. Section2 proves summability. Higher good prime powers as before support l|#J(F_(p^j)), j>=2 and coefficients bounded, total over l O(log(p^j)*w(C p^j)), so weighted sum finite (even powers vanish but not needed). Fixed bad p via potential good reduction support of d701d94 uniformly in P_c (depends only on A eigenvalue1). Own-level p=l: the normalized first rational-prime trace O(1/l) follows exactly the linear inertia estimate of d701d94, independent of choice of point P_c; H unramified at sufficiently large l, ordinary etale eigenvalue !=1 for degree-one places since N_l even and 0<N_l<2l; supersingular Cartan/normalizer coset eigenvalue-one fraction O(1/l) after excluding A=I; higher powers bounded. Thus normalized local log O(l^-2). All corrections uniformly summable, so COMPLETE factors satisfy
 sum_l w_l (1/M_l) sum_c |log L_(l,H,c)(1)|/l < infinity.
Same proof for growing twist gamma-free projections under preceding disjointness and GRH, since bounded Fourier l1 norm and good coefficient multiplier 0..1. In particular joint product prod_l Z_(l,H)(1)^w_l is finite positive with absolute log convergence, since M_l/l^6 bounded. This is stronger than signed cancellation: average absolute rank-one normalized log special value summable. It also gives existence of level-varying directions with individually summable normalized log (choose min), not a fixed characteristic-zero rational direction.

## 5. Why the original direction is still unresolved

For generic A, v≠0, the missing directions form exactly one projective hyperplane (proportion (l^6-1)/(l^7-1)<1/l). P can belong to that hyperplane for every relevant Frobenius without all v_i vanishing: e.g. v=(0,1,0,...,0). Then H_P=1 but H7=0, and joint signed coefficient is -1/l^7 rather than positive. The exceptional fixed direction has weight 1/M_l~l^-6 in our convergent average. No transfer to it from absolute average, independence of characteristic-zero points, or conditional Haar expectations. What is newly controlled is the entire jointly missing population, not individual misses. A possible next target is a uniform bound for incidence of this hyperplane containing the distinguished vector [1:0:...:0] on actual primes; this remains exactly the rank-one issue.

## 6. Executed checks

Python exact integer search and rational equations, non-torsion certificates at listed primes, projective identity checks for (l,r)=(2,7),(3,4),(5,3),(3,7) (128,81,125,9 test vectors respectively, all projective representatives enumerated). Actual finite-field group scan all good inert p<=3000, excluding primes dividing any twist discriminant; 217 rational primes. Compute N_p by square count, ord P by full orbit, seven-point subgroup by adjoining cosets for six selected twists. All point equations and divisibilities K7|I checked. K7=1 at203, K7=2 at14; strict K7<I at212/217. These are finite data, not asymptotic proof and not filtered by eligible sextic roots. No numerical Hecke L-values or zeros. Main and PR83 unchanged.