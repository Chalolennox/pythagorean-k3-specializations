# Affine sieve of translated sextic points removes the growing-cofactor loss

AI-authored; independent review pending. Continues 063d3d8, 2059088, 7242ac6. Strong neutrality and original p^-2 weights. No new exact neutral index or infinitude proof. Actual Python/SymPy enumeration of finite affine densities and integer gcd/lcm tests on prior 642-active-prime table /tmp/neutral_active_100k.json (not regenerated this turn). Main and PR83 unchanged.

## 1. Necessity of simultaneous divisibility

Fix Q0=9P, an exactly neutral seed, and M0 the B³ prime-power-saturated period of 7dfc1fc: all ell<=H(B) to their maximal exponent allowed by H(B³). For B<p<=B³ and a prime compatible with the progression Q0+[M0 k]P (some k integer), there is a sextic point Q in D reducing at a suitable place to an eligible point on that progression. Residual order e=d_p/gcd(d_p,M0) has all prime factors>B, or equals1. In the latter case no compatible hit because Q0 is neutral. Hence the order of red(Q-Q0) divides e, is >1, and is coprime to every auxiliary prime q<=B. It follows that red(Q-Q0) belongs to [q]J(F_p) for every q<=B. This holds uniformly over the whole interval up to B³, regardless of the cofactor of a large prime in #J(F_p). Enlarging M0 by divisibility can only remove compatible primes, never add them.

Work over the fixed field K_Q=Q(Q), not necessarily the entire splitting field. For each eligible point in F_p outside finitely many bad primes, simple x-root and nonzero ordinate lift by Hensel to Q_p; this gives a degree-one prime of one of the finitely many K_Q at which the corresponding Q reduces to the desired point. One may take a field per conjugacy class or sum over all twelve without needing irreducibility of the full point divisor. Discard finitely many exceptional rational primes once B large. By translated torsion theorem 7242ac6, R=Q-Q0 is nontorsion in J(K_Q). The non-CM adelic affine open-image theorem for a nontorsion point over a number field supplies a finite-index closed image in Aff2(Zhat); therefore mod-q representations for all q outside a fixed finite exceptional set are full and independent. Reference Jones, Pappalardi, Stevenhagen, Locally imprimitive points on elliptic curves, section 2, discussion around (2.8), https://doi.org/10.1017/S0305004125101795 (publisher text checked). No assumption of joint independence among twelve different translated points; finite union bound over fixed fields suffices.

## 2. Exact local affine density

For AGL2(F_q), pair (A,v), a fixed point of the affine action is equivalent to v in im(A-I), exactly local q-divisibility of R by good-reduction finite etale multiplication-by-q and Frobenius fixed points. The number of A with rank(A-I)=0 is 1, rank1 is q³-2q-1, rank2 the remainder. Nondivisible affine count
 (q³-2q-1)(q²-q)+(q²-1)=(q-1)³(q+1)².
Divide by q²|GL2(F_q)|=q³(q-1)²(q+1), giving beta_q=(q²-1)/q³=1/q-1/q³. This is a nondivisibility density, NOT the density of q dividing the full reduction order (higher q powers may matter). beta_q/(1-beta_q)>=1/q for q>=2. Exact actual Python exhaustive loop over all four matrix entries, det!=0, rank(A-I) and number of excluded translations q²-q^rank, independently checked q=3,5,7,11,13. Rows q,rank0,rank1,rank2,excluded,total:
3,1,20,27,128,432;
5,1,114,365,2304,12000;
7,1,328,1687,13824,98784;
11,1,1308,11891,144000,1597200;
13,1,2170,24037,338688,4429152.
No claim actual full image at these small primes. The auxiliary sieve dimension remains one: when A-I invertible, every v allowed, so adding more points or conditions solely about divisibility cannot make the leading excluded density exceed 1/q+O(q^-2). Crucial improvement is removing the cutoff q>2L, not changing the sieve dimension.

## 3. Uniform compatible-prime bound

