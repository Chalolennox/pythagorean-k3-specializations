# Primary-aware target-order summability on the 599-unit flip region (2026-12-07)

AI-authored proof given, independent mathematical review pending. Continues TORUS_MASK_TARGET_ORDER_RESULTANT_2026-12-07 and TORUS_EXCEPTIONAL_MASK_AND_RARE_ORDER_TAIL_2026-12-07. No new CAS run or prime scan. No assumption about H, no proof of full K or W variation.

## 1. Restrict to the unit region actually used in the flip argument

Put ell=599. The certified p-adic root on the n=9 mod306 disk has n_*=40707 mod599, i.e. 574 mod599 (from the independently AI-reviewed 599 lifting certificate). Hence all the depth-h flip disks used in the rare-correction argument for h>=1 lie in U={n in Zhat: ell does not divide n}; the ell-primary translation delta_h preserves U. For a baseline hit h0 mod r_p with r_p=ell^j d, ell coprime to d, the target order is m=r_p/gcd(r_p,h0). If j>=1 and the residue class meets U, ell does not divide h0, so v_ell(m)=j. Write m=ell^j e, with e|d and ell coprime to e. For j=0 this decomposition also holds for every hit. Thus masks on residue classes divisible by ell with j>=1 never interfere with the flip; they may be discarded for this restricted theorem. No claim about their distribution outside U.

## 2. Correct layer criterion, weaker than absolute primary summability

Let b_r count the negative residues of a grouped deterministic mask, after discarding the nonunit classes just described and restricting to any chosen sector of baseline hit disks. Define
 A_j = sum_(r: v_ell(r)=j) b_r/(r/ell^j).
If sup_j A_j<infinity and A_j->0, then the previous conditions G1 and G2 follow:
 sum_r b_r/r = sum_j ell^(-j) A_j < infinity,
 ell^h sum_(r:ell^(h+1)|r) b_r/r = sum_(j>h) ell^(h-j) A_j ->0.
The latter follows from the geometric series and sup_(j>h) A_j->0. This is a sufficient condition and does not require sum_j A_j<infinity (which was the stronger G). A finite set of initial layers has no effect on the limit provided its layer masses are finite. It may be combined with any previously controlled masks by taking the symmetric difference; the support size of a product is bounded by the sum of support sizes.

G1 gives Haar-a.e. existence of this deterministic product by Borel-Cantelli; G2 bounds its change probability under delta_h by o(ell^-h). The rare product has a flip of measure c ell^-h at 599 on U, while the other rare corrections have union change probability O(ell^-h/log(ell^h)). Consequently R times this controlled deterministic product has both signs on subsets of U of positive Haar measure. Both signs also have positive limiting frequencies for the order cutoff T(N)=sqrt(N)*(log N)^alpha, 0<=alpha<1/2, restricted to integer n in U (use the earlier finite-prime approximation and order-count transfer, intersecting all sets with the fixed congruence region U). This concerns only the controlled product, not the omitted deterministic sector or the full infinite prime product on the integers.

## 3. Unconditional improved sector

At each exceptional baseline hit, the algebraic target A satisfies [m]A=O modulo p^2 at a degree-one place, with m its exact reduction order. Fixed-point canonical height comparison bounds the log norm of the denominator ideal of x([m]A) by O(m^2). Sum over the fixed finite collection of targets; for a fixed m the total log p over all contributing primes, counting at most 12 hit residues per prime, is O(m^2). No prime ceiling. This uses the norm of the denominator ideal, not an unverified estimate for a polynomial resultant. Hasse gives p>=c r_p>=c m for an absolute positive c and thus log p >> log(2m) (including small m by adjusting constants).

Let L(e)>=1 satisfy
 sum_(e>=1) 1/[e L(e) log(2e)]<infinity.
For example L(e)=(1+log log(3e))^(1+eta), eta>0. On U, restrict to baseline classes satisfying
 d >= m^2 e L(e) = ell^(2j) e^3 L(e).
Equivalently r_p >= m^3 L(e), or gcd(r_p,h0)=r_p/m >= m^2 L(e).
For fixed j,e, the number of possible contributing prime-hit incidences is O(m^2/log(2m)); each has weight 1/d <=1/(m^2 e L(e)). Grouping by exact order and taking an upper bound by the incidence sum yields
 A_j << sum_(e>=1) 1/[e L(e) log(2 ell^j e)].
This series is bounded uniformly in j by the assumed convergent series for L; each fixed e summand tends to zero. Dominated convergence therefore gives A_j->0. The layer criterion proves G1,G2 for the entire sector unconditionally, even though the sum of primary layer masses A_j need not converge.

With the simpler choice L(e)=log(2e)^eta adjusted upward to be at least one, eta>0, the same proof works. The stronger log-log choice above reduces the required logarithmic margin further. For a sparse family of e such that sum_e 1/(e log(2e)) converges (e.g. e prime or e supported on a fixed finite prime set), take L(e)=1. For bounded e the bound is O(1/(1+j)). These are optional refinements, not claims about actual distribution of e.

The previous small-target criterion was d>=m^3(log(2m))^eta. On the unit region the new condition saves the entire factor ell^j in the power part, and reduces the logarithmic margin to a log-log power in the cofactor e. In terms of r_p, the new boundary is r_p>=m^3 L(e), not r_p>=ell^j*m^3 times a log factor. We also avoid needing absolute primary summability for these masks. No extension to nonunit residue classes with v_ell(m)<v_ell(r_p) is claimed; they are unnecessary for the chosen flip proof.

## 4. Residual barriers

For the restricted flip theorem the remaining deterministic masks that can affect the sign now satisfy ell coprime to the index, v_ell(m)=v_ell(r_p), and r_p<m^3 L(e) (plus the simultaneous depth-two and negative-character conditions). The generic case m comparable to r_p is still inside this region. No new bound on that region, nor on large-prime large-order rare corrections, is proved. The full collective distinct-prime neutrality question and the root number remain open. No claim of new numeric execution, and no change to main or PR83.
