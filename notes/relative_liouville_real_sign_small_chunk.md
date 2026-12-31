# Real EDS sign mechanism: arbitrarily small paired threshold on two explicit subprogressions

2026-12-17. Proof given, AI-derived, independent review pending. Inspected PR93 head e55ec0d4a659887dce3095330566dd6afc59b49d, folded_paired_small_chunk_covariance.md, isogenous_sextic_cyclotomic_norm_reciprocity.md, ordinary_primitive_isogeny_liouville_reduction.md, split_ordinary_beta_dyadic_reciprocity.md. New exact real-sign factorization and an arbitrarily small (gap-dependent) sufficient agreement threshold. No estimate of the actual corrected Liouville correlation, no Problem H closure. Main and PR83 untouched.

## 1. Isolate a known irrational sign factor

Use S=Lambda2 Lambda3, Q the full ordinary coordinate product, N=|F| and P0=U V H0 the positive 6-free coordinate polynomial from the cited reciprocity note. That note proves
    SQ = lambda(N P0) * (69/N) * (-1/(U V)) * (-1)^j,
where j is the exact positive-even-valuation correction. Write Lcal= lambda(N P0)*(-1)^j, which is a full, not truncated, sign. Let w_m denote the signed EDS, A_m=w_m/(2^v2(m)*3^v3(m)), and G_n=sgn(w_(n-1)*w_n*w_(n+1)). The archived normalized Ward and formal depth congruences give A_m odd and coprime to3 and
    A_m = (m/2^v2(m)/3^v3(m))*3^1_(4|m) mod8.
At every good prime the t recurrence w_(n-1)w_(n+1)/w_n² is already reduced by the division order law; stripping 2,3 thus gives U V = |A_(n-1) A_n A_(n+1)| on odd n>=3. Hence with chi4 the character mod4,
    (-1/(UV)) = chi4(A_(n-1) A_n A_(n+1))*G_n.
No factorization is required for this character; the absolute-value sign is essential.

Take either progression n=1483 or2203 mod12240. They lie respectively in B=463 mod510 and A=163 mod510. In both, v2(n-1)=1, v3(n-1)=1, v2(n+1)=2, v3(n)=v3(n+1)=0. The three normalized units mod4 are (3,3,1), in that order; their product is1. Also n=13 mod30; F=-1 mod3, and the actual orbit mod23 has period10 with x(3P)=8, hence t=16 mod23 and D(t) is a square unit. Therefore (69/N)=(F/3)(F/23)=-1, using the established odd-branch reciprocity (p23 absent). This proves the exact full-sign identity
    SQ = -G_n Lcal_n
on both explicit progressions, at every index, with the even correction still present. The same argument applies after fixing a periodic multiplier L(n) on a further progression (multiply its modulus by the period of L). Below write SQ L = c G Lcal with c=+-1 constant on the chosen progression. No new prime cutoff involved.

## 2. The known real sign balances on every arithmetic subprogression

