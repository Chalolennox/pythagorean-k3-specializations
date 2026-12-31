# Exact height density of nodal-square transfer on the full rational circle

2026-12-16. Continuation of notes/full_circle_nodal_transfer.md (PR93). Status: Proof given from the universal transfer theorem and published local tables, exact rational arithmetic replay executed, independent review and full CI pending. No orbit-density or Problem H conclusion. Main and PR83 unchanged.

Notation: A=(1-t²)/(1+t²), B=2t/(1+t²), x*=144-6B/A, d=x*³+4Ax*-8B. E:y²=x³+4Ax-8B, V=E^(d), P=767397887. C_p=w_p(E)w_p(V)(-1,d)_p. The preceding note proves W(E)W(V)=sign(d) C2 C3 CP for rational t excluding +/-1. The following completes the two wild charts.

## 1. Dyadic correction

For t in 2 Z2 or s=1/t in 2 Z2 the existing table for j=0,2,4,6 mod8 is respectively (+,+,-,-), (-,+,-,+). Each cell has projective primitive-pair measure 1/12.

For unit t, set k=v2(A)=v2(1-t²)-1>=2 and a=2^-k A (unit). Since v2(x*)=1-k and d/x*³=1 mod8, d has squareclass -6B/A: v2(d)=3(1-k), normalized unit h=-3B/a mod8. If k odd the twist has even valuation; by the canonical w2 and f2=6 (reflection reverses sign for even A and odd B, unramified twist is neutral), C2=1.

If k even, replace d locally by 2h (h odd). The original c4=-192A, c6=6912B, v2(Delta)=10. Twisting by 2h adds (2,3,6) to valuations of (c4,c6,Delta), so the reduced triple in the order (Delta,c6,c4) is (4,5,k+4), with k+4>=6. Appendix A of Kellock–Dokchitser, Root numbers and parity phenomena, DOI 10.1112/blms.12931, gives w2(V)=-1 for both normalized c6 residues mod4: the two applicable cases are C6=5,C4>=5,c6' congruent to 3 mod4 with C4 not equal to 5, and C6=5,C4>=6,c6' congruent to 1 mod4. At the review's borderline k=2, the reduced triple is exactly (4,5,6), which is included in BOTH applicable negative cases according to c6' mod4. The C4=5 rows do not apply. Rechecked against the Appendix A table on printed p.27 of arXiv:2303.07883v1 and the published DOI version on 2026-12-17. This uses their corrected nonminimal table, not an extrapolation from samples. Since w2(E)=-chi4(B), the Hilbert symbol is chi4(h) and C2=chi4(Bh)=chi4(a). Consequently the complete unit-chart formula is C2=+1 if k odd, chi4(a) if k even.

Projective measure of the unit chart is 1/3. Conditional on it, Pr(k=j)=2^(1-j), j>=2: t is uniform in odd 2-adic units, and exactly one of t-1,t+1 has valuation1, the other has valuation k. Thus odd k has conditional mass 1/3. For each fixed k>=2 the normalized a is equidistributed modulo4: put t=epsilon+2^k q, epsilon in {+1,-1}, q odd. Then a=-(epsilon*q+2^(k-1)q²)/( (1+t²)/2 ), and q shifted by 2 mod4 changes a by 2 mod4. (The denominator is 1 mod4 since t odd and t²=1 mod8.) Hence the even-k contribution has mean zero. Even-coordinate charts also have zero mean. E[C2]=1/9, Pr(C2=-1)=4/9.

## 2. Complete ternary correction

Good reduction when t=0,infinity mod3 (projective mass 1/2), so C3=1. Otherwise put k=v3(A)>=1 and a=A/3^k, B unit, B=+/-1 mod9. For k>=2, x* has valuation 1-k<0, d/x*³ is a 3-adic square unit, so v3(d)=3(1-k). Even valuation: f3=2 (canonical section3), C3=1. Odd valuation: twist by 3h (h unit) has valuations (c4,c6,Delta)=(k+3,6,9). The equality c6'^2+2=3c4,4 mod9 holds because c6'=256 B h³ is +/-4 mod9, c4,4 is divisible by3. Rizzo Table II row (>=4,6,9) gives w3(V)=+1=w3(E); Hilbert factor is -1, so C3=-1. Thus k>=2 has C3=(-1)^(1-k).

