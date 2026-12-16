# Well-rounded zero-twist sector: isogeny-weighted prime-order counting

2026-12-16. Status: Proof given, AI-derived; independent review pending. Continues zero_twist_compressed_relation_integer_tail.md at 0f0b91b. Uses canonical paper section on square x(nP), the rational dual isogeny, and standard fixed-number-field prime ideal Mertens theorem (equivalently Chebotarev with partial summation). New exact field-degree checks executed locally in SymPy. No assumption of distribution of exceptional primes or of independence of local masks. Gives a quantitative control of the bounded-index sector, including well-rounded lattices, not the full well-rounded tail. Main and PR83 untouched.

## 1. Count only targets in the isogeny image

Write D(t)=t^6-30t^4-24t²-1, z=1-t, b=1+t². Let K=Q(t0) for a root of D. Irreducibility follows from squarefree modular factor-degree patterns (3,3) at 5 and (2,4) at 29; no proper degree is compatible with both. Norm_K(z)=D(1)=-54, Norm_K(b)=64 (resultant), so z and zb are nonsquares. Also b is nonsquare in K: t0 has a simple residue root 3 at p=7 (D'(3) nonzero mod7), and b reduces to 3, a nonsquare in F7. The degree-one local embedding follows by Hensel, so this excludes squarehood in K. Consequently the field
    L=K(sqrt(z),sqrt(b))
has degree 24, and the twelve target points (z,y), y²=zb, form one orbit over Q; the 24 choices of t0 and the two individual square roots form one orbit too.

The rational 2-isogeny dual hatphi:J'->J has image described by squareclass z, with exceptional O,T irrelevant at discriminant roots. This is the canonical paper's descent map; P=hatphi(2,4) up to sign. At every good prime outside a fixed finite set, every accessible target A=hP has z a nonzero square, and because y²=zb, b is a nonzero square also. Define
    a_p=2 * #{t in Fp:D(t)=0, z and b nonzero squares}.
Then at most a_p hit indices modulo r_p are possible, rather than the uniform maximum 12. The number of degree-one prime ideals of L above p equals 2 a_p: for each such t there are four choices of the two square roots; each has a distinct simple specialization outside a fixed finite set, and conversely. This also follows from the transitive isogeny-preimage divisor. By the prime ideal Mertens theorem in L, higher-residue-degree primes contribute a convergent sum, hence
    sum_{p<=X} a_p/p = (1/2) log log X + C_L + o(1).
The constant is irrelevant for moving intervals. Ordinary Chebotarev alone gives the mean 1/2, while Mertens (or effective prime ideal theorem in the fixed field) supplies the o(1) interval difference. This factor 1/2 concerns a necessary condition for accessibility, not a claim that every point in the isogeny image is in <P>.

## 2. A further exclusion at index two

Write I_p=#J(Fp)/r_p, r_p=ord(P mod p). Since P lies in the dual isogeny image, I_p is even at every odd good prime. For p=1 mod8, J[2] is fully rational (the other roots are 1+/-i), and P is divisible by 2 in J(Fp). Indeed R=(2,4) in J' has square x-coordinate mod p because (2/p)=+1, so R lies in the image of phi:J->J', and hatphi(R)=+/-P belongs to 2J(Fp). Therefore <P> is contained in 2J(Fp), a subgroup of index 4, and I_p cannot equal 2.

In fact the mean a_p on p=1 mod8 is exactly 1/8. To prove this, let C=Q(zeta_8). L has a real embedding (choose the negative real root t0<-1, for which z,b>0), so L cannot contain i or sqrt(-2). It cannot contain sqrt(2) either. In the biquadratic extension over K, a rational class 2 becomes square iff one of 2,2z,2b,2zb is a square in K. The last with z factors have negative norms; 2b is nonsquare at the same p=7,t0=3 place since 2 is a square there and b is not; 2 is nonsquare at p=19,t0=2, a simple root, since (2/19)=-1. Thus L intersect C=Q and [LC:L]=4. Away from the fixed ramified primes, a degree-one prime of L above p=1 mod8 splits into four degree-one primes in LC; at other p there are none in LC. Apply prime ideal Mertens again to LC to obtain
    sum_{p<=X,p=1 mod8} a_p/p = (1/8) log log X + C_1 + o(1).
Consequently for index-two primes (a subset of p !=1 mod8),
    sum_{Y<p<=X,I_p=2} a_p/p
       <= (3/8) log(log X/log Y) + o(1)
as X>=Y->infinity, uniformly by the two Mertens expansions. No assertion that index-two primes have a natural density or that their set is a finite Frobenius condition.

## 3. Actual-integer incidence for bounded-index near-linear orders

Fix 0<delta<1 and integer K0>=2. Consider all n<=N with ANY discriminant hit at a prime p with N^delta<=r_p<=N and I_p<=K0. This includes all such well-rounded exceptional and rare hits, without any valuation or formal-depth restriction. Hasse and I_p<=K0 give p/r_p<=K0+o(1) uniformly as p->infinity, and N^delta/2<=p<=2K0 N for sufficiently large N. Each prime contributes at most a_p(N/r_p+1) indices. The sum of the +1 terms is O(pi(2K0 N))=o(N) since a_p<=12. Therefore
    limsup (1/N) # such indices <= (K0/2) log(1/delta).
For I_p=2 alone use section2 and p/r_p=2+o(1):
    limsup (1/N) # such indices <= (3/4) log(1/delta).       (*)
The o(1) is an actual-index count, not a Haar or independence assumption. Taking delta=3/5 gives (3/4)log(5/3)=0.38311921782449... < .433. This entire near-linear index-two sector by itself cannot compensate the .433 two-sided hybrid margin. In particular if every other omitted sector had o(N) incidence, both actual signs would follow. More generally the complement can have upper incidence below .433 - .383119... > .04988, or the analogous combined liminf criterion (the bound (*) is a limsup). This does not establish such a complement bound. If delta(N)->1 with N^delta(N)->infinity, (*) and its bounded-index generalization instead yield o(N) incidence. For r_p>N and p<=N (log N)^(1-epsilon), any fixed epsilon>0, the prime-count bound alone gives o(N) incidence, since each prime has <=12 hit indices and pi(N log^(1-epsilon) N)=o(N). These estimates apply to both baseline and rare signs, and can be subtracted from the omitted union as appropriate; the fixed finite primes can be included in the hybrid.

## 4. Genuine well-rounded obstruction beyond this sector

For a well-rounded ordinary lattice lambda>=c sqrt(r_p), at an actual hit (-n,1) belongs to the lattice, so r_p<=(n²+1)/c²<=O_c(N²). This limits the orders with r_p>N to a quadratic window, but places no polynomial ceiling on p. Two independent short basis vectors give simultaneous depth >=2 at an exceptional hit by the prior basis theorem; applying the denominator height bound to either one, or averaging over a bounded number of such vectors, still gives only log p=O(r_p). Counting all short vectors of length O(sqrt(R)) in r_p in [R,2R] gives O(R²) total logarithmic prime mass, which is too large to prove o(N) incidence even after depth-two multiplicity. No new generic simultaneous-GCD power saving is established. The recent literature on Wieferich fractions (Katz, Wieferich past and future, 2015, https://collaborate.princeton.edu/en/publications/wieferich-past-and-future/) formulates conjectural equidistribution; this is not a theorem controlling the moving short-residue count here.

A precise sufficient next estimate is: for the remaining accessible well-rounded prime-hit classes of order r in [R,2R], obtain a dyadic count B(R)<<R^(1/2)/(log R)^(1+epsilon), for either exceptional baselines or the relevant rare class population as counted separately. For baselines each class counts at most N/r+1. For r<=N the dyadic tail is O(N/sqrt(T)) as cutoff T->infinity; for N<r<=O_c(N²), the total is O(N/(log N)^(1+epsilon)). This is only a sufficient condition, not a claimed upper bound; substantially weaker short-residue weighted criteria are possible. The near-linear index-two sector is rigorously bounded above by (*) irrespective of that conjectural estimate. The generic lower-order sector, larger-index sectors and huge-prime r>N sectors remain open; absolute sign infinitude is NOT proved.

## 5. Executed arithmetic

Local SymPy factor-degree patterns: p=5 (3,3), p=29 (2,4). Norms z=-54 and b=64 verified by resultant. Simple roots checked at (p,t)=(7,3),(19,2); Legendre tests b mod7 nonsquare, 2 mod7 square, 2 mod19 nonsquare. The degree24 and cyclotomic disjointness deductions above follow from these finite exact checks. Numerical threshold .75 log(5/3)=.38311921782449304 evaluated in Python. No new prime scan, independent root-number engine or full CI. Human review pending.
