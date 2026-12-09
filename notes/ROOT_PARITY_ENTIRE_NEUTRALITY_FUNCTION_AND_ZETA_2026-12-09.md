# Entire neutrality function and Hurwitz zeta representation

AI-authored; independent review pending. Revisits strong neutrality (complete eligible support empty), not the weaker common-inert support avoidance used in the recent multinorm notes. Exact original coordinates, factor products and Euler characters checked by Python Fraction; recursive Lucas certificates at n7 checked. No new neutral index or proof of infinitude. Main and PR83 unchanged.

## Definition and entire function

J:y²=x³-2x²+2x, P=(1,1), T=(0,0), t=1-x(Q), D(t)=t^6-30t^4-24t²-1, gamma=2t(1-t²). For branch Q=nP+epsilon*T, epsilon=0,1, and every p>=5, set d_p=ord(P mod p). Define R_p^epsilon subset Z/d_p as the residues at which Q mod p is finite, D(t)=0, and gamma is nonzero square mod p. All p>=5 are good for J; include p23 for complete eligible-support neutrality. There are at most12 such residues, even at p23; any given rational t_n reduces to finite t if p divides the primitive sextic, and if denominator divisible by p the primitive sextic is a unit. For indices with Q=O assign empty support. The earlier norm triple was described as positive ideal norms of three disjoint populations covering the eligible support; under that convention all-one iff strong neutrality. Exact separate three population definitions not needed and their source was not recovered. This construction is unequivocally for complete eligible support, and not for the weaker Bad(t) of e308c14.

Define K_{d,r}(z)=[sin(pi(z-r))/(d*sin(pi(z-r)/d))]^2 with removable values. The unsquared ratio is the average of d exponentials exp(i*pi*(d-1-2j)*(z-r)/d), j=0..d-1. Thus K entire and |K|<=exp(2*pi*|Im z|), nonnegative on real axis. At integer n equals 1 if n=r mod d and 0 otherwise; derivative at every integer is zero, from the Taylor expansion at the removable poles and double zeros.

Define Z_epsilon(z)=sum_{p>=5} p^-2 sum_{r in R_p^epsilon} K_{d_p,r}(z). Normal convergence, entire exponential type <=2*pi, real on real axis, nonnegative, uniformly almost periodic on real line (uniform limit of periodic trigonometric polynomials). At integer n equals a_n=sum_{p eligible at n} p^-2, hence zero exactly when complete support empty. For noninteger real x every nonempty kernel positive, so no additional real zeros provided at least one active prime. For epsilon0, p83 order39 residues12,16,23,27 explicitly verified. For any neutral integer, Taylor quadratic coefficient c_n=sum_{p,r} pi²/(p²*d_p²*sin²(pi(n-r)/d_p))>0, since all residues are non-hits. Therefore every real zero is exactly double. More generally at every integer Z'=0, and c_n=Z''(n)/2 equals sum of positive contributions from non-hit kernels minus sum over hit primes of pi²*(1-d_p^-2)/(3p²). Branch1 also has active primes (e.g. original nonneutral indices; same formula applies). No equivalence with RH.

## Exact arithmetic replay and nonreal zeros near 7

Python Fraction addition for nP, plus T for translated branch. At n9, t=360706316862320/1115133122044881, abs primitive sextic equals product [599,27269502419,505725298418800171,941088050120417071,949422469729513196700385704989772978754361]; all Euler(gamma)=p-1. At n3+T, t=31/49, abs primitive sextic=2*3³*23*83*2060749; all three p>=5 Euler(gamma)=p-1. Archived factors from main:data/factorizations.json (its N removes 2,3); no fresh primality proof for these two complete entries. Both neutral.

At n7, t=-1471207920/119924401, abs primitive sextic exactly 2479847*6272027*346414885467478394713*1504836637469463028067. Euler(gamma)=-1,-1,+1,+1 respectively. Hence a_7=346414885467478394713^-2+1504836637469463028067^-2 in (0,2*10^-40). p83 active residue12 provides c_7>=pi²/(83²*39²)-pi²*a_7/3>10^-7. Z'(7)=0. On |z-7|<=1, uniform entire bound 12*exp(2*pi)*sum_{m>=5}m^-2<10^4. Cauchy Taylor remainder after quadratic term on |z-7|=r=10^-16 bounded by 10^4*r³/(1-r)<2*10^-44. Thus c_7*r²>10^-39>a_7+remainder. Rouche theorem with c_7(z-7)^2 gives exactly two zeros counted with multiplicity in this disk. No real zero in disk because all real zeros are neutral integers, and 7 is not neutral. Conjugation symmetry implies distinct conjugate nonreal pair, both simple. This disproves the naive all-real-zero analogue of RH for this specific entire function and weights. It does NOT disprove infinitude of real zeros. The tiny distance reflects the large size of isolated eligible primes at 7P.

