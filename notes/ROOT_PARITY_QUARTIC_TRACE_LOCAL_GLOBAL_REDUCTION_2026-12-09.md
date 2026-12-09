# Quartic trace fibres: all good local places and an explicit adelic progression

AI-authored, independent review pending. Continues e28b7ab8. No new global rational quartic witness or original weak success. Ordinary local solubility is distinct from the support-dependent unit constraints.

Let D(T)=T^6-30T^4-24T^2-1, d(T)=6T(T²-1), K=Q(theta), D(theta)=0, c=d(theta)/D'(theta). Let L_r be the degree<=5 representative of d(theta)r² for r in K. Lagrange interpolation gives coeff(T^5,L_r)=Tr(c r²) and L_r(t)=Tr(c D(t)/(t-theta) r²). Thus quartic parameter fibre X_t is defined by these two quadrics in P6 on (r,w):
Q=Tr(c r²)=0, Q_t=Tr(c D(t)/(t-theta) r²)-w²=0.
For every rational t, D(t) nonzero (irreducibility), and over algebraic closure c_i nonzero and the six values D(t)/(t-theta_i) are distinct. The pencil has determinant proportional to b*prod_i(a+b D(t)/(t-theta_i)). All seven roots simple. Hence X_t is a smooth complete intersection: gradient dependence at a common zero would put its coordinates in a single eigenline (or w-axis), which is not isotropic for both forms.

Exact SymPy computations this turn: |disc(D)|=2^6*3^18*23², |Res(D,d)|=2^8*3^12. For every p outside S={2,3,23}, K_p is etale unramified, c is a unit, trace form unimodular. Work with its integral etale algebra R=Z_p[T]/D.
- t integral, D(t) unit: both forms have smooth intersection modulo p by same distinct-pencil-roots argument; Chevalley-Warning (7 variables, sum of degrees 4) ensures nonzero common zero. Smooth Hensel lifting gives Q_p-point.
- t nonintegral: on Q=0 remove degree-five coefficient in evaluation, use t^-4 L_r(t) and w/t². Reduction of t^-4 L_r(t) is coeff(T^4,L_r)=Tr(c theta r²) (since coeff(T^5)=0); take the degree<=4 evaluation form on all r, ignoring T^5. Pencil modulo p again has distinct eigenvalues theta_i and w-axis. Same argument.
- t integral, p|D(t): simple root alpha in Z_p congruent t. Decompose R=Z_p x R' rank5. Set component r_alpha=0 and w=0. The equations on R' become Tr'(c r'^2)=Tr'(c/(t-theta) r'^2)=0, after division by nonzero D(t). Both coefficients are units, the five eigenvalues 1/(t-theta_i) distinct mod p. Chevalley-Warning (5>4) gives nonzero point, gradient independence since simultaneous isotropy impossible on a single eigenline. Lift to Q_p. This argument works regardless of whether d is square at p. It proves ordinary solubility even at a forbidden prime.
- At a sextic hit p outside S, if d(t) square mod p, one can impose the additional open condition r_alpha a unit. Mod p set r_alpha=1, choose r' so Tr'(c r'^2)=-c_alpha (a nonzero value represented by nondegenerate rank5 finite-field quadratic form), choose w with w²=d(t) nonzero. The two gradients independent since w derivative nonzero and Q has nonzero r-gradient. Smooth lift produces integral r and w with r(t) unit. Conversely if d nonsquare and r(t) unit then w²=L_r(t) modulo p impossible. Thus at FIRST-INERT hits, local unit-solubility is EXACTLY the weak avoidance condition, while ordinary solubility imposes none of it. At first-split hits no unit condition needed.
- Real place: K has complex embeddings; use a single complex component of r, choose c_i r_i² pure imaginary nonzero, so Q=0. D(t)/(t-theta_i) nonreal and changing sign of imaginary value makes L_r(t)>0. Thus real point for every rational t.

## Exact local witnesses at exceptional primes
Actual Python Fraction random parameter search (seed 20261209) solved Q1=0 using a=-(29B²+106Bc+53Y²+2Yz+54c²+x²-z²)/(2B), cleared denominator and gcd. Evaluated quartic coefficient formulas from e28b7ab8 with exact fractions. Found all 12 p-adic witnesses in 15 iterations; nonzero square criterion even valuation and square normalized unit (mod8 at 2, mod p at odd primes). Table n,p, r coordinates (a,B,c,x,Y,z), (valuation,unit):
2,2,(86,121,-66,-55,-55,-77),(-6,1)
2,3,(-10439,162,108,0,54,198),(2,1)
2,23,(-4822,9,-36,-36,-30,3),(0,13)
3,2,(-1607,40,12,-48,-20,0),(6,1)
3,3,(-3013,121,-66,77,132,-44),(-4,1)
3,23,(-4822,9,-36,-36,-30,3),(0,3)
6,2,(86,121,-66,-55,-55,-77),(-6,1)
6,3,(-3013,121,-66,77,132,-44),(-4,1)
6,23,(-1375,1,5,11,-4,8),(0,16)
9,2,(-1375,1,5,11,-4,8),(2,1)
9,3,(-3013,121,-66,77,132,-44),(-12,1)
9,23,(-1375,1,5,11,-4,8),(0,6).
All Q1 zero checked exactly. Also exact SymPy verified [T^5] rem(d*r²,D)=6Q1 with r polynomial defined in b90c78d. These are independent local witnesses, not one rational point.

## Infinite ordinary adelically soluble progression
Every n=6 mod30, n positive, gives X_t with points over all completions. At 2, n even => v2(t)<=-2. Use previous quartic L=17508t^4+180120t³+29160t²+28860t-1308, leading coeff 4*4377 a 2-adic square and lower terms relative to leading lie in 8Z2. At 3, n divisible by3 => reduction O (P order3 in J(F3), good reduction), hence v3(t)<0. Use r=(-3013,121,-66,77,132,-44), whose exact coefficients descending are (1675080,68064948,-373795884,-55209600,-11757636). Leading valuation4 unit1 mod3, all others valuations>=4. Therefore L(t) square in Q3. At23, exact modular group computation gives ord(P)=10, 6P=(2,21), t=-1. For n=6 mod30 same reduction. Use r=(-1375,1,5,11,-4,8), L=(-158100,7022334,3278304,-11424198,185892) in descending coefficients. L(-1)=16 mod23, nonzero square. All other places covered above. Positive indices distinct t. Ordinary adelic solubility on this progression is unconditional. It does not assert admissibility; many n have forbidden support (e.g. n=12 mod78 intersecting n=6 mod30? gcd(78,30)=6, yes 12=6 mod6, so infinitely many fail by p83).

## Global issue
Morgan-Skorobogatov, Hasse principle for intersections of two quadrics via Kummer surfaces, arXiv:2407.16459, abstract checked this turn, proves Hasse principle for smooth complete intersections of two quadrics in P^n n>=5 assuming finiteness of Tate-Shafarevich groups of genus-two Jacobians. Therefore under their stated hypothesis each ordinary fibre on progression has a rational point. No unconditional theorem for P6 identified; Heath-Brown's unconditional result concerns P7. See https://arxiv.org/abs/1304.3894 and https://arxiv.org/abs/2305.00313. Even conditional ordinary rational solubility does not establish weak approximation with variable unit conditions, or prove infinitely many admissible t. At first-inert sextic hits the exact unit condition remains the original missing avoidance step. Main and PR83 unchanged.
