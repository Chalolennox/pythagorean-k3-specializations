# Real-zero companion functions and complementary phase counting

AI-authored; independent review pending. Continues b432eaf and 5397d0d; use Riemann coordinates s=1/2+iz. Strong neutrality, original p^-2 weights; all-one interpretation conditional on earlier norm triple convention. No new neutral index or proof of infinitude. Actual container Python/SymPy and mpmath calculations this turn, prior 642-prime table /tmp/neutral_active_100k.json (not regenerated). Main and PR83 unchanged.

## 1. Hardy obstruction and Herglotz cotangent representation

Hardy's sign-change proof for Riemann zeta (DLMF 25.10) cannot directly apply to Z(x)>=0; all its real zeros are double. Let a_n=Z(n), n in Z, a_0=0. H(z)=sum_n a_n(1/(n-z)-n/(1+n²)), odd meromorphic Herglotz function. Since each prime's residue set is invariant under negation, regularization constants cancel and
 H(z)=-sum_p (pi/(p² d_p)) sum_{r in R_p} cot(pi(z-r)/d_p).
This follows from the symmetric partial-fraction formula for cotangent, normal convergence off integers (uniform summable bounds on compact subsets), or by differentiating both sides and checking oddness. Independent exhaustive finite-field walk of P at all primes 5<=p<=83 this turn verified first active prime83, d83=39, R83={12,16,23,27}. Thus put A=sum_active p^-2<=1/82 and C=sum_active |R_p|p^-2<=12/82, by integral comparison with all integers >=83. At integer n,
 H(n+w)=-a_n/w+g_n(w).
The regular part g_n analytic on |w|<1, g_n(0) real. Cotangent bound |(pi/d) cot(pi j/d)|<=1 for nonzero integer residue j (reduce to |j|<=d/2). The constant term at hit residue is zero, so |g_n(0)|<=C. Also g'_n(w)=sum_{m!=n} a_m/(n+w-m)^2, hence |g'_n(w)|<=A*pi²/(3*(1-|w|)^2)<0.072 for |w|<=1/4. Thus |g_n(w)|<0.2 uniformly there. This proof does not need completeness of large prime table.

## 2. Two real-zero entire functions

G_+(z)=sin(pi z)(H(z)+1), G_-(z)=sin(pi z)(H(z)-1). Both entire since pole cancellation, G_+-G_-=2sin(pi z), G_+(-z)=G_-(z). Nonreal zeros impossible: sin has only real zeros and H cannot attain real values off real axis. For neutral n, both vanish simply since |g_n(0)|<1. For nonneutral n, both equal -pi*(-1)^n*a_n!=0. So their common zeros are exactly neutral integers. In s coordinates Psi_±(s)=G_±(-i(s-1/2)), both all zeros on Re s=1/2, and Psi_+(1-s)=Psi_-(s). Not a theorem about Riemann zeta, not a claim individual companions satisfy the original Xi symmetry.

For a_n>0, solving H(n+w)=lambda with lambda=±1 amounts to -a_n+w(g_n(w)-lambda)=0. On |w|=2a_n<=2/82<1/4, compare -lambda w with -a_n+w g_n(w): latter modulus <1.4a_n<2a_n. Rouche gives exactly one solution in disk, simple, real by Herglotz. All real solutions must belong to these disks: if dist(x,Z)>=1/4, cot formula gives |H(x)|<=4C<1, since distance to every residue lattice >=1/4 and |(pi/d)cot|<=1/dist. If dist(x,Z)<1/4, local expression yields |w|=a_n/|g_n(w)-lambda|<1.25a_n (none if a_n=0). Thus each companion has exactly one simple zero per integer cell [n-1/2,n+1/2], no others. Write x_n^- for G_- zero (lambda=1), x_n^+ for G_+ zero (lambda=-1). At nonneutral n, x_n^-<n<x_n^+; both n at neutral.

Uniform expansion w_lambda=a_n/(g_n(0)-lambda)+O(a_n²); explicit error <=4*0.072*a_n²/(|g_n(0)-lambda|) <=0.34a_n². In fact using |w|<1.25a_n and denominator>=1-C gives error <0.14a_n². Consequently
 x_n^+-x_n^-=2a_n/(1-g_n(0)^2)+O(a_n²),
 and 1.99a_n<=gap<=2.06a_n from the sharper bound, also true at a_n=0. In contrast to Z's off-axis height ~sqrt(a_n), companion gap linear in a_n. No improvement in information-theoretic detection of exact zero: gap may be extremely small.

Both G are sine-type entire of exponential type pi: sin(pi z)/sin(pi(z-r)/d) is (up to sign) a finite sum of d exponentials, bound d exp(pi(1-1/d)|Im z|). Multiplying cot factor by sin therefore bounded by pi exp(pi|Im z|) per term before weight. This yields global upper exponential bound. For |y|>=1, |H(x+iy)|<=sum p^-2 |R_p|*(pi/d_p+1/|y|)<=C(pi+1)<1, by |cot(u+iv)|<=coth(|v|)<=1+1/|v|. Hence |H±1| uniformly bounded away from zero there; |G±| comparable to exp(pi|y|), proving sine type. Each has exactly N zeros in [1/2,N+1/2]. Common zeros count remains unknown.

