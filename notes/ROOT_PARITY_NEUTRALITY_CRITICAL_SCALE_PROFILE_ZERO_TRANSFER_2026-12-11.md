# Critical-scale profile to zero: summable small-support decomposition and local analytic transfer

AI-derived; independent review pending. Continues e810759, a527ce7, 93cd25a and frontier audit 1aaafbe; checked branch head f580753, previous endpoint prime/semiprime and boundary normality notes. New actual-prime estimate under archived Dedekind GRH, open affine image and finite-level mean: exact microscopic profile with absolutely summable small-support errors, uniform for complex c on compact sets in z=c/log X, including c=0. Negative part is a bounded signed Laplace measure on the one/two-rough-prime exponent band, with nonnegative real profile. New conditional compactness transfer to zero: bounded logarithmic-average exposure at one FIXED critical c0>0 gives normal family across zero on |c|<c0; leading coefficient on any interior accumulating set then forces undamped leading coefficient. This is not fixed-z normality and does not assume bounded K moment. No actual generic positive tail estimate or proof of bounded critical exposure at c0; no leading coefficient at zero, finite regular part or Problem H. Main and PR83 untouched. Executed local Python exact rational tests: 296 local comparisons and 2795 rough-support factorizations PASS.

## 1. Notation and actual moment inputs

For eligible degree-one places on either branch D=C_a x C_b, I=ab, q=U mod <P>, w_e=|D/eD|1_(q in eD), c_r=sum_(e|r) mobius(r/e) w_e, f_z=sum_(r|b)c_r r^-z. M_X(F)=(1/2)sum_(eligible places X<p<=2X) F/N_p, mu_X=(log X)M_X. Fixed exceptional primes omitted, restore finite terms. Put Z=X^1/8, S_X=sum_(e|b,e<=Z) w_e. Use e810759:
 mu_X((tau(b) S_X)^(9/8)) << 1,
 mu_X(tau(b)S_X 1_E) << mu_X(E)^(1/9)
 for every actual subset E. Also finite-level signed main .5 int_X^2X dt/(t log t)+O(X^-c1) for F_small=sum_(r|b,r<=Z)c_r r^-z, by 93cd25a. At z=c/log X with complex |c|<=C, same error holds uniformly (factor |r^-z|<=e^(C/8)). Constants may depend on fixed C and previous fixed arithmetic inputs. Use positive regrouping identity from a527ce7, valid as finite complex identity:
 f_z=sum_(e|b) w_e e^-z prod_(ell|b/e)(1-ell^-z).
 Define P_X(c)=M_X(sum_(e|b,e>Z) w_e e^(-c log e/log X) prod_(ell|b/e)(1-exp(-c log ell/log X))). Entire in c; nonnegative on real c>=0. Retain ALL its summands, including those on exceptional primes, throughout this note.

## 2. Good small-support sector with summable error

Fix 0<eta<1/48, W=X^(1/4-eta), R=(log X)^4. Discard for SMALL-SUPPORT terms only the event E_X that some d|I in [R,W], or b>X^(2/3+eta). Archived rank-one quotient bounds give normalized mass for first event << sum_(d>=R) d^(-2+eps)+X^-1/2 W^(2+eps)log^C X << R^-1/2+X^-c2 (eps sufficiently small). Rank-one denominator height gives number of primes with ord(P)<=D0 bounded by O(D0^3/log X); b>X^(2/3+eta) implies I>=b and ord(P)<<X^(1/3-eta), so normalized mass O(X^-3eta). Thus mu_X(E_X)<<R^-1/2+X^-c3. By previous 9/8 moment, M_X(tau(b)S_X 1_E_X)<< (log X)^(-1-2/9)+power saving. This is summable over X=2^j. Do NOT use it to discard arbitrary large full weights on E_X.

On good pairs, factor b=s*r with s supported on primes <=W, all prime factors of r>W. The no-divisor event implies s<R: if s>=R, either a prime factor in [R,W], or greedy multiplication of smaller factors crosses R at a divisor <=R²<W. Also r<=b<=X^(2/3+eta), and W³>X^(2/3+eta) because eta<1/48. Hence r=1,ell,ell1*ell2 (including repeats). All divisors of b <=Z are precisely divisors of s for sufficiently large X. No need to assume rough-primary quotient cyclic.

For e|s, w_e depends only on s-primary quotient. Put f_s(c)=sum_(e|s) w_e exp(-c log e/log X) prod_(ell|s/e)(1-exp(-c log ell/log X)). On good pairs F_small=f_s(c), and exact small-supported positive regrouping factors as
 sum_(e|b,e<=Z) w_e exp(-c log e/log X) prod_(ell|b/e)(1-exp(-c log ell/log X))
 = f_s(c) prod_(ell|r)(1-exp(-c log ell/log X)).
 Uniformly on |c|<=C, |f_s(c)-w_s|<<_C S_X log(2s)/log X: terminal term e=s differs by this bound, all other terms contain at least one factor 1-exp(-c log ell/log X), bounded O_C(log s/log X); remaining products are bounded by exp(O_C(log s/log X)). More generally for any e|b the entire damping/Euler factor has magnitude bounded by exp(O(C log b/log X)), using |1-exp(-c u)|<=|c|u exp(|c|u)<=exp(2C u), u>=0. Thus small-supported positive terms on E_X are bounded by O_C(S_X), and F_small there by O_C(tau(b) S_X). All such losses have summable M_X. Replacing f_s(c) by w_s on good costs O_C(loglog X/(log X)^2) using mu_X(S_X)<<1. In particular from finite-level signed main,
 M_X(w_s 1_good)=.5 int_X^2X dt/(t log t)+O((log X)^(-1-2/9)+loglog X/(log X)^2+X^-c4).
