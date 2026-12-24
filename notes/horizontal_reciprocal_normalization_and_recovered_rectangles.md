# Recovering nonzero horizontal edges by reciprocal normalization and direct rectangles

Continuation of horizontal_uniform_fixed_gap_recurrence.md, horizontal_global_raw_unit_density_and_cocycle.md, horizontal_exact_finite_factor_density.md. Distinguish carefully the ORIGINAL oriented character J and its reciprocal-coordinate EXTENSION J^circ. The extension agrees on all original nonzero edges, but is a new character on previously zero edges. Both original and extension results are given separately. No absolute root-number hypothesis.

## Exact nonzero masks, any gap

For i<j (i≥2), t=u_i/v_i, s=u_j/v_j, N=|F_i F_j|, L=u_j v_i−u_i v_j, define the rational Jacobi symbol of reduced a/b by (a/N)(b/N); it is zero iff some p|N has nonzero valuation of a/b. The original character uses c=(s/t)(s−t). Define
c^circ=(s−t)/(ts)=1/t−1/s=L/(u_i u_j),
so c=s² c^circ. Thus this is the same rational squareclass with a different representative for zero detection. For any p|N at least one of the two homogeneous F-values vanishes mod p; its parameter has numerator and denominator units (F(0,1)=−1, F(1,0)=1). If the other numerator vanishes, L is a unit; if L vanishes, both numerators are units. Consequently no nonunit numerator/denominator cancellation is possible in c^circ at p|N. Exact equivalence:
J^circ_ij≠0 iff gcd(N,u_i u_j L)=1.

For the original c, if the second parameter s has nonzero valuation, p∤F_j and p|F_i, t is a p-adic unit. If s is a zero, v_p(c)=v_p(s)>0; if s is a pole, v_p(c)=2v_p(s)<0. Both give J=0. If v_p(s)=0 the square s² is a local unit and does not alter the character. Hence the second exact equivalence:
J_ij≠0 iff gcd(N,u_i u_j L v_j)=1.
In particular J^circ=J on every original nonzero edge (all fixed gaps), and J^circ nonzero at some original zero edges only because a second-endpoint pole has been removed. The failure of the earlier raw criterion gcd(N,u_i v_i u_j v_j L)=1 can be a first-endpoint pole even for original J, which does not obstruct c or c^circ.

The full fixed-gap formula of the uniform recurrence note holds verbatim on the weaker normalized condition gcd(N,u_i u_j L)=1:
J^circ_ij=(-1/N)^δ (-1/|L_odd|)^(k mod2)
   (B_(i−1) B_(j+1)/|F_(k+1)|)(B_(i+1) B_(j−1)/|F_(k−1)|),
δ=[u_i u_j L<0]. In the proof, the signed reciprocity step uses exactly u_i,u_j,L and their coprimality with N. At a prime dividing either numerator, its own denominator is a unit and the other primitive parameter has the fixed-anchor F-value up to a sixth-power unit; at a prime dividing L the two projective parameters agree, so their F-product is a square unit, also at infinity. No coprimality with the denominators was needed for this version. The cancellation of the reciprocity signs and dyadic powers is unchanged. For original nonzero edges use J=J^circ. Thus all previously established finite and real character factors hold at newly admitted edges. Exact rational replay of 211 weaker-coprimality formula instances for gaps 1 through 11 passed.

## Exhaustive nonzero masks for k=1,2

Prior finite candidate calculation established all raw obstructions. For p=23,4241, order r=10,1029, gap1 exclusions {1,r−2} come from a zero parameter at one endpoint (the other is ±2P with F divisible). They cannot be recovered. Gap2 exclusions {0,r−2} come from a pole at one endpoint (the other is ±2P). At n≡0 the FIRST endpoint is a pole, so original J already nonzero locally; at n≡r−2 the SECOND endpoint is a pole, so only J^circ is nonzero. For p=307,7743563, order 163,3872025, gap2 exclusions {1,r−3} come from a zero parameter (other endpoint ±3P) and remain excluded. No other raw obstructions for the two gaps, by prior exact finite-prime proof. Therefore:
p=23,4241: gap1 bad {1,r−2} all modes; gap2 bad raw {0,r−2}, original {r−2}, normalized none.
p=307,7743563: gap1 none, gap2 bad {1,r−3} all modes.
Exact nonzero (not merely sufficient raw) masks for original and normalized gap1/2. Examples in exact replay: edge (8,10) original 0, normalized −; (10,12) original −, normalized −; (18,20) original 0, normalized +; (20,22) original +, normalized +. Raw gcd 23 in these four cases.

