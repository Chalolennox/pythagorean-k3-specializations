# A zeta coefficient law for the Gaussian determinants

PR #93. AI-assisted with ChatGPT. Pointwise proof and exact checks supplied, independent review pending. A fixed pair of ideal-counting series determines the original determinant and the full correction. A second quadratic extension gives the raw conjugation determinant. The coefficient recursion takes no Gaussian roots, eigenspace dimensions or root numbers as inputs. The values at the special orbit ideals still pose a parity problem. There is no infinitude or fast-evaluation claim.

## The fixed arithmetic data

Use [the two norm ranks](both_norm_ranks.md), [Gaussian descent](gaussian_cubic_descent.md) and [the even-depth correction](gaussian_translation.md). On the first branch take
$$
F(X)=X^6-30X^4-24X^2-1,\quad K=\mathbb Q(\theta),\quad F(\theta)=0,\quad
\gamma=2\theta(1-\theta^2),\quad L_\pm=K(\sqrt{\pm\gamma}).
$$
Each radicand is negative at one real embedding. Its norm is $-186624$, supported at 2 and 3. Work with nonzero integral ideals of K prime to 6 throughout. Both extensions are unramified there.

Use formal series with coefficients in $\mathbb F_3$, writing $[\mathfrak a][\mathfrak b]=[\mathfrak a\mathfrak b]$. Put $H_k=\sum h(\mathfrak a)[\mathfrak a^k]$ when $H=\sum h(\mathfrak a)[\mathfrak a]$. Thus multiplication is Dirichlet convolution and $H_3=H^3$. A series with constant term 1 has a unique inverse. Define
$$
Z=\sum_{\mathfrak a}[\mathfrak a],\qquad
T^\pm=\sum_{\mathfrak b\subseteq\mathcal O_{L_\pm}}
       [N_{L_\pm/K}\mathfrak b],
$$
with the same exclusions and only nonzero integral ideals in both sums. In particular $T^\pm(\mathfrak a)$ counts ideals of prescribed **relative ideal norm** modulo three. These are the ideal-labelled versions of the incomplete Dedekind zeta series.

## The law

Given either $T=T^\pm$, define U by constant term 1 and
$$
\boxed{U\,U_2\,Z_2 Z_3 Z_4 T=U_3\, Z Z_6 T_2.}\tag{1}
$$
Write $U^\pm$ for the two outputs. For $t_n=1-x(nP)=u_n/v_n$ reduced with $v_n>0$, put
$$
\mathfrak a_n=(u_n-v_n\theta),\qquad N_n=|v_n^6F(t_n)|.
$$
With residues 1 and 2 in $\mathbb F_3$ interpreted as $+1$ and $-1$ respectively, the result is
$$
\boxed{\begin{aligned}
\det(-\sigma\mid Y_n)=W_n&=U^+(\mathfrak a_n),\\
\det(\sigma\mid Y_n)&=U^-(\mathfrak a_n),\\
C_n&=\left(\frac{-1}{N_n}\right)U^+(\mathfrak a_n).
\end{aligned}}\tag{2}
$$
In particular **Z and $T^+$ alone suffice for the full correction**, even at repeated primes. The second line by itself differs from that correction by $(-1)^{e(N_n)}$, where e counts primes $3\bmod4$ of positive even depth.

For a direct rule set $A=Z_2 Z_3 Z_4 T$, $B=Z Z_6 T_2$. At any nonunit ideal $\mathfrak a$,
$$
U(\mathfrak a)=
\sum_{\mathfrak d^3\mathfrak e=\mathfrak a} U(\mathfrak d)B(\mathfrak e)
-\sum_{\substack{\mathfrak b\mathfrak d^2\mathfrak e=\mathfrak a\\
                  \mathfrak b\ne\mathfrak a}}
 U(\mathfrak b)U(\mathfrak d)A(\mathfrak e).
$$
Every U on the right has strictly smaller norm. This proves existence and uniqueness directly. It also gives a formula containing only the two input series. Set $K_*=B/A$ and $\Phi(H)=H_3/H_2$. Then
$$
U=\prod_{j\ge0}\Phi^j(K_*).
$$
Indeed (1) gives $U=K_*\Phi(U)$ and $\Phi$ respects products. The minimum norm of a nonconstant term at least squares at each iteration. At any prescribed ideal the product therefore truncates exactly. No analytic convergence assumption enters.

## Proof of the determinant evaluation