For k=1, a=1 mod3 (A=3 mod9), d mod3=2B is a unit, f3=3. C3=+1 for B=-1 mod3 and -1 for B=1 mod3 by unramified twisting. For k=1, a=-1 mod3 (A=6 mod9), f3=4 and w3(E)=+1. Even valuation of d gives C3=+1. Odd valuation: twist by 3h gives triple (4,6,10) and c6'=256 B h³=+/-4 mod9. The Table II condition for positive root number in this row is c6'=+/-2 mod9; hence w3(V)=-1, which cancels the Hilbert factor. Thus C3=1 regardless of d in this last case.

References: Rizzo, Average root numbers for a nonconstant family of elliptic curves, Compositio Math 136 (2003), 1–23, Table II p.4, DOI 10.1023/A:1022669121502 (actual printed table inspected). The known typo in the (>=5,6,9) row is irrelevant because our k>=2 case satisfies the separate equality row.

Projective bad chart mass 1/2; conditional Pr(k=j)=2/3^j (j>=1) since A has simple zeros at +/-1 over Z3. Conditional k=1 each unit a is equiprobable, independent of B mod3 (the two discs). Thus the k=1 mean is 1/2, its unconditional mass 1/3. For k>=2 the unconditional mass is 1/6, and the conditional mean of alternating (-1)^(1-k) is -1/2. Hence E[C3]=1/2+1/6-1/12=7/12, Pr(C3=-1)=5/24.

## 3. Exact height density

Let alpha< -1 and 0<beta<1 be the two real roots of the degree-eight N(t) in the preceding note. Verified isolating intervals (rational endpoints):
alpha in (-2196188186/2107803527,-2092710337/2008490100);
beta in (1733321015/1808091097,2129003413/2220842004).
Numerical values alpha=-1.0419321145770148, beta=0.958646949744922 (corrects rounded beta in chat, not the preceding note's rigorous interval).

For height max(|u|,v), v>0, the limiting real density for t=u/v is dt/[4 max(1,t²)]. Indeed the primitive lattice points equidistribute in the rectangle [-1,1] x [0,1], and the substitution u=t v gives the stated Jacobian density. Negative sign(d) intervals (alpha,-1) and (beta,1) therefore have total mass gamma=(2+1/alpha-beta)/4=0.0203994061810861, not the Haar elliptic-orbit measure.

The exceptional correction mean is 1-2delta where delta=(1-1/[2(P+1)])/(P+1), as in the preceding note. All three p-adic measures and the real density are independent for height-ordered primitive rational pairs: for fixed moduli CRT and Mobius inversion give the product measure, and all valuation tails at 2,3,P have arbitrarily small measure by finite residue counting. Pole/endpoint rays have measure zero. Consequently the actual limiting relative-sign mean exists and equals

    (1-2gamma)*(1/9)*(7/12)*(1-2delta).

The exact opposite-sign density is

    D_minus = [1 - (7/108)*(1-2gamma)*(1-2delta)]/2
            = 0.4689147764075665...

Equal-sign density is 1-D_minus. No absolute sign distribution, independence of the two global root numbers, Chowla, or GRH is used. This is a full rational-circle density theorem, not a result on the original thin elliptic orbit. It does not decide which individual family supplies positive signs, nor does it assert simultaneous-positive density (separate section91).

## 4. Executed checks

Python Fraction/SymPy enumeration on all 20085 primitive finite pairs |u|<=128,1<=v<=128 excluding t=+/-1: algebraic dyadic squareclasses, ternary valuations for k>=2 and unit residue for k=1,a=1, and the c6' residue for k=1,a=-1 and odd valuation all passed. The table of (C2,C3) using the proved formulas: (++):8773, (-+):7059, (+-):2359, (--):1894. This is a replay of the exact algebraic inputs to the published table, not independent root-number engine verification or the proof of the density. Numerical density and rigorous real-root isolation executed. The earlier dyadic chart replay also passed all 5037 points with counts 1695,1694,1648. See code/verify/pr93_full_circle_density.py. Review follow-up 2026-12-17: hash-verified archived script (blob 10121c853fce005f78f18627861cf8c71c4102f5) rerun in 2.19 s, reproducing the 20085 cases and interval (0.4689147764075664939280, 0.4689147764075664939356) to displayed precision. See `notes/data/pr93_review_followup_order_circle_output.txt`. This is an exact-arithmetic replay of the algebraic inputs and density evaluation, not a fresh independent root-number engine check. Independent human review and CI pending.
