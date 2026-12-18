# Largest archived primes: global eligibility exclusion and a 17-digit independent orbital phase

2026-12-18. Proof given (AI-derived with ChatGPT GPT-6.2; independent review pending) and observed exact computations. Continues two_primary_orbital_matching.md at input head 539c8458. Uses the canonical data/factorizations.json (complete and partial lists), not a claim to know the largest prime divisor of the uncomputed orbit. Primality of the listed large factors is inherited from the archived certifications; SymPy isprime was also replayed (its >64-bit probable-prime test is not a new primality proof). No full parity-tail estimate, original root-number recurrence, or Problem H resolution.

## 1. The five largest archived primes never contribute an eligible-prime minus on either branch

For a good prime p>=5, p!=23, let D(t)=t^6-30t^4-24t^2-1, beta=(69/p), chi(t)=(2t(1-t²)/p). A discriminant root t can be reached only if (1-t)(1+t²) is a nonzero square modulo p, since this is y² on J with z=1-t. Moreover the standard 2-isogeny descent squareclass sends z(nP) to 1 and z(nP+T) to 2. At these sextic roots z is a unit. Thus the additional necessary condition is (1-t/p)=1 on nP and (1-t/p)=(2/p) on nP+T. These are necessary conditions, not a claim that every such point is in the cyclic orbit. Compute the complete modular root list by gcd(D,X^p-X) using exact modular polynomial powering, then verify the three characters at each root. Both branches' archived prime divisibility and anchor characters were also independently replayed using rational chord addition.

In descending archive order:

| digits | archived anchor | beta | number of roots satisfying BOTH necessary accessibility tests AND chi=+1 (first, second branch) |
| --- | --- | --- | --- |
|119|12P|-1|0,0|
|88|11P+T|+1|0,0|
|63|9P+T|-1|0,0|
|43|8P|+1|0,0|
|42|9P|-1|0,0|
|42|10P+T|+1|2,2|

The largest prime is
63444875642234219830688037601870240082732857828883494817671516344727361247789078750329402859044190800003740275757566803.
Its only linear roots are t=56071464461620110358590571109712417420793308275021308569056889423994189035965294161805417200207530508431383524871624080 and -t mod p. At t, the curve-accessibility character is +1 and chi=-1. At -t, accessibility is -1 and chi=+1. Thus this prime is ineligible for ALL rational J points, irrespective of valuation. It also has beta=-1 and beta*chi=+1 at the accessible root, so both the raw split factor and the positive-even correction in the horizontal Z=RE decomposition are neutral. The 88-digit prime has an eligible accessible root on J(F_p), but its z squareclass is nonsquare while (2/p)=+1, excluding it from both designated orbit branches. The other three exclusions are likewise certified by the root table. The five exclusions concern the actual eligible-prime factors; the beta=+1 cases need NOT be neutral in the separately decomposed raw/correction representation.

The sixth prime, p0=514182363436225319787643322205506400496631, is actually eligible at 10P+T. Its order r0 exceeds 10^10 by exact baby-step/giant-step no-collision search (100000 by 100000); no exact order claimed. At translated-branch gap starts 9, 9+10 and 9+6630, its endpoint eligible bits are respectively (0,1), (0,0), (0,0). These give exact recurring single-prime gap-edge reversals at lags 10 and 6630 for m=9 mod lcm(10,r0). The latter lag also freezes the reduction periods 39 and 51, but not every factor or the full second-branch edge. Every fixed real open arc within this progression is recurrent by irrational rotation; no inference about other omitted primes.

## 2. Exact point counts and orders at two first-branch archival primes

The largest actually eligible prime at a first-branch archived anchor is 55102940955616303821050453 at 8P (beta=-1). The largest actually eligible AND beta=+1 prime at a first-branch archival anchor is

p=42860533277935211047396357 at 6P.

For these two primes we executed GMP affine Hasse-interval baby/giant searches yielding annihilators, then factored them and certified exact reduction orders by direct multiplication. A low-64-bit x hash is ONLY a lookup accelerator: all candidate integer annihilators are checked by full point multiplication. The two certified results are:

| p | #J(F_p) | r_p |
| --- | --- | --- |
|42860533277935211047396357|42860533277935966376271664|21430266638967983188135832|
|55102940955616303821050453|55102940955627903229953816|9183823492604650538325636|

For the first, group cardinality factorization is 2^4 * 11 * 61 * 107 * 769 * 48518230118844103; the point order has 2^3 instead of 2^4. For the second, group cardinality factorization is 2^3 * 3^2 * 3083 * 4177 * 165367 * 359381266199; the point order has 2^2 * 3 instead of 2^3 * 3^2. For each, check [r]P=O and [r/l]P!=O for every prime l|r (all l<2^64, deterministic SymPy checks); then r exceeds the entire Hasse interval width, so the displayed multiple of r in that interval is necessarily #J(F_p). Reproduction of the certificate does not require repeating the search. The original searches took 12.1 and 13.8 seconds, respectively.

## 3. A singleton q-phase, independent of every prime below almost 4.85e16

For p=42860533277935211047396357 write its order r=s*q with

    q=48518230118844103 (prime),
    s=441695144.

