# Large primary phase: extend the controlled prime cutoff from 4.85e16 to 10^22 by Hasse windows

2026-12-18. AI-derived proof given, exact integer computation observed; independent human review and CI pending. Continues largest_archived_prime_orbital_phase.md at dc5d43d and the earlier two-primary moving-cutoff matching. No all-prime tail bound, original sign recurrence or Problem H solution. Uses the previously archived primality and singleton/order certificates, not a new primality proof. Main and PR83 unchanged.

## 1. A larger initial cutoff, allowing primary interference

Write q=48518230118844103, s=441695144, p*=42860533277935211047396357. At p*, r=s*q, and on m=5 mod s the actual eligible edge is exactly (-1)^[m=5 mod r], by the four-target point certificate in the preceding note. The old cutoff B=48518229678307019 was chosen so no good prime <=B can have an order divisible by q. Instead set Y=10^22, less than p*, with Y+1+floor(2 sqrt(Y))<q². For each good prime l<=Y, r_l divides #J(F_l), hence its q-primary part is either 1 or q. Choose a finite q-free M divisible by 10, s, the vertical exceptional period 47965488, and ALL q-free parts of reduction orders of good primes <=Y (existential LCM; no enumeration or computation of M). On C={m=5 mod M}, every q-free eligible edge is constant, and every q-primary eligible edge is a function of m mod q. At l!=23 outside the bad set, the eligible-node criterion is D(t)=0 and chi(t)=(2t(1-t²)/l)=1. The raw factor decomposition is unnecessary.

At both anchor endpoints the exact complete factorizations yield eligible sets {12281} at 5P and {6907,p*} at 6P. The small orders are q-free by Hasse. Thus in phase m=5 mod q on C, every q-primary prime l<=Y contributes +1 to the edge (it has the same reduction at both endpoints as the anchor), whereas p* contributes -1. The normalized controlled edge A=-product of eligible edge factors for l<=Y together with p* is +1 on this phase. Away from this phase it is -1 whenever no q-primary prime <=Y contributes a negative edge. We now bound the union of all those interfering supports, without finding their primes, reduction orders or discrete logs.

## 2. Exact Hasse-window and 2-torsion restrictions

If q|r_l, then #J(F_l)=k*q, with k even because T=(0,0) is rational order 2. Hasse implies k<=K=floor((Y+1+floor(2 sqrt(Y)))/q). Squaring |l+1-kq|<=2 sqrt(l) gives exactly (l-(kq+1))²<=4*k*q. Therefore every candidate prime l lies in the integer interval centered at kq+1 with radius floor(sqrt(4*k*q)), intersected with [5,Y]. There are only K/2 possible even k (rounded down).

A stronger parity restriction holds for this particular J:y²=z(z²-2z+2):

    #J(F_l)=2 mod4  iff  l=3 mod8.

Proof: if l=1 mod4 the quadratic factor splits, so full rational 2-torsion forces group cardinality divisible by 4. If l=3 mod4, T is the only rational point of order 2. It is divisible by 2 precisely when 2 is a square: the doubling x-map requires z²=2 to reach T. If sqrt(2)=a exists, the two possible radicands at z=+/-a are 2a(2-a) and -2a(2+a); their product is -16, a nonsquare when l=3 mod4. Both are nonzero and exactly one is a square, yielding a point doubling to T. If 2 is nonsquare, no such half exists. A finite abelian group with unique order-2 point has cardinality divisible by 4 iff that point has a half. The supplementary character (2/l) finishes the proof.

Thus k=2 mod4 requires l=3 mod8, and k=0 mod4 requires l=1,5,7 mod8. Further, at l=3 mod4, the roots of even D occur in pairs +/-t, and chi(-t)=-chi(t), with nonzero chi at all roots outside 2,3,23 since D(0)=-1, D(+/-1)=-54. There are at most three eligible roots and six curve points. Each point corresponds to at most one phase on C at a given endpoint (the order is s_l*q with s_l|M and q not dividing M); hence at most 12 negative edge phases. At l=1 mod4 the same bound using six roots is 24. These are upper bounds independent of actual accessibility; simultaneous endpoint hits would cancel and only improve them.

## 3. The wheel count, no large-prime scan

Take W=8*3*5*7*11*13*17*19*23=892371480, phi(W)=145981440. Every candidate prime exceeds 23 (Hasse, q huge). Each odd residue mod8 has phi(W)/4 reduced residue classes mod W. In an interval of L integers each reduced residue class occurs at most ceil(L/W) times, so it suffices to count ceil(L/W) blocks. Sum these upper counts over the exact clipped Hasse intervals, using lower clip 31 (all candidates exceed 31, again by Hasse). Let J2,J0 denote summed block counts for k=2,0 mod4. For k=2 mod4 there is one permitted mod8 class with phase weight at most 12, hence phase bound 3*phi(W) times J2. For k=0 mod4 there are three permitted classes with weights 24,24,12, hence 15*phi(W) times J0.

