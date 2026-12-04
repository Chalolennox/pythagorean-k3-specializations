# Structured central orders and exact orders three/four (2026-12-04)

Continuation of ORDER_SIEVE_CENTRAL_TAIL_2026-12-04.md. Only the original nP branch of J:y²=x³−2x²+2x, P=(1,1), is under consideration. AI-derived arguments pending independent mathematical review. No conclusion on global empty signatures or Problem H.

## Exact finite central-order classification

Let r_p=ord(P mod p), d=ord(mP mod p)=r_p/gcd(m,r_p). An eligible neighbor at m±1 forces the central coordinate to satisfy the translated polynomial G of the preceding note. Central orders 1 and 2 were already excluded. For exact order 3 or 4, intersect G modulo p with the corresponding division polynomial in x. As all translated targets are nontorsion, the integer resultants are nonzero. Every candidate rational prime therefore divides the corresponding resultant.

Complete exact factorizations:
|R3|=2^12 * 83 * 74101 * 11895289402564762433.
|R4|=2^30 * 7^3 * 71 * 409 * 1151 * 154417 * 45023729 * 217133753689.
All factors are below 2^64 and SymPy isprime is deterministic for this range. At each p>=5 compute the full set of linear factors of gcd(G,P_d) over F_p, where P3=3x^4−8x^3+12x²−4 and P4=2x^6−8x^5+20x^4−40x²+32x−16. An accessible central point has square x by the rational two-isogeny descent map (the kernel contains P); x=0 is torsion of order 2, not a candidate here. Lift both y signs, check exact order d, and test the sextic and eligibility character on both neighbors. This removes every candidate except:
- d=3,p=83: r=39, eligible central classes 13,26 modulo 39.
- d=3,p=74101: r=37248, eligible central classes 12416,24832 modulo 37248.
- d=4,p=217133753689: qualifying points exist, but not in <P>.

The remaining prime at d=3 fails eligibility. For d=4, primes 7,71,409 fail the square-x condition; 1151,154417,45023729 fail eligibility. For the last large prime, baby-step giant-step in the Hasse interval gives the unique annihilating integer 217133883360, necessarily #J(F_p). The exact order r=9047245140=2²*3²*5*131*383683 is verified by multiplication and all maximal proper divisor tests. The two elements of exact order 4 in <P> occur at indices 2261811285 and 6785433855. Both have x=43999543359, whereas the only eligible central x is 30743307967. Direct tests on both neighbors also give nonzero sextic residues. Hence central order 4 has no eligible obstruction at any p>=5. Exact order 3 is classified by the two congruences above; no claim that those congruences account for higher-order obstructions.

Provenance: local constituent scripts central34.py, d4large.py and centralcheck.py actually replayed during this commit turn. Outputs archived in notes/data/pr92_central_order_34_replay.txt. code/verify/pr92_central_order_34.py is a consolidated standalone reconstruction adding completeness assertions and final expected-class regression; the constituent computations ran, the consolidated file itself has not been separately executed. No prime-size cutoff in the certificate.

## General weighted family bound (unconditional)

Fix a set S of positive central orders (possibly depending on X), D>=1. The preceding note constructs positive integers C_d with log C_d << d², using denominator norms of dV for the fixed translated target points V. If r_p>X and a neighbor of m is eligible at p, then p|C_d, p>>X, and there are at most 24 such m in [2,X] per p. Thus for large X,
T_S(X,D) := #{2<=m<=X: some eligible obstruction p has r_p>X, d in S, d<=D}
<< (1/log X) sum_{d<=D,d in S} d²
<= D² # (S intersect [1,D])/log X.
This bounds first obstructions too, without requiring that the prime be a first obstruction. The constant depends only on the fixed curve/targets. It does not control the full tail.

If S consists of squarefull integers, each is a² b³ with b squarefree, and the count is <= sum_{b<=D^(1/3)} D^(1/2)b^(-3/2) << D^(1/2). Therefore T_S << D^(5/2)/log X, so D=X^(2/5) gives O(X/log X). For k-th powers with fixed integer k>=2 the count is <=D^(1/k), so T_S<<D^(2+1/k)/log X and D=X^(k/(2k+1)) works. These are restricted-family improvements only.

If some s>=S0 has s²|d, the count is at most sum_{S0<=s<=sqrt D} floor(D/s²) << D/S0 (S0>=1). Hence T<<D³/(S0 log X). Example D=X^(2/5), S0=X^(1/5) yields O(X/log X). No squarefree assumption in this bound.

## Smooth central orders, including squarefree (unconditional)

Take y=(log X)^A with fixed A>0, and fixed 0<sigma<1 satisfying A(1−sigma)<1. Rankin's elementary inequality is
Psi(D,y) <= D^sigma prod_{q<=y, q prime}(1−q^(-sigma))^(-1).
The log Euler product is O_sigma(sum_{n<=y} n^(-sigma))=O_sigma(y^(1−sigma))=o(log X). Thus Psi(D,y)<=D^sigma X^o(1); the same upper bound holds for squarefree y-smooth integers by inclusion. By the family bound T_smooth<<D^(2+sigma) X^o(1)/log X. For D=X^alpha this is o(X) when alpha(2+sigma)<1. For A>1 any fixed alpha<1/(3−1/A) is admissible by choosing sigma>1−1/A sufficiently close to that lower endpoint. For 0<A<=1 any alpha<1/2 is admissible with sufficiently small positive sigma. Explicit thresholds: A=4 alpha<4/11; A=3 alpha<3/8; A=2 alpha<2/5; A=1 alpha<1/2. Strict inequalities are required by this argument. No unrestricted exponent improvement or endpoint estimate is asserted.

Only a part of d needs to be smooth: suppose d=u v with u>=U>=1, P^+(u)<=y, d<=D, with no restriction on v. Count such integers (overcounting representations is harmless) by
sum_{v<=D/U} Psi(D/v,y)
<= X^o(1) D^sigma sum_{v<=D/U} v^(-sigma)
<< X^o(1) D/U^(1−sigma)
for 1<=U<=D and fixed sigma as above. Hence T<<D³ X^o(1)/(U^(1−sigma) log X).
For fixed alpha,beta with 0<=beta<=alpha, D=X^alpha and U=X^beta, the tail is o(X) if 3alpha−beta(1−sigma)<1. Example alpha=0.45, beta=0.4, A=1, sigma=0.1 gives exponent 1.35−0.36=0.99 (plus o(1)). This includes squarefree orders with sufficiently large smooth divisor; it does not include arbitrary squarefree orders. These estimates are elementary consequences of the preceding denominator-norm bound, not an independent replacement for it.

## Remaining simultaneous divisibility problem

Write g=gcd(m,r_p), r_p=g d. For a large-order obstruction with m<=X,
g|m, g<=X, g d>X, p|b_{gd}, p|C_d,
where b_n is the denominator root of x(nP). Thus a necessary arithmetic condition is p|H(g,d):=gcd(b_{gd},C_d). To exploit this condition one must preserve exact order r_p=gd and the actual accessibility/neighbor residue, or use the gcd as an overcounting upper bound. A bound on H(g,d) individually is not yet an aggregate exceptional-index bound: summing over g may lose the desired saving. No nontrivial averaged gcd estimate is established. Results for related elliptic divisibility sequence gcds over number fields may be conditional; function-field analogues do not settle this case. The unresolved rough squarefree region and, more generally, unrestricted d>X^(1/3) remain open outside the specified sparse families. The periodic sieve density and first-obstruction tail are likewise not resolved. Do not mistake stronger structured thresholds for closing a whole contiguous interval.

No canonical paper or PR83 changes.
