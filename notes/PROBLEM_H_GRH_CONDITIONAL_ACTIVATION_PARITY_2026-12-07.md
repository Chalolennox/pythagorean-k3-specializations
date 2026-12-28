# Conditional activation sieve for arbitrary overlapping rough periods (2026-12-07)

**Correction (2026-12-07): the selected sectors in Sections 2 and 6 are eventually EMPTY.** Since Q_p has at most two cyclic generators, exp Q_p<=p^delta implies I_p<=p^(2delta), hence r_p>>p^(1-2delta) by Hasse. But r_p<=RV, p>=V^C, C(1/2-3delta)>5, and R=V^o(1) for both choices. These are incompatible for all sufficiently large N. The composite aligned bound in Section 1 and the conditional-moment calculation are retained as formal estimates only; the claimed nontrivial arithmetic extension is withdrawn. See PROBLEM_H_GRH_SMOOTH_ORDER_PART_REDUCTION_2026-12-07.md for the nonvacuous replacement and precise residual range. Independent review pending.


AI-authored proof given, independent human review pending. Continues PROBLEM_H_GRH_COMPOSITE_ROUGH_SUPPORT_DELETION, PROBLEM_H_GRH_JOINT_PRIMARY_QUOTIENT_SIEVE and PROBLEM_H_OVERLAPPING_ROUGH_BLOCK_PARITY_EXTENSION. Uses archived rank-two affine adelic openness, target independence, uniform Dedekind-zeta GRH prime-ideal bound, fixed-depth hybrid local/height inputs. No new external source verified or numerical execution. The proposed arithmetic sector is eventually empty. Only the formal estimates are retained. Neither H_pi nor H follows.

## 1. Aligned estimate for arbitrary composite rough levels

Write r_p=ord(P mod p), Q_p=J(F_p)/<P>, I_p=|Q_p|. Accessible means some signed rational geometric sextic target A lies in <P>. For b>=1 and an integer a call p aligned accessible if for some such A, b|r_p and A-[a]P belongs to bJ(F_p). Let c_m(Q_p) count surjections Q_p->Z/m. In Z<p<=2Z outside the fixed bad set, take b,m<Z, so p does not divide bm.

Use exactly the joint tuples from PROBLEM_H_GRH_JOINT_PRIMARY_QUOTIENT_SIEVE, with arbitrary b replacing its 599-power q:
(A,T_b,V_b,f_m,[V_P]_f,[V_A]_f),
where T_b exact order b, [b]V_b=A-[a]P, f_m:J[m]->Z/m primitive, [m]V_P=P,[m]V_A=A, and the last two coordinates are cosets modulo ker f_m. Cardinality O(b^4 m^4). The full affine orbit bound is gcd(b,m)^2: apply the previous local vector/covector common-level pairing calculation at each prime, multiply via CRT to get at most gcd(b,m) linear orbits; for fixed torsion and covector data the translations act on the vector and two scalar coordinates with sole compatibility f_g(w)=t-a s mod g, g=gcd(b,m), giving index g. This suffices independently at each primary component, hence no extra per-prime constant. The archived fixed-index joint affine adelic image multiplies orbit count by at most its fixed index, uniformly in a,b,m. Sum over the fixed target collection. Total degrees O(b^4 m^4), log discriminant sum O(b^4 m^4 log²(2bm)), since ramification is contained in the fixed bad set and primes dividing bm, by the archived different estimate. The variable shift a introduces no new ramification by the proper good elliptic model.

At an aligned accessible p there are at least phi(b) rational T_b and b rational V_b in a nonempty division fibre, because b|r_p. For the same A, each character supplies m² rational scalar fibre pairs by the previous finite-field Kummer argument. Thus at least b phi(b) m² c_m fixed tuples. Counting degree-one prime ideals by all prime ideals and using the archived uniform GRH prime-ideal bound gives
 sum_(p~Z,aligned accessible) c_m(Q_p)
 << gcd(b,m)^2 Z/(b phi(b) m² log Z)
    + (b³/phi(b)) m² sqrt Z log²(2bmZ).
For arbitrary b, the Euler product satisfies
 sum_(m>=1) gcd(b,m)^2/m² <= zeta(2) tau(b).
