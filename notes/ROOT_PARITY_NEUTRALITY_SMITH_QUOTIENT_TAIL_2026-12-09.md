# Smith-type quotient count and additional weighted tail sectors

AI-derived; independent review pending. Continues ed36b6ba6cdf86355c8b5ba7bb5987b3d952f0e4 and 16d80298b982a44cebf792f0b889f23ac4614f25. No full tail transfer, undamped regular-part limit or exact-neutral infinitude proved. No new prime scan. Main and PR83 branch unchanged. Hypotheses are the preceding open joint affine image over the fixed eligible field L, GRH for the relevant Dedekind zeta functions, and (for the prior finite-level main term) all-level transitivity. Both branches apply, with Q'=Q-epsilon*T.

## 1. Exact Smith-type quotient counts

At a good degree-one place of L, let G=J(F_p), D=G/<P>, H=G/<P,Q'>=Z/a x Z/b, a|b, K=ab, E=b. If s|a and st|b, H surjects onto B=Z/s x Z/(st). Conversely such a quotient exists iff s|a and st|b, by the primary invariant factors. Let M_(s,t) count lattices U of Smith type (s,st) containing the two columns of A-I and both Kummer vectors u,v'. Work modulo n=st, at good p not dividing n. Finite-field Kummer identifies this with the count of such quotients of H. In particular M_(s,t)>=1 whenever the displayed divisibilities hold.

A lattice U of this type is sV for a unique lattice V of cyclic quotient order t. The number of such V is psi(t)=t prod_(ell|t)(1+1/ell): count primitive surjections onto Z/t and divide by phi(t). The permutation scheme Sur((Z/n)^2,B) x B^2 with action (lambda,z1,z2)->(lambda A^-1,z1+lambda A^-1 u,z2+lambda A^-1 v') counts M_(s,t) after dividing fixed counts by |Aut B| |B|^2. Thus normalized degree is exactly psi(t), independent of s. Each orbit field has degree polynomial in n, ramifies only at fixed bad primes and divisors of n, with log root discriminant O(log^2(2n)) as in prior notes.

The exact ambient Haar mean is
 E M_(s,t) = psi(t)/(s^8 t^4) * prod_(ell|st)(1-ell^-2)^-1 * prod_(ell|s)(1-ell^-1)^-1.
Proof: before conditioning A on invertibility, all four vector constraints in fixed U have probability [T:U]^-4=(s^2 t)^-4. At ell|s, A=I mod ell so invertibility is automatic, giving correction ((1-ell^-1)(1-ell^-2))^-1. At ell|t but ell not dividing s, U mod ell is a line; in a suitable basis A-I has image in this line, and the remaining diagonal entry is uniform, so invertibility probability is 1-ell^-1, giving correction (1-ell^-2)^-1. Multiply and sum over psi(t) lattices. Bounded Haar density transfers an upper bound (not the exact equality) to Gamma. In particular E_Gamma M_(s,t) <<_delta s^(-8+delta)t^(-3+delta). Translated v' is uniform conditional on A,u in the ambient model as before.

For t=1, M_(s,1) is the indicator of A=I,u=v'=0 mod s, i.e. complete splitting in L(J[s],[s]^-1 P,[s]^-1 Q'). This is equivalent to H admitting quotient (Z/s)^2. GRH for orbit-field zetas and normalization as in ed36b6b give, uniformly for st<=X^c, c<1,
 sum_(degree-one places X<p<=2X) M_(s,t)/N_p
 <<_delta s^(-8+delta)t^(-3+delta)/log X + psi(t) X^-1/2 log^C X.
Finite excluded primes do not matter asymptotically. No assumption of actual prime independence.

## 2. Sparse two-parameter selector theorem

Let S_X subset [X^beta,2X^beta], T_X subset [X^gamma,2X^gamma] have sizes <=X^(d_s beta+o(1)), <=X^(d_t gamma+o(1)), with 0<=d_s,d_t<=1; exponent zero permits singleton {1}. If K<=X^alpha and there exist s in S_X,t in T_X with s|a and st|b, bound K log^2(2I) by O(X^alpha log^2 X sum M_(s,t)). Provided beta+gamma<1, the resulting dyadic logarithmic moment is
 << X^(alpha-(8-d_s)beta-(3-d_t)gamma+o(1))
  + X^(alpha+d_s beta+(1+d_t)gamma-1/2+o(1)).
