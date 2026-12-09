# Cubic and quartic multiplier unions: mixed-prime local obstruction

AI-authored, independent review pending. Continues 6e3a034 and ae7ddfb. No new weak-success original index or global admissible degree<=4 multiplier found.

Let D(T)=T^6-30T^4-24T²-1, d(T)=6T(T²-1), L_r=rem(d*r²,D). For r=a+bT+cT²+eT³+fT⁴, actual SymPy expansion gives [T^5]L_r/6 =
Q=2a(c+29f)+(b+29e)²+53e²+29c²+1788cf+27517f².
Degree3 set f=0. For c+29f nonzero solve for a rationally. If c+29f=0, Q=(b+29e)²+53e²+54f², hence only constant multiplier over Q. Degree3 and degree4 parameter fibres at fixed t are two quadrics in P4 and P5 respectively, smaller than the full Salberger P6 fibre. No application of general P6 result to them.

Actual Python random seed 20261209, 200000 draws each, b,c,e in [-80,80], f=0 or uniform [-10,10], solve Q=0 by multiplying by 2(c+29f), primitive divide gcd, skip c+29f=0. Counts for n2,3,6,9 respectively: degree3 198754 tested per n, positive real counts 1602,8,198224,3 and positive real+nonzero Q2 square counts 125,1,13892,1. Degree4 199674 draws per n, positive counts 263,2,199516,20 and joint counts 26,1,16511,0 (the last is only a finite scan; degree<=4 contains degree3). No positive exact square in either scan. Duplicates not removed; not exhaustive by height. Explicit degree3 r coefficients ascending for n3=(-997,539,49,-14), n6=(-323669,-105,225,405), n9=(-185,132,8,-4). Q=0 exactly and positive v^4 L(u/v) has v2 respectively 2,2,4 and normalized unit 1 mod8; v^4 a square. Thus degree3 removes previous real/dyadic obstruction at all known successes. No claim all local places soluble.

## New exact mixed-prime obstruction

At good p>=5, p!=23 with v_p(D(t))=1 and d(t) nonsquare mod p, any primitive integral degree<=3 r with L_r(t)=w² must have w and r(t) divisible by p. (This does not require first field inert.) Write r=(T-t)q+epsilon, q=x+yT+zT², epsilon in p Z_p. Since L_r(t)=6D(t) R_t(q) mod p² (cross-term divisible by epsilon*D(t), square term by epsilon²), R_t(q)=0 mod p, and Q_t(q)=[T^5]L_{(T-t)q}/6=0 mod p. q nonzero mod p because r primitive; w integral automatically. Exact SymPy:
R_t=2txz+ty²+29tz²-2xy-58yz,
Q_t=2t²xz+t²y²+29t²z²-4txy-116tyz+x²+58xz+29y²+894z².
Equivalently Q_t-t R_t=(x+29z-ty)²+(29-t²)y²+53z².
If z=0, R gives y=0 or x=ty/2; nonzero simultaneous solution requires 3t²=116. If z!=0 normalize z=1, and if y=t then R=t(t²-29), nonzero except t²=29 (t unit). Away from these exceptions eliminate x uniquely:
x=-(ty²+29t-58y)/(2(t-y)).
The resultant in x is
Phi_t(y)=(116-3t²)y⁴+(4t³-232t)y³+(174t²+212)y²-(116t³+424t)y+1053t².
If Phi has no root in F_p then whole degree<=3 multiplier fibre locally insoluble. Conversely a root with nonsingular Jacobian for (Q_t,R_t) in x,y lifts via Hensel to exact q with Q_t=R_t=0 and w=0, so yields ordinary local point; this argument does not assert admissibility at a first-inert hit (which is impossible for d nonsquare regardless of degree). Necessary test uses valuation exactly1. At first-inert GOOD hits with d square, outside 53 the degree3 Q is unimodular mod p (Hessian det -848=-16*53), restriction to affine r(t)=1 has quadratic rank>=2, represents 0 by diagonalization/completing squares over F_p. Then choose w nonzero square root d(t); gradients independent since Q nonsingular and w nonzero, so Hensel gives unit condition. Degree4 Q Hessian det -91584=-2^6*3^3*53 similarly. This only concerns sextic hits with square d, not all p.

## Actual prime-side replay and infinite exclusion

Used existing container circle_roots_30m.csv.gz, rows p<=10000, p=1 mod3, gamma character -1 (d same character at split first field), excluding special p=19,769,20347,324773 and t²=29 or 3t²=116; require (1-t)(1+t²) and 1-t nonzero squares and exact accessibility by walking <P> mod p. Stopped at tenth no-root case (not exhaustive up to10000; 18 root-present,10 no-root among first28 tested accessible roots). No-root rows (p,t,ord(P),indices mod order):
307,39,163,53/110;
541,48,288,40/248;
541,493,288,8/280;
823,364,426,126/300;
1483,637,761,221/540;
2551,724,1250,103/1147;
2851,2083,1451,5/1446;
4519,2578,2302,1037/1265;
4957,1488,2516,978/1538;
4957,3469,2516,1026/1490.
Actual mod p² recurrence: (p,n,t mod p²,D(t)/p mod p)=(307,53,27362,171),(541,8,201204,66),(541,40,220776,527),(2851,5,6530873,2074). Thus v_p(D(t_n))=1. At p541 t=493, Phi factors modulo p up to nonzero constant as (y²-118y+246)(y²-58y-88), both irreducible (SymPy factor_list). The p² reduction group kernel has order p for good p, so every n=8 mod (288*541) has same simple hit and obstruction; similarly other rows with known valuation. This is infinite exclusion of this auxiliary family, not infinite exclusion of the weak norm criterion, since 541 splits in first field. At n=5,8 the known complete factorization already exists, but no claim they satisfy weak success.

Actual known mixed allocation primes: p631 at n6, p505725298418800171 and p941088050120417071 at n9. For these archived primes, exact resultant factorization and substitution give smooth common points z=1 with (x,y,Jacobian determinant mod p) respectively (423,165,215), (132805921017797590,137667879658081620,176173699834178258), (404927152497736645,563906377930478882,141972153147398672). Thus cubic multiplier fibre has ordinary local point at each via Hensel; no new primality proofs. These are first-split primes, no unit constraint. No assertion complete global rational solubility at n3,6,9.

## Degree4 removes these particular mixed obstructions

Use r=(T-t)q, q degree<=3, analogous Q,R exact from symbolic reduction. At each of four checked no-root rows, elimination of the two quadratic equations in first two q coefficients and modular factorization produced smooth solutions (q coefficients ascending; first-two-coordinate Jacobian determinant):
p307,t39: (205,212,160,1),195;
p541,t493: (274,235,97,1),436;
p541,t48: (370,524,346,1),305;
p2851,t2083: (2583,874,994,1),1169.
All values and minors checked by exact substitution via SymPy. Hence each lifts to ordinary local degree4 multiplier with w=0, removing this particular obstruction. Not a global degree4 theorem; other places still need analysis. The union strategy with degree<=5 multipliers already has HP/WA via full fibre, whereas reducing degree introduces new local obstructions. No new rational original success or infinitude proof. Main and PR83 unchanged.