Exact integer outputs:

    K=206108
    J2=15423539
    J0=15423752
    bad=phi(W)*(3*J2+15*J0)=40528374206791680
    q-1-bad=7989855912052422.

Overlaps among intervals or eligible supports can only reduce the union size. Thus AFTER including *every* eligible prime <=10^22 and the chosen p*, there are at least 7,989,855,912,052,422 nonspike phases on C in which every q-primary prime has neutral edge, and A=-1. Their relative fraction is >=0.16467739842285023... >16.46%. The spike phase itself has A=+1. No statement that all primes up to 10^22 are individually frozen; the primary ones are controlled by an exact worst-case incidence bound. The protected cutoff is 206108.097... times B. The count is only 103054 even Hasse intervals, not a scan of primes up to Y.

The same general argument with fixed wheel gives an O(Y^(3/2)/q + Y/q) upper phase bound with an absolute constant as long as Y<q²-O(q). Thus the method can protect a cutoff of order c*q^(4/3), with small enough c, for any separately certified analogous singleton seed and anchor with no other active primary hit in the spike. It does not establish an infinite supply of such prime coordinates.

## 4. Actual lags, both layers, and moving q-free extension

Choose any of the certified-to-exist clean nonspike phases h. We have not individually identified h (that would require more arithmetic), but there are at least the displayed number of choices. Choose L=0 mod M and L=h-5 mod q, with positive representative. CRT allows this, and irrational rotation gives any desired limiting real displacement along this congruence class. For every m in C with m=5 mod q, A(m)=+1 and A(m+L)=-1. These pairs are disjoint and have source density 1/q conditional on C. The many choices of h reuse the same source phase; do NOT add their densities.

With H_W=-W_m W_(m+1), H_V=K_vert H_W and A^V=K_vert A, the exceptional clock is neutral on this C (m+1=6 mod47965488). Choose L with near-zero real angular displacement. On any fixed real arc, the fraction of source points for which the two endpoints stay in the arc and K_vert is preserved can be made arbitrarily close to 1, by the finite real boundary set. Thus simultaneous controlled reversal has the same limiting pair density 1/q after taking the near-return error to zero, via the sequence of FIXED lag limits used in the preceding note.

More generally include every q-free eligible edge of prime size <=Z for any fixed Z>=Y, as well as the fixed primary population <=Y and p*. Keep the SAME original C, without refining its density normalization. These additional q-free edges may vary across C, but take L divisible by all their periods. This is compatible with the spike-to-clean shift mod q. They cancel across the paired endpoints, regardless of their signs. The seed-to-clean phase reversal is unchanged. For each fixed Z, eventual constancy of either full row would require its common omitted sign U_Z to be negative on a lower relative density at least 1/q on C (or C restricted to any fixed positive-length arc). Indeed every controlled reversing pair must have differing U_Z values, so one endpoint is negative, and the pairs are disjoint. For the companion use near-return accuracy epsilon then N->infinity, and only afterward epsilon->0. This argument does not assume uniformity of the omitted sign. Choosing fixed Z_j->infty and fixed compatible lags L_j with near-return error tending to zero, then sufficiently large prefix thresholds N_j, yields the same liminf lower budget for the corresponding arbitrarily slowly growing diagonal cutoff Z_N and lags <=min(b(N),log N) for any prescribed divergent b(N). The finite q-primary cutoff Y is kept fixed. Unconditional full-sign recurrence would follow if this actual omitted duty had liminf <1/q, which is not established. The all-prime tail can still cancel the seed.

## 5. What can be forced about further order coordinates?

Under eventual original constancy, H_W is eventually -1 while H_W(5)=+1. For any fixed modulus M0, and any R, choose a return modulus divisible by M0*lcm(1,...,R), and by the anchor's full eligible reduction orders. At a sufficiently late return to 5, the contribution of every prime whose order divides the return modulus is exactly that at the anchor, hence some extra eligible edge prime must have order not dividing the return modulus. In particular its residual order r/gcd(r,M0)>R, since otherwise r would divide M0*lcm(1,...,R). This is a conditional unbounded residual-order escape statement, compatible with the earlier anchored return results. Repeating it while incorporating previously selected orders produces unbounded new residual periods. It does not prove their largest prime factors tend to infinity: powers of fixed primes remain possible. The finite-level transport theorem in original_eligible_transport_finite_level_density.md does not yet show full accessibility of an infinite growing-q family either.

## Verification

    python code/verify/pr93_large_phase_hasse_wheel.py

PASS (about 0.2 s local). The exact rational anchor divisibilities/characters, archived complete lists, finite mod-4 law regression through 999, Hasse-window wheel bounds and clean-phase arithmetic were replayed. The law has a proof above; the finite test is only a regression check. No enumeration of the enormous C or primes <=Y, no new factorization of orbit values. Full CI and independent review pending.
