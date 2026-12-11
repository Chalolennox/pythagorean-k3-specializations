# Leading coefficient at z=1: weighted bounded-cofactor reduction and noncyclic prime-Smith localization

AI-derived, independent review pending. Continues a527ce7, bc517f3, 93cd25a, and frontier audit 1aaafbe. Checked KUMMER_JOINT_SUPPORT_BOUNDED_COFACTOR_REDUCTION_2026-12-02 (unweighted support), LOGARITHMIC_BOUNDARIES, VALUATION_ENDPOINT_SIEVE, COMMON_INDEX_QUOTIENT_SELECTION_LOG_MOMENT, and prior Smith/positive-regrouping notes. New actual arithmetic weighted reduction for the weaker leading coefficient (not finite regular part): on small-A retained sector the bounded-cofactor reduction now controls actual positive weights via a bounded 3/2 moment, not just density; an exact equivalence with zero harmonic density of fixed-cofactor rough support is obtained. Large-A weighted tail localizes, up to summable errors, to a prime near quarter-power times a small cofactor with B/A bounded as below. Neither retained sector proved negligible. No new generic power cutoff, no finite C(1), no undamped transfer, no Problem H conclusion. No new numerical scan or computational test needed for inequalities. Main and PR83 untouched.

## 1. Setup and goal

Use notation of a527ce7: D=J(F_p)/<P>=C_a x C_b, H=D/<q>=C_A x C_B, A|B, K=AB; h=max{e|b:q in eD}, A|h|B. Work over fixed eligible field L, good degree-one primes, counting with previous half normalization (two b-coordinate choices in eligibility field; here b denotes quotient exponent). Denote M_X(F)=(1/2)sum_(eligible places X<p<=2X) F/N_p. Fixed bounded multiplicities immaterial for upper bounds. Let Z=X^(1/5), and
 T=sum_(e|h,e>Z) gcd(e,A) phi(b/e)/(b/e).
Then 0<=T<=A tau(B). Positive regrouping theorem gives E_1(2X)-E_1(X)=(1/2)int_X^2X dt/(t log t)+M_X(T)+O(X^-c). Under same Dedekind GRH and all-level mean input, leading E_1(X)~(1/2)loglog X iff sum_(j<=J) M_(2^j)(T)=o(log J). This is weaker than absolute tail summability. Because T>=0, it suffices and is necessary that each retained disjoint positive population has o(log J) cumulative mass.

Use old joint quotient permutation counts N_d^(2)>=1_(d|K), with M_X(N_d^(2)) <<_eps d^(-3+eps)/log X + sigma_1(d) X^-1/2 log^C X. Also rank-one analogue mean O(d^-2+eps), and prime-level mean O(l^-2). Normalized degree-one complete split estimate M_X(1_(s|A)) << s^(-8+eps)/log X + X^-1/2 log^C X. For smaller invariant g of J(F_p), same with s^-4+eps from linear splitting. Rank-two height count M_X(1_(K>=V)) << X/(V² log X). CM polynomial estimate M_X(1_(A>=V)), also for g, << X^1/2 V^-3 log(2+X/V²)/log X for V>2. All as previous notes; no claim GRH alone proves omitted estimates. Use divisor bounds tau(B)<<_eps X^eps and sigma_1(d)<<_eps d^(1+eps), arbitrarily small eps fixed separately. The rest is arithmetic consequences.

## 2. Small-A sector: weighted reduction

