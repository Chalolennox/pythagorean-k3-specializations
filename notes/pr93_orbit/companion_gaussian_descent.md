# Gaussian rotations for the corrected and uncorrected companion

PR #93. AI-assisted with ChatGPT. Proof supplied, independent review pending. We work on the original $nP$ orbit. The companion is the twist $E_t^{(d)}$ at the same t, distinct from the driver translate $nP+T$.

There are two questions. Does twisting change the Gaussian cubic at the sextic primes? And what linear spaces encode the **full** corrected and uncorrected companion signs? Outside the exceptional classes the first answer is no. The second requires the contribution of the other primes.

## The twist is a change of coordinates on the sextic

Use [Gaussian descent](gaussian_cubic_descent.md), $t=u/v=1-x(nP)$, $F(t)=t^6-30t^4-24t^2-1$, $N=|v^6F(t)|$, $D=2uv(v^2-u^2)$. Write $X_N(D)$ for $z^3=Dz$ over $\mathbb Z/N$ and $Y_N(D)$ for the same cubic over $(\mathbb Z/N)[i]$, with the ternary vector space law in the linked note. Let $\sigma$ be Gaussian conjugation. The dimensions of its plus and minus spaces are a and b.

Put $A=(1-t^2)/(1+t^2)$, $B=2t/(1+t^2)$, $s=144-6B/A$, $d=s^3+4As-8B$ and $h=12(144-9B/A)$. Direct subtraction gives
$$
d-h^2=\frac{-64(9t^2+t-9)F(t)}{(t^2-1)^3(1+t^2)}.
$$
Every denominator is a unit modulo N by the [nodal calculation](../full_circle_nodal_transfer.md). Thus $d=h^2\bmod N$, even at repeated prime powers. By [the exceptional residue calculation](../original_orbit_nodal_transfer_density.md), h is a unit there except for
$n\equiv\pm12930364\bmod47965488$. In particular it is a unit at all odd indices. Away from those classes, the local split character of the twist uses $Dd$ and
$$
Y_N(D)\longrightarrow Y_N(Dd),\qquad z\longmapsto hz
$$
is an isomorphism. Indeed the cubic scales by $h^3$, and the factor $1-3zw/(2D)$ in ternary addition is unchanged when both inputs are scaled and D is multiplied by $h^2$. This map commutes with $\sigma$ and carries the original fixed roots onto the twisted fixed roots. It also transports linear rotations by conjugation. In particular Gaussian conjugation still acts as the identity on fixed roots. It supplies no new quarter-turn.

## Where the companion sign comes from

Denote the original signs by $W,G$ (actual and uncorrected) and the corresponding companion signs by $V,\widetilde V$. The [matched controls](../genuine_common_twist_transfer_square.md) give
$$
V=RW,\qquad \widetilde V=RG,\qquad
R=(-1)^{n+1}\operatorname{sgn}(d)C_{p_*},\quad p_*=767397887.
$$
Let m be the odd part of the absolute product of the reduced numerator and denominator of d. The signed odd dyadic unit of d is $1\bmod4$ for odd n and $-1\bmod4$ for even n by the [two charts](../full_circle_nodal_transfer.md). Hence $(-1/m)=(-1)^{n+1}\operatorname{sgn}d$ in Jacobi notation.

Form the set T of primes $q\equiv3\bmod4$ with $v_q(d)$ odd, including negative valuations and allowing 3. Toggle membership of $p_*$ if $C_{p_*}=-1$. Then $R=(-1)^{|T|}$. These are the odd places at which the two local signs differ, by the nodal transfer. Away from the exceptional classes T is disjoint from the support of N. Thus on those indices the companion adds one fixed coordinate for each q in T. Only the parity of the number added is required for the rotation tests.

## A cubic model for both full signs

Here is an explicit representation of the sign parities. It is a choice of auxiliary solution spaces, not an endomorphism of the elliptic curves.

First assume N squarefree and the index nonexceptional. Put $M=\prod_{q\in T}q$ and choose L by CRT with $L=Dd\bmod N$, $L=1\bmod M$. Use
$$
X_c=X_{NM}(L),\qquad Y_c=Y_{NM}(L).
$$
For $q\mid M$, $i$ is not rational modulo q and the cubic $z^3=z$ has just the three fixed roots $0,1,-1$ in the Gaussian residue field. Therefore the dimensions for $Y_c$ are
$$
\dim Y_c^+=\dim X_c=a+|T|,\qquad \dim Y_c^-=b.
$$
The twisted sextic space is the summand with all T coordinates zero. Both signs have now been represented by one Gaussian space:
$$
\boxed{V=\det(-\sigma\mid Y_c),\qquad
\widetilde V=\det(-I\mid Y_c),\qquad
V\widetilde V=\det(\sigma\mid Y_c)=WG.}
$$
Signs here are identified with nonzero elements of $\mathbb F_3$.

