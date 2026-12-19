# Variable-lag prime vectors: actual singleton projections and exact finite-cutoff constraint

2026-12-19. AI-derived; independent review pending. Continues
translated_liouville_literature_variable_lag.md and
translated_middle_constant_eligibility_jacobi.md. On m=864k+3,
Q_k=mP+T, t=1-x(Q_k)=u/v, D(t)=t^6-30t^4-24t^2-1,
N_k=|F_m|/54, M_k=N_k B_k (B_k is the product of eligible primes with
positive even N_k valuation). W_k=lambda(M_k)=-(-1)^#{eligible p|F_m}.
The last form uses the established stable wild factor -1 and neutral
hypotenuse factors. Eligibility is chi_p(gamma(t))=+1, gamma=2t(1-t^2).

## 1. Actual eligible singleton projections for every fixed cutoff index

Enumerated every prime 5 <= p <= 1000, including 23, and the entire
reduction orbit of Q_k under R=864P. These are ALL eligible-hit clocks
in that range (period r, hit residues k mod r):
  83: 13, {1,11}
  397: 49, {34}
  491: 241, {111,212}
  617: 155, {48,93}
  673: 169, {2,49,93,140}
  811: 397, {244,255}
  907: 473, {41,409}
At O the homogeneous F is a unit. At finite roots gamma is a unit
(p>=5, since D(0)=-1, D(+/-1)=-54); hence the hit status depends only
on reduction mod p, regardless of valuation. This is exact for all k.

The period L=58087565190655 is the product of pairwise coprime moduli
169,49,241,155,397,473. The 83 hit residues mod13 are disjoint from the
reductions mod13 of the 673 hit residues. Thus the eligible vector
restricted to p<=1000 is zero on k=0 mod L and is precisely each of the
seven standard basis vectors on these respective k mod L:
  83: 54306717752210
  397: 14225526169140
  491: 27477105525870
  617: 38600123965403
  673: 50525870313765
  811: 15948475077535
  907: 12649089248705
All these are infinite progressions of genuine orbit points and can
be made arbitrarily late. If gcd(q,L)=1, CRT imposes the same prescribed
k mod q on every row, so the differences from the zero row constitute
an actual rank-seven singleton projection within one hypothetical
period class. No complete factorization of the distant rows is needed.
This uses ELIGIBLE radical vectors, not the corrected Liouville vector;
in particular the seven switches below are a different set.

There are 30 odd residues in the combined 83/673 clock mod169 (26+4).
The other five clocks are CRT independent. Thus the exact finite
eligible parity mean is
 (109/169)(47/49)(237/241)(151/155)(393/397)(469/473)
 = 4827441307131/8298223598665.
Its odd-sign density is delta=1735391145767/8298223598665 =
 0.20912802904541955... (20.9128029 percent).
If W_k is eventually -1 then the parity of eligible primes >1000
must agree with the <=1000 parity eventually, so its odd-event
density is EXACTLY delta. If eventual +1, it is exactly 1-delta.
Unconditionally, if eta is the upper density of odd eligible parity
above 1000 on THIS progression, the lower density of W_k=+1 is
at least delta-eta, because on an odd-small/even-large sample
the total eligible parity is odd. The necessary upper bound eta<delta
has NOT been proved; an unrelated cutoff or branch estimate cannot
be substituted.

## 2. Seven corrected-carrier p-adic depth switches, any period q

Independently, exact x-only modular ladder calibration finds seven primes
p with an INELIGIBLE sextic root in the k progression and unit derivative
of the normalized p-adic interpolation. Rows below are
(p,r,k0,a,c,kr,D(kr)/p^2 mod p,D(kr+rp)/p^2 mod p), with
a=D(k0)/p mod p and c=(D(k0+r)-D(k0))/p mod p:
 (83,13,0,40,10,1027,38,48)
 (163,83,51,48,20,10675,55,75)
 (307,163,119,35,289,3216,71,53)
 (491,241,125,94,60,27358,378,438)
 (631,169,44,37,85,33844,178,263)
 (811,397,12,497,566,267590,416,171)
 (823,71,7,713,647,21875,768,592).
Here kr=k0+r*(-a/c mod p). At p the reduced Q is in the finite chart;
gamma is a nonsquare unit throughout the k0 mod r class. Unlike the
eligible radical, for the corrected carrier M the p coordinate in this
class is precisely v_p(D(t(Q_k))) mod2: v is a unit, 54 is a unit
and B_k does not contain p. r is prime to p in all seven cases.

To justify arbitrary-depth switching, [r]R lies in the formal group
at p. It has formal parameter of valuation at least 1. On the finite
chart around Q_k0 the function D(t) is integral analytic. The formal
logarithm and translation give a p-adic analytic function in j
for Q_k0+j[r]R, with D(t)/p = a+cj mod p and normalized derivative
c mod p (higher powers of j have coefficients divisible by p,
since the formal step has parameter in p Z_p and p>=5).
Since c is a unit, Hensel gives a unique j_* in Z_p with a simple zero,
and v_p(D(t(Q_(k0+rj))))=1+v_p(j-j_*). Let kappa=k0+rj_* in Z_p.

Fix ANY hypothetical period q, cutoff K, and finite prime set S
containing p. For every other ell in S, ell>=5, let r_ell be the
reduction order of R. Set L0=lcm(q,r,all r_ell) and b=v_p(L0).
Choose a residue a0 mod L0 with a0=k0 mod r and a0=kappa mod p^b;
this is possible since gcd(p,r)=1. Choose an integer a in this residue.
Every other prime's corrected-carrier coordinate is locally constant
at this actual sample, including at denominator poles (where F is a
unit), and for ell=2,3 the coordinate is identically zero. Thus for
ell>=5, ell!=p there exists e_ell such that k=a mod r_ell ell^e_ell
keeps that coordinate unchanged. Enlarge L0 to L1 by these moduli.
v_p(L1)=b since ell!=p. The congruence k=a mod L1 remains compatible
with arbitrary higher p-adic digits near kappa. Choose two such
progressions with distinct parity of the arbitrarily high valuation
v_p(k-kappa), and representatives k,l>K. They satisfy k=l mod q,
and their corrected squareclass difference projects to exactly e_p
on S. This proves singletons in EVERY finite projection, for each
of the seven p above, without any condition on q.

Under eventual q-periodicity their full difference vectors have even
augmentation. Since the finite projection is e_p, the residual
outside S must contain an ODD number of primes. Repeat enlarging S
by all earlier residual supports: the residual packets can be taken
pairwise disjoint, with odd cardinality under the hypothesis.
This is a genuine finite-coordinate control, but NOT a contradiction.
Infinitely many disjoint odd residual packets can each balance the
local singleton. In particular convergence of these packets to zero
in the product topology does not imply their augmentations vanish:
the Liouville augmentation on the direct sum is discontinuous in
that topology. Nor do ineligible depth switches directly toggle the
eligible local root sign; weighted Jacobi reciprocity already constrains
the ineligible population. To finish, one needs an actual finite
algebraic cancellation of all remaining coordinates, or an independent
bound on the parity of the sign-relevant eligible tail in section 1.

## Verification

code/verify/pr93_translated_prime_vector_switches.py independently
replays both scans, checks all calibration lifts and all seven CRT
singletons, and computes the exact finite density. Executed locally
with Python 3 (PASS), also checked by a separate JS BigInt implementation.
No CI or independent review; no claim of new absolute signs or
aperiodicity. Main and PR83 unchanged.
