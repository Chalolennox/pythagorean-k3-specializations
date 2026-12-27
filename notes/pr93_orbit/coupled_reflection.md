# Coupling the reflected coordinate to the original root

PR #93. AI-assisted with ChatGPT. Proof supplied, independent review pending.

On the original $nP$ branch put $t=1-x(nP)=u/v$ in lowest terms, $D=2uv(v^2-u^2)$ and $N=|u^6-30u^4v^2-24u^2v^4-v^6|$. Use the [original root number formula](norm_parity_cubic.md) and [uncorrected ordered pairs](uncorrected_cubics.md). All congruences on coordinates are modulo N. The counting statements work for every odd N with D a unit. Read signs $+1,-1$ as $1,3\bmod4$.

## A projection on the actual pairs

Write $X=\{x:x^3=Dx\}$, $Y=\{y:y^3=-Dy\}$ and $A=|X|$. The independent count $P=|X\times Y|$ represents $G_n$ modulo four for squarefree N. In general multiply P by $(-1)^e$ for the number e of primes $3\bmod4$ appearing to positive even depth.

For $x\in X$, the element $e_x=x^2/D$ is idempotent since $x^4=Dx^2$. Define
$$
\pi(x,y)=(x,e_xy).
$$
This is a retraction of $X\times Y$ onto
$$
Z=\{(x,y):x^3=Dx,\ y^3=-Dy,\ (x^2-D)y=0\}.
$$
Indeed $e_x^3=e_x$ preserves the reflected equation and $\pi^2=\pi$. At every full prime power dividing N, x is either zero or a unit with square D. Thus the reflected coordinate can be nonzero only where the original coordinate is nonzero.

**Original ordered-pair formula.** For all multiplicities,
$$
\boxed{W_n\equiv B:=|Z|\pmod4.}
$$
The axis $y=0$ contributes A. Every remaining pair has both coordinates nonzero and so has four distinct sign choices $(\pm x,\pm y)$ in Z. Hence $B\equiv A\bmod4$. The projection is set-theoretic. Its dependence on x generally prevents linearity for the ternary addition law.

## Two cubics and the exceptional fiber

For squarefree N one can equivalently count just
$$
\boxed{x^3=Dx,\qquad y^3=-x^2y.}
$$
At each prime, $x=0$ forces $y=0$, and otherwise $x^2=D$. With repeated factors impose $(x^2-D)y=0$ as well to recover Z exactly.

More generally let $H(\lambda)$ count
$$
x^3=Dx,\qquad y^3=-\big(\lambda D+(1-\lambda)x^2\big)y .
$$
Thus $H(1)=P$. For squarefree N, $H(0)=B$. The change occurs only on the local branches where $x=0$.

For every unit $\lambda$ and $R=\operatorname{rad}(N)$,
$$
\boxed{H(\lambda)\equiv\left(\frac{-\lambda}{R}\right)\pmod4.}
$$
To prove this, at $p^j\Vert N$ write $A_p(c)$ for the number of roots of $z^3=cz$ over the residue field. Unit coefficients give simple roots lifting uniquely at every depth. The local count is
$$
A_p(-\lambda D)+(A_p(D)-1)A_p(-D)
\equiv A_p(-\lambda D)A_p(D)\pmod4,
$$
since the two possible reflected counts are odd. The product is $(-\lambda/p)$ modulo four by $A_p(c)\equiv-(c/p)$. Apply CRT. Every unit parameter therefore loses the dependence on the square class of D at fixed N. The value zero lies outside this law.

At $\lambda=0$ the zero branch contributes $p^{\lfloor 2j/3\rfloor}$ choices since $y^3=0$ means $p^{\lceil j/3\rceil}\mid y$. For Z the contribution is one. The remaining local contribution $(A_p(D)-1)A_p(-D)$ is even. Multiplying an even number by an odd number preserves it modulo four. Thus
$$
H(0)\equiv B\prod_{p^j\Vert N}p^{\lfloor2j/3\rfloor}\pmod4.
$$
For $N=49,D=1$ the raw count is 9 and the projected count is 3.

## Two separate parities from one count

Let s count distinct primes where both D and $-D$ are squares, and r those where only D is a square. At each prime power the projected count is 7 in the first case ($1+2\cdot3$), 3 in the second ($1+2\cdot1$), and 1 otherwise. Hence
$$
B=7^s3^r,\qquad A=3^{s+r}.
$$
The residue of B modulo eight recovers both parities forgotten in part by the [independent reflection](reflected_sums.md).

| $B\bmod8$ | $s\bmod2$ | $r\bmod2$ | $W_n$ |
|---:|---:|---:|:---:|
|1|0|0|+|
|3|0|1|−|
|7|1|0|−|
|5|1|1|+|

At $3P$ the independent count is 9 and the projected count is 3. At $6P$ the independent count is 243 and the projected count is 21, including 12 pairs off the axis. The projection retains genuine reflected solutions.

## Verification and limit

The [verifier](../../code/verify/pr93_orbit/verify_coupled_reflection.py) exhaustively computed the sets for all 2,107 unit choices of D over odd moduli through 101, and the counts for 120,933 unit parameter cases. The first nine original positions were checked by local factors using the [certified archive](both_norm_ranks.md) supplied via the GitHub connector. All passed. No full CI was run.

These identities supply a pair model for the original and distinguish the exceptional fiber from the unit fibers. They do not predict how often B is 1 modulo four on the orbit or give a faster way to evaluate that parity.
