# Systematic loss of whole F9 descent: exact return words and disjoint defect blocks

PR #93. AI-assisted with ChatGPT. Proof given below; independent human review pending. [Exact verifier](../../code/verify/pr93_orbit/verify_rotation_defects.py) checks rational group arithmetic, geometric inequalities, complete support gcds at seed and example, and the archived primalities and local characters for n=3,5,9. No large cofactor factorization or statistical tail assumption. The positive-root-number infinitude problem remains open.

## 1. A basis-independent definition of destroyed field directions

Use the [exact whole uncorrected space](uncorrected_tower.md) U=X+Y+E, projection pi:U->X, and K=ker pi=Y+E. On the nP branch W=(-1)^dim X, G=(-1)^dim U. In this note J0 denotes a linear quarter-turn on U, not the elliptic driver J. Suppose G=+1, so at least one J0 with J0^2=-I exists. For any such choice define

$$B=\pi J_0|_K,\qquad d=\operatorname{rank}_{\mathbb F_3} B.$$

This is the rank of the failure of kernel invariance. Its kernel is H=K intersect J0 K, because J0^-1 K=J0 K; H is J0-invariant. Thus d=dim K-dim H, and dim H is even. Since dim U is even,

$$
\boxed{d\equiv\dim K\equiv\dim X\pmod2.}
$$

There is an exact structural refinement. K+J0 K is invariant under J0. The maximal quotient of X on which the prescribed action descends is

$$X/\operatorname{im}B \simeq U/(K+J_0 K),$$

an F9-space of dimension (dim X-d)/2 over F9. Indeed the displayed quotient of U is invariant; every further equivariant quotient factoring through pi must kill both K and J0 K and therefore factors through this one. To see the lost field directions, choose a ternary complement L to H in K. Then L and J0 L have zero intersection and their sum is a J0-invariant direct summand, containing d F9-lines with one ternary line killed and one retained by pi. Pair a basis of L with its image under J0. The sum H+(L+J0 L) equals K+J0 K; choose an F9-linear complement to obtain the remaining descended directions.

Here d is a nonnegative integer depending on the prescribed rotation. A compatible whole action exists precisely when d=0 for some J0. Its minimum over all J0 is zero if dim X and dim K are even, and one if both are odd: pair bases within each summand except for one mixed pair in the odd case. In particular **if G=+1 and W=-1, every whole uncorrected quarter-turn loses an odd number of field lines under projection**, at least one. It is not just a bad choice of pairing.

The rank defect is unlike the rank of a chosen rectangular companion map; it is defined using the actual projection and all its kernel directions.

## 2. Two distinct actual mechanisms

At a split prime p=1 mod 4, the raw original and reflected cubic directions either both occur or both vanish. At an inert prime p=3 mod 4 exactly one occurs. At even sextic depth the extra factors E have even total dimension for split p and dimension one for inert p. Hence the primes with odd local kernel dimension are exactly:

* p=1 mod 4 with (D/p)=+1;
* p=3 mod 4 at odd depth with (D/p)=-1;
* p=3 mod 4 at even depth with (D/p)=+1.

This identity is exact, including repeated valuation corrections. It agrees with the correction support in the earlier lag-two notes.

At 3P and 5P we have actual original signs (-,-) but uncorrected signs (+,+). At 3P the single original axis is 307 and the single kernel axis is 7743563, both inert. Every rotation mixes the two (defect d=1). At 5P the single original axis is the shared split prime 12281. The kernel has the reflected copy of 12281 and the inert primes 2851 and 2694341003516553346451. A local pairing rotates the original and reflected 12281 copies as one mixed field line and pairs the remaining two kernel directions internally. Again every rotation has d=1 (because dim X=1 and d is odd). Thus there are genuinely different arithmetic sources for the same forced loss.

There is also an unconditional restriction on prime-local rotations: the verifier proves P has order 1534 modulo 12281, so the shared split axis persists on n=5 mod 1534. On this odd progression there are infinitely many visits to G=+1 real arcs. A rotation respecting projection onto this local prime block and preserving X could induce a quarter-turn on the one-dimensional local original factor, impossible. Thus a descent there, if it exists, must mix prime coordinates. This does NOT say arbitrary whole actions on X fail on the progression.

## 3. Exact return gaps, no numerical integration

The [gap-two exclusion](../uncorrected_gap_two.md) states that G_n,G_(n+2) cannot both be negative on odd n. We sharpen it to the exact first-return gaps **2,5,7 in units of 2P** (index gaps 4,10,14).

