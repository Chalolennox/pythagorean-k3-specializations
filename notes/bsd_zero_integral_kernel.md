# Zero-integral two-scale explicit formula: exact conductor cancellation

2026-12-20. Follow-up to bsd_full_relative_prime_bound.md. Uses the same original orbit subset S={n=2 mod4,d_n>0}, exact relative sign -1, and known positive algebraic ranks outside finitely many exceptions. Under eventual original analytic rank one, Delta_n=analytic rank(E_n)-analytic rank(V_n)<=-1 eventually on S. The goal remains to contradict this, with conversion to general algebraic rank jumps conditional on the claimed BSD rank equality.

## 1. Standard zero-integral kernel

For L=log X, h_L(gamma)=(sin(L gamma/2)/(L gamma/2))^2 is the triangular explicit-formula test used in the predecessor note. Take rational 0<a<1 and

    H_{a,L}(gamma)=(h_L(gamma)-a h_{aL}(gamma))/(1-a).

Then H(0)=1 and integral_R H=0 because integral_R h_L=2pi/L. Under the usual Fourier convention of Watkins et al., section 7 (https://magma.maths.usyd.edu.au/~watkins/papers/RANK7.pdf), the kernel on the prime side is

    G(u)=[F_L(u)-a F_{aL}(u)]/(1-a),
    F_L(u)=(1-|u|/L)_+/L.

For positive u,
    G(u)=u/(a L^2)                         if u<=aL,
         (1-u/L)/((1-a)L)                  if aL<=u<=L,
         0                                otherwise.

Thus the conductor term is removed exactly because G(0)=0, and the gamma-factor terms cancel in the difference because the two elliptic L-functions have the same gamma factor. The prime weights remain NONNEGATIVE although the zero-side test is signed. Small prime powers are suppressed by the initial rising side of the tent.

Write P_X(n) for the previous full prime sum. The new full sum is

    P^circ_{a,X}(n)=(P_X(n)-a P_{X^a}(n))/(1-a)
                  =-2 sum_{p^j<X} (A_E(p^j)-A_V(p^j)) log(p) G(j log p)/p^j.

Under GRH use real ordinates gamma of nontrivial zeros; let Z_C^circ=sum_{gamma!=0} H(gamma) with multiplicity. The explicit formula becomes exactly

    P^circ_{a,X}(n)=Delta_n + Z_E^circ(n)-Z_V^circ(n).

No conductor ratio, no exchange of prime-cutoff and orbit-density limits. The standard explicit formula itself also has an interpretation at complex ordinates without GRH, but the real-zero comparison below uses GRH. The kernel is signed, so the single-curve positivity argument of Mestre/Bober is not valid for this relative test.

## 2. Certified numerical lower bound

Executed code/verify/pr93_bsd_zero_integral_kernel.js: replays the finite prime cycles, direct trace pairs, hypotenuse quadratic-character and formal-depth certificates, and upper/lower local alternatives of the preceding script. Changes from the triangular test are solely the positive weights. The branch decision p^j<=X^a is made with exact integer powers. For rational a=m/b, local coefficients 2 log(p) G(j log p)/p^j have interval bounds using the earlier 24-term scaled-integer atanh log intervals: on the rising side numerator 2 b j log(p)^2, denominator m L^2 p^j; on the falling side numerator 2 b (L-j log(p)) log(p), denominator (b-m)L^2 p^j. The p=3 additive alternative uses a lower of zero or its full local score. The p=2 argument is inherited.

All p^j<1000 included. Certified conditional mean lower bounds on S:
| a | bound |
|---:|---:|
| 1/4 | -.179090824852221 |
| 1/3 | -.201477177958714 |
| 1/2 | -.098342985812567 |
| 2/3 | .041801984899219 |
| 3/4 | .117343774534866 |
| 4/5 | .109874347561070 |

For a=3/4, the exact lower contributions by category are known-good .223496924281030, hypotenuse -.000595925901934, t=+/-1 -.040273501521900, d=0 -.065283722322330, nodal/2/3 zero. Thus the new lower bound is POSITIVE even allowing all pessimistic omitted-chart local alternatives. This is not an optimized global choice of a, only the best of six tested values.

If Delta_n<=-1 eventually, then liminf mean_S (Z_E^circ-Z_V^circ)>=1.117343774534866. A sufficient condition for analytic rank jumps is therefore

    liminf mean_S (Z_E^circ-Z_V^circ)<1.1173.

The conductor has disappeared from this condition, but the test is signed and a=3/4 is the combination 4h_L-3h_(3L/4), so it can amplify fluctuations. A larger threshold does not automatically mean a simpler analytic estimate.

## 3. Exact zero-count reduction and limit of standard techniques

Under GRH let M_C(T) count noncentral zeros with 0<|gamma|<=T. Put

    D_n(T)=M_E(T)-M_V(T)-(T/pi) log(N_E/N_V).

Integration by parts gives

    Z_E^circ-Z_V^circ = -integral_0^infinity H'(T) D_n(T) dT.

For the linear conductor term, the boundary term vanishes and integral H(T) dT=0. Hence no term proportional to the conductor difference remains. The usual degree-two zero-count main term common to both gamma factors cancels as well; removing the central zeros changes only the counting remainder.

Classical individual Riemann-von Mangoldt estimates nevertheless bound the counting remainder by a quantity growing with log(N_E N_V (T+2)), not by an orbit-uniform constant. Integrating against fixed H' produces a bound growing with the conductors, not the required 1.1173. GRH alone gives no separation/pairing of the two curves' noncentral zeros. A relative weighted estimate on the fixed sparse progression is required. Standard one-level density results for fixed-curve quadratic twist families or polynomial-height families (e.g. Young, Low-lying zeros of families of elliptic curves, https://sites.math.rutgers.edu/~mpy4/eczeroslong.pdf) are not automatically uniform for our simultaneously varying curves and twisting data. In particular the fixed unscaled H corresponds to a conductor-normalized test varying with the conductor, not the fixed Schwartz test usually used for one-level density.

No uniform relative discrepancy estimate has been established; the new kernel removes an algebraic/analytic obstruction but does not prove the rank conclusion. No changes to main or PR83; independent review pending.