## 3. Cayley transform and fixed real-line phase count

Theta(z)=(H(z)-i)/(H(z)+i) is holomorphic in upper half-plane, |Theta|<1, extends across real line (poles of H removable, value1), unimodular on real line. At integer n nonneutral Theta(n)=1 exactly; neutral Re Theta(n)=(g_n(0)^2-1)/(1+g_n(0)^2)<=-0.95 by C bound. This is a uniform signed separation at the boundary, but cannot evaluate it by uniform prime truncation: any nonneutral n hit only above cutoff is still neutral for truncation. No continuous interpolation sign-change argument follows (crossings between integers need not be neutral).

Lift continuous real phase phi(x) with exp(i phi(x))=Theta(x). Away from poles phi'(x)=2H'(x)/(1+H(x)^2)>0, extends across each pole with phi'(n)=2/a_n. Between poles take phi=pi+2arctan H plus integer multiple of 2pi. At each pole the branch increments by 2pi (H jumps from +infinity to -infinity). At half-integers |H|<=2C by cot bound. Thus for N>=1 integer and S(N) exact number neutral indices 1..N,
 [phi(N+1/2)-phi(1/2)]/(2pi)
 =N-S(N)+(arctan H(N+1/2)-arctan H(1/2))/pi.
Boundary error <=2 arctan(2C)/pi <0.19<1/2. Exact count S(N)=N-round((phi(b)-phi(a))/(2pi)), without a shrinking-strip boundary. Phase can be integrated on the real axis, but its derivative has arbitrarily narrow potentially unresolved peaks 2/a_n. This is not an efficient algorithm or a lower bound for S(N).

Theta zeros are H=i solutions. Same Rouche proof with lambda=i yields exactly one simple zero z_n in upper half-plane |z_n-n|<2a_n for each nonneutral n, expansion n+a_n/(g_n(0)-i)+O(a_n²) with error <=0.12a_n². No others: for y>=1/8, Im H<=A*pi*coth(pi y)<1 by integer Poisson kernel sum; for 0<y<1/8 and nearest integer n with |z-n|>=1/4, Im H<=A*(2+pi²/8)<1 by isolating n and summing reciprocal half-integer squared distances. In remaining disks |w|<1/4 use local equation |w|<1.25a_n and no solution at neutral n. In particular .97a_n<Im z_n<1.01a_n for nonneutral n. Exact neutral count is also N minus number of Theta zeros with 1/2<Re z<N+1/2, Im z>0. All complementary zeros lie in 0<Im z<2/82. This is a fixed-height half-strip count, but its open boundary at Im z=0 still requires detecting tiny heights. Standard meromorphic inner factorization would give phase derivative as sum of Poisson kernels of these zeros; not needed for count proof.

## 4. Actual numerical checks

Independent finite-field walk for p<=83 as above. Prior table 642 active primes through100000 gives A_B=.0002438576294921142, C_B=.0008067505500243444 (float sums). Numerical cotangent H_B values and mpmath 55-digit local root computations for truncated companions and Theta: at n=3,6,12,16, a_B respectively 1.06101921505798e-5,2.09614387294316e-8,.000145161903698803,.000190201965129566; regular g_B respectively 1.50141989311209e-5,3.37976475813723e-5,5.70294334003556e-5,-7.39807388649739e-6. Companion gap divided by a_B respectively 2.000000000314666,2.000000002284127,2.000000001726601,1.999999994358644. All roots consistent with uniform theorem; numerical (not certified enclosures). At n7 truncation has a_B=0 but full a7=8.774698148757036e-42 from prior complete certified factorization c507d79. Full companion gap thus rigorously between 1.99a7 and2.06a7, about 1.75e-41; Theta height between .97a7 and1.01a7. At n9 both full companions share exact zero. No new primality proof this turn.

Finite-table pole counts (N,poles,neutral-in-truncation,phase change/2pi via exact lift formula with numerical endpoint cot sums):
10,5,5,5.000040268342706
20,9,11,9.000006581122811
39,16,23,15.999998199621205
100,47,53,47.000062554368995
1000,381,619,381.0000037179379
10000,3777,6223,3776.999905301627.
These evaluate the endpoint correction using the finite pole count, not independent numerical phase unwrapping. They illustrate size of boundary error, not independent evidence for full counts. At n7 the full phase derivative is 2/a7 about 2.279e41 despite truncation incorrectly giving Theta(7) near -1. This explains why fixed real-line integration is not automatically easier than shrinking-strip counting.

Replay: for each p,d,r in table, H_B(x)=-sum pi/(p²d) cot(pi(x-r)/d). At integer n omit r=n mod d for regular part at w=0; for nonzero w in hit term use (1/w-(pi/d)cot(pi w/d))/p². Solve -a_B+w(g_B(w)-lambda)=0 for lambda in (1,-1,i), initialized a_B/(g_B(0)-lambda), mpmath dps55. Pole counts by exact residue membership. Small-prime first-active verification via walking P to O and testing D(t)=0 and Euler(gamma)=1. No global lower bound for common zeros.