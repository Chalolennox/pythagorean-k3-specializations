# A reciprocity construction of companion rotations at positive transfer

PR #93. AI-assisted with ChatGPT. Proof and finite certificates supplied, independent review pending. There is a full construction at $7P$ and an unconditional 26-dimensional quotient on infinitely many indices with $R_n=+1$. The kernel on those indices has unknown parity. This does not establish Problem H.

## Inputs and the two directions of reciprocity

Use the first branch and the [companion Gaussian model](companion_gaussian_descent.md). Work at odd n so that the exceptional class is absent. The original fixed-root space X has a ternary axis for each distinct eligible sextic prime p, with eligibility $(D_n/p)=1$ and $D_n=2u_nv_n(v_n^2-u_n^2)$ for $t_n=u_n/v_n$. The transfer space T has one axis per prime $q\equiv3\bmod4$ with $v_q(d_n)$ odd. The supports are disjoint. We have
$$
X_c\simeq X\oplus T,\qquad W_n=(-1)^{\dim X},\quad
R_n=(-1)^{\dim T},\quad V_n=W_nR_n.
$$
These are auxiliary solution spaces. The construction below is a linear operator on ternary coordinates. It is not an endomorphism of the elliptic curve. In particular, the twist scaling itself preserves individual sextic components, and no operator acting separately on a nonzero one-dimensional ternary component can square to $-I$.

Label the two nonzero roots at p by $1,-1$, choosing one orientation per axis. Take any subset Q of the actual transfer primes. For $z\in X$ form
$$
\Phi_Q(z)=\left(
\left(\sum_p (q/p)z_p\right)_{q\in Q},
\left(\sum_p (p/q)z_p\right)_{q\in Q}
\right)\in\mathbb F_3^Q\oplus\mathbb F_3^Q .
$$
The two sums use Legendre symbols in opposite directions, interpreted in $\mathbb F_3$. The target has the fixed quarter-turn
$$
J_0(u,v)=(-v,u).
$$
When $R_n=+1$, T itself can be rotated by sorting the transfer primes and pairing consecutive axes. The remaining problem is whether the displayed $J_0$ acts on X via the two readings. The two copies of $\mathbb F_3^Q$ are spaces of readings, not two sets of extra companion coordinates. Reversing any axis labels changes the construction by conjugation and preserves its rank tests.

## Exact criterion

Split the eligible primes into S and I according as $p\equiv1$ or $3\bmod4$. With $A=((q/p))_{q\in Q,p\in S}$ and $B=((q/p))_{q\in Q,p\in I}$, quadratic reciprocity gives
$$
\Phi_Q=\begin{pmatrix}A&B\\A&-B\end{pmatrix}.
$$
Write $U=\operatorname{im} A$, $V=\operatorname{im} B$. Changing coordinates by $(u,v)\mapsto((u+v)/2,(u-v)/2)$ takes the image to $U\oplus V$ and the turn to $(s,i)\mapsto(i,-s)$. Therefore

* $\ker\Phi_Q=\ker A\oplus\ker B$.
* The largest $J_0$-stable subspace of the image becomes $(U\cap V)\oplus(U\cap V)$. Indeed both a vector and its turn must lie in the image.
* The whole quotient $X/\ker\Phi_Q$ inherits the turn exactly when $U=V$.
* The two readings alone transport the turn to **all of X** by inversion onto the image exactly when $U=V$ and both matrices have independent columns. This is a sufficient test for a companion rotation when $R_n=+1$. It requires as many split as inert eligible primes and is stronger than even total dimension.

When $U=V$, a turn on X intertwining $\Phi_Q$ with $J_0$ exists exactly when the kernel is even dimensional. Necessity follows by restriction to the kernel. Conversely use any linear section of the quotient and a separate turn on the kernel. In particular, if $U=V$ then
$$
W_n=(-1)^{\dim\ker\Phi_Q}.
$$
The readings can be formed without the sign as an input, but the construction uses labelled prime components. It does not bypass the problem of identifying the eligible support.

## A full example and a counterexample

On the [certified orbit through 9](both_norm_ranks.md) the positive transfers occur at $1,3,7,9$. The original space vanishes at 1 and 9.

