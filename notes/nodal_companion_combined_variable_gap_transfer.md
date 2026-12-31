# Variable-gap support-resolved transfer and all-small-order-frozen real reversal pairs

2026-12-16. Continues d118265 (gap-two support transfer), long note sections71,79,89–90, and fixed-cutoff experiment p<=999983. Owner asks whether the previous variable-gap theorem can be used. New uniform combined envelope including the fourth norm and all mixed supports; a new matching construction which freezes ALL small reduction-order inherited signs, without selecting primary clocks, and reverses the exact fourth sign by real half-rotation. No full inherited-tail agreement estimate or positive-sign infinitude proved. Main and PR83 unchanged.

## 1. Combined-support variable-gap envelope

Use primitive homogeneous values of the three x-coordinate polynomials f_D(x)=D(1-x), f_H(x)=N(1-x), f_U(x)=2-x, degrees 6,8,1. These describe the three inherited norm components through D and the two fourth-norm components through H,U. For k>0 write x(kP)=a/b in reduced terms. The integral addition biquadratic is
 Q_k(x,w)=(b x-a)^2 w^2 - 2[(b x+a)(a x+2b)-4ab x]w+(a x-2b)^2.
Its vanishing on x(nP),x((n+k)P) follows from chord addition; it also describes x(Q±kP), with projective homogenization. For each ordered support pair i,j define
 E_ij(k)=Res_x(f_i(x),Res_w(Q_k(x,w),f_j(w))).
Every common prime outside the fixed leading-coefficient/bad-prime set divides this integer: both reduced coordinates are finite outside that set, and the cleared biquadratic identity and two resultants apply. This concerns prime support, not full valuation multiplicity. The x(kP) denominator need not be a unit for this cleared identity.

All nine resultants are nonzero except i=j=U,k=2. Indeed the geometric targets for D and H are single rational Galois orbits of sizes12 and16 (irreducibility and norms of (1-t)(1+t²), independently recomputed: -3456 and 41600/3759303514149, nonsquares). Translation by ±kP is rational; intersection of two transitive orbits would require equality, impossible for different sizes or a nonzero translation preserving a finite set. U corresponds to the rational pair ±(P+T); rational translations cannot meet the nonrational target sets. The two U points are separated by 2P (up to sign), so U/U intersects only at k=2. The addition biquadratic has no spurious roots in characteristic zero at these source targets: its w-leading coefficient is nonzero since x(kP) is rational and not 2, whereas D/H roots are irrational. The exceptional U/U case is the exact intermediate numerator cancellation from d118265, not an envelope error.

Heights of a,b are O(1+k²); all polynomial degrees are fixed. Fixed-size Sylvester determinants imply log|E_ij(k)| << 1+k², uniformly in k. Consequently the product of the nonzero envelopes over the nine support types has the same logarithmic bound. At the same endpoint the three different raw supports have only finitely many common primes by their coprime characteristic-zero polynomials. Include those in the fixed bad set. In particular for sufficiently large order thresholds this yields privacy across all six raw support slots (D,U,H at each end) at gaps k!=2. The partition of D into three inherited norms is already disjoint at one index.

There is a sharper elementary U/U order restriction for k!=2: if both points have x=2 modulo odd p, their difference is 0 or ±2(P+T)=±2P. Hence r_p=ord(P mod p) divides one of k,k-2,k+2. All are nonzero for k!=2, so r_p<=k+2. For k=2 use the exact gcd formula K_(n+1) instead.

## 2. Uniform integer incidence, even for adaptively chosen gaps

For r_p>R beyond the finite exceptional orders, Hasse gives p>R/2; each nonzero envelope therefore has O((1+k²)/log(2R)) distinct candidate primes with such order. A raw support of any of the three types has at most16 residue hits in the reduction orbit, hence at most 16(N/r_p+1) actual occurrences for n<=N. The number of starts with a high-order shared prime in ANY of the support pairings at fixed k!=2 is
 << (1+k²)/log(2R) * (N/R+1).
At k=2 omit U/U, whose exact shared factor is known. In contrast to the finite list of gap types in section90.4, union over every k<=L gives
 << (1+L³)/log(2R) * (N/R+1)
bad starts for ANY such gap and pairing (again omit U/U at k=2). Thus for L=N^{o(1)} and R=(1+L³) loglog N all these collisions can be discarded at o(N) cost simultaneously. This also permits a gap chosen depending on n. For one gap or a fixed finite number of gaps use the sharper quadratic threshold (1+L²) loglog N. Neither bound is an independence claim.

## 3. New matching construction using the explicit fourth sign

