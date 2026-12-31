# Exact finite-factor averages for gap one, gap two, and mixed reversal

Continuation of horizontal_global_raw_unit_density_and_cocycle.md. This removes the worst-case finite-character loss. All densities are ordinary natural densities among positive n unless conditional explicitly. Raw-unit criterion as before; nothing asserted about omitted edges or absolute root signs.

## Pair-product reduction

Let ψ_m be the standard signed division polynomials evaluated at P=(1,1) on J. The prior formula gives (on the specified raw-unit edges)
J1(n)=K1(n)G1(q_n), K1(n)=(-1)^n (ψ_(n−1)ψ_(n+2)/97543);
J2(n)=K2(n)G2(q_n), K2(n)=(ψ_(n−1)ψ_(n+3)/2377273841).
Here parentheses are Jacobi symbols; moduli 97543=23·4241, 2377273841=307·7743563; q_n=nα mod1. This uses the signed denominator replacement and dyadic factor proved previously.

For a constituent prime p, define a_p(m)=Legendre(1−x(mP)) and b_p(m)=Legendre(1/4−x(mP)) for nonidentity reductions; at identity set both equal to Legendre(−1). Then
Legendre(ψ_(m−1)ψ_(m+1))=a_p(m),
Legendre(ψ_(m−2)ψ_(m+2))=b_p(m).
Indeed the division-polynomial addition formula is ψ_(m−d)ψ_(m+d)=ψ_m²ψ_d²(x(dP)−x(mP)), for d=1,2. At ψ_m=0, the polynomial version gives −ψ_d²φ_m, with φ_m nonzero and a square mod p: the projective coordinate identity ω_m²=φ_m³−2φ_m²ψ_m²+2φ_mψ_m^4 gives ω_m²=φ_m³. Use good reduction and nonsingular P. Since ψ_1=1, ψ_2=2 are units, the convention at O is exact. This also covers centers at O that are allowed by the raw-unit condition.

Consequently finite signs are obtainable directly from x-coordinates on the finite-field orbit, without enumerating the vast full EDS periods:
K2(n)=product of b_p(n+1) for p∈{307,7743563}.
C(n)=K1(n)K1(n+1)K2(n) = − product of a_p(n+1)b_p(n+1) for p∈{23,4241}, times product of b_p(n+1) for p∈{307,7743563}.
B(n)=C(n)C(n+1)=K1(n)K1(n+2)K2(n)K2(n+1) = product of a_p(n)a_p(n+3) for p∈{23,4241}, times product of b_p(n+1)b_p(n+2) for p∈{307,7743563}.
For C the grouping at p|97543 is ψ_(n−1)ψ_(n+3) and ψ_n ψ_(n+2), both centered at n+1; for B group the K1 terms centered at n,n+3. The two K1 dyadic factors for C contribute −1; those for B contribute +1. This proves periodicity of these particular products with constituent orders r_p, independent of the full ψ period.

## Exact gap-one balance by reflection

K1(−n−1)=−K1(n), since ψ_(-m)=−ψ_m and the two ψ signs cancel while (-1)^n changes sign. The raw-unit gap1 mask is invariant under this reflection (same x-coordinate for negated points, reversed endpoints). Thus on the finite period the admissible + and − factors are equally frequent. Finite-field signed ψ translation theorem (Silverman, as already invoked in the uniform recurrence note) gives a quadratic-character period 2r_p: ψ_(2r_p+j)=a^(2j)b^4 ψ_j, both exponents even. The period lcm(2,2·10,2·1029)=20580 suffices for K1 and the mask. Direct modular ψ enumeration yields 8216 positive and 8216 negative residues, verified also by reflection and period replay. As G1 has sign probabilities α and 1−α independent of these fixed residues, J1=+ and J1=− both have exact density 2054/5145=0.3992225461613217...

## Exact finite counts for gap2, triangles, four-position blocks

