# Superseded PCC closure attempt and retained conditional error implication (2026-12-02)

Status: WITHDRAWN PCC CLOSURE CLAIM; the intermediate odd-prime support window remains OPEN. The literal uniform strong PCC premise is inconsistent, not a viable conjectural package. The algebraic counts and conditional implication from a separately assumed uniform family error bound are retained. Independent Claude review (AI, not human peer review): [Addendum 53 review](https://github.com/Chalolennox/pythagorean-k3-specializations/pull/83#issuecomment-7356565585).

> **Status update (AI edit by Claude, a language model, 2 Dec 2026 evening; no human review; the original text below is kept, except that the Disposition line at the end is struck through).** The conditional theorem in this note is **vacuous as stated**. It assumes PCC(chi; chi(1), chi(1)^-1, 1) (that is, m_chi = n, c_chi = 1/n, r = 1) with implied constants uniform as q varies. `KUMMER_PCC_UNIFORMITY_OBSTRUCTION_2026-12-02.md` (Certificate 1) shows that this specialisation cannot hold uniformly in chi: at y = 0 the pair-correlation sum is at least N_chi(T), which forces n to be bounded. `KUMMER_PCC_FREQUENCY_LEAKAGE_AND_AVERAGED_ZERO_CRITERION_2026-12-02.md` strengthens this to nonzero frequencies and to the actual critical frequency. Consequently the odd-prime support window X^(1/4)/(log X)^delta < q < sqrt(X)(log X)^delta is **not** currently established by the published PCC package used here. What remains from this note: (i) the counting (small-q and large-q arithmetic, the reduction from the two-branch problem to joint support, the formula |C_q| = q^5 - q^3 - q, which I rechecked); (ii) the implication "uniform bound on the family error, in the form sqrt(x/q) log^C, implies the window", which is valid but whose hypothesis is no longer attached to a published conjecture; (iii) the narrower alternatives (signed block bound; (M_log)), which are open. See `KUMMER_DEPENDENCY_MAP_AND_REVIEW_CHECKLIST_2026-12-02.md` section 7.

## Setting and algebraic inputs

J: y^2=x^3-2x^2+2x, P=(1,1), T=(0,0), h=x^6-6x^5-15x^4+100x^3-189x^2+162x-54. For each of the finitely many eligible geometric candidate points U choose a fixed field F containing its coordinates and the eligibility square root. Every eligible rational reduction outside a fixed finite bad set is represented by a degree-one prime of one of these fields. Write R_p=[J(F_p):<P,U>] for that candidate. Use the archived independence modulo torsion of P,U and assume the full affine image over F for all sufficiently large odd primes q:
G_q=(V+V) semidirect GL_2(F_q), V=F_q^2.
These algebraic premises are those of KUMMER_CANDIDATE_INDEPENDENCE and KUMMER_JOINT_CONDUCTOR_PROJECTIVE, not independently recertified here. Finite exceptional q can be absorbed in L.

For q != p, the obstruction q|R_p is equivalent to the matrix with columns (g-I,a,b) having rank <2; this follows from the Kummer description of reduction modulo q. For rank(g-I)=1, both a,b must lie in its image. For g=I, a,b must be dependent. The conjugacy-invariant obstruction set C_q thus has
|G_q|=q^4(q^2-1)(q^2-q),
|C_q|=q^2(q^3-2q-1)+(q^3+q^2-q)=q^5-q^3-q.
Indeed there are (q-2)q(q+1)+(q^2-1)=q^3-2q-1 rank-one linear elements, by the split distinct-eigenvalue and nontrivial unipotent cases. The count of dependent pairs is q^2+(q^2-1)q.

## Conjugacy class count

For each GL2 conjugacy class represented by g, affine classes over it are centralizer orbits on (V+V)/(g-I)(V+V). There are q^2-q-1 linear classes with no eigenvalue 1, giving one orbit each. There are q-2 classes diag(1,lambda), lambda !=0,1, and one nontrivial unipotent class. Their cokernel is two scalar coordinates and the centralizer acts by all nonzero scalars, giving 1+(q^2-1)/(q-1)=q+2 orbits each. For g=I, GL2 acts on pairs of vectors: zero pair, q+1 rank-one orbits indexed by projective coefficient ratios, and one rank-two orbit, hence q+3. Thus
k(G_q)=q^2-q-1+(q-1)(q+2)+q+3=2q^2+q.
No numerical group replay is claimed.

## Historical analytic assumption (inconsistent in the required uniform form)

M. Ram Murty, V. Kumar Murty, Peng-Jie Wong, The Chebotarev density theorem and the pair correlation conjecture, J. Ramanujan Math. Soc. 33 (2018), 399–426, https://www-math.nsysu.edu.tw/~pjwong/stuff/PCC-JRMS.pdf . Theorem 5.1, p.411 (original PDF inspected) gives a weighted Chebyshev class mean-square bound. Assume GRH, Artin holomorphy and PCC(chi; chi(1), chi(1)^(-1), 1) in their notation for all irreducible Artin characters of these Galois extensions, with the required uniform implied constants as q varies. Theorem 5.1 then gives
sum over conjugacy classes D of |psi_D(x)-|D|x/|G||^2/|D| <<_F x log^2(x) log^2(Mx) k(G)/|G|.
For a union C use Cauchy-Schwarz with weights |D| to get
|psi_C(x)-|C|x/|G|| <<_F sqrt(x |C| k(G)/|G|) log(x) log(Mx).
This applies to the union directly, not by summing Corollary 5.2 errors class by class. M is the paper's ramification-degree parameter. Since the Kummer extension is unramified outside q and a fixed set, and has polynomial degree in q, log M=O_F(log(2q)) (finite etale multiplication over good reduction).

For C_q this yields O_F(sqrt(x/q) log^C(xq)), compared to ordinary PCC Theorem 1.1 which gives O_F(q sqrt(x) log^C(xq)) and does not improve the archived monomial cutoff. This is a historical formal substitution, not a viable uniform assumption: the later obstruction certificates rule it out in its literal stated range. The displayed family error can instead be posited separately as an unproved sufficient arithmetic hypothesis; no published PCC theorem establishes it here.

## Retained conditional implication from the separately assumed family error bound

Let X<p<=2X, L<q<=Y=X^(3/5). Each rational witness lifts to a degree-one prime of a fixed candidate field; count all such prime ideals, allowing extra higher-degree primes and powers in the nonnegative Chebyshev sum. Divide by log X. Fixed bad primes are irrelevant; q=p cannot occur in this small-q range. Summing gives
# small-q witnesses << X/(L^2 log X) + sqrt(XY) log^C X,
using sum_{q>L} q^-3 << L^-2 and sum_{q<=Y} q^-1/2 << sqrt(Y), even over all integers.

For q>Y, R_p>Y and #<P,U> << X/Y by Hasse. Independence of the two points gives the standard rank-two height argument: a box of side O(sqrt(X/Y)) contains more distinct characteristic-zero points than the reduced subgroup, so a nonzero relation of that size reduces to O. There are O(X/Y) possible vectors and each denominator norm has logarithm O_F(X/Y) by quadratic height. Each prime counted contributes at least log X. Hence the number of large-q witnesses is O_F(X^2/(Y^2 log X)). This also covers q=p without a Kummer claim.

Combining, and taking the finite union over candidate fields,
# {X<p<=2X : some eligible U and some q>L with q|R_p}
<< X/(L^2 log X) + X^(4/5) log^C X.
Summation over dyadic intervals and the prime number theorem give lim_{L->infty} limsup_{x->infty} (# witnesses p<=x)/pi(x)=0.

For actual accessibility on either branch, H_p=<P,T>, I_p^*=[J(F_p):H_p], and U in H_p. The indices of <P,U> and H_p differ by at most 2, so their odd prime support is identical. Thus the stronger joint support result implies the actual two-branch support result, without assuming I_p^*=q or 2q. This would close the entire odd-prime support window if the separately assumed uniform family error estimate were established. It is not a closure under the withdrawn PCC premise.

## Narrow alternative to the full analytic package

The archived covector majorant is F_q=Theta_00/[q^2(q-1)] + q^-2 sum_{xi in P^1(F_q)} Theta_xi. Its Haar mean is 1/[q^2(q-1)] for full affine image. The nonzero projective characters are monomial; their L-functions equal zeta_{F(D)}/zeta_F for qD=uP+vU. Thus a direct estimate for these characters needs no general Artin holomorphy assumption. The degrees and log discriminants are O_F(q^2) and O_F(q^2 log q).

One alternative sufficient assumption, NOT asserted to follow from ordinary PCC or GRH, is the following one-sided signed block error estimate for centered prime sums with a fixed nonnegative smooth weight supported in [1/2,3] and >=1 on [1,2] (Chebyshev log weights):
sum_{Q<q<=2Q} q^-2 sum_xi E_{q,xi}(X) << sqrt(X) Q^(1-delta) log^C X
for some fixed 0<delta<1, uniformly up to Q<=X^(1/2+epsilon), with epsilon>0 sufficiently small that (1/2+epsilon)(1-delta)<1/2. Use Dedekind GRH for these fields and the zero direction; its normalized per-q error is O(sqrt(X)/q times log^C X), by the archived degree estimate. The Haar mean is summable; the dyadic signed errors sum to o(X), and the rank-two height tail above X^(1/2+epsilon) is o(X/log X). Smoothing is harmless for the nonnegative majorant. Small primes are handled by the same estimates or fixed-level Chebotarev. This assumption requires cancellation only for the specific family and is consistent with the formal diagonal zero heuristic in the projective-zero-correlation note; that heuristic does not establish it.

A pointwise projective second moment sum_xi |E_q,xi|^2 << X q^(3-eta) log^C X, eta>0, would also suffice by Cauchy-Schwarz, but demands a power saving even over the naive diagonal scale X q^3. It is not claimed to be more plausible or logically implied by strong PCC. Prefer the signed block hypothesis if seeking a weaker analytic route. Neither alternative has been proved.

## Disposition

**[Superseded, see the status update at the top.]** ~~Mark intermediate odd-prime SUPPORT window conditionally closed under the explicit published strong PCC package.~~ The window is open; the implication from a uniform family error bound to the window is the only part retained. Park GRH-only closure until new input. No assertion of unconditional support, bounded-index tightness at prime powers, weighted uniform integrability, global parity or Problem H. No code execution claimed; proof and source checked, independent human review pending.