At $7P$ take $Q=\{2239\}$. This is a genuine pole prime with $v_{2239}(d_7)=-3$. In order of increasing eligible prime
$$
p_1=346414885467478394713,\qquad p_2=1504836637469463028067
$$
the actual symbol matrix and the resulting operator are
$$
\Phi_Q=\begin{pmatrix}1&1\\1&-1\end{pmatrix},\qquad
\Phi_Q^{-1}J_0\Phi_Q=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$
Thus a transfer prime supplies a rotation mixing both original prime components. The recovered map in these labels is the familiar two-axis rotation. The result concerns the corrected space even though the uncorrected companion at 7 has odd dimension.

At $3P$ the only eligible prime is 307. The reading at 31 is the column $(-1,1)^t$. Every transfer prime gives the same anti-diagonal constraint by reciprocity, so there is no nonzero stable image. In fact $T$ has dimension two and $X_c$ has dimension three. No rotation on the corrected companion is possible despite positive transfer.

## A uniform 26-dimensional construction

There is a progression $n=a+mk$, $k\ge0$, with every n congruent to $3\bmod4$. The [verifier](../../code/verify/pr93_orbit/verify_reciprocity_rotation.py) lists all congruences and regenerates a and m. Here are the key certificates.

1. Thirteen split and thirteen inert eligible primes from the [local tables](../../code/verify/pr93_orbit/orbit_local.py) are imposed simultaneously at the **same** position. For each triple $(p,r,h)$ in SPLIT and INERT, the verifier checks $[r]P=O\bmod p$, the sextic and eligibility at $hP$, and $n\equiv h\bmod r$. This freezes the axes at all positive depths.
2. The thirteen transfer primes, in row order, are
$$
127,191,1087,2239,3391,5503,6079,6143,6271,7103,10687,11839,12479 .
$$
For each $(q,k)$ in POLES the verifier proves $v_q(x(kP))=2$. The congruences give $n-1=kj$ with j odd and prime to q. As in the [endpoint construction](three_rotation.md), $kP-(0,0)$ has formal depth one since $x(Q+(0,0))=2/x(Q)$. Multiplication by j preserves that depth and the torsion translate. Thus $nP$ is at depth one from $(0,0)+P$, of abscissa 2 and nonzero ordinate. Hence $v_q(x(nP)-2)=1$. The parameter $d_n$ has a pole of order three there with unit leading coefficient at all the listed primes, so $v_q(d_n)=-3$. These primes belong to T and do not divide the sextic.
3. On the 26 specified columns, the two $13$ by $13$ determinants in the verifier's ordering are $-69632$ and $-77824$. Both are units modulo 3. Consequently the restriction of $\Phi_Q$ to those coordinates is invertible. Additional unknown columns cannot destroy surjectivity.

This gives a quarter-turn on the **whole quotient** $X/\ker\Phi_Q$ for every index in the progression. It also gives a specified lift on the span of the 26 chosen axes by inverting that minor. For $R_n=+1$ we can add a rotation of T, giving a rotation on $X_c/\ker\Phi_Q$. There are infinitely many such indices: odd n have $R_n=\operatorname{sgn} d_n$, and $d>0$ on a real neighborhood of P since $d(P)=2986560$. The real driver is a connected circle and P is nontorsion, so every progression meets that neighborhood infinitely often.

### A limitation of these thirteen transfer primes

The further congruence $n\equiv3\bmod163$ is compatible and adds the eligible axis 307. This yields infinitely many positive-transfer indices with a **nonzero kernel**. If M is the selected 26-column matrix and w the column at 307, then $(-M^{-1}w,1)$ with other entries zero is an explicit kernel vector. This shows why a full-rank minor on designated axes cannot justify an injectivity claim for the full matrix. It does not show that the kernel dimension is odd or that a larger set of transfer primes cannot help.

On the constructed positive-transfer returns, the original problem reduces exactly to even kernel dimension infinitely often. The verified 26-dimensional rotation alone removes an even number of axes, so it does not force that conclusion.

## Verification

Run the verifier with Python 3.10+, SymPy and assertions. It uses the projective abscissa recurrence from orbit_local and the recursive prime certificate in [verify_both_norm_ranks.py](../../code/verify/pr93_orbit/verify_both_norm_ranks.py). The sample, modular hits, index congruences, integer determinants, squared operators and extra-axis certificate passed with dependencies and archive supplied via the GitHub connector. Independent global root-number computation and full CI were not run.
