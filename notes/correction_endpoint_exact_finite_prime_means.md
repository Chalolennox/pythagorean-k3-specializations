# Exact s=1 finite-prime endpoint means and required remaining tail

2026-12-21. Exact finite-prime computation and conditional tail target; independent review pending. Continues correction_laplace_finite_parameter_mean.md. Original nP branch. No proof of full unsmoothed mean.

For B>=5 define C_n^B=(-1)^|K_n intersect [5,B]|. Compute its endpoint mean m_B and parity-conditional means m_B^even,m_B^odd exactly, through B=1100. Enumerating <P mod p> for every prime p<=1100, p>=5, gives the following complete nonempty sextic hit list as (p, order, eligible residues, ineligible residues), where residue sets mean n modulo order:
    (23,10,[],[2,8])
    (83,39,[12,16,23,27],[])
    (149,84,[16,68],[])
    (197,92,[33,59],[])
    (307,163,[3,37,126,160],[23,53,110,140])
    (467,227,[],[94,133])
    (541,288,[],[8,40,248,280])
    (547,51,[10,41],[])
    (599,306,[],[9,297])
    (631,338,[67,271],[6,332])
    (653,348,[],[24,324])
    (757,356,[72,84,272,284],[])
    (823,426,[22,211,215,404],[126,183,243,300])
At split p (p=1 mod4), K equals A; so 541,653 have no correction. At each inert prime in the list, D' nonzero at all hit residues, and exact rational multiplication verifies v_p(z(order*P))=-2, v_p(v(order*P))=-3 for p=23,83,307,467,547,599,631,823 (order as above). Ordinate is a unit at each hit. Therefore the formal group and Hensel-coordinate argument of correction_laplace_finite_parameter_mean.md gives geometric valuation distribution conditional on a hit. Conditional probability of K membership for p inert and eligible is 1/(p+1) (even valuation); for p inert ineligible p/(p+1) (odd valuation). For p split these probabilities are 1 and 0, respectively.

Formal p-depth digits are independent between these inert primes and of the other ACTIVE order clocks (CRT): sole occurrence of any inert support prime as divisor of another active order is 23|92, but p=197 only hits odd indices whereas p23 only hits even indices, so the possible conflict has no effect on the product. To combine remaining order clocks with overlaps, condition on the shared modulus
    H=lcm(2, gcd(o_p,o_q) for all distinct active p,q).
Within each residue mod H, the remaining congruence choices modulo the individual orders are pairwise coprime in their residual prime powers and jointly independent by CRT. (At each prime power, all but at most one order exponent are <= the shared exponent.) At B=1100 H=2652. Finite endpoint averages now reduce to rational arithmetic with no huge product-of-orders enumeration.

Reproduction of exact rational averages:
    from fractions import Fraction as F
    from math import gcd,lcm
    from itertools import combinations
    raw=[(23,10,[],[2,8]),(83,39,[12,16,23,27],[]),
    (149,84,[16,68],[]),(197,92,[33,59],[]),
    (307,163,[3,37,126,160],[23,53,110,140]),
    (467,227,[],[94,133]),(547,51,[10,41],[]),
    (599,306,[],[9,297]),(631,338,[67,271],[6,332]),
    (757,356,[72,84,272,284],[]),
    (823,426,[22,211,215,404],[126,183,243,300])]
    for B in [23,83,149,197,299,307,467,547,599,631,757,823,1100]:
        active=[x for x in raw if x[0]<=B]
        H=lcm(2,*(gcd(a[1],b[1]) for a,b in combinations(active,2)))
        sums=[F(0),F(0)]
        for n in range(H):
            m=F(1)
            for p,o,e,i in active:
                g=gcd(H,o)
                ep=F(1) if p%4==1 else F(1,p+1)
                ip=F(0) if p%4==1 else F(p,p+1)
                m*=1-2*(sum((x-n)%g==0 for x in e)*ep+sum((x-n)%g==0 for x in i)*ip)/F(o,g)
            sums[n%2]+=m
        ev,od=[2*x/H for x in sums]
        print(B,(ev+od)/2,ev,od)

Results:
    B     m_B
    23    37/60 = 0.6166666666666667
    83    30229/49140 = 0.6151607651607651
    149   7421/12285 = 0.6040700040700041
    197   158428/282555 = 0.5606979172196563
    307   4911268/9211293 = 0.5331790010370965
    467   128144804656/244642730787 = 0.5238038516156452
    547   298406930907184/569772920002923 = 0.523729577926682
    599   21165786774176/41287892753835 = 0.512639065896867
    631   497669566476724774/975261314738336535 = 0.5102935582041926
    757   131872404590617892168/260394771035135854845 = 0.5064326140897197
    823   1893512058387209035625729/3808533921159897012962970 = 0.49717610439728893
B=1100 same as B=823. At B=1100 parity-conditional means are approximately ev=0.1805149583555178 and od=0.81383725043906.

## Required unsmoothed infinite-tail mean under eventual negativity
Let T_n^B=C_n*C_n^B, the ordinary parity of K_n primes above B. If W_n=-1 eventually then C_n=-(-1)^n f(n omega). Joint real rotation/finite-p-adic-clock equidistribution (with the same mean approximations for valuation parity) gives the exact conditional formula
    Mean(T^B)=-fhat(0)*(m_B^even-m_B^odd)/2.
Here fhat(0)=2ell-1=-0.5922653741610511... . At B=1100 eventual negativity would force Mean(T^B)=-0.18754743214269678..., i.e. odd tail parity on density 0.5937737160713484... . This density is a precise target for the remaining primes if eventual negativity holds. Under eventual positivity the sign of the tail mean reverses.

These means are established as genuine limiting empirical densities for EACH fixed prime cutoff, not as finite index samples. The decreasing values through the computed range do not prove monotonicity for arbitrary cutoffs, convergence as B tends to infinity, or equality with the untruncated mean. A uniform prime-tail result (or a direct endpoint constraint on T^B) remains necessary; no conclusion about eventual negativity from the computed means alone.