## Direct mixed rectangle does not require the middle gap-one edge

Use the four edges (n,n+1),(n+2,n+3),(n,n+2),(n+1,n+3). No edge (n+1,n+2) needed. Use either all original nonzero characters or all normalized nonzero characters consistently. Each respective compatibility status is S_h(n)=W_n W_(n+h) times that character. Their product around this rectangle cancels all W factors:
S1(n) S1(n+2) S2(n) S2(n+1)=R(n),
R(n)=J1(n)J1(n+2)J2(n)J2(n+1).
Using the now extended fixed-gap formula, R(n)=B(n)H(q)H(q+α), with the same finite product
B(n) = product at p=23,4241 of a_p(n)a_p(n+3),
       times product at p=307,7743563 of b_p(n+1)b_p(n+2)
from the exact finite-factor note. The definitions a_p=Legendre(1−x), b_p=Legendre(1/4−x), with value Legendre(−1) at O, remain valid including newly allowed pole centers. Identity involves only four edges, not the hypothetical middle edge's actual value. The real negative fraction is still 2α via the formal H identity. If R=−1 exactly one gap's paired compatibility reversal occurs (gap1 between n and n+2, gap2 between n and n+1). This is valid even when the middle gap-one character is zero.

CRT data: common modulus L0=432962091450; shared divisors 5,3,1,15, same finite orbit scanner grouping as prior note. For each mode (raw criterion, original exact, normalized exact), count gap2 starts, triangles for comparison, and rectangles with just four edges. Exact counts and signed sums (count C, finite sum U):
raw gap2 (341454562512,−2466780), raw triangle (255592260448,−27360), raw rectangle (167949750342,128858).
original gap2 (384510447650,−5309940), original triangle (255592260448,−27360), original rectangle (210142377666,73872).
normalized gap2 (427649452258,−8180550), normalized triangle (255592260448,−27360), normalized rectangle (252417091602,48450).
Raw rectangle exactly coincides with raw triangle-pair usable block because its existing forbidden residues already exclude the middle gap1 obstruction. After recovery it does not. Both triangle populations remain unchanged because the gap2 pole recovery is blocked by adjacent gap1 zeros there; the direct rectangle is essential.

The exact original gap2 nonzero density is 1098601279/1237034547=0.8880926419268...; normalized gap2 is 623395703/631140075=0.9877295511618.... Gap1 unchanged 4108/5145. Original rectangle usable density 11674576537/24053449525=0.4853597620111...; normalized 42069515267/72160348575=0.5830004441189....

## Improved forced reversal populations and absolute sign alternative

For each rectangle mode, the exact forced-one-reversal density is (C+(4α−1)U)/(2L0). Certified using prior rational enclosures for α:
original exact: (0.2426798965672055,0.2426798966195053)
normalized: (0.2915002322657852,0.2915002323000870).
Thus even without redefining the character the original reversal guarantee rises from 19.39543636% to >24.26798965%; the extension yields >29.15002322%. Bounds refer to the exact forcing population; union of actual paired reversals may be higher. At least one of the two fixed gaps has limsup of paired reversals ≥half the corresponding bound and simultaneous limsup of its two status proportions (minimum) ≥one quarter. No specific gap selected. Vertical switching preserves statuses in both modes.

For gap2 negative sign density use (C+(4β−1)U)/(2L0), positive C/L0 minus this value. Rigorous positive sign lower bounds: original >0.4440426881559, normalized >0.4938591788390. Negative sign is slightly more frequent in both modes. Gap1 each sign density exact 2054/5145. If either actual compatibility sign is finite at a fixed gap, the corresponding original W has both signs in lower densities at least half the smaller character sign density (each vertex incident to at most two opposite-W edges). Thus designated-gap2 alternative strengthens to >22.2021344% for original J and >24.6929589% for normalized; designated-gap1 remains 1027/5145≈19.9611273%. In particular on the original graph, either BOTH gaps exhibit mixed compatibility infinitely often or both original absolute signs have lower densities at least 1027/5145. This is conditional alternative, not an unconditional absolute-sign theorem or a proof of specified actual compatibility.

Verification: C++ local scanner with three modes and Python CRT aggregator executed successfully, matching old raw counts and producing all stated integer counts. Exact Fraction/SymPy replay on small orbit points checked both precise masks and all nonzero formula values; 211 general weaker-formula checks passed. No grown discriminants factored. No independent review/full CI yet.
