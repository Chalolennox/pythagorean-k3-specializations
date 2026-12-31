# Joint sextic–octic logarithm rank and the normalized companion

## Scope

On the translated progression \(Q_k=[864k+3]P+T\) on
\(J:y^2=z^3-2z^2+2z\), let \(P=(1,1),T=(0,0)\), \(t=1-z\),
\(R=[864]P\). Use the *normalized* nodal companion \(V\) of
`translated_octic_horizontal_root_transfer.md`, not its raw root number.
The exact decomposition is
\[
W=Cg_F,\qquad V=-Cg_Fg_H,\qquad WV=-g_H.
\]
Here \(C=Wg_F\) is the full correction, not just the even-depth factor.
Thus an eventual \(W=-1\) forces \(C=-g_F,\ V=g_H\) on the tail.

Use the sextic
\[
D(t)=t^6-30t^4-24t^2-1
\]
and octic
\[
H(t)=46647t^8+11663t^7-92304t^6-11634t^5-54t^4-11640t^3+
92376t^2+11665t-46665.
\]
In the real-circle orientation with \(T\) at the origin, the carrier
\(g_F=+1\) on \((c,1-c)\), and \(g_H=-1\) on
\(B=(a,b)\cup(1-b,1-a)\), with step \(\delta\). Reversing the circle
orientation does not affect the lag-pair computations.

## Proposition 1: joint logarithm rank

The numbers \(1,a,b,c,\delta\) are linearly independent over
\(\overline{\mathbb Q}\).

Inputs from `original_transfer_frequency_rank_four.md`:
the signed Galois group of the octic zero-points is
\(C_2^8\rtimes S_8\), these points are nontorsion, and
\(\operatorname{End}_{\overline{\mathbb Q}}J=\mathbb Z\).
The finite inputs have a separate check in
`code/verify/pr93_independent_frequency_rank_inputs.py`.
The sextic zero-point orbit is transitive and its point is independent of \(P\)
modulo torsion, as in
`all_translated_regular_square_and_simultaneous_exception.md`
(the sign-changing automorphism over the sextic parameter field and the
incompatible 3-parts of orders 12 and 56 in reductions above 7 and 47).

Let \(L_F,L_H\) be the splitting fields of all lifted sextic and octic
zero-points on \(J\). Since \(D\) is a cubic in \(t^2\), its splitting
field has degree dividing \(2^3\cdot6=48\); adjoining the six possible
square roots for the \(y\) coordinates increases this by a divisor of
\(2^6\). Consequently \([L_F:\mathbb Q]\) divides 3072 and is prime to
5 and 7. The normal subgroup
\(N=\operatorname{Gal}(L_H/(L_H\cap L_F))\) has index dividing that
degree. It contains the pure 5-cycles, hence \(A_8\).
Normality in \(C_2^8\rtimes S_8\) then puts every even sign flip into
\(N\): for a permutation \(\sigma\in A_8\) taking \(i\) to \(j\),
the commutator with the single sign flip \(e_i\) is \(e_i+e_j\).
Every such automorphism extends to the compositum while fixing \(L_F\).

For any two distinct octic parameter roots, choose corresponding
zero-points \(A,B\) and any sextic zero-point \(S\). In an integer
relation modulo torsion between \(A,B,S,P\), flip \(A\) and an unused
octic point, leaving \(B,S,P\) fixed. Subtraction shows that twice the
coefficient of \(A\) times \(A\) is torsion. Thus that coefficient is
zero. Repeat for \(B\), then use sextic independence from \(P\).
A single octic point and a sextic point also satisfy the corresponding
independence. Translation by \(T\) changes none of these conclusions.

The logarithms for \(a,b,c,\delta\) are, up to signs and periods,
logarithms of these independent algebraic points divided by the
real period \(\Omega\). A nontrivial algebraic-linear relation among
\(1,a,b,c,\delta\) would put the log vector
\(\Omega(1,a,b,c,\delta)\) in a proper algebraic hyperplane in
\(\operatorname{Lie}(J^5)\). Wüstholz's analytic subgroup theorem gives
a positive-dimensional algebraic subgroup with Lie algebra contained
in the hyperplane and containing the log vector in its Lie algebra.
Its connected component must contain the corresponding point up to
torsion. Because End(J)=Z, the annihilating integer rows of this
subgroup must all vanish on the last four points, by their independence
modulo torsion. Hence the only possible proper connected subgroup is
\(\{O\}\times J^4\) (use Poincare reducibility). Its Lie algebra cannot
contain the log vector with first coordinate \(\Omega\ne0\).
This contradiction proves the proposition. This is *linear*
independence, not polynomial algebraic independence.

## Proposition 2: forced joint frequency rank on a constant negative tail

