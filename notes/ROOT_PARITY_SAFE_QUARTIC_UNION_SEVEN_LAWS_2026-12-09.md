# Seven-law globally safe quartic union

AI-authored; independent review pending. Continues b9f4443. Actual container C++ and Python/SymPy calculations. No new weak-success original orbit index.

## Refined sufficient safety criterion

For integral multiplier r, L=rem(d*r²,D), d=6T(T²-1), D=T^6-30T^4-24T²-1, assume r nonzero of degree<=4 and L separable quartic. At any rational t with L(t) square and good p|F, t,d(t) p-integral with d unit. Outside Res(D,r) we get d square. At each first-inert resultant prime, it suffices to check d(a) square at every common root a in F_p of r,D; no common F_p root is also safe. This is weaker than requiring all resultant primes split, and is sufficient for EVERY rational point on the law to be weakly successful over the full circle. Not asserted necessary, because a bad common root might not be accessible on the auxiliary curve.

## Expanded actual search at t3=-40/9

Reused exact integer search of b9f4443, removing early termination; C=1..65, E,F=-3C..3C, B=b0-30C in steps 2C through30C, A from 2AC+B²+29C²+106CF+53E²+54F²=0. Evaluated v^4 L(t) with signed 128-bit arithmetic (within range), modular square filters and integer-square confirmation. 119048744 candidates, 886264 positive, 13 square hits including scaled repetitions, 8 distinct primitive multipliers. Independent SymPy checked all remainders, exact squares, nonzero discriminants and resultant factor products. Seven safe rows below; r coefficients descending, w at t3, absolute resultant factorization, any first-inert common roots with d character (all +):
1: (1,-7,-15,214,-355), w=14816/9, res=2*3^9*727*11637463; none.
2: (8,-27,-215,753,-1935), w=79726/27, res=2^4*3^7*239²*433*11730031; gcd mod239=T²+59T+42 irreducible (disc206 nonsquare), no rational roots.
3: (55,-24,-1552,693,-5793), w=19358/27, res=3^7*7*103*181*1223*75253*55619; (1223,150),(55619,2257).
4: (3,-45,-42,1113,-2419), w=15940/27, res=2^5*313993*5958357976303; none.
5: (13,-69,-326,2085,-4061), w=58912/9, res=2^5*3^13*7²*19*43969*442733; (442733,-129338).
6: (37,-13,-1019,418,-3527), w=16968, res=2*3^6*239*44621*101611417; (239,74),(44621,18567).
7: (31,-31,-842,805,-3449), w=275692/27, res=2^6*3^7*7*19*3593053*1005541; none.
All common roots obtained by exact gcd and factorization over F_p; Euler powers d(a)^((p-1)/2) mod p =1 at all listed roots. Eighth law r=(-23,-54,722,1407,-1473), w=273362/27, res=3^7*7*19681*44971*897119, common root -373893 mod897119 has d nonsquare; fails sufficient global safety test, not claimed to have actual bad rational point. All seven safe laws have distinct primitive multipliers and hence distinct L modulo rational square scaling by irreducibility of D.

L coefficients descending in same row order:
1 (-53136,124578,1566216,-768366,27216)
2 (-65412,7326666,29154096,-22746150,483444)
3 (-1452996,19295550,68475168,-204302790,827316)
4 (824940,18771972,59125212,-35430108,1116720)
5 (-4727484,21896244,170131428,-100412460,2843424)
6 (-758160,2673810,24369336,-75787326,270864)
7 (-1573956,6332148,48176460,-72463788,607536).

## Positive rank and original orbit sieve

For each law apply quartic-to-Weierstrass formula of b9f4443 with shift x=T+40/9 and q=w(t3). For L=a*x^4+b*x³+c*x²+d0*x+q², cubic coefficients C=c, B=b*d0-4*q²*a, K=q²*b²+a*d0²-4*q²*a*c. Point X=d0²/(4*q²)-c, Y=-(X*d0+2*q²*b)/(2*q). Exact substitution into Y²=X³+C X²+B X+K checked. For each row, good reduction certificates (p,cubic discriminant mod p, reduction point, exact order):
1 (11,8,(9,6),16)
2 (17,8,(8,2),25)
3 (17,12,(8,16),16)
4 (11,5,(6,3),17)
5 (11,6,(8,2),14)
6 (11,9,(4,2),17)
7 (17,14,(0,5),18).
Orders >12 imply infinite order by Mazur. Thus every law has infinitely many rational t and all are weak successes over full circle, without exceptional congruence restrictions.

Sieved the union for all 1<=n<=10000 on original nP branch. For successive primes p>=5 of good reduction on J, walk P mod p to its order m, retain classes n mod m where L(1-x(nP)) is zero or square mod p; at n=0 mod m test leading quartic coefficient (homogenized square condition at infinity). Exact modular group arithmetic. Stop when only n=3 survives. Last primes respectively 103,109,107,107,139,113,97. Thus each of the seven laws has precisely one positive original index in this finite interval, n=3. This is a necessary-condition sieve, with the one survivor verified rational exactly. No original rational points above bound excluded; each fixed law has finite intersection by Faltings. The seven-law union produces no new original orbit point up to 10000. A finite union is finite on J; infinitely many distinct safe laws are not proved by this computation.

## Alternative norm-safe multiplier construction

For r=(a+bT+cT²)^2+3k² and good first-inert p not dividing k, r cannot vanish at rational t mod p. If p|k require gcd(D,a+bT+cT²) no rational root mod p, or d square at common roots. Quartic condition is
4a³c+6a²b²+174a²c²+348ab²c+3576ac³+29b⁴+5364b²c²+27517c⁴+k²(12ac+6b²+174c²)=0.
Verified symbolic expansion. Actual integer search c=1..100, -80c<=a<=-1, 1<=b<=4c, gcd(a,b,c)=1; solve for positive integer k² with nonzero coefficient. Three hits (a,b,c,k)=(-41,6,2,21),(-67,6,4,25),(-1429,246,64,1941). All give separable quartics; no rational square at t3,t6,t9 or |u|<=500,1<=v<=300, gcd(u,v)=1 and positive L(u/v). This is bounded search, no global nonexistence claim. The family is not used to claim positive rank or original-orbit coverage.

## Primality verification and reproducibility

Actual recursive Lucas certification for every prime factor of seven resultants: factor p-1 recursively using SymPy, require complete product, base 2, find a<1000 with pow(a,p-1,p)=1 and gcd(pow(a,(p-1)//q,p)-1,p)=1 for each q|p-1. All passed. This is independent of probable-prime tests. To replay, target primes [727,11637463,239,433,11730031,313993,5958357976303,3593053,1005541,1223,55619,75253,181,103,43969,442733,44621,101611417,7,19,2,3]. Large factor 5958357976303: witness5, p-1=2*3*7733447*128411; witness5 for 7733447, p-1=2*7*31*103*173; witness2 for128411, p-1=2*5*12841; witness21 for12841, p-1=2^3*3*5*107; recursion as above. Polynomial and rank checks can be reproduced from rows and explicit formulas. Main and PR83 unchanged.

## Conclusion

The union of globally safe laws is now computationally richer, with a weaker exact sufficient safety test, but has not enlarged the known original successes. The previously established WA permits infinitely many laws with law-specific local restrictions through a successful seed; it does not guarantee global safety without those restrictions, nor infinite original intersections. Need new seed indices or independent existence theorem controlling moving parameters. No implication for original root-number parity from weak success alone.
