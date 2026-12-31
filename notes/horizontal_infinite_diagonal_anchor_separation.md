# Infinitely many distinct forward diagonal transfers

Continues horizontal_joint_state_sharpness.md and
horizontal_diagonal_absolute_sign_dichotomy.md. The central selected
question is whether S1(n)S2(n) takes both signs infinitely often on
its domain. A theorem for an infinite family of forward comparisons
is established; the designated original comparison remains open.

## 1. Align all diagonals at the same adjacent pair

For fixed h>=1 and m>h+1 define (on its raw-unit domain)

    Q_h(m) = S_h(m-h) S_(h+1)(m-h)
           = W_m W_(m+1) A_h(m),
    A_h(m) = J_(m-h,m) J_(m-h,m+1).

Thus Q_1(m)=S1(m-1)S2(m-1), up to the harmless restriction to the
raw-unit domain. For all h,k on their common domain,

    Q_h(m) Q_k(m) = A_h(m) A_k(m).

The two absolute signs cancel. If the right side takes both signs
infinitely often, Q_h and Q_k cannot both be eventually constant.
The raw-unit restriction is sufficient to prove mixed recurrence
on the larger nonzero domain if it is proved on the raw domain.

## 2. Produce an infinite family of common raw-unit domains

Use orbit J:y^2=x^3-2x^2+2x, P=(1,1), t_i=1-x(iP), and F_i the
homogeneous sextic value at primitive t_i=u_i/v_i. Fix the two
adjacent endpoint indices m0=3 and m0+1=4, and use anchor i0=2.
The two exact raw-unit edge characters J_(2,3), J_(2,4) are +1.
t2=3/4, t3=-40/9, t4=-561/400.

Lemma: if one endpoint r is fixed, all possible odd raw-unit
obstructions for the edge (a,r), as a varies, are among the
prime divisors of F_r u_r v_r. Indeed self numerator/denominator
factors cannot divide their own F by primitivity and the unit
leading and constant coefficients. If p|F_a and p|L, where
L=u_r v_a-u_a v_r, the two primitive projective pairs coincide
mod p, so F_r=0 mod p. The remaining possibilities use a fixed
coordinate factor or F_r itself. There is no 2-obstruction because
all F_i are odd. For every odd p in this finite set, raw-unit
conditions depend only on reducing the two points of J mod p
(projective t values and homogeneous F evaluations).

For r=3,4 the union of odd primes in the lemma is

    p | order of P mod p
    3 | 3
    5 | 4
    11 | 5
    17 | 5
    307 | 163
    4372373 | 2184784
    7743563 | 3872025
    146767982243 | 73383854667.

All prime factors and exact orders independently checked. The
least common multiple of these point orders is

    M = 33729781621685262282313200.

Hence for every positive a congruent to 2 mod M, both edges from
a to 3,4 are raw-unit: their local conditions coincide with the
anchor a=2. Since t_(-a)=t_a, both edges from -a to 3,4 have this
same property. Put h=3+a; these are exactly the two edges from
m0-h to m0,m0+1 at m0=3, with h≡5 mod M.

For each fixed h in that progression, the earlier all-fixed-gap
finite raw-unit obstruction theorem (horizontal_uniform_fixed_gap_recurrence.md)
then supplies a residue class of *positive, arbitrarily large*
m (through m0 mod its modulus) where these edges remain raw-unit.
More explicitly, for any finite collection of the h's together with
h=1, take a common modulus divisible by the point orders at all
their finite fixed-gap obstruction primes. On m≡3 modulo that
modulus the selected edge reductions coincide with the anchors
just checked. This works even though the auxiliary index m0-h is
negative: its point and its projective parameter are perfectly
well-defined. Actual edges at large positive m have both endpoints
positive. Enlarge the modulus by the periods of all finite signed
EDS factors and by 2. All finite factors in the fixed-gap
reciprocity formula are now constant, and m alpha mod2 remains
equidistributed. The modulus is allowed to depend on the finite
collection of gaps, not on m.

## 3. A distinct real jump for infinitely many anchors

Keep the earlier real coordinate q=m alpha mod1, oriented so
t(q)=1-x(q), and beta for the unique positive real coordinate
in (0,1/2) with t(beta)=-r, r the positive real root of D(t).
The previously certified rational bounds give
0<beta<alpha<1/3. Here D(t)=t^6-30t^4-24t^2-1.

Select the infinite explicit family

    H = {h>=5: h≡5 (mod M), h alpha mod1 belongs to (0,alpha-beta)}.

Its natural density among positive integer h is (alpha-beta)/M,
between 5.7409e-27 and 5.7476e-27, by irrational equidistribution
on the arithmetic progression. No assertion is made that searching
that progression is a practical way to find small gaps; see section 5.

For h in H, consider the real point q*=h alpha+beta mod1.
By selection q* is in (beta,alpha), hence

    t(q*-h alpha)=-r,
    -r<t(q*)<0,
    0<t(q*+alpha)   (since alpha<q*+alpha<2alpha<1-alpha).

In the exact fixed-gap character formula for an edge i,j,
write delta=[t_i t_j (t_j-t_i)<0]. Its first real sign factor is

    (-1/|F_i F_j|)^delta
       = [(-1)^(j-i) sign(D(t_i) D(t_j))]^delta.

Here (-1/N) denotes the Jacobi symbol, and the equality follows
from signed F_s≡(-1)^s mod4. The two factors of A_h at q*
have delta=0 for the first edge and delta=1 for the second:
both t_j-t_i are positive, the first endpoint t_j is negative
and the second positive. Therefore the simple zero of D(t_i)
at the moving anchor q*-h alpha=beta produces a genuine sign
jump in A_h, without cancellation.

