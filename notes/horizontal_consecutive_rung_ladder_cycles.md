# Consecutive-rung ladder cells: 4/6/8-edge cycles and mixed-status density

Continuation of horizontal_reciprocal_normalization_and_recovered_rectangles.md. Treat original nonzero horizontal characters and reciprocal-normalized characters as two separate modes, agreeing on common edges. All starts/densities among positive orbit indices; no assumption about the actual absolute root signs. This expands beyond the previous four-edge rectangle while retaining exact arithmetic counts.

## Ladder decomposition

Fix the parity of a rung start n (a gap-one edge n→n+1); rails are gap-two paths of both endpoint parities. A rung is usable iff its gap-one character is nonzero. The only exclusions are residues {1,r−2} at p=23,4241 with orders r=10,1029. Along starts n,n+2,n+4, the exclusion set at p=23 occurs at most once (the two bad residues have opposite parity and the three starts are distinct mod10). At p=4241 at most once (the two bad residues differ by 3 mod1029 up to sign, not 2 or 4). Therefore no three consecutive rung starts of one parity can all be unusable: successive usable rungs are separated by 2h, h∈{1,2,3}.

For every usable rung at n, let n+2h be its next usable rung in that parity. Select the ladder cell if all 2h intervening rail edges of gap two, starting at n,n+1,...,n+2h−1, are usable in the chosen mode. The cycle has 2h+2 edges: its two rungs and the two paths of length h. Interior rungs are deliberately unusable. Use the exact original or normalized gap2 masks from the previous note; no middle rung needed. Counts of cells of different h are disjoint as start populations.

## Finite and angular products for longer cells

For the cycle character R_h(n) multiply J1(n)J1(n+2h) and all J2(n+j), j=0,...,2h−1, using chosen mode. From the fixed-gap factor formulas:
R_h(n)=B_h(n) ∏_(j=0)^(2h−1) H(q+jα),
H(q)=G1(q)G1(q+α)G2(q) negative precisely on (β−2α,−β) mod1. The intervening G1 factors cancel algebraically, as real functions even where the corresponding actual character is zero.

For finite factors, at p|97543 group signed division polynomials in the two pairs ψ_(n−1)ψ_(n+2h−1), ψ_(n+2)ψ_(n+2h+2). Both separations are 2h, so by the established division-polynomial addition identity their Legendre symbols are those of x(hP)−x((n+h−1)P), x(hP)−x((n+h+2)P), respectively. At the identity use Legendre(−1) by the polynomial φ/ω identity as before. ψ_h is a unit at these primes for h≤3, since their orders are 10,1029. x(hP)=1,1/4,49/9 for h=1,2,3. The two periodic dyadic factors cancel. At p|2377273841, each gap2 contributes b_p(n+j+1)=Legendre(1/4−x((n+j+1)P)), with identity convention. Thus
B_h(n)=∏_(p=23,4241) a_(p,h)(n+h−1)a_(p,h)(n+h+2)
       ·∏_(p=307,7743563) ∏_(j=1)^(2h) b_p(n+j).
Here a_(p,h)(m) uses x(hP)−x(mP). All factors nonzero on usable cells. Independent of W, periodic on common modulus L=432962091450 as prior.

Real negative fraction d_h: XOR the 2h arcs (β−(j+2)α,−β−jα) mod1 for j=0,...,2h−1. Exact affine endpoint sorting using the certified rational α,β bounds in the angular distinction note gives
d1=2α;
d2=2−8α+8β;
d3=2−4α−4β.
All distinct endpoints have certified strict order, by rational interval checks. Bounds respectively (0.59120650595,0.59151303222), (0.44909988070,0.45087520778), (0.40912331977,0.41001098331). This is exact angular geometry rather than random-parity assumption.

## Exact counts and densities

For each mode and h, count local residue tuples admitting the two end rungs and all rail edges, and exclude all usable interior rungs by inclusion-exclusion over any subset of the h−1 interior starts required usable. Each included subset validity is a product of local conditions. CRT aggregation by common j mod15 with local bin divisors 5,3,1,15 as prior. Sum signed B_h similarly, with the same inclusion-exclusion. The C++ scanner enumerates each finite orbit, checks first return exactly at r, verifies expected zero locations of all a_(p,h), b_p, and rejects any zero value on included local masks. The Python aggregator performs exact arithmetic.

Results (mode, h, admissible count C, signed sum U over L):
Original:
1: (210142377666,73872)
2: (41051103185,3897)
3: (0,0)
Normalized:
1: (252417091602,48450)
2: (82342271610,−19062)
3: (315956628,0).

For each h, negative cycle density = [C+(2d_h−1)U]/(2L), by equidistribution within every fixed residue class.
Usable total original 251193480851/432962091450=0.5801743058145...
Usable total normalized 11169177328/14432069715=0.7739137593266...
Negative cycle total original in (0.2900871680107670,0.2900871680790460);
Negative cycle total normalized in (0.3869568920324744,0.3869568921449382).
These are certified enclosures; counts at h=1 reproduce the previous direct rectangle result. Unlike rectangles alone, usable longer cycles pick up skipped rungs. Approximate negative-cycle percentages 29.0087168% and 38.6956892% respectively.

## Stronger actual compatibility bounds via incidence

Each gap-one edge is a rung of a unique parity ladder, incident to at most two selected consecutive-rung cells (before and after). Each gap-two edge belongs to at most one cell within a given parity ladder, since their rail start intervals are disjoint; across BOTH parity ladders it belongs to at most two cells. Omitting cells with unusable rails only reduces incidences.

For a negative cycle, the product of actual compatibility statuses around its even number of edges is −1 since every vertex W cancels. If the two rung statuses are opposite, assign the cell to gap1. Otherwise assign it to gap2: its 2h rail statuses have product −1, so at least one is + and one −. Exactly one of these mechanisms occurs, and the assigned gap contains at least one edge of each actual compatibility sign in the cell. This works regardless of W.

Let C_h(N),I_h(N) count compatible and incompatible usable edges at gap h for starts up to N (now h=1,2 labels gaps). Let A_h(N) count negative cycles assigned to gap h. Each sign occurrence serves at most two cells by incidence; boundary error O(1) since longest cell spans 7 indices. Thus A_h(N)≤2 min(C_h(N),I_h(N))+O(1). Sum over h, and A1+A2 counts all negative cycles. If D is the exact total negative-cycle density,
liminf_N [min(C1,I1)+min(C2,I2)]/N ≥ D/2.
For original D/2>14.5043584%; normalized D/2>19.3478446%. At least one fixed gap has limsup of its minimum compatible/incompatible proportions ≥D/4: original >7.2521792%, normalized >9.6739223%, with both populations large along the same subsequence. These are unconditional compatibility results for actual W, not merely character frequencies. If either gap has minority-status upper density zero (in particular if a status is finite), the other gap has BOTH actual compatibility signs each at ordinary lower density ≥D/2, in the relevant mode. A separate fixed gap with positive lower density of both is not forced by this argument alone.

All conclusions survive vertical switching, since compatibility statuses are invariant. No designated gap or absolute root-number density determined unconditionally. This improves mixed-status incidence bounds, not a claim that all longer negative cells correspond to the short paired reversal events of the previous rectangle theorem. Finite-field orbit scanner and exact CRT/affine interval verifier both ran successfully. Independent review and full CI pending.