For odd n write v_n=G_n w_n where G=sgn d, w=original root sign, v=companion root sign. No exceptional correction on this parity. The negative real arcs A of G have certified total measure gamma in [.07685480232828,.07685480233128] (long note section95). They are enclosed in (.201,.205),(.464,.536),(.795,.799). Their translations by ANY real displacement in (.48,.52) have disjoint closures from A; this follows directly by rational endpoint comparison (checked in script). Hence a half-rotation takes every negative-G start to positive G, without requiring a near-return.

For every integer T>=12 choose an even positive k_T>max(T,2), divisible by lcm(1,...,T), and with k_T theta mod1 in (.48,.52). Such k_T exists by irrationality of the fixed elliptic angle theta; choose it before selecting the prefix length. A diagonal construction suffices: choose increasing thresholds N_T>=exp(k_T), tending to infinity, and for N use the largest T with N>=N_T. Then T grows arbitrarily slowly, k=k_T<=log N=N^{o(1)}, with the desired congruences and real displacement. No effective rate for T is claimed or needed here.

On every odd n<=N-k with G_n=-1, match n to n+k. The latter is odd and G_(n+k)=+1; sources and targets are disjoint and translation is injective. Equidistribution on odd indices and loss O(k) at the prefix end give gamma N/2+o(N) disjoint pairs. All original local signs of reduction order r_p<=T agree at endpoints exactly (including the fixed small factors using their archived periods; at 2,3 constant on this branch and at23 period divides10). This frozen set is finite, since an order <=T prime divides one of finitely many denominators x(jP). Unlike the earlier selected-primary matching, no low-order coordinate is deliberately changed. No factorization or prime-size restriction is needed for this freezing. Every fixed prime cutoff is eventually contained, though T(N) may grow very slowly.

Write w_n=L_T(n) Z_T(n) with L_T all frozen local signs, Z_T full remaining inherited tail. For each pair the exact transfer gives
 v_n v_(n+k) = - Z_T(n) Z_T(n+k).
Thus each agreeing-tail pair contains exactly one positive companion endpoint. If e_N is the count of matched pairs with disagreeing tails divided by N, then
 # {n<=N:v_n=+1}/N >= gamma/2-e_N-o(1).
We may discard o(N) pairs using the combined-support envelope above at order threshold R=(1+k²)loglog N. On the remaining pairs all high-order raw support slots are private, including the fourth-norm numerator and mixed inherited/fourth supports. The lower bound remains valid with e_N counted on the retained pairs. If the companion is eventually negative, every sufficiently late matched pair must have Z_T(n) Z_T(n+k)=-1, and in particular the private high-order inherited signs must compensate the intermediate-order product. Any fixed positive proportion of agreeing pairs along infinitely many prefixes proves positive upper companion density. This is a direct variable-gap criterion for the companion, not a proof of the tail agreement. Private support alone cannot supply it. The full fourth sign is explicit; no need to estimate or factor its private primes.

## 4. Executed exact checks and fixed-cutoff diagnostic

Actual local SymPy/Fraction run recomputed both nonsquare norms, 62 nonzero support resultants across gaps1,2,3,4,5,8,12 (all nine pairings except U/U at2), and 1175 exact gcd-stripping tests on positive rational points through24P. All passed. The U/U resultant vanished precisely at the excluded gap2. At gaps1,2,3,4,5,8,12 the H/H resultant bit lengths were 581,827,1246,1820,2533,5620,12036; D/H lengths321,498,794,1217,1736,4089,8868. The actual computation uses a homogeneous cleared x-coordinate addition polynomial, not the larger translation envelope of section79. No factorization needed. Script code/verify/pr93_combined_variable_gap_transfer.py includes the executed core and optional dataset diagnostic.

Actual pandas/NumPy run on the user's fixed cutoff 999983, same one million indices, independently rebuilt every truncated original sign from the 11894 prime-hit rows in the earlier scan. Exact equality on all rows. Selected even gaps120,3360,55440 are multiples of lcm(1,...,T) for T=6,8,12 respectively and their midpoint real displacements .48158482304124,.48437504515473,.49218824505313 lie well within (.48,.52) even with the archived theta error. In every selected pair G reversed and there was no duplicated endpoint. Exact counts:
T,k,pairs,truncated inherited agreement,disagreement,both companion+,both companion-,active frozen primes
6,120,38424,20841,17583,8819,8764,0
8,3360,38299,20777,17522,8782,8740,1
12,55440,36299,19940,16359,8223,8136,5
The truncated inherited agreement fractions are about54–55%, not zero. The frozen primes here are all active p<=999983 with r_p|k, possibly more than the small-order set. This is a practical demonstration at modest gaps, not an all-prime test, a growing-prefix asymptotic estimate, or a claim that the full cutoff is frozen by these particular gaps. The complete original dataset and prime-clock tables were supplied in previous chat turns; no new binary upload needed. No new full root-number computation, human review or CI. The mathematical gap is the full tail disagreement count, not another enlargement of the fourth-norm prime cutoff.
