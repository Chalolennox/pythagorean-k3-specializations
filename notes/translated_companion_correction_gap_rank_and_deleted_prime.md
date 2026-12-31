# Companion correction: exact conditional return gaps, rank five, and a deleted-prime obstruction

Continues translated_companion_joint_logarithm_frequency_rank.md.
AI-derived; independent review pending. Same progression
\(Q_k=[864k+3]P+T\). Use normalized nodal sign \(V\), original
sign \(W\), and define both corrections relative to the *same*
sextic carrier: \(C_O=Wg_F,\ C_V=Vg_F\).
Then \(C_V=-g_HC_O\). Distinguish \(C_V\) from the nodal sign \(V\).
An eventual \(W=-1\) forces \(C_V=X=g_Fg_H\) on the tail.

## 1. Exact return gap law

For the real rotation of step \(\delta\), the negative set of X is
\[
B=[-a,a]\ \cup\ (b,c)\ \cup\ (1-c,1-b)
\]
on the circle (boundary convention irrelevant: the actual rational
orbit never hits a sextic or octic zero, by their established
irreducibility). Write \(h=2(a-b+c)\) for its measure.

The exact first-return masses, measured per progression index rather
than per negative return, are
\[
M_2=-3+h+6\delta,\quad M_3=4+h-9\delta,\quad
M_5=-1-h+3\delta.
\]
All are strictly positive, sum to h, and
\(2M_2+3M_3+5M_5=1\).
No other return gap occurs. Proof: split the circle at all six
boundaries shifted by each of 0 through 5 times \(\delta\). On each
open cell membership in B at these six times is constant. For the
cells starting in B the first return is at 2, 3 or 5, with summed
cell lengths as above. The rational interval certificate explicitly
checks the entire ordering and each cell. In particular the negative
pair at lag one is forbidden and five consecutive positive values
are forbidden. Under eventual W=-1 both restrictions hold beyond
the cutoff. Infinitely many occurrences of either forbidden pattern
in actual C_V would refute eventual W=-1. This is not an
assertion that such occurrences have been established.

Normalized gap frequencies are \(M_j/h\).
Approximate per-index masses: .07586503, .06470414, .13083150.
The gap three mass is NOT the same as the unrestricted lag-three
pair count in a general sequence (here minimum gap two prevents
any intervening return). The formula uses the certified real
carrier, not direct factorization of C_V.

## 2. Rank five for the companion correction ALONE

For \(j=0,2,10,13\) write \(u_j=\Pr(C_V(k)=C_V(k+j)=-1)\),
conditional on eventual W=-1. The signed interval-overlap
calculation gives the coefficient matrix for
\((1,u_0,u_2,u_{10},u_{13})\) in \((1,a,b,c,\delta)\):
\[
\begin{pmatrix}
1&0&0&0&0\\
0&2&-2&2&0\\
-3&2&-2&2&6\\
6&2&-4&0&-10\\
12&0&-2&2&-26
\end{pmatrix}.
\]
Its determinant is -96. The preceding note proves algebraic-linear
independence of the phase coordinates, so these five quantities are
algebraic-linearly independent too. This is stronger than the
previous upper bound five for C_V or rank five for the joint pair.
All finite-word frequencies lie in the span of those phase coordinates:
they sum lengths of cells cut by the six shifted boundaries.
Thus rank is EXACTLY five for C_V under the hypothesis. It would suffice
to establish ANY nontrivial algebraic-linear relation for these four
actual lag-pair frequencies together with 1.

The same certificate checks absence of negative pairs at lags
1,4,6,11,14,16,19 (not claimed exhaustive).

## 3. Exact eventual block complexity

Under eventual W=-1, the length-L block complexity of the infinite
recurrent tail is exactly 6L for all sufficiently large L.
Indeed the 6L cuts \(\pm a,\pm b,\pm c-j\delta\), meaning each
of the six endpoints shifted by each of j=0,...,L-1, are distinct
by algebraic-linear independence. No nonzero real translation is
a symmetry of X: any such symmetry permutes the six endpoints and
therefore has finite order, but distinct endpoints cannot be
separated by a rational circle distance (same independence).
Let d be the minimum distance between distinct endpoints.
For any two phases at distance at least d/2, irrationality
gives a nonnegative iterate at which their labels differ with
both iterates off boundaries: the two step functions translated
by their difference disagree on an open interval. Compactness of
the set of such pairs and continuity away from the boundaries
give a uniform finite bound on the required iterate. For L beyond
that bound, equal words must have starting phases at distance
less than d/2. Their shorter connecting arc then meets at most
one boundary per lag coordinate. If they lie in different cut
cells, at least one coordinate changes sign on that arc, contrary
to equal words. Thus the 6L cells give distinct words, each
occurring infinitely often by irrational rotation. Removing any
finite prefix does not change these recurring word counts.
The same argument gives 2L for C_O when W=-1.

This is another exact obstruction: an independently proved
different eventual block complexity of the full arithmetic C_V
would rule out the constant negative tail. No such complexity
calculation for the full prime product is claimed.

## 4. A single deleted-prime continuity target