The real driver is a connected circle and translation by 2P is an irrational rotation. Let r>0 be the unique positive zero of F(t)=t^6-30t^4-24t^2-1. On odd n a negative uncorrected sign means F(t_n)>0, equivalently x(nP)>x*=1+r. On the real circle this is one open arc I centered at the identity, of normalized length ell. Orient the circle so that 2P (with negative ordinate) is a positive displacement on the half-circle from O to T. The signed distance from O in (-1/2,1/2) has absolute value strictly decreasing with x (>0), with y<0 giving positive sign in this orientation.

The bounds 11/2<r<28/5 follow by exact evaluation and the unique positive zero (Descartes). Thus 13/2<x*<33/5. The point with x=sqrt(2) doubles to T; hence x*>sqrt(2) implies the boundary is at distance less than 1/4, so ell<1/2. The doubled boundary has distance ell, and its x-coordinate is

$$x(2Q_*)=(x_*^2-2)^2/(4x_*(x_*^2-2x_*+2)).$$

Bounding numerator and denominator separately on the rational interval (13/2,33/5) gives 9/5 < x(2Q_*) < 11/5. No elliptic integral approximation is needed.

For k=1,3,4,6 the exact group-law values x(2kP) are <9/5, hence the distance of that shift from the identity exceeds ell; those translates of I are disjoint from I. For k=2,5 the values x(4P),x(10P) are >11/5, giving displacements of absolute size <ell. Their signs from the ordinates are respectively negative, positive. Write them as -a and b. Since x(10P)>x(4P), we have 0<b<a<ell. Disjointness at shift 3, whose displacement is their difference b-(-a), gives a+b>ell.

Identify I with (0,ell) by translating its left endpoint. First return in two steps occurs for s in (a,ell); first return in five steps occurs for s in (0,ell-b). These are disjoint by a+b>ell. The remaining interval (ell-b,a) has positive length, and at step seven the displacement b-a sends it into (ell-a,b), wholly within I. No earlier return occurs there. The partition boundaries cannot be actual orbit points, because they are a boundary point of I or a translate of one, and a rational orbit point cannot have sextic boundary parameter. Thus every negative sign has the next negative at gap 2,5 or 7, and all three intervals have nonempty interior. All three gaps recur infinitely often, also along any prescribed odd-index progression for the block's starting position by irrational rotation.

In particular gaps seven yield exactly six consecutive positive uncorrected signs bracketed by negatives. The verifier checks the actual G-negative pair at indices 37,51, with interior G-positive sites 39,41,43,45,47,49. It also checks that the full sextic moduli at those six sites are pairwise coprime, without factorizing them.

## 4. Finite common-prime support for every fixed nonzero lag

Here is an algebraic reason why finite-lag support overlap can be controlled without testing the large primes. Let mathcal D be the twelve geometric boundary points on the driver with F(1-x)=0.

First F is irreducible over Q. Its even form comes from the irreducible cubic s^3-30s^2-24s-1 (rational root test); thus a proper factor of F would have degree 3. The two monic cubic factors must be exchanged by t -> -t, because a cubic invariant after normalizing its leading coefficient would be odd and have root zero. Their form would be (t^3+a t^2+b t+c)(t^3-a t^2+b t-c) with integral a,b,c. Matching coefficients yields c=+/-1, 2b-a^2=-30 and b^2-2ac=-24. The first nonconstant relation makes a even and b odd; the second is impossible modulo 4. Let theta be a root. The ordinate above t=theta has square (1-theta)(1+theta^2), whose norm to Q is F(1)F(i)F(-i)=(-54)*(-8)^2=-3456. It is not a square in Q(theta). Therefore the twelve points of mathcal D form **one Galois orbit**.

For every nonzero integer h,

$$\boxed{\mathcal D\cap(\mathcal D-hP)=\varnothing \text{ over }\overline{\mathbb Q}.}$$

Indeed if A,B=A+hP are both boundary points, there is an automorphism sigma of a finite Galois field containing all twelve taking A to B. Since hP is rational, sigma^k(A)=A+khP. But sigma has finite order and P is nontorsion, a contradiction. This proof works for every nonzero fixed lag, not just the small lag-two resultant calculation.

