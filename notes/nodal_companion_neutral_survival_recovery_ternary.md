# Neutral interval: survival words, destruction, recovery and ternary exclusion of triple runs

2026-12-16. Derived and executed exact rational checks; independent review pending. Owner asks for the pattern of current states before destruction and its continuation. Continues nodal_companion_neutral_interval_first_return.md at adbdddb and nodal_companion_fourth_norm_gaussian_split.md. No proof of infinitely many actual Gaussian-neutral states or H. Main and PR83 unchanged.

## 1. Exact geometric patterns

Use the previous notation a,b,h,c=1/2-h, with first-return map R on A=(a,b), B=(1-b,1-a), updating parity p by p+k mod2 for return gap k. Label a visit 1 when it lies in the necessary real/parity set S1, 0 otherwise. These are compatible states, NOT truth values of M=1. The parity flip commutes with R and exchanges 0 and 1. Thus the prior S4=empty also rules out 0000. Every four consecutive visits contain both labels. This is a statement about the real necessary conditions only.

Exact affine interval propagation gives just three families for two consecutive 1's, described by the starting q interval and original gap:
    (1-a-2h,1-b-h), gap4
    (1+b-3h,1+a-2h), gap4
    (3/2-3h,1/2+h), gap2
All start odd and end odd. To survive a third visit there are precisely two routes:
    A: q in (1+b-3h,1+a-2h), gaps (4,2);
    B: q in (2-a-4h,2-b-3h), gaps (2,4).
Both start odd. Both intervals have length L=a-b+h=.03331386870149 approximately. Their current states after three visits are exactly the prior S3 intervals. The next two gaps are necessarily (1,2) and both visits fail S1: EVERY triple has continuation 11100. The original index offsets through this point are (0,4,6,7,9) or (0,2,6,7,9), respectively. All such blocks recur infinitely often in the actual orbit, by irrational rotation equidistribution in the odd progression.

Continue three more visits. The exact partition of the two starting intervals and all length-eight words is:
    route A, (1+b-3h,4-b-10h):
       gaps (4,2,1,2,4,1,2), word 11100011;
    route A, (4-b-10h,1+a-2h):
       gaps (4,2,1,2,1,3,1), word 11100101;
    route B, (2-a-4h,4+b-13h):
       gaps (2,4,1,2,1,3,1), word 11100101;
    route B, (4+b-13h,2-b-3h):
       gaps (2,4,1,2,1,4,2), word 11100111.
These nonempty open intervals exhaust the triple starts. Boundaries are avoided by the actual orbit: they are translates of the irrational-t boundary or the torsion-translated seed at t=-1. Every listed open subinterval recurs infinitely often on odd indices. The recovery is on the third failed-run visit in the sense that after exactly two incompatible visits the next is compatible, except the first narrow A piece, where three fail before recovery. Conditional proportion of late recovery among triple starts equals (3-2b-7h)/(2L), approximately .02974969984. This is an exact affine-length ratio by real equidistribution. It is NOT an estimate of full M=1 recovery.

## 2. The prime 3 destroys both geometric triple routes

Let H_n=v_n^8 N(u_n/v_n) as previously. For M=1 it is necessary that v3(H_n) be even. Using the prior good-reduction/formal group calculation, [3]P has formal depth1, [9]P depth2 and [27]P depth3. For n not divisible3, t is divisible3; since N(0) divisible9 and N'(0) is a 3-unit, v3(H_n)=1 unless t=0 mod9. The smooth-point formal chart and exact order9 mod9 show this latter condition requires n=+/-1 mod9 (only +/-P reduce to z=1 modulo9 since their y coordinates are units and the sign is unique on each mod3 disc). For n divisible3 put s=1/t; s=-w²+O(w^4) in the integral formal parameter w with depth at least1. Translating n by27 preserves w mod27, hence s mod81; the power series has no linear term and the difference is divisible81. Thus the truncated v3(H_n) up to threshold4 depends only on n mod27 on these discs: H_n=u_n^8 Nrev(s), with u_n a unit. Direct exact rational computation for the residues gives:
    n mod27  0  3  6  9 12 15 18 21 24
    v3(H_n)  2  3 >=4 2  3  3  2 >=4 3