**Repeated primes and exceptional classes.** The following modification gives the same determinant identities for all n. Use a copy of $Y_N(D)$ and take a direct sum with $|T|$ fixed axes, one per transfer prime. If $p_*$ overlaps the sextic, keep the summands separate. This expresses the transfer law without claiming an invertible coordinate change at the exceptional residue. Further add one **anti-fixed** axis per prime $p\equiv3\bmod4$ with positive even $v_p(N)$. Write e for their number. Such an axis changes only the uncorrected sign. This is because $(-1)^{a+b}$ counts all distinct inert divisors, whereas $G=(-1/N)$ counts just those at odd depth, as in the [lifted cubic identity](uncorrected_cubics.md). Thus the general model has dimensions $(a+|T|, b+e)$. This is a parity representation and makes no claim to reproduce the precise cardinality of the earlier lifted cubic sets.

## What can rotate?

Use a linear quarter-turn $J^2=-I$, equivalently an extension of scalars on the same vector space to an $\mathbb F_9$-action.

| Space or condition | Exact criterion |
|---|---|
| Corrected companion $X_c$ | $V=+1$ |
| Uncorrected companion $Y_c$ | $\widetilde V=+1$ |
| Rotation on $Y_c$ preserving $X_c$ | Both signs positive |

This follows from the even-dimension test on the fixed subspace and its quotient. When a preserving rotation exists, it can be built by pairing bases separately on the two eigenspaces. This is an existence test, not a formula generating the rotation from $\sigma$.

**A second restriction.** When $R=-1$ and $V=+1$, the fixed subspace is even dimensional, but both its sextic and transfer summands are odd dimensional. No rotation on it can preserve either summand, since its restriction would square to negation on an odd-dimensional space. More precisely the rank of the map from the sextic summand to the transfer summand obtained by applying J and projecting is odd: its kernel is the intersection of the sextic summand with its J-image and is J-stable. On a nonexceptional index the sextic summand is exactly the transported original space. This prevents a companion rotation from restricting to an original one whenever the companion sign became positive by a sign reversal.

**An infinite subfamily.** On odd n with $d<0$ one has $F(t)<0$ by the two [real intervals](../full_circle_nodal_transfer.md). Consequently $G=+1$, $R=-1$ and $\widetilde V=-1$. These indices occur infinitely often by real irrational rotation. There the uncorrected companion has no rotation at all, and the corrected companion admits an internal rotation exactly when the original does not. This does not decide which corrected sign occurs infinitely often there.

## Checks through n = 9

The table uses the actual companion V and the matched uncorrected companion. The last column asks whether a rotation of the latter space can preserve the former. The zero space is included as the trivial case.

| n | a | b | R | V | $\widetilde V$ | preserves $X_c$ |
|---:|---:|---:|---:|---:|---:|---|
|1|0|0|+|+|+|yes, trivial|
|2|1|2|−|+|+|yes|
|3|1|1|+|−|+|no|
|4|1|2|−|+|+|yes|
|5|1|3|−|+|−|no|
|6|2|3|−|−|+|no|
|7|2|3|+|+|−|no|
|8|1|2|−|+|+|yes|
|9|0|4|+|+|+|yes|

At $2P$, $T=\{3,7,19,1259,3511\}$, so the corrected space has dimension six and the uncorrected one has dimension eight. A preserving rotation can pair the single original axis with the axis at 3, pair the other four transfer axes in twos and pair the two anti-fixed axes. It cannot keep the original one-dimensional axis invariant. At $3P$, $T=\{3,31\}$ and the dimensions are three and four. Every ambient rotation loses at least one original fixed-space direction there.

[Verifier](../../code/verify/pr93_orbit/verify_companion_gaussian.py) using Python 3.10+, SymPy and assertions. The rational identity, congruences, Gaussian root dimensions, signs against the [archived base and octic rows](../period9_global_signs.csv) at 2 through 9, and rotation criteria passed. The full CRT models and rotations were also built through 3. Higher rows only need the transfer parity and use the [verified sextic archive](both_norm_ranks.md). The run used repository inputs from the GitHub connector. No full CI or independent global root-number engine was run.