Fresh primality certification for all four n7 factors: recursive Lucas, factor p-1 fully, product check, find integer a<1000 with pow(a,p-1,p)=1 and gcd(pow(a,(p-1)//q,p)-1,p)=1 for all q|p-1, recursively starting at 2. Actual SymPy factorint and Python modular checks passed. Top-level rows p:a:factorization:
2479847:5:2*1239923
6272027:2:2*479*6547
346414885467478394713:10:2³*3*17*83*10229591467856083
1504836637469463028067:2:2*7*61*7817*121493*1855410959.
Other intermediate factors p:a:factorization:
1239923:2:2*41*15121
15121:11:2^4*3³*5*7
479:13:2*239
239:7:2*7*17
6547:2:2*3*1091
1091:2:2*5*109
109:6:2²*3³
10229591467856083:3:2*3*7*243561701615621
243561701615621:2:2²*5*12178085080781
12178085080781:3:2²*5*1181*18899*27281
1181:7:2²*5*59
59:2:2*29
18899:2:2*11*859
859:2:2*3*11*13
27281:6:2^4*5*11*31
7817:3:2³*977
977:3:2^4*61
121493:2:2²*7*4339
4339:10:2*3²*241
241:7:2^4*3*5
1855410959:19:2*113*647*12689
647:5:2*17*19
12689:3:2^4*13*61.
Remaining small factors certified recursively as above, can reproduce directly.

## Near-zero recurrence and dichotomy

Fix neutral n0=9 for branch0. For B>=83 let M_B=lcm(d_p:p<=B,p>=5), choose positive multiples m_B of M_B with m_B increasing unbounded, n_B=n0+m_B. All p<=B kernels exactly periodic under shift m_B. For complex |h|<=1,
|Z(n_B+h)-Z(n0+h)|<=24 exp(2*pi*|Im h|) sum_{p>B}p^-2<=24 exp(2*pi*|Im h|)/(B-1).
At real integer n_B, 0<=Z(n_B)<=sum_{p>B}p^-2. At n0 double zero with c>0, for small radius rho, min_{|h|=rho}|Z(n0+h)|>=c*rho²/2. Choose rho=C/sqrt(B) with fixed sufficiently large C and B large. Rouche yields exactly two zeros in each disk |z-n_B|<rho, counting multiplicities. For disjoint disks (choose n_B increasing sufficiently), either double real neutral zero at n_B or distinct conjugate nonreal pair. Hence either infinitely many real neutral indices, or infinitely many nonreal pairs approaching real axis as real parts tend to +infty, or both. Finite-prime approximation cannot distinguish alternatives. This is an exact analytic form of moving-tail issue, not a solution.

## Genuine Hurwitz zeta representation

For Re(s)>1 define D_epsilon(s)=sum_{n>=1} a_n n^-s. Write residues as r=1,...,d_p (zero represented by d_p). Absolute convergence and progression summation give
 D_epsilon(s)=sum_p p^-2 d_p^-s sum_{r in R_p} zeta(s,r/d_p).
Each periodic incidence has summatory discrepancy <=|R_p| from density |R_p|/d_p, so A(x)=sum_{n<=x} a_n=rho*x+O(1), rho=sum_p |R_p|/(p²*d_p). Consequently D_epsilon(s)-rho*zeta(s) extends holomorphically to Re(s)>0 by partial summation of bounded discrepancy. The weighted zeta series has simple pole at s=1 if rho>0. Hurwitz zeta definition/meromorphic continuation reference https://dlmf.nist.gov/25.11. This is first-moment information only, not neutral zero count. Neutral Dirichlet series C(s)=sum_{n>=1,a_n=0} n^-s = lim_{lambda->infty} sum_n exp(-lambda*a_n)n^-s for Re(s)>1 by dominated convergence. Limit not uniform toward s=0; cannot infer infinitude from pole of D. Infinitude equivalent to C(s)->infty as real s decreases to 0 in extended nonnegative sense. Need lower bounds on exact zeros rather than near-zero pairs. No claim of analytic continuation of C or RH implication.

Scope: choice p^-2 gives convenient normal convergence, not unique. The analytic function differs from Riemann zeta, and does not inherit its functional equation or Euler product. Near-zero theorem and explicit nonreal pair identify exactly why a naive critical-line claim fails. No new neutral index.