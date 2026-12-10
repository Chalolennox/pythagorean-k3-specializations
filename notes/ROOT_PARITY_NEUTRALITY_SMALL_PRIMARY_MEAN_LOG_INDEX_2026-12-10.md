# Small-primary logarithmic index theorem and exact mean-log-loss criterion

AI-derived, independent review pending. Continues 935a845, 7ad3b22, d701d94, 93cd25a, 18ffdfd. New GRH theorem: the full small-primary part of the rank-one index up to p^(1/6), including arbitrarily high valuations, has a finite limiting mean on inert degree-one eligible places. Exact ambient local logarithmic expectation. The full weighted mean-log-index criterion is equivalent to the gamma-free Abel boundary finiteness, modulo prior GRH and summable full-torsion and twist sectors; not merely a sufficient pointwise estimate. The large-primary mean is not bounded adequately. No closure of negative inert tail, full exposure transfer or exact-neutral infinitude/finitude. Main and PR83 unchanged. Executed seven exhaustive finite-ring checks (526008 affine elements), no new rational-prime reduction scan or numerical zero computation.

## 1. Notation and finite-level estimates

J:y²=x³-2x²+2x, P=(1,1), N_p=#J(F_p), d_p=ord(P), I_p=N_p/d_p. Eligible degree24 L, K=Q(sqrt(-3)), xi quadratic character. Write n_L(p) for number of degree-one places of L over p; sum only good p outside fixed finite bad set. For p>=7, N_p even and N_p<2p, hence p does not divide N_p. All index primes are prime to p.

Use rank-one quotient count N_r^(1) as in 93cd25a and 18ffdfd: r|I_p implies N_r^(1)>=1. For prime power r=l^k, uniform ambient expected count <=6/r²; true affine image over L has bounded density, giving the same with fixed constant. GRH smooth positive permutation estimate (normalized degree sigma_1(r)) gives for r<=X^c, p~X,
 (log X)/X sum_(p~X) n_L(p) 1_(xi(p)=-1) 1_(r|I_p)
 << r^-2 + sigma_1(r) X^-1/2 log^C X.
This follows also from earlier harmonic normalized estimate after multiplying log X, using N_p~X. We use only r=l^k<=X^(1/5), so p not dividing r. Uniform constants fixed L,J,P. In particular for prime powers sigma_1(r)<=2r. No independence assumption on actual rational primes.

## 2. Small-primary logarithmic mean, including unbounded valuations

Define L_small(p)=sum_(l<=p^(1/6)) v_l(I_p) log l, L_large=log I_p-L_small. Take Z=X^(1/5). For X<p<=2X all l<=p^(1/6) satisfy l<Z for sufficiently large X. Truncate the small contribution at prime powers r=l^k<=Z. The omitted part can be nonzero only if some l<=p^(1/6) has l^k|I_p with l^k>Z. For such l choose its largest power r<=Z. It divides I_p and satisfies sqrt Z<r<=Z: if l>sqrt Z this follows from r>=l, otherwise r>Z/l>=sqrt Z (equal endpoint harmless). Thus the exceptional population has normalized mean count
 << sum_(sqrt Z<r<=Z, prime powers) (r^-2 + r X^-1/2 log^C X)
 << Z^-1/2 + Z² X^-1/2 log^C X.
Since log I_p<=log(3X), this gives a power-saving bound for the omitted log mean. All valuations, not just first powers, are included.

For any fixed B>=2, the normalized log mean contribution from B<r<=Z prime powers, with l<=p^(1/6), is bounded by
 << sum_(r>B) log r/r² + X^-1/2 log^C X sum_(r<=Z) r log r
 << (1+log B)/B + X^-1/10 log^(C+1) X.
Here upper bounds over all integers suffice. For r<=B every l is eventually <=p^(1/6); Chebotarev on the fixed affine division extension composited with LK gives convergence of each fixed-level term. Let delta_(l,k) denote Haar probability of (xi=-1 and v_l(I)>=k) on the actual joint affine/quadratic Galois image over L, with I interpreted via local quotient. Higher-degree places contribute o(X/log X) at every fixed level. Then
 lim_(X->infty) (log X)/X sum_(X<p<=2X) n_L(p)1_(xi(p)=-1) L_small(p)
 = C_small = sum_l log l sum_(k>=1) delta_(l,k) < infinity.
The constant is unconditional as a convergent Haar sum (bounded by the local quotient expectations), but transfer to actual growing small-primary mean uses GRH. One can make the convergence quantitative O((1+log B)/B + X^-c log^C X + B^C X^-1/2 log^C X + O(1/log X)) using effective finite-level Chebotarev for r<=B=(log X)^A and polynomial degree/discriminant bounds; the qualitative theorem suffices and no optimized uniform error claimed. Since n_L counts each eligible point twice by b signs, this mean is twice the corresponding point-weighted mean. No claim about full mean log I.

## 3. Exact ambient logarithmic local expectation

At a prime l outside fixed exceptional set, A uniform Haar in GL2(Z_l), u independent uniform Z_l², define I_l=[Z_l²:span(columns(A-I),u)]. Work on the 2x3 augmented matrix mod l. Put D=(l²-1)(l²-l). The number of A!=I with eigenvalue 1 is h=l³-2l-1, by (l-2) distinct eigenvalue classes of size l(l+1) and l²-1 nonidentity unipotents. Rank-zero probability for augmented matrix p0=1/(D l²); rank-one probability p1=h/(D l)+(1-l^-2)/D. Rank2 gives valuation0.