It follows that at each fixed lag h there is a finite set of primes S_h such that the original sextic supports at n and n+h are disjoint outside S_h, uniformly in n. Explicitly one may obtain S_h via polynomial elimination: write hP=(a,b), x=x(Q), y^2=g(x)=x^3-2x^2+2x. Put B(x)=(x-a)^2 and A(x)=(x+a-1)B(x)-g(x)-b^2. The translated t parameter at x != a is (A(x)+2by)/B(x). Take the product of the two homogeneous F-values on (A+2by,B) and (A-2by,B), replace y^2 by g(x), and clear denominators to give H(x) in Z[x]. It has no common root with F(1-x) over Qbar by the disjointness theorem; no boundary point can have x=a rational. A nonzero integer resultant, along with the cleared denominators and bad primes, bounds S_h. At good primes outside those denominators a simultaneous boundary hit forces the resultant to vanish modulo p, even at an indeterminate chord since the homogeneous expression then vanishes. This construction does not require factoring the resultant. Equivalently, spread out the two disjoint finite divisors over the integers and remove the finite set of collision primes.

## 5. Infinitely many full-support disjoint six-positive blocks

Use the seed at indices 1,3,5,7,9,11. The verifier checks the 15 pairwise gcds of these full sextic moduli: each is 1. Put S_bad = union of the finite S_h for h=2,4,6,8,10. Require n=1 modulo the period of P in J(F_p) for every p in S_bad with p>=5, and require odd n. This is a nonempty progression through 1. On it the reduction of every slot n+2i agrees with that at seed 1+2i for all these primes. Thus no two slots share a prime in S_bad by the seed gcds; no two can share any prime outside S_bad by Section 4. The moduli are **pairwise coprime in full**, not just below a cutoff.

On this progression require n to be the first interior point following a gap-seven negative return (an open arc by Section 3). Irrational rotation supplies infinitely many such n. Therefore

$$
\boxed{\begin{gathered}
G_{n-2}=G_{n+12}=-1,\qquad G_{n+2i}=+1\ (0\le i<6),\\
\gcd(N_{n+2i},N_{n+2j})=1\quad (0\le i<j<6)
\end{gathered}}
$$

at infinitely many actual indices. No factorization of any unbounded N_n or estimate of its prime tail is used.

We can additionally fix **all local states on any prescribed finite set S** at their values at the respective seed slots. At good primes this is done by returning to the seed in the p-adic elliptic group modulo a sufficiently large power of p; at a present prime we fix the valuation and eligibility, and at an absent prime fix nonvanishing of the homogeneous F. Each return condition contains a progression through 1; their intersection with the previous progression is nonempty. The real open-arc requirement still recurs infinitely often.

## 6. Consequence for systematic destruction of rotations

On every resulting six-positive block, either some actual W is positive, or every chosen whole quarter-turn of U at each of the six sites has odd defect rank d (at least one). In the latter case at least one prime of each sextic support must have odd local kernel dimension by Section 2. All six such primes are distinct by full support disjointness.

There is a sharper arbitrary-cutoff version. At seed 1 the original and kernel dimensions vanish; at seed 9 (fifth slot) the original dimension is zero and the kernel dimension is four, with squarefree N_9 by the verified archive. Enlarge the finite prescribed set S by all prime divisors of N_9. Fix the local states as above. At the first and fifth slots of the new six-positive block the contributions to both original and kernel dimension from S are then even (original contributions zero). If both actual signs there are negative, each slot has odd dimension in both original and kernel outside S. Consequently a kernel parity-active prime outside S is required at each of two distinct sites, and the two primes cannot coincide. An original-eligible prime outside S is also required at each of these sites (it may be the same prime as the kernel contribution within that site).

This gives a non-statistical **fresh-prime obligation** under eventual negativity: for each arbitrary finite excluded set there are infinitely many six-site blocks needing six distinct kernel parity contributions and at least two beyond that set. By enlargement one may insist that the latter primes escape every previously observed finite list. The hypotheses do not rule out fresh contributions always arriving; a proof of that exclusion, or a compatible rotation at one site infinitely often, would still be needed for Problem H.

The geometric and support statements, the defect-rank criterion, and the two local finite examples are unconditional. Only the destruction assertions conditioned on original negativity have that premise. In particular we do not infer eventual positivity from disjointness or from the bounded return gaps alone.

Run python code/verify/pr93_orbit/verify_rotation_defects.py with assertions and SymPy enabled. The checks completed in under one second locally. No full CI claimed.