Here n=27 is the representative for 0. The values >=4 are actual 5 and4 for n=6,21 respectively; their parity is not fixed across the residue. The necessary allowed residues for M=1 are therefore
    C={0,1,6,8,9,10,17,18,19,21,26} mod27.
Modulo9 this is contained in {0,1,3,6,8}. A triple geometric route has offsets (0,k,6), k=2 or4. In either case the mod9 test forces n=6 mod9. Of n=6,15,24 mod27 only6 belongs to C, but n+6=12 mod27 does NOT belong to C. So both geometric triple routes are excluded at prime3 alone.

Hence every THREE consecutive visits to I include a state M!=1, a strict improvement of the real bound four. Genuine neutral runs have length at most TWO. We have not proved even a double of actual M=1 exists. The necessary pair masks for the geometric gaps are:
    gap2: n mod27 in {6,8,17,19,26}
    gap4: n mod27 in {6,17}.
These are necessary, not sufficient, since deeper 3-adic valuations and all other inert primes remain. The length-eight words in section1 continue to describe the real dynamics but cannot have their initial 111 interpreted as true neutral states.

## 3. Bounded recovery for a finite-local necessary event

On n=1 mod54 the index is odd, t=0 mod27 (formal depth3 of [27]P), and v3(H_n)=v3(N(0))=2. Thus every such index with q in the odd compatible real arcs (c,b) or (1-b,1-c) is a valid real-and-ternary candidate. On this fixed progression the real rotation is by 54h mod1, i.e. a backward step epsilon=16-54h. The certified h bounds give .03109624<epsilon<.03547672. The two target arcs have length b-c>.25969, much larger than epsilon, and their complement's maximum connected gap has length 2c<.40872136 (the other is 1-2b<.07188696). Since 14 epsilon>.43534, any initial phase in a complementary gap reaches a target within at most14 steps of this progression without jumping over the target. From an arbitrary original index the next n=1 mod54 occurs within53 steps; hence within at most53+14*54=809 original steps there is a real-and-ternary candidate. This is a constructive bounded-gap recovery theorem for a subset of the necessary conditions, not for M=1. No contradiction with possible finite actual M=1 visits. Arbitrary fixed finite prime conditions that are simultaneously met on a nonempty index cylinder admit a similar qualitative bounded-gap argument via rotation on that cylinder. Infinite-prime conditions are a different problem.

## 4. Actually executed checks

Recomputed root isolation of N with SymPy Sturm counts. Independently verified the prior rational a,b,h box by 20000 midpoint intervals, integer sqrt rounding at scale10^12 and Lipschitz error 3L²/20000 on [0,L] for the two g integrands in the prior note. Obtained bounds a in (.20173921377740445,.2017874639857061), b in (.464125512784335,.46413282127301747), h in (.29563932025728196,.2957204328640812); the decimal displays are rounded but comparisons with the archived outward box used exact Fractions. The box is therefore valid. All subsequent interval intersections were compared using affine coefficient vectors in (1,a,b,h), with exact evaluation at the eight corners, requiring sign certainty (or exact affine equality). The executed interval propagation retained each initial interval, cumulative displacement, parity, return gaps, and 0/1 history; intersect with translated first-return pieces, add kh minus wrap integer, update parity, intersect with the four real/parity subintervals. There are exactly two length3 all-one start pieces and exactly four length8 pieces extending them, as listed. Fixed an initial Python tuple-comparison implementation error by overriding both greater-than and less-than comparisons (the earlier debug output was discarded); the corrected exact interval checks give the stated results. Enumerated all words of lengths1..8; no 0000 or1111. Executed exact Fraction affine addition for n=1..81 and computed homogeneous H_n modulo 3^12 using integer modular powers; observed the stated ternary valuations and the two residue-mask exclusions. Only the finite residue computations plus formal periodicity justify the theorem, not extrapolation from n<=81. No independent root-number engine, full CI or review. No claim that neutral states are finite or infinite.