For concreteness use A<=X^(1/1000), W=X^(6/25)=X^.24, V0=X^(1/100)=X^.01. Remove, with summable M_X(T), the following three events:
(i) K>X^.51: rank-two height times A tau(B) gives O(X^(-.019+eps)/log X).
(ii) some d|B in [V0,W]: use d|K, sum N_d^(2) and multiply by X^(.001+eps). Main O(X^(.001-.02+O(eps))/log X), error O(X^(.001-.02+O(eps)) log^C X). Strict power saving.
(iii) g>=W: split g at X^.25, use complete linear split bound summed over actual integers s=g in [W,X^.25], giving M_X <=O(W^(-3+eps)/log X+X^(-1/4)log^C X); above X^.25 use CM budget giving O(X^(-1/4)). Multiply by X^(.001+eps) for summable T. This ensures every large prime l>W sees cyclic l-primary part of J(F_p), hence of D; eliminates noncyclic D_l even if common H_l cyclic. No need to assert cyclicity at small factors.

On retained small-A pairs, write B=s r with s supported on primes <=W. If s>=V0, either one prime lies in [V0,W], or greedily multiply smaller primes with multiplicity until reaching V0, obtaining divisor in [V0,V0²] subset [V0,W] for large X. Contradiction. Thus s<V0. A divides s as A<=X^.001<W. All prime factors of r exceed W and r<=K<=X^.51, hence r=1,l,l1*l2 including equality, since W³>X^.51. Define c=A*s<X^.011, so K=c*r, and c|K. As h|B,
 T<=A tau(B)<=4 A tau(s)<=4 A s=4c.
If r=1 then h<=s<X^.01<Z and T=0. For r>1, take any prime l|r; the l-primary part of D is cyclic by (iii), so l|B iff l|h (in fact v_l(h)=v_l(B)). Thus l|h and l>W>Z, and gcd(l,A)=1. In particular T>=phi(b/l)/(b/l).

New weighted cofactor moment on this retained sector: for 1<u<2 (take u=3/2), since c is an actual divisor of K, and c<X^.011,
 M_X(c^u 1_retained) <= sum_(d<=X^.011) d^u M_X(N_d^(2))
 <<_u 1/log X + X^(-1/2+.011(u+2+eps)) log^C X.
Choose eps small enough that u<2-eps and power negative. The bound holds without conditioning Chebotarev on the retained event (positive majorization only). Therefore for each fixed R>=1,
 M_X(T 1_retained,c>R) << R^(-1/2)/log X + O(X^-c0)
 for u=3/2. Uniform constant independent of R, with fixed exponent slack. Summing dyadic X<=2^J yields O(R^-1/2 log J +1). This upgrades unweighted bounded-cofactor result to actual positive weights. No full moment of K asserted.

## 3. Exact leading-coefficient criterion on small A

For each fixed R define H_R(J)=sum_(j<=J) M_(2^j)(1_retained,c<=R,r>1). Then small-A positive tail cumulative mass o(log J) iff H_R(J)=o(log J) for EVERY fixed R. Sufficient by T<=4R on bounded cofactor, zero if r=1, discarded populations summable, and section2 weighted tail O(R^-1/2 log J+1); take J->infty then R->infty.

Necessity requires checking Euler factor lower bound; do not assume phi(b/l)/(b/l) bounded below universally. For fixed integer M>=2 let V(p)=sum_(qprime|b,qprime>M) 1/qprime. Since b|I, for M<qprime<=X^.1 use rank-one quotient count and GRH:
 M_X(V_small) << (sum_(qprime>M) qprime^-3)/log X + X^(-.4) log^C X
 << M^-2/log X+power saving. For qprime>X^.1 there are at most 11 such prime factors of b<=3X eventually, so pointwise contribution O(X^-.1) and weighted sum power-saving. Thus M_X(1_(V>1/2)) <=2M_X(V) << M^-2/log X+power saving. If V<=1/2, product over qprime>M of (1-1/qprime)>=1-V>=1/2, and
 phi(b/l)/(b/l) >= (1/2) prod_(qprime<=M)(1-1/qprime)=c_M>0.