Previous note gives raw bad residues for p=23,4241 as gap1 {1,r−2}, gap2 {0,r−2}; p=307,7743563 have no gap1 bad residues and gap2 {1,r−3}. Orders in prime order 23,4241,307,7743563 are 10,1029,163,3872025; common modulus L=432962091450. Shared gcds with the least common multiple of other orders are 5,3,1,15 respectively. CRT compatibility of local residues is exactly agreement with a common j mod15 in the corresponding classes mod5,3,1,15. (Each compatible tuple corresponds to one residue mod L.) Thus it suffices to enumerate each finite-field subgroup separately and group its admissible counts and signed sums modulo these small shared divisors. Multiply the four local count or signed-sum bins and sum j=0..14, with global minus for C. No enumeration modulo L. The largest orbit has 3,872,025 points; it was scanned exactly in C++ with modular inverses and square table, confirmed first return to O at that order. This computes K2 on all raw gap2 starts, C on all raw triangles, B on all raw four-position blocks. At the allowed residues all relevant local character products are nonzero. Independently verified pair-product identities using modular ψ recurrences at sample indices including r,2r (O centers) and neighboring points for all four primes.

Exact counts over L (admissible count, sum of finite sign):
gap2 K2: (341454562512, −2466780);
triangle C: (255592260448, −27360);
four-block B: (167949750342, +128858).
The counts/L reproduce the earlier exact rho2,rho3,rho4. The conditional + fractions are respectively 0.4999963878356, 0.4999999464773, 0.5000003836207. These tiny corrections are real arithmetic counts, not statistical assumptions.

## Densities and consequences

For either geometric sign factor whose negative arc has measure d, if finite + and − admissible densities are cp=(count+signed)/(2L), cm=(count−signed)/(2L), the negative *total* character density is
Dneg=cp*d+cm*(1−d).
Irrational equidistribution on every fixed arithmetic class proves this exactly. For gap2 d=2β, for triangle defect T=C·H d=2(α−β), for adjacent triangle product T_nT_(n+1)=B·H(q)H(q+α) d=2α. Using earlier rigorous rational α,β bounds, the numerical enclosures for Dneg are:
gap2: (0.3943255425327352, 0.3943255433150267);
triangle: (0.2951670269049444, 0.2951670269329915);
four-block: (0.1939543636313610, 0.1939543637225895).
Display approximations based on earlier numerical α,β: respectively 0.39432554286315874, 0.2951670269196428, 0.19395436367696872. Positive gap2 density ≈0.39432216846062207; positive triangle ≈0.2951670127003517.

Thus the density of raw four-position blocks forcing exactly one of the two specified paired compatibility reversals is EXACTLY
D_rev=(167949750342+(4α−1)·128858)/(2·432962091450),
strictly >19.39543636%. The previous worst-case lower bound was 15.84556%. This is an exact density of the forcing population, a lower bound for the actual union of reversal events (other blocks may have both reversals). Independent of absolute W, at least one fixed gap has limsup paired reversal density ≥ D_rev/2 >9.69771818%; along the same subsequence the minimum of its two compatibility status proportions is ≥D_rev/4 >4.84885909% (each sign occurrence belongs to at most two pairs). No selection of which gap follows from this alone. On the original and vertically switched companion the statements are identical.

Sharper designated-gap alternative: if one status is finite at gap h on its raw graph, S_h eventually constant there. On all sufficiently late raw edges with J_h opposite that constant, W_nW_(n+h)=−1. Each vertex is incident to at most two such edges, so the lower density of EACH absolute root sign is at least half the smaller raw-character sign density:
h=1: 1027/5145≈19.9611273%;
h=2: (rho2−upper bound for Dneg2)/2 >19.7161084%.
Thus either BOTH specified gaps exhibit recurrent mixed compatibility, or both absolute root signs have ordinary lower densities >19.7161%. No eventual-negativity assumption, and no actual large-root factorization. More generally, if one absolute sign has upper density b, the lower density of either selected compatibility status at gap h is at least its corresponding raw-character density minus 2b (since a transition W_n W_(n+h)=−1 involves a minority endpoint).

Verification: compile C++ local orbit scanner then feed its output to Python CRT/EDS aggregator. Both executed successfully. Reproducible integer counts, modular checks, density bounds; independent review and full CI pending. Exact paired reversal population improved, not a designated-gap theorem for actual W.
