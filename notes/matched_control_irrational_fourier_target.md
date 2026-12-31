# Fourier spectrum of the matched-sextic uncorrected transfer

2026-12-21. Continues genuine_common_twist_transfer_square.md. Exact formulas with numerical integration, independent review pending. No proof of eventual-negativity exclusion claimed.

Use J:y^2=x(x^2-2x+2), x>=0 on its real locus. Let L=integral_0^infty dx/sqrt(x(x^2-2x+2)), and theta(x)=integral_x^infty dx/sqrt(x(x^2-2x+2))/(2L) on the positive-y branch, using the opposite real Lie group coordinate orientation if needed. Thus O has angle 0, T angle 1/2, and P has angle omega=theta(1)=0.295679873525343671... . It is irrational since P is nontorsion. Negative-y branch gives the negative angle. Functions in x are even functions of the circle angle.

The negative real root of D is -r, r=5.5480413859812764..., and t<=1 on J(R). Put a=theta(1+r)=0.10193365645973722487575..., ell=2a=0.20386731291947444975... . f(theta)=sign(F)=2*1_{|theta|<a}-1 on [-1/2,1/2]. Boundary values arbitrary. Exact complex Fourier coefficients fhat(0)=2ell-1, fhat(k)=2 sin(pi*k*ell)/(pi*k), k !=0. Real and even. On full original branch raw g_n=(-1)^n f(n*omega). On fixed parity progressions the rotation angles n*omega remain equidistributed.

For the companion off the exceptional p* residue, h(theta)=-sign(F*d). The negative d intervals are t in (alpha,-1) and (beta,1) with alpha=-1.041932114577014843..., beta=0.9586469497449220615... . Put b=theta(1-alpha)=0.20176336024309356396..., c=theta(2)=0.20432012647465632891..., e=theta(1-beta)=0.46412936506694956945... . I_d is indicator of b<|theta|<c or e<|theta|<=1/2 (d formula itself not defined at singular parameters). I_F=1_{|theta|<a} is disjoint from I_d. Therefore h=1-2I_F-2I_d, and
    hhat(0)=1-2[2a+2(c-b)+1-2e]
    hhat(k)=-2[sin(2pi*k*a)+sin(2pi*k*c)-sin(2pi*k*b)-sin(2pi*k*e)]/(pi*k), k !=0.
On odd/exceptions-neutral AP the uncorrected original is -f, companion h.
Numeric:
 k   fhat(k)            hhat(k)
 0  -0.592265374161051   0.438555769502598
 1   0.380425385981154  -0.241128358682859
 2   0.305031218795378  -0.435206719579660
 3   0.199296815128537  -0.058584755980394
 4   0.087183498472993  -0.215898089476957
 5  -0.007729869571059   0.112537083914084
 6  -0.068452222762870  -0.037154097657529
Reproduce with mpmath: substitute x=s^2 and s=z/(1-z), giving L=quad(lambda z:2/sqrt(z^4-2*z^2*(1-z)^2+2*(1-z)^4),[0,.5,1]). For theta(x) use same integrand from sqrt(x)/(1+sqrt(x)) to 1 and divide by 2L.

## Single irrational-frequency target
Define A_N=(1/N) sum_{n=1}^N C_n exp(-2pi*i*(omega+1/2)*n), actual correction C_n=(-1)^|A_n triangle I_n| (here A_n inside cardinality is eligible set, not Fourier mean). Since W_n=g_n*C_n, eventual W_n=-1 implies A_N -> -fhat(1)=-0.380425385981154... . Eventual W=+1 implies the positive coefficient instead. More generally for every integer k eventual negativity forces Fourier-Bohr coefficient at 1/2+k*omega to be -fhat(k), with irrational frequency for k!=0; positive case reverse sign. This is exact by equidistribution and Riemann integrability. No numerical fit. In particular any proof that limsup |A_N|<fhat(1) excludes either eventual constant sign. For positivity alone, showing liminf |A_N+fhat(1)|>0 suffices and gives a lower density bound:
    (1/N)# {1<=n<=N: W_n=+1} >= (1/2)|A_N+G_N|,
    G_N=(1/N) sum g_n exp(-2pi*i*(omega+1/2)*n) -> fhat(1).
Hence if A_N -> 0 then original positive signs have lower density >= fhat(1)/2 = 0.190212692990577... . Similarly for negative signs.

## Finite-prime Fourier vanishing and precise infinite-tail obstruction
For a fixed finite set S of primes >=5, C_n^S=(-1)^|K_n intersect S| is a product of finite local functions on compact closures of <P> in the p-adic groups. Each is approximable in empirical L^1 by periodic functions: away from a finite set of p-adic sextic roots the membership/finite valuation/character bits are locally constant. Neighborhoods of the finite exceptional points of arbitrarily small Haar measure exist since the closure of the nontorsion P is infinite and non-atomic. It has finite-index open subgroups (p-adic elliptic group), so a locally constant truncation on residue cosets gives a periodic integer sequence; uniform distribution of nP in its closure gives the requisite density bound. Equivalently one can use congruence truncations at growing p-depth. Therefore every finite-prime product has zero Fourier-Bohr coefficient at the irrational frequency omega+1/2: periodic exponential means vanish and the approximation error can be made arbitrarily small. This includes factors depending on exact local valuation parity, not just fixed-depth indicators.

If C_n were the limit of these finite-prime products in Besicovitch mean L^1 along the orbit, its irrational coefficient would vanish as well. But convergence for each fixed n as the prime cutoff grows says nothing about mean convergence; interchanging those limits is precisely the unproved arithmetic requirement. Under eventual negativity at least 0.203867312919474... density of mismatches must persist between C_n and ANY fixed finite-prime product. Indeed joint uniform distribution with finite periodic clocks yields mean(C*C^S)=-fhat(0)*mean((-1)^n*C^S), so absolute correlation <= |fhat(0)|. Periodic approximations give the same statement for finite-prime products with arbitrarily deep valuations. Also the correction's exact irrational-line spectral mass would have to be sum_{k !=0}|fhat(k)|^2=1-|fhat(0)|^2=4ell(1-ell)=0.6492217265698701... by Parseval under eventual constancy. This last value is conditional on eventual constancy (either sign); no unconditional bound on the actual irrational mass is proved.

Thus a genuinely arithmetic Fourier target is now a single nonzero irrational mode, with an exact necessary amplitude and phase. The common multiplier/transfer identities alone do not control it. Pointwise finite-prime expansions cannot justify disappearance of that mode without an additional uniform-tail argument.