On retained r>1, section2 gives T>=c_M on that event. For fixed R, H_R(J)<=c_M^-1 sum_(j<=J) M_(2^j)(T 1_small-A)+O(M^-2 log J+1). If small-A tail o(log J), first let J->infty then M->infty; limsup H_R/log J=0. No independence or uniform lower bound for all b. This makes small-A leading coefficient equivalent to the harmonic-density version of isolated joint support with fixed c, not the stronger full natural-density theorem and not the rank-one index problem. Existing fixed-cofactor joint support window remains open. Can take R fixed integer and finite union over c<=R; no uniform claim as R grows with X.

## 4. Large-A sector: new weighted localization to near-quarter prime Smith invariant

On A>X^.001, remove A<=X^.24 via sum over actual s=A, GRH complete splitting, weighted by s X^eps:
 M_X(T 1_(X^.001<A<=X^.24)) << X^eps [sum_(s>X^.001) s^(-7+eps)/log X+X^-1/2 X^.48 log^C X],
power-saving. Remove A>=X^.26 via CM tail, dyadic integration weighted by A and X^eps: O(X^(.5-2*.26+eps))=power saving. Thus only X^.24<A<X^.26 need be considered in large-A sector.

If A has any divisor d in [X^.05,X^.23], use complete splitting at d, multiply union bound by X^(.26+eps):
 main O(X^(.26-.35+O(eps))/log X), error O(X^(.26+.23-.5+eps)log^C X), both power saving. Outside this set every prime factor of A is either <X^.05 or >X^.23, and the full part supported on primes <X^.05 is <X^.05 by greedy crossing and X^.10<X^.23. Since A>X^.24, there is at least one large factor; since A<X^.26 and 2*.23>.26 there is precisely one, with multiplicity one. Hence
 A=s*l, l prime, X^.23<l<X^.26, s<X^.03 (from A/l).
Finally if B/A>X^(.155)=X^(1/8+.03), then K=A²(B/A)>X^.635. Rank-two height weighted by X^(.26+eps) gives O(X^(.26+1-2*.635+eps)/log X)=power saving. So B/A<=X^.155 on remaining large-A weighted positive tail.

More general replace .24,.26 by 1/4-delta,1/4+delta for any fixed sufficiently small delta>0 (e.g. delta<.02), keep lower A threshold .001 or reduce it if needed; use divisor interval [X^.05,X^(1/4-2delta)], whose main exponent (1/4+delta)-7*.05<0 and error exponent -delta. Greedy crossing valid .10<1/4-2delta. Then A=s*l with X^(1/4-2delta)<l<X^(1/4+delta), s<X^(3delta), B/A<=X^(1/8+3delta), since height weighted exponent (1/4+delta)+1-2*(1/2-2delta+1/8+3delta)=-delta. Arbitrarily small fixed eps absorbed in strict margins. This is an actual weighted exclusion of composite large Smith invariant except small cofactor, not just a statement that noncyclic reductions have density zero. No estimate eliminating prime near quarter in this large-A weighted sector. GRH and CM meet at that scale. The pure A=l, B=l case is still possible algebraically; T has contribution l*phi(b/l)/(b/l). No claim of existence or density of this actual prime population.

## 5. Summary and limitations

Under prior GRH, leading E_1 coefficient 1/2 iff both (i) all fixed-R H_R(J)=o(log J) of section3, and (ii) sum M_X(T) over section4 retained large-A sector=o(log J). All discarded masses are summable. The two sectors are disjoint by A threshold. This differs from prior unweighted bounded-cofactor joint support: weighted cofactor tightness proved, and large-A weighted residual explicitly isolated using the class-polynomial budget. Generic isolated cyclic prime q in quarter-to-half window and critical noncyclic near-quarter prime Smith sector remain open. The latter cannot be thrown away just because its prime density tends to zero: its weight can be of size X^1/4. Weaker leading coefficient does not automatically follow from GRH. Even if proved at z=1, it does not transfer to z=0 without another uniform estimate. No new numerical tests claimed, no external source beyond previously archived input invoked, independent mathematical review pending.