Use Zywina Theorem3.3 for each fixed K_Q, F=Q, independent family of mod-q affine representations away from fixed exceptions, |AGL2(F_q)|<q^6 (r=6); at good places of characteristic !=q, division point fields unramified because [q] on the good abelian scheme is finite etale and the section R extends by properness. Allowed affine elements are those with fixed point, conjugacy invariant and nonempty. Actual PDF pp.13-14 inspected this turn, https://pi.math.cornell.edu/~zywina/papers/LargeSieve.pdf. For x in [B,2B³], choose unconditionally Q_sieve=c(log x/(log log x)^2)^(1/36), or under GRH for the relevant affine division-field Dedekind zeta functions Q_sieve=x^(1/42) (r=s=6, error O(Q_sieve^19 sqrt(x) log x)=o(x/log x)). Both <B for large B. The sieve denominator is >= sum of mu(d)^2/d over squarefree d<=Q_sieve supported outside the finite exceptional set, hence >> log Q_sieve by the harmonic-sum decomposition in 063d3d8 with a fixed excluded product. Thus count of degree-one primes satisfying all local divisibilities <= count of prime ideals of norm <=x satisfying the affine sieve << x/(log x W), W=log log B unconditionally, W=log B under GRH. Finite union over K_Q gives
 # {B<p<=min(x,B³): p compatible with M0 progression} << x/(log x W).
No factor log(2x/B) appears. Uniformity follows from fixed fields, fixed representations, and Q_sieve<B throughout x<=2B³. This is a bound on compatible primes, not all primes with large factor of group order.

## 4. Selective saturation without cofactor loss

Take Y=B W. Add d_p only for primes p<=Y compatible with M0, i.e. M=lcm(M0, those d_p). By affine bound there are O(B/log B) such primes, each costs O(log B) in log M. Hence log M=O(B). All p<=Y absent on new progression through Q0, either because already incompatible or because their orders now divide M and seed neutral. For p in (Y,B³] compatible with M, they were compatible with M0, and new residual order remains >B. Weighted sum over dyadic blocks of compatible primes p>Y up to B³ is O(1/(W Y log B)) by section3; final block can use x<=2B³. For K>=B², using <=12(1/B+1/K) incidence, plus trivial all-prime tail beyond B³,
 (1/K)sum a_(9+Mk) << 1/(B W Y log B)+1/(K Y log Y)+1/(B³ log B)
 << 1/(B² log B W²).
Compared to 063d3d8, gained factor (log W)^2 in weighted tail, log W in strip width. Choose B proportional to eps log X with sufficiently small constant to ensure M<=X^eps; K=floor((X-9)/M)>>X^(1-eps). Markov and uniform local zero law yield, for each fixed eps in (0,1), with constant C_eps and large integer X, unconditionally
 N(X, C_eps/(log X sqrt(log log X) log^(3) X)) >>_eps X^(1-eps),
and under GRH
 N(X, C_eps/(log X (log log X)^(3/2))) >>_eps X^(1-eps).
log^(3) denotes triple iterated natural log. Same original entire function. GRH here includes affine division fields over K_Q, not only linear torsion fields or ordinary RH. Exact Jessen derivative rounding gives the corresponding lower bound at slightly larger boundary height not containing a zero. No lower bound at exp(-C X²).

## 5. Actual finite arithmetic tests

Using existing active list through100000, H0(B)=B+2+floor(2sqrt B) >=H(B), construct M0 with saturation through H0(B³). For p in (B,Y], g=gcd(M0,d_p), count rough active if d_p>g and compatible if any r congruent9 mod g. Verified every compatible has d_p/g>B. Compute log10 of lcm of M0 with each list minus log10 M0. At Y=4B (B=83,149,307,1000,10000), counts rough vs compatible equal respectively 1,0,0,2,8, and conditional partial tail means reproduce prior 7dfc1fc. Thus no numerical gain at those examples. At Y=100000:
B,rough active,compatible,extra log10 period all rough,extra log10 period compatible
83,461,138,1031.3445,474.3216
149,415,130,1007.9045,454.5517
307,342,125,943.2017,437.8780
1000,235,105,772.8541,383.6427
10000,48,41,202.8996,173.5614.
For B1000,Y10000 counts11,9; log10 cost32.6601 vs26.3201. All tests relative to finite archived active list; not asymptotic evidence and not a new complete prime scan. Exact compatibility and lcm computed by integer operations, displayed logs rounded. These finite tests illustrate why selective incorporation must use compatibility, rather than just roughness.

## 6. Remaining limit

Affine local divisibility conditions cannot improve sieve dimension beyond one because absence of q-torsion automatically satisfies them for every point. The improvement comes from using conditions at all q<=Q_sieve even for growing cofactor, not from more than dimension one. Further exponent savings would need different input (stronger global distribution, or finer arithmetic structure beyond these local congruences). Near-real pairs still need not be actual neutral roots. No new neutral index or proof of infinitude.