Conditional on any fixed residue matrix of rank1, a unit pivot eliminates one row and column; the remaining two entries are independently uniform in l Z_l, by Haar independence of higher digits and invertible elementary transformations (conditional on the pivot row and column). Thus expected index valuation is 1+1/(l²-1). In rank0 divide all columns by l, giving a uniform unconstrained 2x3 matrix, and valuation increases by 2. Expected index valuation for a uniform unconstrained 2x3 matrix is 1/(l³-1)+1/(l²-1): take minimum first-row valuation (geometric with tail l^-3k), then use unimodular column transformations to leave its primitive direction in the first coordinate; remaining two entries of independent uniform second row give independent geometric minimum with tail l^-2k. Thus exactly
 E v_l(I_l)=p1*(1+1/(l²-1))+p0*(2+1/(l³-1)+1/(l²-1))
 = l(l^4+l³-2l-1)/[(l-1)^3(l+1)^2(l²+l+1)].
Asymptotic l^-2+O(l^-3). For large l the joint image over LK is full affine by openness, so delta_(l,k)=1/2 Pr(v_l(I_l)>=k). Consequently C_small is sum of finitely many exceptional local means plus half the convergent explicit series sum_(l outside S) log l * E v_l(I_l). No numeric value for the actual exceptional local means asserted. Ambient values l=2,3,5,7,11 respectively 38/63,303/1664,3695/71424,19103/787968,175439/19152000. These are not the actual small-level exceptional means for J.

## 4. Exact equivalence of boundary finiteness with weighted mean log index

Let w(x)=(loglog(3x))^beta, beta>=0. Define
 S_beta=sum_(p good,inert) n_L(p) w(p) log I_p/(p log p).
The full small-primary part contributes finitely, since section2 gives bounded normalized mean, and dyadic contribution is O(w(X)/(log X)^2), summable for every fixed beta.

For large-prime factors l>p^(1/6), each contributes v_l(I_p) log l/log p between 1/6 and O(1), and w(l) comparable to w(p) uniformly (l<=N_p<=3p). Thus the large-primary sum is finite iff
 sum_(p inert good) n_L(p)/p sum_(l|I_p,l>p^(1/6)) w(l) < infinity.
All sums nonnegative. We may drop fixed exceptional l and p (finite contributions). We can also discard full-torsion identity A=I mod l in this last double sum, with summable errors under GRH: for p~X and X^(1/6)<l<=X^(5/12), complete splitting in Q(J[l]) has density O(l^-4) and normalized permutation degree1, so harmonic mass summed over l is O(X^-1/2/log X+X^-1/12 log^C X). For l>X^(5/12) necessarily l<=sqrt(3X), N_p=k l² and p≡1 mod l. Hasse yields p=k l²+a l+1 with k<<X^(1/6), |a|<<X^(1/12) (sign of a irrelevant). At most O(X^(3/4)) triples, hence harmonic mass O(X^-1/4). Bounded multiplicity and w(X) preserve summability. This repeats the complete splitting estimate of 93cd25a, not an assumption that full torsion is absent. When A!=I and l|I_p, H_l=1 by previous exact quotient identity. The discarded all-positive twist population has summable weighted mass by 7ad3b22 (or directly apply CRT with l>p^(1/6), monotonic r_l, bounded number of divisors). Moving twist primes q_i are o(l), so cannot equal p when l<=3p and l>p^(1/6) is large. The division prime p=l cannot divide N_p. We are left exactly with half the nonnegative coefficient series of 935a845, where p<=l^6 is equivalent to l>p^(1/6) for rational prime p. Therefore under the same GRH assumptions,
 lim_(sigma down1) log mathscr G_beta(sigma) is finite iff S_beta<infinity.
Equivalently, defining
 M(X)=(log X)/X sum_(X<p<=2X,inert) n_L(p) log I_p,
 finiteness iff sum_(j large) (loglog X_j)^beta M(X_j)/(log X_j)^2<infinity, X_j=2^j.
This is an equivalence of weighted summability, not a pointwise asymptotic equivalence of the means and not an equivalence to actual negative discrepancy (our criterion is still a majorant) or exact neutrality. A pointwise bound M(X)<<log X/(loglog X)^(beta+1+eta) remains sufficient. In particular M(X)=O((log X)^(1-eps)) with eps>0 would suffice. Neither is established for the large-primary component. The result identifies the mean loss log N_p-log d_p of the original rank-one point exactly, while proving finite limiting mean for all small-primary contributions.

## 5. Verification and literature

Executed Python exact exhaustive finite-ring check over GL2(Z/l^k) semidirect (Z/l^k)^2 for (l,k)=(2,1),(2,2),(2,3),(3,1),(3,2),(5,1),(7,1), counts 24,1536,98304,432,314928,12000,98784 totaling 526008. Index via gcd of all 2x2 minors of [A-I | u | l^k I]. Independently derived finite expectation recursion from rank probabilities and truncated geometric series; exact means 11/24,871/1536,19469/32768,35/216,14161/78732,149/3000,391/16464. All matched. These are ambient finite-ring checks, not actual arithmetic prime scan.

Rechecked Jones–Pappalardi–Stevenhagen, Locally imprimitive points on elliptic curves, 2026, Introduction and section2, https://doi.org/10.1017/S0305004125101795 : infinite splitting-condition error terms remain largely open for elliptic primitive roots under GRH. Average group exponent results (On the Average Exponent of Elliptic Curves Modulo p, IMRN 2014, https://academic.oup.com/imrn/article-abstract/2014/8/2265/689156) concern the exponent of the entire reduced group, not order of P. Strong exponent results therefore cannot be substituted for our rank-one mean. No general literature theorem found proving the required large-primary estimate for J,P. No claim of equivalence to full elliptic Artin conjecture. Main and PR83 unchanged.