Set \(m_j=\Pr(V_k=V_{k+j}=-1)\) for \(j=0,1,2\), and
\(m_F=\Pr(C_k=-1)\). These probabilities here are conditional on eventual
\(W=-1\). Irrational rotation then gives
\[
m_F=1-2c,\quad m_0=2(b-a),\quad m_1=4b-1,\quad
m_2=2(b-a)-2+4\delta.
\]
Indeed the lag-one overlap of \(B\) with its shift consists of
two intersections of respective lengths \(2b+\delta-1,2b-\delta\).
At lag two the shift modulo 1 has magnitude \(\epsilon=1-2\delta\)
smaller than the separating gaps and the interval length, so only
the two self-overlaps remain, each of length \(b-a-\epsilon\).
The earlier coarse certified bounds
\(0.035<a<0.038,\ 0.2956<b<0.2998,\ 0.38<c<0.41,\)
\(0.4674016<\delta<0.4674196\)
suffice for these orderings.

The affine formulas have inverse
\(c=(1-m_F)/2,\ b=(1+m_1)/4,\ a=b-m_0/2,\
\delta=(2+m_2-m_0)/4\).
Hence \(\{1,m_F,m_0,m_1,m_2\}\) is algebraic-linearly independent.
All finite joint cylinder frequencies belong to
\(\operatorname{span}_{\mathbb Q}(1,a,b,c,\delta)\), since the cells
are cut by the endpoints shifted by finitely many integer multiples of
\(\delta\). Thus the joint rational frequency rank under the hypothesis
is exactly five, and the companion alone has rank four. Numerical
illustrations (not the proof):
\(m_0\simeq0.52473200964772,\ m_1\simeq0.19294655902764,\
m_2\simeq0.39437491323544815\).

Corollary (conditional obstruction): no fixed finite-window Boolean
decoder from \(C\), even with finitely many periodic auxiliary clocks,
can yield \(V\) on this tail. Freeze the periodic clocks in one
congruence class. The real orbit remains dense there. Under the
hypothesis \(C=-g_F\), the decoder is a step function whose possible
boundaries are \(\pm c-j\delta\) modulo 1 for a finite set of integer
lags \(j\). But \(V=g_H\) has boundaries \(\pm a,\pm b\), none equal to
these by Proposition 1. Equality along the dense orbit is impossible.
The same reasoning works for clocks locally constant on a congruence
neighborhood of one sampled integer (e.g. finitely many nonsingular
local prime factors at finitely many lags). No independent decoder for
the actual full companion has yet been proved, so this is a criterion,
not an unconditional contradiction.

## Proposition 3: actual shared-prime clocks

An exact certificate at the prime \(p=3779\equiv3\bmod4\) gives
\(r=\operatorname{ord}_{J(\mathbb F_p)}R=1871\) (prime),
and \(v_p\) of the formal parameter of \([r]R\) equals one.
The projective x-coordinate of this point modulo \(p^3\) is
\((501818173:48069310806)\), with first coordinate a unit and second
of valuation two. Both hit charts below have simple roots and
nonzero curve \(y\)-coordinates mod p; the sextic root is eligible
and the other polynomial is a unit in each chart.

| polynomial | hit class k mod r | t mod p | derivative mod p | first two p-adic phase digits (least significant first) |
| --- | ---: | ---: | ---: | --- |
| D | 259 | 2386 | 1371 | 2458, 987 |
| H | 280 | 3490 | 802 | 3062, 422 |

The exact formal-group/Hensel calculation on \(k=a_f+rj\) gives
\[
v_p(f(t_k))=1+v_p(j-\alpha_f),\qquad \alpha_f\in\mathbb Z_p.
\]
It also applies to the homogeneous polynomial since the denominators
are units on these charts. The independent non-CM algebraic points
\(P,S_F,S_H\), with \(S_f\) the corresponding lifted zero-point minus
\(T\), have algebraic-linearly independent p-adic logarithms by the
p-adic analytic subgroup theorem (C. Fuchs and D. H. Pham, Theorem 2.2;
multiply by a common integer to work inside the logarithm neighborhood).
Since
\[
\alpha_f=
\frac{\log_p(S_f)/\log_p(P)-3-864a_f}{864r},
\]
the three numbers \(1,\alpha_F,\alpha_H\) are algebraic-linearly
independent. In particular the two phase intercepts have no algebraic
affine relation. These are intercepts of the same p-adic odometer,
not independent slopes or probabilistically independent sign clocks.

The sextic correction depth clock at this eligible inert prime is
\((-1)^{v_p(j-\alpha_F)}\), whereas on the octic chart the new odd-depth
character is \((-1)^{1+v_p(j-\alpha_H)}\). The direct companion formula
on this progression uses distinct eligible sextic hits and odd-depth
inert octic hits; this local separation does not prove that the
products over the remaining primes cannot cancel them.

Reproduce the modular certificate and interval inequalities with
`node code/verify/pr93_joint_padic_companion_phases.js`.

## Remaining gap

The mathematical novelty is the joint real rank five and the
independent p-adic phase intercepts at an actual prime. To prove
positive-sign infinitude for the original, an independent restriction
on the *full* companion or full sextic correction is still required:
e.g. the finite-window decoder above, an algebraic-linear frequency
relation, or a mechanism preventing cross-prime parity cancellation.
Neither individual aperiodicity nor phase independence is by itself
such a restriction. No density bound is improved and no unconditional
positive-sign infinitude theorem is claimed. Independent review of
the new proof remains pending.