Indeed for ell^e||b, the local sum divided by the zeta(2) local factor is (e+1)-e/ell²<=e+1, by summing separately j<=e and j>e. Fix 0<delta<1/6, sigma=1/2-3delta. Sum m<=(2Z)^delta to bound full I_p on exp Q_p<=p^delta, divide by Z, and obtain
 sum_(p~Z,aligned accessible,exp Q_p<=p^delta) I_p/p
 << tau(b)/(b phi(b) log Z)+(b³/phi(b))Z^-sigma log²(2bZ).
As in the composite rough-support note, if b<=V<=Y, all prime bases >T=floor(c log N), Y=N log N/(q log log N) for fixed q, then b/phi(b) is uniformly bounded, since log(b/phi(b))<=2 log b/(T log T). Thus when b<Z the last display simplifies to
 << tau(b)/(b² log Z)+b² Z^-sigma log² Z.
This is uniform in the prescribed a, an upper bound, not a parity correlation estimate.

## 2. Withdrawn application — Entire arithmetic sector and parameters

Use the fixed-depth hybrid of the earlier notes, q=599^h fixed sufficiently large (chosen after the uniform pair count), T=floor(c log N), M_0=q*product_(ell<=T,ell!=599) ell^floor(C0 log T/log ell) for fixed C0>=4, coarse modulus M'=M/599² and fine modulus M<=sqrt N as in the fixed-depth proof; choose c sufficiently small. Put g_N=log log N, Y=N log N/(q g_N), U=sqrt Y. Keep all frozen ordinary factors r_p|M_0 and usual rare factors p<=Y or r_p<=U.

Select ALL accessible ordinary factors p satisfying
 V^C <= p <= Y, exp Q_p<=p^delta,
 r_p=r_0 d, r_0|M_0, 1<=r_0<=R, 1<d<=V,
 every prime base of d greater than T.
The factorization into small-base r_0 and rough d is unique. No squarefree assumption. Group by exact residual period d, forming one sign G_d for each nonempty group. There are at most V groups; their support sizes and overlaps are unrestricted. Each G_d is a function mod d after fixing the coarse class. Set X_d=1[G_d=-1]. We prove the enlarged hybrid has >=c_*N disjoint opposite-sign pairs for sufficiently large N, conditional on GRH, with no additional graph hypothesis, provided either of the following parameter choices:
 (A) V=exp(log N/g_N²), R=g_N;
 (B) V=exp((log N)^a0), R=(log N)^gamma, fixed 0<a0<1, gamma>=0, a0+gamma<1.
Take C fixed with C sigma>5 in either case. Then V grows faster than any fixed power of log N, V^C<Y eventually, and the selected prime range is nonempty as an interval (no assertion on actual count of selected primes). One can select any subset of this sector as well, with identical uniform bounds. The symbol C here is unrelated to the exceptional masks and to C0.

## 3. Withdrawn application — Conditional activation mass

Fix a coarse class a_0 mod M'. Averaging over all coarse classes, the uniform rough-CRT expectation of sum_d X_d is <=sum_(selected p)12/r_p by exact CRT and the union bound inside each group. Hasse and the previous weighted accessible quotient GRH estimate imply the latter sum is O(g_N), by dyadic summation over p>=V^C up to Y. The constants are independent of fixed q for all sufficiently large N. As in the previous matching proofs, restrict to seed n=9 mod306, n=1 mod10, n=alpha mod q, remove small-prime shallow rare ambiguity, and apply Markov to retain a fixed positive relative fraction of the seed coarse classes on which sum E X_d<=K_q g_N, for a sufficiently large fixed K_q. This survival fraction is bounded below independently of q; K_q may depend on q. The two fine types v_599(n-alpha)=h or h+1 have the previous fixed fractions d0,d1 and opposite distinguished rare signs.