Here the o(1) convention follows by using arbitrarily small delta and absorbing logs. Both terms are power-saving if both displayed exponents are strictly negative. Thus the dyadic moment is summable on this sector.

Examples (all inequalities require fixed positive slack):
* s arbitrary near X^(1/16), t=1: alpha<7/16. E.g. K~X^.40, a~X^.06 with a near that scale (or take beta=.06 directly), b~X^.34 is controlled: alpha-7beta=-.02, alpha+beta-1/2=-.04. Not claimed for every K<=X^(7/16).
* s restricted to perfect k-th powers near X^(1/16), t=1: d_s=1/k, alpha<1/2-1/(16k). In particular squares permit alpha<15/32.
* s=1, t near X^(1/8) restricted to k-th powers: alpha<(3-1/k)/8. Squares permit alpha<5/16, cubes alpha<1/3; applies even to cyclic common quotients if t|K. Prime powers of fixed exponent k are a subset. Does not cover a prime K on a larger scale.
* Dense s,t: beta=0.02,gamma=0.085 gives alpha<0.31 (with strict slack). Conditions are s|a, st|b, not merely s^2 t|K.

These are new sufficient sectors; they neither replace the prior hyperbolic selector nor imply all K up to the displayed thresholds are controlled.

## 3. Stronger negative-tail removal with a logarithmic Smith cutoff

Let w_m=I_m 1_(q in mD) as before, m=lcm(1,...,floor(c log X)) with c small and m^2<=X^(eta/4). In ambient Haar, conditional on A,u and v' in sT, with U_m=(A-I)T+Zu+mT, one has
 E(w_m | A,u,v' in sT) = [T:U_m+sT] <= gcd(s,m)^2 <= s^2.
This is the exact probability of membership in U_m for a uniform element of sT, multiplied by [T:U_m]. Together with complete splitting constraints on A,u,v', this gives E_Gamma(w_m M_(s,1)) <<_delta s^(-6+delta), by bounded density. The Cartesian product of the w_m permutation scheme with the regular action for the joint s-Kummer field, normalized by the extension degree and by the usual m factor, has normalized degree m^2, independent of s. The same GRH formula yields
 sum w_m M_(s,1)/N_p << s^(-6+delta)/log X + m^2 X^-1/2 log^C X.
Take B=log log X (for sufficiently large X), and K<=X^(1/2+eta); then a<=sqrt(K)<=X^(1/4+eta/2). Any pair with a>=B contributes to the negative discrepancy Delta_-<=w_m, and is counted using s=a. Sum B<=s<=X^(1/4+eta/2):
 sum Delta_-/N_p << 1/(log X B^(5-delta)) + m^2 X^(-1/4+eta/2) log^C X.
For small fixed eta and delta<1, summable on dyadic X. The prior rank-two short-relation argument controls K>=X^(1/2+eta). Hence ALL negative discrepancy with a>=log log X is summably controlled under the same assumptions. The remaining negative large common index population is therefore nearly cyclic: a<log log X, in addition to previous restrictions. This does not remove the rough cyclic small-K cofactor population. Positive discrepancy remains unbounded in the large cyclic common-index sector.

## 4. Actual verification

Executed exact Python enumeration (no prime data): for 14 pairs (s,t), enumerated cyclic HNF lattices V of index t, rescaled U=sV modulo st, counted invertible A with columns of A-I in U, and multiplied by the two independent Kummer probabilities. All degree and Haar identities passed. Pairs: (1,1),(1,2),(1,3),(1,4),(1,6),(2,1),(2,2),(2,3),(3,2),(2,4),(3,3),(4,1),(6,1),(2,6). Means respectively 1,1/4,1/18,1/32,1/72,1/96,1/512,1/1728,1/15552,1/4096,1/78732,1/24576,1/373248,1/9216. This checks the exact local formula, not the asymptotic GRH estimate.

## 5. Remaining barrier

The principal positive obstruction persists for a=1, K=I=ell a large prime and q=0. There is then no useful smaller common quotient; neither Smith-type selection nor sparse composite-level selection applies. The common index weighted count for ell near X^beta has GRH error of order X^(3beta-1/2+o(1)) with existing schemes, so beta>1/6 is still out of reach for the full positive weight. The negative rough cyclic factor window from the preceding note likewise remains. No proof that exceptional signed remainder converges and no claim that literature resolves it.