There is a concrete arithmetic formulation that does not presuppose
a frequency rank bound. In the notation of
translated_sextic_carrier_eligibility_correction.md,
\(C_O=(-1)^{|A\triangle I_F|}\) and
\(C_V=C_O(-g_H)\), with \(-g_H=(-1)^{|I_H|}\).
Consequently C_V has a literal local-prime product, with no
normalization ambiguity.

Use the verified p=3779, r=1871, sextic chart k=259+rj
of translated_companion_joint_logarithm_frequency_rank.md.
The eligible inert sextic root is simple and regular, the octic
is a unit on this chart. Its local correction factor is
\[
c_p(k)=(-1)^{v_p(j-\alpha_F)}
\]
for the certified p-adic intercept. Define the actual deleted-prime
sign \(D(k)=C_V(k)c_p(k)\), the parity of all remaining primes.
For h>=0 let \(A_h=\{k=259+rj:v_p(j-\alpha_F)=h\}\). Each is a
nonempty finite union of congruence classes, of positive density.
If W=-1 eventually, equidistribution gives
\[
\operatorname{mean}(C_V\mid A_h)=\mu=1-4(a-b+c)>0.
\]
As \(c_p=(-1)^h\) identically on \(A_h\), this forces
\[
\boxed{\operatorname{mean}(D\mid A_h)=(-1)^h\mu.}
\]
In particular the p-deleted sign must have alternately prescribed
nonzero conditional means on every successive p-adic valuation
annulus around its *removed* local root.

For comparison, for ANY fixed finite-prime product excluding p
the corresponding annulus means are eventually constant in h.
Proof: for q≠p, the finite q-adic truncation periods can be
chosen as a fixed reduction-order period times powers of q,
by the pro-q formal group. Their p-parts are thus bounded
independently of valuation depth. For finitely many q, use
the maximum p-adic exponent of these periods. Every deeper
A_h has the same low p-adic digits and the same distribution
of the remaining residue coordinates by CRT (also conditioning
on the base chart k=259+rj). Therefore each finite-precision
mean is identical on all sufficiently deep A_h, with a common
threshold independent of valuation truncation. Pass to the
untruncated finite collection by the fixed-prime null
high-valuation tails. This uses no claim about convergence of
the product over all other primes.

It would therefore suffice to prove that the actual p-deleted
mean on A_h converges as h→∞ (or merely cannot alternate
between two opposite nonzero constants of this size).
This is a structural continuity target at a single removed
prime, not a demand for precise absolute sign densities.
The step from finite prime sets to the full p-deleted product
is exactly the uncontrolled cross-prime tail; neither pointwise
finiteness of the prime support at each integer nor phase
independence justifies it. No unconditional positive-sign
infinitude is claimed.

## Exact verification

Run node code/verify/pr93_companion_correction_gap_rank.js.
The script certifies root brackets by integer homogeneous polynomial
evaluation, phase bounds by rational trapezoid intervals with
integer square roots and the existing 32/200 second derivative
bounds, checks every shifted cell order, sums affine return/pair
masses, and verifies determinant -96. It ran successfully.
The phase box is
a in (.03586,.03589), b in (.29822,.29825),
c in (.39805,.39808), delta in (.4674016,.4674196).
The code uses no root-number factorizations at large orbit indices.
The actual full companion correction rank, gaps, and deleted-prime
continuity remain unproved. Independent review pending.


## 5. Matched-progression comparison with the original correction

The five-gap law {5,8,9,17,22} from the odd-branch relative
transfer is NOT the appropriate comparator. On this same translated
progression, under eventual W=-1, the negative set of C_O=-g_F
is (c,1-c). Split at its two boundaries shifted by j=0,...,13;
the extended certificate checks that its first-return set is
exactly {2,11,13}, with positive per-index masses
\[
M^{O}_2=2\delta-2c,\qquad
M^{O}_{11}=6-2c-11\delta,\qquad
M^{O}_{13}=-5+2c+9\delta.
\]
The masses sum to 1-2c and their return-length weighted sum is 1.
The companion correction negative-return set on the SAME progression
and same sign convention is {2,3,5}, as in section 1. Both laws
belong unconditionally to their respective real carrier words,
but conditionally only to the actual arithmetic corrections.
In particular, all five DISTINCT gap lengths across the two
corrections, {2,3,5,11,13}, must recur infinitely often in the
indicated correction after the hypothetical cutoff, not all five
in either correction individually.

Under the hypothesis the original and companion negative sets
are disjoint. The three joint states (-,+), (+,-), (+,+)
occur with positive measures; (-,-) is forbidden. Indeed
g_H=-1 only in the side intervals where g_F=-1.
Unconditionally, simultaneous negative corrections imply W=+1:
vertical equality entails g_H=-1, so C_O=-1 and g_F=-1 give W=+1.
Infinitely many such simultaneous negative corrections would
therefore prove positive original infinitude. Their occurrence
is not established here. This comparison does not assume that
a finite observed pattern must recur in the actual arithmetic words.

Executed extended code/verify/pr93_companion_correction_gap_rank.js:
all cell order checks to lag 13 and the three original return masses pass.
