# Global raw-unit densities and the gap-two defect of the gap-one cocycle

Continuation of horizontal_uniform_fixed_gap_recurrence.md and horizontal_gap1_gap2_exact_angular_distinction.md. This removes the sparse-cylinder density loss and gives explicit global sign-independent bounds. Genuine actual root numbers remain unknown at large n; no eventual-sign hypothesis is used.

## Exact raw-unit obstruction sets for k=1,2

For t_n=u_n/v_n, F_n, L and J_ij use the preceding notes. At odd p, P has good reduction and order r_p≥3, since P is neither O nor 2-torsion. For a gap k=1,2, raw-unit failure means p divides F_n F_(n+k) and at least one of u_n,v_n,u_(n+k),v_(n+k),L. If a numerator or denominator vanishes mod p, the projective parameter is 0 or infinity, and its own F is a unit. The other endpoint must therefore specialize to a zero of F at one of the fixed anchors ±(k−1)P, ±kP, ±(k+1)P. This can only occur at primes dividing F_(k−1)F_kF_(k+1). For L=0 the reduced x-coordinates are equal projectively. Both cannot be O because kP≠O; equality forces (n+k)P=−nP mod p, since kP≠O. Then 2nP=−kP, and x(2nP)=x(kP). The doubling formula is x(2Q)=(x(Q)²−2)²/(4f(x(Q))), f=x³−2x²+2x. If x(kP)=a/b, the resultant
Res_X(H(X), b(X²−2)²−4a f(X))
must vanish modulo p; H(X)=F(1−X,1). Here f(x(nP)) cannot vanish because 2nP is not O. Both denominators b=1,4 are units at odd p. This is much sharper than the entire shifted-discriminant resultant: shared F alone does not invalidate a raw edge.

Exact resultants for k=1,2 are 422356032=2^6·3^4·7·103·113 and 131910598656=2^18·3^3·18637. Combine with F_0=1,F_1=−1,F_2=−97543=−23·4241,F_3=−2377273841=−307·7743563. The necessary odd prime sets are S₁={3,7,23,103,113,4241} and S₂={3,23,307,4241,18637,7743563}. No 2-obstruction since every F is odd.

For each prime, all potential bad starts n modulo r are in {0,±1,−k,−k±1} or solve 2n+k=0 mod r. Direct finite-field evaluation of primitive projective t and homogeneous F gives the following exact results. A blank means no failures:

p | r_p | gap1 bad residues | gap2 bad residues
3 | 3 | — | —
7 | 6 | — | —
23 | 10 | 1,8 | 0,8
103 | 54 | — | —
113 | 14 | — | —
307 | 163 | — | 1,160
4241 | 1029 | 1,1027 | 0,1027
18637 | 9368 | — | —
7743563 | 3872025 | — | 1,3872022

All primes are verified prime by SymPy (small enough for deterministic checks). Orders obtained by finding an annihilating multiple in the Hasse interval and removing prime factors; each exact order verified by group operations. Exhaustive full cycles independently checked when r<20000; largest order uses proven finite candidate list. Thus the raw-unit condition is periodic exactly for the two gaps, and all actual obstructions on this orbit arise from only four primes.

For a four-position block at n, take gap1 starts n,n+1,n+2 and gap2 starts n,n+1. The exclusions are:
mod 10: 0,1,6,7,8,9;
mod 163: 0,1,159,160;
mod 1029: 0,1,1025,1026,1027,1028;
mod 3872025: 0,1,3872021,3872022.
All densities computed exactly by CRT inclusion-exclusion; for any selection of residue conditions, their intersection contributes 1/lcm(moduli) iff all residues agree pairwise modulo the gcd, otherwise zero.
Exact usable densities:
rho1=4108/5145=0.7984450923...;
rho2=8129870536/10308621225=0.7886477113...;
rho3=18256590032/30925863675=0.5903340396... (three-edge triangle);
rho4=27991625057/72160348575=0.38790867297... (five-edge four-position block).
These are exact densities for the sufficient raw-unit criterion, not for all nonzero reduced Jacobi symbols.

## Global periodic factors (uniform 2-adic check)