On any retained coarse class, condition on arbitrary exact residues of a union of rough coordinates of total modulus D which is the lcm of at most J+1 moduli <=V. Here J=ceil(C_q g_N), with fixed C_q later chosen sufficiently large. Such D may include the moduli p of intermediate rare avoidance factors T<p<=T³ (which are <=V eventually). It is coprime to M and M'. Conditional on n mod D, the remaining coordinates have their uniform CRT law, including lifts if D does not contain the full power of a coordinate. This conditioning is legitimate even when D is enormous. For a remaining ordinary block with period d put b=gcd(d,D), so its conditional residue ranges uniformly over the d/b compatible classes.

If b=1 its expected activation is unchanged by conditioning; their total is at most K_q g_N. If b>1, a negative block implies a negative constituent V_p for some p in the group. Its probability after conditioning on coarse and D residues is <=12 b/d=12 r_0 b/r_p<=12 R b/r_p, and it is zero unless there is a compatible hit class. Such a hit class h_p mod r_p satisfies h_p=a mod b for the assigned residue a mod b. The rational target at that hit equals [h_p]P, so A-[a]P=[h_p-a]P belongs to bJ(F_p); also b|r_p. This is exactly the necessary aligned condition of section 1. Hasse gives 1/r_p<<I_p/p. Summing constituent probabilities over all groups with gcd(d,D)=b, then enlarging to all aligned accessible primes in the selected prime range, bounds their total conditional expected activation by
 << R b sum_(V^C<=p<=Y,aligned accessible at b,a,exp Q_p<=p^delta) I_p/p
 << R g_N tau(b)/b + R b³ V^(-C sigma) (log V)^2.
The final bound uses dyadic summation of section 1, with harmonic sum of reciprocal log bands O(g_N), and a geometric tail starting at V^C up to fixed dyadic constants. All b<=V and p>=V^C, so the level and prime exclusions in section 1 hold. No independence of arithmetic prime events.

Sum this bound over b>1 dividing D with b<=V. The main sum is bounded using
 sum_(b|D,b>1) tau(b)/b <= product_(ell|D)(1+O(1/ell))-1
 << log D/(T log T)
when log D/(T log T)=o(1). In fact the local full power sum is <=(1-ell^-1)^-2=1+O(1/ell), all ell>T, omega(D)<=log D/log T, and log D<=(J+1)log V. The error sum over b<=V of b³ is O(V^4). Thus the conditional activation mass of all overlapping remaining ordinary blocks is
 << R g_N (J+1)log V/(T log T) + R V^(4-C sigma) (log V)^2.
For choice (A) this is O_q(1)+o(1), since R=g_N, J=O_q(g_N), log V=log N/g_N² and T log T asymp log N*g_N. For choice (B) it is O_q(g_N (log N)^(a0+gamma-1))+o(1)=o(1). In both cases it is o(g_N) for each fixed C_q. Consequently for sufficiently large N the total conditional expected activation of unused ordinary blocks is <=(K_q+1)g_N, uniformly over all assigned residues, chosen supports and prefix of at most J+1 moduli. The choice of C_q is not circular: the overlap estimate is o(g_N) for ANY fixed C_q, so can choose the degree multiplier using only K_q+1 and let N grow afterward.

This is a genuine conditional mass bound, not a bound on the degree of the dependency graph. It allows unbounded read degree and many distinct periods. It uses the arithmetic alignment of the actual sextic hits to obtain the uniform estimate over the shared residue.

## 4. Formal estimate only — factorial moments with avoidance, without independence of the blocks

In a retained coarse class, the ordinary product is prod_d(1-2X_d). Let Z_l be the intermediate rare avoidance forbidden indicator on n mod l for each prime T<l<=T³ (at most twelve forbidden residues, ignoring order congruence as before), and let U_0=prod_l(1-Z_l). These Z_l are independent in the uniform rough CRT model because they use different prime coordinates; their sum of means <=C_A for an absolute constant, and E U_0>=rho>0 uniformly. No independence between Z_l and the ordinary blocks is assumed.

For any fixed assignment of the residues of t avoidance coordinates and any ordered prefix of s distinct ordinary blocks, condition on exact residues of the assigned moduli; this fixes all prefix indicators. The remaining total conditional expected X_d is <=K g_N, K=K_q+1, if t+s<=J+1. Iterating this bound gives for every t+s<=J+1, conditional on ANY t avoidance coordinate assignment,
 sum_(distinct ordinary unordered subsets of size s) E(prod X_d | assignment) <=(K g_N)^s/s!.