The two modular roots of D at p are +/-34065628120736603493711681; both are accessible, satisfy the first-branch squareclass restriction, and have chi=+1. In particular beta*chi=+1 for ALL accessible roots: the prime's raw factor is exactly its actual eligible sign and there is no positive-even correction at p.

There are just four points above the two roots. For each point Q and n=5,6 test [q]Q=[q*n]P, a necessary condition for Q=(n+s*k)P. None of the four passes for n=5; exactly one passes for n=6, namely 6P itself (mod p). Therefore on ALL starts m=5 mod s, the p-edge factor is exactly

    e_p(m)=(-1)^[m=5 mod r].

This uses equality of the POINTS, not merely x coordinates. It gives complete q-phase support on that progression without solving a giant discrete logarithm.

Set B=q-2 ceil(sqrt(q))-2=48518229678307019. By Hasse, #J(F_l)<q for every good prime l<=B. Thus every such reduction order is prime to q. Also l!=q, so all finite-depth local clocks at these primes are q-free; the exceptional vertical period 47965488 and prime 767397887 are q-free too. The prime q itself has no linear D root. Choose M divisible by 10, s, the exceptional vertical period and ALL good-prime reduction orders for l<=B (existence, not explicit enumeration), without including q. We can extend this to any additional FIXED finite collection of q-free eligible-prime clocks. On C={m=5 mod M} all original eligible-prime factors <=B are exactly frozen at the two endpoints. Write A(m) for the normalized horizontal edge -W_m W_(m+1) truncated to these primes and the single selected p (with fixed bad-place factors as in the established branch formula). For some a in {+1,-1},

    A(m)=a*(-1)^[m=5 mod q]   on C.

Here s|M, gcd(M,q)=1, and r=s*q, so the two phase predicates are equivalent on C. This is a SINGLE exact opposite phase after freezing an enormous initial prime population, not a heuristic about largest-prime randomness.

Choose any L with L=0 mod M and L=5s mod r. Compatibility follows from gcd(M,r)=s and q not dividing 5s. In particular L preserves the coarse progression and displaces the q phase nontrivially. For illustration 5s=2208475720 itself has hit bits (0,1,0,0) at vertices 5,6,5+5s,6+5s; it is NOT claimed to be divisible by the enormous M. The actual lags satisfying both congruences exist by CRT. Exactly a fraction 2/q of C has A(m)A(m+L)=-1; selecting only m=5 mod r produces disjoint directed reversing pairs at relative mass 1/q=2.06108095359e-17. This is much smaller than the 13/17 matching mass but protects all primes up to B. Absolute density among all starts is a further factor 1/M, and among arc-restricted starts a factor equal to arc length if not conditioning on the arc. No claim of a larger two-primary density bound.

## 4. Same lag on the two-layer circle

By the established vertical transfer, H_V=K H_W. Since M includes 47965488, both m+1 and m+L+1 are 6 mod that period; neither is an exceptional vertical class (+/-12930364), so the exceptional factor is identically +1 here. For L in the given CRT class, L alpha mod1 can approach any angle (irrationality of alpha). Fix any open circle arc on which G(theta)G(theta+alpha) is constant, then take a smaller closed subarc with interior and choose a positive L in the CRT class with near-return angle small enough to preserve the product on the subarc. Both A and A^V=KA reverse on the selected phase pairs there, infinitely often. More generally one may choose L with any specified limiting real angle. Each fixed arithmetic cell recurs with Haar arc measure; this is not recurrence of the full arbitrary prime tail.

With U=H_W/A the full signs still satisfy H_W=A U and H_V=K A U. On the selected pairs a simultaneous controlled reversal becomes simultaneous full preservation precisely when U differs across the pair. Thus eventual constancy of either family's node signs would require a negative omitted edge on at least one endpoint of every sufficiently late reversing pair for that family's controlled row. On C, for original constancy the disjoint arithmetic pairs alone give lower omitted-negative duty >=1/q. For companion constancy, fix epsilon>0 and choose the lag angle so small that the measure of the source arcs on which K is preserved exceeds 1-epsilon (the finitely many boundaries have measure zero). The selected source phase and target phase are disjoint; within each phase equidistribution on C gives the required successful pair duty at least (1-epsilon)/q. Endpoint losses at N are O(L)=o(N) for this fixed L. Since U and C are fixed, taking epsilon->0 AFTER the limiting lower density gives the same >=1/q bound. For a fixed positive-length test arc J, additionally restrict sources to the part of J whose translate by the lag angle remains in J; the loss in arc measure tends to zero as the lag angle approaches zero. The identical argument gives >=1/q conditional on C intersect J. There is no assumption that U itself equidistributes. The remaining q-primary primes above B and the wider omitted q-free tail are not controlled. An enormous prime-size cutoff does not make the infinite tail disappear, and the argument does not prove original positivity.

## 5. Reproduction

    python code/verify/pr93_largest_archived_prime_phase.py

reads canonical data/factorizations.json; exact modular root gcds, characters, rational divisibilities, point-order certificates, the singleton q-phase, and the 10^10 order exclusion all passed. The optional original point-order discovery:

    g++ -O3 code/verify/pr93_large_prime_hasse_search.cpp -lgmpxx -lgmp -o hasse_search
    ./hasse_search 42860533277935211047396357
    ./hasse_search 55102940955616303821050453

uses GMP. Main and PR83 unchanged. Full CI and independent review pending.