J has connected real locus, since its cubic has exactly one real root. The signed EDS is nonsingular and unbounded (non-torsion P, or the denominator height theorem). Silverman–Stephens, The sign of an elliptic divisibility sequence, Theorem4 connected case (https://arxiv.org/abs/math/0402415), yields an irrational 0<beta<1 and an inverse-EDS choice nu=0 or1 with
    sgn(w_m)=(-1)^(floor(m beta)+nu*(m-1)).
For odd n the sum of the three inverse-EDS exponents is 3(n-1), even. Thus
    G_n=g(n beta mod2),
    g(x)=(-1)^(floor(x-beta)+floor(x)+floor(x+beta)).
It is a piecewise constant sign on the length-two circle with g(x+1)=-g(x). By irrational rotation it has exactly mean zero and both signs have density1/2 on EVERY fixed arithmetic progression, including all further refinements of the two chosen above. Consequently if SQ L=+1 eventually there, Lcal=cG eventually. This forces zero mean of Lcal against every bounded periodic test on that progression, not just one particular finite core.

A nonzero limiting or subsequential bias of Lcal on any further arithmetic progression therefore suffices for infinitely many mismatches. Quantitatively, for a periodic predictor H taking values +-1, if limsup Pr(Lcal!=H)<1/2 there, then lower mismatch density of SQ L is >=1/2-limsup Pr(Lcal!=H)>0, since cG H is balanced. More generally a nonzero subsequential bounded periodic correlation gives positive upper mismatch density by subtracting the known zero correlation of cG. This is a new sufficient criterion, not an assertion that the actual Lcal has bias or finite-period approximation.

## 3. Arbitrarily small threshold via a fixed almost-antipodal gap

Fix either progression and any eta>0. Choose a positive multiple h of its modulus M (include the period of any L) so that dist(h beta,1+2Z)<eta/3, by irrational rotation. For the sign (-1)^floor(x) on the length-two circle, a shift by delta changes it on a fraction |delta| for |delta|<=1. Applying this to each of the three factors of g and using g(x+1)=-g(x), the reversal frequency of G along the fixed h is >=1-3 dist(h beta,1+2Z)>1-eta. Equidistribution proves the limiting bound, independently of Lcal.

Let a_N(h) be the frequency of Lcal(n+h)=Lcal(n) for pairs within this progression up to N. Every such agreement paired with a G reversal forces exactly one mismatch among the two full relative signs. A vertex participates in at most two ordered fixed-gap pairs; endpoint losses are O_h(1). If d_N is the fraction of relative mismatches on this progression, then
    limsup d_N >= (limsup a_N(h)-eta)/2
and similarly for liminf. Hence for any prescribed eta>0 it suffices to find agreement above eta on an appropriately chosen near-antipodal gap. This removes the fixed 1.365% threshold of the finite-prime guard route, but the gap now depends on eta. It does NOT say that the actual Lcal has positive agreement for any of these selected gaps, or that the limit of a_N(h) is uniform in h. If eventual equality holds, Lcal=cG eventually and its agreement along every fixed h is exactly the agreement of g with its translate (in particular <=eta on the constructed h). No contradiction with arbitrary binary parity functions.

Equivalent spectral version: on the progression the sequence Lcal must equal a specific irrational-rotation coding eventually. Any proof of an additional periodic bias or other nonmatching frequency, or any nonzero fraction of deviations on its explicitly signed real arcs, rules out permanent equality. The earlier small-chunk cross-cylinder criterion remains useful if a prime-side agreement estimate becomes available instead.

## 4. Literature boundary and verification

The real sign theorem above is a genuine existing arithmetic mechanism on this very EDS. Bhakta et al., The elliptic sieve and Brauer groups, Proc LMS (2023), https://doi.org/10.1112/plms.12520, uses related irrational sign and EDS residue methods to bound norm-soluble fibres of certain conic bundles. Its theorems concern local norm obstructions (one bad local prime suffices); they do NOT establish parity of the total number of such primes or the Lcal correlation needed here. Likewise Silverman's primitive divisor theorem supplies a new prime, not its net parity. No application of either to infer the missing agreement is claimed.

Executed exact Python Fraction/integer EDS recurrence through index121, checked all121 normalized signed units and 59 odd-index character identities U V=abs(Aprod) and chi4(UV)=chi4(Aprod)*G. Intersecting the exact sign constraints floor(m beta) mod2 from these terms yields beta in (34/115,21/71) for nu=0, or (50/71,81/115) for nu=1, consistent with the sign theorem; no irrationality inferred from these finite tests. Executed the exact reduction orbit at p23 (order10) and normalized residue computations for both selected progressions, obtaining unit product1 and (F/23)=+1. All PASS. Proof uses the established all-index normalized unit law and Silverman–Stephens, not a fitted real frequency. No calculation of Lcal at these enormous indices or of its limiting correlation, no full CI or independent review. The next actual arithmetic target is to exploit a norm or parity relation giving a positive amount of agreement of Lcal across near-antipodal gaps, or a bias on a single refined progression. Mere support disjointness does not do so.