To ensure this jump is isolated from any other mechanism, use the
degree-twelve Galois orbit Z above H(X)=D(1-X). As established in
horizontal_uniform_fixed_gap_recurrence.md, g(s)=s^3-30s^2-24s-1
is irreducible and totally real with two negative roots; hence a
root cannot be a square in its cubic field, so D and H are
irreducible of degree6. With f(x)=x^3-2x^2+2x,
Res(H,f)=-3456, a negative norm, hence f is not a square in the
sextic field. Each geometric divisor point Z has degree12;
the twelve points form a transitive Galois orbit. Because P is
nontorsion, Z and Z+lP are disjoint for every nonzero integer l:
one intersection and Galois transitivity would imply equality
of the two finite sets. Furthermore 2Z_point can never be rational
for a divisor point, since the rational doubling fiber has at most
four geometric points, whereas a point of degree12 has twelve
distinct conjugates.

At q* all endpoint parameters except the h anchor have nonzero
finite t and nonzero D: rational t zeros/poles occur at O,±P;
the D zeros are excluded by the translated-divisor disjointness.
The edge differences cannot vanish there: equal x-values imply
equal or opposite curve points, and the opposite case would give
2Z_point an integral multiple of P, impossible. The signed EDS
factors have real boundaries only at integral orbit shifts of
O (using sign psi_n=(-1)^floor(n alpha) as in the earlier note);
none occurs at q*. For odd gaps the extra L-odd character has
only the real sign of the difference as a variable part
(L≡(-1)^i mod4), hence is locally constant there. These facts
verify every other real factor is locally constant at the cut.
The same statements hold on the doubled circle needed for the
signed EDS factors.

For any k!=h, k>=1, the other moving anchor at q*-k alpha
is Z_point+(h-k)P, so not a D zero and not rational. Its two
endpoints and differences are likewise nonsingular and nonzero.
Consequently A_k has NO jump at q*. On the common arithmetic
progression for h,k from section 2, A_h A_k has opposite signs
on the two sufficiently small adjacent open real intervals.
Irrational equidistribution, and bounded-gap returns to open
intervals of an irrational rotation, prove both signs recur with
positive lower densities and bounded gaps among positive m.

## 4. Infinite-family theorem and quantitative interpretation

Let H*=H union {1}. For every distinct pair h,k in H*,
A_h A_k takes both signs infinitely often on their common raw
domain, with positive density. In fact it has a positive lower
density for either sign on a common fixed residue progression.

Therefore at most ONE h in H* can have Q_h eventually constant
on its raw domain. All other members have both Q_h signs infinitely
often (hence also on their original nonzero domain).

More quantitatively let m_h(N) be the smaller of the two Q_h sign
counts on its raw domain up to N. For each distinct pair some
delta_hk>0 satisfies liminf_N (m_h(N)+m_k(N))/N >= delta_hk. Indeed,
for any chosen constant preferences c_h,c_k, a ratio A_h A_k
opposite to c_h c_k forces at least one of the two corresponding
mismatches. The ratio frequencies are positive for both choices,
so minimize over the preferences. The same statement holds
uniformly on long intervals by the finite-progressions/rotation
proof. For every finite collection, with delta the minimum of
its pair constants, at all sufficiently large cutoffs at most
one minority count is less than (delta/3)N. This provides a
simultaneous positive-density separation even though the identity
of the potential exceptional h can change with the cutoff.
It implies at most one member has vanishing minority upper density.
No claim of positive lower density for each individually follows
without additional control.

If Q_1 is eventually constant, ALL the infinitely many other
members constructed here mix. Conversely an eventually constant
Q_h at any h in H would prove the originally selected Q_1 mixes.
The present result cannot identify an exceptional member: the
original Q_1 can be forced constant by an abstract sign assignment
on its adjacent-pair forest, regardless of all other characters,
as shown in horizontal_joint_state_sharpness.md. Thus the actual
unconditional mixed recurrence of Q_1 on the positive orbit
remains open. This theorem supplies infinitely many alternatives,
not a proof of the designated statement or of an absolute root sign.

## 5. Separate small-gap arithmetic certificate

A direct exact finite search using rational orbit addition and
Jacobi symbols (no sextic factorization) also separates ALL 190
pairs of h,k in {1,...,20} at raw-unit four-edge patterns.
For every pair there is a + and - witness among endpoint indices
m<=40. For example:

    (h,k) | m for ratio - | m for ratio +
    (1,2) | 4 | 5
    (1,3) | 5 | 6
    (1,4) | 6 | 8
    (1,5) | 8 | 14
    (2,3) | 5 | 14
    (2,4) | 13 | 6
    (2,5) | 8 | 9

The established fixed-gap raw-unit recurrence replays each finite
pattern on a positive-density bounded-gap sequence; no need for
the explicit infinite-family progression at these small gaps.
Thus **at least nineteen of the first twenty forward diagonal
products must each have both statuses infinitely often**.
Each pair obeys the above joint minority lower bound with some
strictly positive constant, not numerically evaluated here.
This is arithmetic character evidence plus a recurrence theorem,
NOT computed actual root signs at forty indices.

## 6. Reproduction

    python scripts/verify_horizontal_infinite_anchor_family.py
    python scripts/verify_horizontal_diagonal_anchor_scan.py

The first script verifies fixed anchor characters, prime factors,
order certificates via Hasse interval BSGS and exact multiplication,
arithmetic progression modulus, real parameter inequalities,
irreducibility and resultant. The second verifies the exact raw-unit
ratio witnesses for all 190 small-gap pairs and lists them. Both
executed successfully locally; independent review and full CI
pending. No assumption of eventual negativity, no extrapolation from
root-number samples, no modifications to main or PR83.