At a prime ideal $\mathfrak p$ put $x=[\mathfrak p]$ and $\eta=(\pm\gamma/\mathfrak p)$. The local factors of Z and T are
$$
z(x)=\frac1{1-x},\qquad t(x)=\frac1{(1-x)(1-\eta x)}.
$$
For a split prime there are $j+1$ ideals of relative norm $\mathfrak p^j$. For an inert prime there is one at even j and none at odd j. Consider
$$
u(x)=1-\eta\sum_{j\ge1}x^j=
\begin{cases}
(1+x)/(1-x)&\eta=+1,\\
1/(1-x)&\eta=-1
\end{cases}\quad\text{in }\mathbb F_3[[x]].
$$
Direct substitution in the two cases gives
$$
\frac{u(x)u(x^2)}{u(x^3)}
=\frac{(1-\eta x)(1-x^3)(1-x^4)}{(1-x^6)(1-\eta x^2)}
=\frac{z(x) z(x^6)t(x^2)}{z(x^2)z(x^3)z(x^4)t(x)}.
$$
Here $1\pm x^3=(1\pm x)^3$ in characteristic three. The product of these local solutions satisfies (1), so by uniqueness it is U. Its coefficient at every positive power of $\mathfrak p$ is $-\eta$. This proof uses the prime decomposition, while (1) can be evaluated without it.

The [norm-rank proof](both_norm_ranks.md) shows $\mathfrak a_n$ has norm $N_n$, prime to 6. Exactly one prime ideal above each $p\mid N_n$ divides $\mathfrak a_n$, of residue degree one, with $\theta\equiv t_n$. This includes 23, where the two rational roots are simple. For $D_n=2u_nv_n(v_n^2-u_n^2)$ the local characters are $(\pm D_n/p)$ since $D_n=v_n^4\gamma(t_n)$. Thus $U^+$ contributes a minus exactly at a fixed ternary axis and $U^-$ at an anti-invariant axis. This proves the determinant lines. Finally $G_n=(-1/N_n)$ and $C_n=G_nW_n$ prove the last line.

## Why the labels matter

At 307 the two orbit positions $3P,23P$ reduce to $t=132,175$ respectively. The two degree-one primes have the same norm 307, yet the $U^+$ coefficients are $-1,+1$ respectively. Taking just the sum of coefficients at integer norm 307 loses this distinction. The fixed-field statement needs the ideal labels. It does not identify an ordinary Dirichlet-series coefficient indexed only by $N_n$, or a generating function indexed by n.

## Computing with integer convolutions

For a chosen $n>1$, an alternative implementation uses the integer series with coefficients
$$
Z(m)=\mathbf1_{(m,6D_n)=1},\qquad
L(m)=Z(m)\left(\frac{\pm D_n}{m}\right),\qquad T=ZL
$$
where L is set to zero off the support of Z and the last product is Dirichlet convolution. The ideal divisors of $\mathfrak a_n$ correspond multiplicatively to the integer divisors of $N_n$ by the degree-one statement. The local factors of T on this lattice are exactly the required ones. Thus the same equation evaluated at $N_n$ suffices. One can use ordinary Jacobi symbols at all eligible integer arguments and the recursion above, without a list of the supporting primes. This builds a table as far as the integer input, which is expensive for large orbit values. At $n=1$ the unit coefficient suffices.

On squarefree ideals (1) reduces to $UT=Z$ on the divisor lattice. Equivalently $U^+(\mathfrak a_n)=\mu(N_n)(D_n/N_n)$ when $N_n$ is squarefree. This recovers the [period-six character](boundary_reciprocity.md) times the Möbius sign. Equation (1) also covers the nonsquarefree case. For example $23^2\Vert N_{32}$ and $D_{32}\equiv99\bmod529$. At this prime square the positive-radicand coefficient is $+1$, the negative-radicand coefficient is $-1$, and the full correction contributes $+1$.

## Verification and scope

Run [verify_gaussian_zeta.py](../../code/verify/pr93_orbit/verify_gaussian_zeta.py) with Python 3.10+ and assertions. Seven coefficient tables through 100000 passed against a separate local sign sieve, along with 1302 direct cubic checks, both labels over 307 and the local depth-two check. The full table at $D=168$ includes $N_2=97543$. The nine archived positions passed using subset convolution on the [certified squarefree divisor lattices](both_norm_ranks.md). The large archive checks use the supplied divisors, not a full table to those norms. No full CI or independent global root-number engine was run.

This is a pointwise law independent of the cubic as computational input. It does not give a recurrence among finitely many preceding orbit signs. In particular the squarefree restriction shows why a sign prediction along infinitely many orbit positions remains a separate question.