In the earlier exact angular partition, the factors K₁,K₂ are constant on residue classes. This holds on a single finite common modulus for the entire raw-unit graph, not merely an anchor neighborhood. At odd primes, signed ψ-values modulo primes dividing F₂ or F₃ are purely periodic by the established finite-field EDS result. The positive denominators differ from signed ψ by absolute sign and powers of 2, the latter invisible to both Jacobi moduli. To make the dyadic sign globally uniform, note x(nP) is a rational square for every n≥1: x(P)=1, and the product of x-coordinates of three intersections of a nonvertical rational secant/tangent with J is the square of its intercept (including multiplicities). Apply induction; nP is never O or T, so the factors are nonzero. Negation leaves x unchanged. Hence for odd n, u_n≡0,v_n≡1 mod4 (both numerator and denominator of x are odd squares), while even n gives u_n≡−1,v_n≡0 mod4. For adjacent indices L≡(−1)^n mod4; therefore (-1/|L|)=sgn(L)(−1)^n. This supplies a uniform period-2 finite factor. Refine by raw-unit periods and all signed EDS periods. On each class the raw-edge mask and K₁,K₂ are fixed, and q=nα mod1 is equidistributed. No explicit enormous common period has to be enumerated.

## Gap-one cocycle and gap-two defect

Use certified angular partition from the preceding note. Apart from endpoints,
G₁(q)=−1 exactly on (β−α,β) mod1, and G₂(q)=−1 exactly on (−β,β) mod1. Thus
G₁(nα)=(-1)^[floor((n+1)α−β)−floor(nα−β)] = e_n e_(n+1),
where e_n=(-1)^floor(nα−β). This is an exact telescoping real cocycle (on the doubled circle). The product of consecutive G₁ factors is negative on (β−2α,β) mod1 because 2α<1. Since α>2β, the G₂ negative arc is strictly contained in that interval. Let
H(q)=G₁(q)G₁(q+α)G₂(q).
Then H is negative precisely on the arc (β−2α,−β), length l=2(α−β). This is the real triangle defect between the direct gap-two character and the two gap-one characters. Normalize W by e_n if desired: gap1 compatibility becomes K₁(n)(W_n e_n)(W_(n+1)e_(n+1)); gap2 contains the additional H(q).

For any usable triangle define T_n=J_(n,n+1) J_(n+1,n+2) J_(n,n+2); equivalently it is the product of the three actual compatibility signs (node signs cancel). T_n=C(n)H(q_n), C(n)=K₁(n)K₁(n+1)K₂(n) periodic on the finite refined classes. Both defect signs therefore have ordinary density at least rho3 min(l,1−l)=rho3·2(α−β)>0.2286252. A positive triangle forces at least one compatible edge, a negative triangle forces at least one incompatible edge. No specified edge is forced.

For a usable four-position block, T_n T_(n+1) is C(n)C(n+1) H(q)H(q+α). Because l>α, l+α<1 (both certified), the symmetric difference of the negative arc and its translate has length 2α; the complementary equal-sign region has length 1−2α. Whichever finite sign applies, the conditional fraction with T_n T_(n+1)=−1 is at least 1−2α (α>1/4). Summing over ALL usable residue classes gives a global ordinary natural density at least
rho4(1−2α)>0.15845563759
using the previous rigorous upper bound α<477465708401/1614387789944. This is unconditional and independent of W.

For such a block, put S_h(n)=W_n W_(n+h)J_(n,n+h). Cancellation gives
S₁(n) S₁(n+2) S₂(n) S₂(n+1)=−1.
Exactly one of S₁(n)≠S₁(n+2), S₂(n)≠S₂(n+1) holds. Therefore the *union* of these paired reversal events has lower ordinary density >15.84556%. At least one fixed gap h has limsup paired-reversal density at least rho4(1−2α)/2 >7.92278%. Each occurrence of a given sign may serve as an endpoint in at most two such events for a fixed h. Hence at least one fixed gap has, along a common subsequence of cutoffs, limsup of the MINIMUM of the compatible/incompatible proportions >3.96139% among all indices. The argument does not force which fixed h or separate positive lower density for each h. All conclusions apply unchanged to the vertically switched companion.

## Quantitative designated-gap alternative

Each gap's raw character has both signs with ordinary densities at least rho1·α>0.2360229 (gap1) and rho2·2β>0.1607169 (gap2), by summing the real minority fraction over the usable residue classes; the finite signs cannot decrease that minimum. If one of the two actual compatibility statuses at a specified gap occurs only finitely often on its raw-unit graph, S_h is eventually constant there. Wherever J_h is its opposite, W_n W_(n+h)=−1. Each node can belong to at most two such edges. Consequently both actual root signs have lower natural densities at least rho1·α/2>11.80114% if gap1 fails mixed recurrence, or rho2·β>8.03584% if gap2 fails mixed recurrence. In particular, either BOTH specified gaps have infinite mixed compatibility or original root signs each have lower density >8.0358%. This quantifies the previous syndetic alternative, without any eventual negativity assumption.

Exact computation of all prime orders, forbidden residues, CRT densities and rational lower bounds performed in accompanying script. Uses earlier certified angular enclosures. Independent review and full CI pending. Absolute sign distribution unresolved; no claim of a designated actual gap forced in every case. No factoring of growing F_n.