No arithmetic density of the rough population assumed.

## 3. Actual microscopic profile

For each good pair with r>1 define finite signed measure on exponent t:
 if one distinct rough prime ell (including repeated ell²), nu_pair=delta_(log ell/log X);
 if two distinct ell1,ell2, nu_pair=delta_(log ell1/log X)+delta_(log ell2/log X)-delta_(log(ell1*ell2)/log X).
 Let nu_X=M_X(w_s 1_good,r>1 nu_pair), positive weighting of these signed measures. Put V_X=M_X(w_s 1_good,r>1). Then nu_X(total)=V_X, total variation <=3 V_X<<1/log X, support contained [1/4-eta,2/3+eta]. Define L_X(c)=int exp(-ct) dnu_X(t). Exact factorization in section2 and finite-level main imply
 M_X(f_(c/log X))=.5 int_X^2X dt/(t log t) + P_X(c)-L_X(c)+O_C((log X)^(-1-2/9)+loglog X/(log X)^2+X^-c4).
 Uniform on every fixed complex disk |c|<=C. All displayed errors summable dyadically. For real c>=0,
 e^(-(2/3+eta)c) V_X <= L_X(c) <= 2 exp(-(1/4-eta)c) V_X
 because per pair the deficit is 1-prod_(ell|r)(1-exp(-c log ell/log X)), between the largest individual exponential and their sum. At c=0 L_X(0)=V_X, and P_X(0)=M_X(w 1_(b>Z)) exactly. Hence actual undamped leading coefficient iff
 sum_(j<=J)(P_(2^j)(0)-V_(2^j))=o(log J).
 This is a profile refinement of earlier signed tail criterion, not a proof of cancellation. It identifies the SAME bounded negative measure at every microscopic damping, with absolutely summable uniform small-support errors; it does not require zero harmonic density or absolute negative convergence. P_X(c) may be large, and no claim of boundedness is made. Positive spikes on exceptional pairs retained in P_X.

## 4. Conditional normal family and transfer to zero using one critical-scale bound

For J>=2 let G_J(c)=(1/log J)sum_(j=1..J) M_(2^j)(f_(c/log(2^j))). (Finite omitted blocks irrelevant.) Real c>=0 gives G_J(c)>=0. Fix c0>0. For each e|b write a=log e/log X>=0 and u_l=log l/log X>0 for l|b/e. Then a+sum u_l<=log b/log X<=C0, with absolute C0 (b<=N<=3X for large X; enlarge for finitely many initial blocks). For |c|<=c0,
 |exp(-ca)|/exp(-c0 a)<=exp(2c0 a),
 |1-exp(-c u)|/(1-exp(-c0 u)) <= (|c|/c0)exp(2c0 u).
 The latter follows from integral bounds numerator <=|c|u exp(|c|u), denominator >=c0 u exp(-c0 u). Multiply and use |c|/c0<=1, obtaining
 |f_(c/log X)| <= exp(2c0 C0) f_(c0/log X).
 This is termwise positive comparison at a single microscopic parameter, not a full joint-index majorant. Thus if sup_J G_J(c0)<infinity, then G_J is uniformly bounded on |c|<=c0; Montel gives locally normal family in |c|<c0. Cauchy estimates give uniform Lipschitz control near 0, e.g. |G_J(c)-G_J(0)|<<_(c0,C0) |c| sup_J G_J(c0) for |c|<=c0/2. Also real c in [0,c0] individual f_c>=exp(-c C0)f_0, and every nonterminal term has at least one |c|/c0 factor in comparison, yielding direct real Lipschitz bound. No GRH required for this abstract comparison once finite-quotient identities hold.

If G_J(c)->1/2 on a set with accumulation point inside disk |c|<c0, then every subsequential analytic limit is constant 1/2 by identity theorem, so G_J(0)->1/2 and locally uniform convergence in disk. In particular it is sufficient to prove the leading coefficient on ANY nonempty open interval of positive FIXED CRITICAL c values; choose c0 inside interval above a smaller subinterval, where convergence gives boundedness. No need to first prove intermediate fixed damping values or take interval all the way to zero. This is genuinely different from prior fixed-z normality condition requiring mixed K I^theta moment. It is conditional: no bound on G_J(c0) or plateau at microscopic scale proved here. Fixed z>1 convergence corresponds to c=z log X growing with X, and does not furnish the needed fixed-c0 bound. Moving c_X->infinity lower bound likewise insufficient.

## 5. Verification and limits

Actually executed local Python rational tests: 296 local weight comparisons at t and t² (the case of c/c0=1/2), for small primary Smith parameters, and 2795 exact factorizations of small-supported positive terms for cyclic b=s*5,s*25,s*5*7 and all q for s=1,2,4,6,12,18, with rational local parameters. All PASS. The tests verify algebraic identities only; no new arithmetic prime scan, no new L-values, no proof of general GRH estimates. New uniform small-support profile and conditional microscopic analytic transfer are the deliverables; generic positive tail bound remains open, as does the actual balance at zero. Main and PR83 unchanged.