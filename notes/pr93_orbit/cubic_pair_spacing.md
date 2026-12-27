# How far apart must matched cubic pairs be?

PR #93. AI-assisted with ChatGPT. Proof supplied, independent review pending. This is a separate restriction on constructing internal rotations in the ordinary residue metric. See [reflected sums](reflected_sums.md) for the arithmetic cancellation.

## Three negation signs

On $nP$ take $t=1-x(nP)=u/v$ in lowest terms, $D=2uv(v^2-u^2)$ and $N=|u^6-30u^4v^2-24u^2v^4-v^6|$. Write $X=\{z\bmod N:z^3=Dz\}$ and $A=|X|$. By the [reflected cubics](uncorrected_cubics.md), negation on all residues, on X and on the complement has respective permutation signs
$$
G_n=(-1)^{(N-1)/2},\qquad W_n=(-1)^{(A-1)/2},\qquad C_n=G_n W_n=(-1)^{(N-A)/2}.
$$
The residue count N represents the uncorrected sign modulo four. It need not equal the reflected count.

Represent each nonzero opposite pair by its member in $[1,(N-1)/2]$. Matching these representatives in twos gives four-cycles $x,y,-x,-y$ whose squares are negation. Conversely any permutation squaring to negation commutes with it, fixes zero if present and induces a matching on the nonzero opposite pairs. On X the existence criterion agrees with that for a [linear rotation](gaussian_cubic_descent.md), although a given matching need not be linear. If $G_n=+1$, every matching on all representatives has a number of mixed edges (one root and one nonroot) congruent to $(A-1)/2$ modulo two by counting root endpoints.

Define width as the largest $|x-y|$ in a matching, zero for the empty matching. For an even sorted list $x_1<\cdots<x_{2l}$ the minimum width is the maximum of $x_{2j}-x_{2j-1}$, or zero for an empty list. Each odd initial segment must send an edge across its final gap, and consecutive pairing attains the bound. Thus all representatives when matchable have minimum width at most 1. Nonroot representatives when matchable have minimum width at most 3. Indeed three consecutive roots with center z would give $6z=0\bmod N$ by second differences, impossible in the positive half since 6 is a unit.

## Lower bound for the original roots

Assume $\gcd(N,30)=\gcd(N,D)=1$. This includes the branch above. The [cubic formula](norm_parity_cubic.md) gives the conditions at 2 and 3 and the unit condition. Modulo 5 the sextic for v a unit is $v^6(t^6+t^2-1)$, nonzero for $t^2=0,1,-1$. If 5 divides v then u is a unit there.

Call a full prime power $m=p^j\Vert N$ active if D is a square modulo p. Let I be the product of inactive full prime powers. For each active m let $0<d_m<m/2$ satisfy $d_m^2=D I^{-2}\bmod m$. Suppose $A>1$ and the root representatives admit a matching. Every such matching has width at least
$$
\boxed{I\max_{m\ {\rm active}}\max(d_m,m-2d_m)
\ \ge\ I\left\lceil\frac{\max_{m\ {\rm active}}m}{3}\right\rceil.}
$$
In particular the required width grows without bound as N tends to infinity under these hypotheses. The largest full prime power tends to infinity, and the bound is at least one third of it even if that power is inactive.

**Proof.** There are a positive even number a of active powers since $A=3^a\equiv1\bmod4$. Every root is a multiple of I. Dividing by I identifies the representatives with those for $D'=D I^{-2}$ modulo $N/I$, dividing all distances by I. Fix an active m, write $N/I=mK$ and $d=d_m$. Thus $K>1$ and all its factors are active. Let H be the scaled width.

There are $3^{a-1}$ opposite pairs nonzero modulo m. This odd number forces an edge to a pair zero modulo m. Such an edge has length at least d. Also two nonzero pairs must be matched to each other since only $(3^{a-1}-1)/2$ pairs are zero modulo m. This gives the elementary additional check $H\ge\min(2d,m-2d)$, valid before scaling as well with the corresponding unscaled square root.

Suppose $H<m-2d$. Around the circle modulo $mK$ all possible sites lie in blocks $jm-d,jm,jm+d$ indexed by $j\bmod K$. The gap between blocks is at least $m-2d$. Lift the matching to all nonzero roots by matching negatives too. Every edge stays in a single block. Each block away from the center $0\bmod mK$ must then contain an even number of roots.

Let $f(y)$ be the indicator in $\mathbb F_2$ of the cubic roots for $D'$ modulo K. Multiplication by m permutes residues modulo K, so the block parity condition is
$$
f(y-d)+f(y)+f(y+d)=0\qquad (0\ne y\bmod K).
$$
If $d=0\bmod K$ this contradicts the existence of a nonzero root modulo K. Otherwise the additive order of d modulo K is at least 7. Applying the recurrence at $y=jd$ for $1\le j\le5$ gives $f(3d)=f(6d)=f(0)=1$ by period three. Choose $q^r\Vert K$ not dividing d. Both $3d,6d$ are nonzero roots there, hence units with square $D'$ by the local three-root description. Subtraction gives $q^r\mid27d^2$, impossible. This proves $H\ge m-2d$ for each m.

The exclusion of 5 matters. At $N=35,D=29$ the list $7,8,13,15$ has minimum width 2, less than $\lceil7/3\rceil$.

## Checks and scope

The [verifier](../../code/verify/pr93_orbit/verify_cubic_pair_spacing.py) tested all 24,178 unit cases for odd moduli from 5 through 400 prime to 3, including 2,289 with nonempty matchable root lists. It tests the block bound only when 5 is absent. It also checks the primitive sextic modulo 5, the example $t=3/8$ with minimum width 185953, and the first nine $nP$ positions with the [archive](both_norm_ranks.md). These passed with the archive and primality helper supplied via the GitHub connector. No full CI was run.

This bound concerns distances between opposite pairs in the specified residue coordinates. It leaves open arbitrary long-range pairings, indices with only the zero root and the infinitude question.