Proof: sum over ordered distinct tuples, condition on the exact residues of the preceding tuple, and bound the sum over possible next blocks by the uniform conditional activation bound. Induct, then divide by s!. No ordinary independence, maximum overlap or support size needed. Multiplying by prod of the t chosen avoidance indicators and averaging, then summing over avoidance subsets, gives mixed moments bounded by (K g_N)^s/s! times C_A^t/t!, by independence of the avoidance coordinates only.

For the signed avoidance product U_0 prod_d(1-2X_d), write all factors as 1+w_i, where w_i=-2X_d or -Z_l. Taylor-expand prod_i(1+t w_i) through degree J at zero and set t=1. The absolute remainder is bounded pointwise by e_(J+1)(|w_i|), since |1+t w_i|<=1 for 0<=t<=1. Its uniform CRT expectation, using the mixed moment bound and the binomial identity, is at most
 (2K g_N+C_A)^(J+1)/(J+1)!.
Take C_q sufficiently large in J=ceil(C_q g_N); the factorial lower bound j!>=(j/e)^j yields o(1). The avoidance-only expansion has the same conclusion. This proves the needed remainder with no bound on read degree or count of simultaneously correlated blocks other than their arithmetic conditional mass.

## 5. Withdrawn application — Transfer to integer progressions and match

For a fine class mod M inside a retained coarse class, its actual progression length L=N/M+O(1)>>sqrt N, step coprime to all block and avoidance moduli. Any monomial of degree j<=J+1 (including in the absolute remainder) has period bounded by the product of its constituent moduli and magnitude <=2^j. Its empirical mean discrepancy is <=2^(j+1) product of moduli/L. There are at most floor(V) ordinary blocks by exact period and <=T³ avoidance blocks; sum of all moduli O(V²) for large N. Total discrepancy for degrees through J+1 is bounded by exp(O(J log V+log(2J)))/L=o(1), since J log V=o(log N) in both choices (A),(B). The fine-class averages of U_0 and U_0 prod G_d therefore agree with their uniform CRT means up to o(1) uniformly. The means depend on the coarse class but not on the fine 599 digit type, and E U_0>=rho. Match equal added signs surviving avoidance across the two types within each retained coarse class. The minimum counts for each sign give at least (d1 rho-o(1))*N/M' disjoint pairs per such class, as in the earlier proofs. Frozen signs and shallow small rare signs agree; R_599 reverses. This gives >=c0 N/q disjoint hybrid reversals before deletion of the remaining included rare interference, with c0>0 independent of q and the selected sector, since the Markov survival fraction and avoidance product lower bound were uniform. The fixed-depth rare estimates O(N/(q log q))+o(N/q) apply to arbitrary disjoint matching; choose q sufficiently large relative to c0, then N sufficiently large. The remaining pairs number >=c_*N, for fixed c_*>0.

## 6. Withdrawn application — Scope

Example delta=1/12 gives sigma=1/4; C=24 works. Choice (A) then includes the entire shallow-primary moderate-exponent sector with r_0<=log log N, d<=exp(log N/(log log N)^2), p>=exp(24 log N/(log log N)^2) and p<=Y. Choice (B) with a0=1/2,gamma=1/4 permits r_0<=(log N)^(1/4), d<=exp(sqrt(log N)), p>=exp(24 sqrt(log N)). Both allow arbitrary prime powers, arbitrary numbers of shared coordinates, arbitrary numbers of distinct residual periods up to V, and widely separated rough factors. This is not a claim that these sectors exhaust the actual population or that they have positive density of prime incidence. Other shallow-primary ordinary factors with larger frozen part, larger residual moduli, smaller p outside the new range, large quotient exponent, deep-primary factors and p>Y remain unresolved (some separate subclasses covered by earlier notes). The far rare tail remains open. The full W factorization and oriented-pair criterion are unchanged; the matching is not a common shift. No estimate of favorable residual orientation, no solution of H_pi or H. No numerical execution or new external verification. Main, canonical paper and PR83 unchanged.
