# Recovering the original sign from a unit parameter

PR #93. AI-assisted with ChatGPT. Proof supplied, independent review pending. The unit count at $-1$ determines the sign, even at repeated primes. Computing that count on infinitely many indices remains a separate problem.

Use the [coupled reflection](coupled_reflection.md) and [original cubic](norm_parity_cubic.md). On $J:y^2=x^3-2x^2+2x$, $P=(1,1)$, take $t=1-x(nP)=u/v$ reduced,
$$
D=2uv(v^2-u^2),\qquad N=|u^6-30u^4v^2-24u^2v^4-v^6|.
$$
The counting results apply to any odd N and unit D. Write $R=\operatorname{rad}N$, $S=\prod_{p\mid N,\ (D/p)=1}p$ and $W=(-1)^{\omega(S)}$. On this branch $W=W_n$. Count ordered pairs modulo N by
$$
H(\lambda)=\#\{(x,y):x^3=Dx,\quad y^3=-[\lambda D+(1-\lambda)x^2]y\}.
$$
Let B be the count at zero with the additional condition $(x^2-D)y=0$. Then $B\equiv W\bmod4$ and $B=H(0)$ for squarefree N. Count the empty modulus as one solution.

## A single ordinary fiber suffices

At $\lambda=-1$ the second equation is $y^3=(D-2x^2)y$. On each full prime power, $x=0$ gives the original cubic in y. Each nonzero x gives the reflected cubic in y. All roots in these two branches lift simply. Let s count primes of S congruent to 1 modulo 4 and r the others.

| Local condition | Choices at $x=0$ | Choices at $x\ne0$ combined | Total |
|---|---:|---:|---:|
| D nonsquare | 1 | 0 | 1 |
| D square, $p\equiv1\bmod4$ | 3 | 6 | 9 |
| D square, $p\equiv3\bmod4$ | 3 | 2 | 5 |

It follows that $H(-1)=9^s5^r\equiv1\bmod4$. Yet $9^7\equiv5^7\equiv-1\bmod29$, so
$$
\boxed{H(-1)^7\equiv W\pmod{29}.}
$$
Read residues 1 and 28 as signs $+1$ and $-1$ respectively. This gives the projected zero-fiber sign for all N without an even-depth correction. For example on $6P$ we have $H(-1)=45$, $B=21$ and $W=+1$. The seventh power here is a modular calculation on the count.

**Minimality for this count.** No function of $H(-1)\bmod m$ alone suffices universally for $2\le m<29$. For a finite proof put
$$
E_i(m)=\{9^s5^r\bmod m:0\le s\le3,\ 0\le r\le10,\ s+r\equiv i\bmod2\}.
$$
The verifier checks $E_0(m)\cap E_1(m)\ne\varnothing$ for each such m. Every tested pair is realized by taking $D=1$ and N the product of s distinct primes $1\bmod4$ and r distinct primes $3\bmod4$. This minimality is for unrestricted odd moduli and units. It makes no claim of minimality on the orbit.

## The unit law lifted to modulo eight

For units $\lambda$ put $U=(-\lambda/R)$ and $V=(\lambda/S)$ using Jacobi symbols. Then
$$
\boxed{H(\lambda)\equiv(2-U)(3-2V)\pmod8.}
$$
To check it write $\epsilon=(-\lambda/p)$ and $a=(D/p)$. The local count is $2+\epsilon a+(1+a)(2+(-D/p))$. If $a=-1$ this is $2-\epsilon$. If $a=1$, the following four cases exhaust it.

| $(-1/p)$ | $(\lambda/p)$ | count | residue modulo 8 |
|---:|---:|---:|---:|
| +1 | +1 | 9 | 1 |
| +1 | −1 | 7 | 7 |
| −1 | +1 | 3 | 3 |
| −1 | −1 | 5 | 5 |

These residues equal $(2-\epsilon)(3-2(\lambda/p))$ modulo eight. Both assignments $u\mapsto2-u$ and $v\mapsto3-2v$ are multiplicative on signs modulo eight since $3^2=5^2=1\bmod8$. CRT proves the result.

Thus the residues $1,3$ give $V=+1$ and $5,7$ give $V=-1$. The entire unit function modulo eight recovers the character with conductor S. Indeed it factors through S and, for each $p\mid S$, one can change $\lambda$ to a nonsquare at p while keeping it 1 at every other prime power, flipping V. In contrast the unit function modulo four at fixed N is independent of D. For example $N=7$, $D=1$ and $D=3$ give identical unit functions modulo four and opposite W. The conductor statement concerns the full function and is not a fast algorithm.

## Partial degeneration at every depth

For squarefree N let $g=\gcd(N,\lambda)$. The primes of g see the zero fiber and the others see the unit law. In particular
$$
H(\lambda)\equiv(-1)^{\omega(\gcd(g,S))}\left(\frac{-\lambda}{N/g}\right)\pmod4.
$$
For arbitrary odd N fix $p^j\Vert N$, write $k=\min(v_p(\lambda),j)$ with $k=j$ for zero, and set $a=(D/p)$. The exact local count is
$$
H_{p^j}(\lambda)=(1+a)(2+(-D/p))+p^{\min(k,\lfloor2j/3\rfloor)}
\begin{cases}
2+\left(\frac{-D(\lambda/p^k)}p\right)& k\ \text{even},\ 3k<2j,\\
1&\text{otherwise}.
\end{cases}
$$
Here $(-D/p)$ denotes a Legendre symbol. The first term comes from nonzero x. For $x=0$, solutions with both $y^3$ and $\lambda D y$ separately zero have valuation at least $\max(\lceil j/3\rceil,j-k)$, producing the power of p shown. All other solutions require equal valuations $3v_p(y)=k+v_p(y)<j$. Thus $k=2h$, $3h<j$, and $y=p^h z$ with z a unit satisfying $z^2=-D(\lambda/p^k)\bmod p^{j-3h}$. Each of zero or two unit roots lifts in $p^{2h}$ ways to z modulo $p^{j-h}$. This proves the formula.

## Periodic tests on the orbit

A useful specialization is $\lambda=-m^2$ for fixed nonzero integer m. If $j>3v_p(m)$, the zero-branch term reduces modulo four to $2+a$, and the local total is 1 modulo four. Otherwise the zero-branch term is $p^{\lfloor2j/3\rfloor}$. The other term is even, hence is unchanged modulo four by multiplication by this odd number. Therefore
$$
\boxed{H_n(-m^2)\equiv
\prod_{\substack{p^j\Vert N_n\\p^j\mid m^3}}
\left[-\left(\frac{D_n}p\right)p^{\lfloor2j/3\rfloor}\right]\pmod4.}
$$
Removing the powers of p by multiplication by the same signs gives exactly the original contribution of the selected prime powers. This corrected product at $m=k!$ eventually equals $W_n$ for each fixed n. There is no assertion of convergence in density.

For fixed m the test and its correction are periodic in n. Only primes $p\ge5$ dividing m matter. At each such p the driver has good reduction (discriminant $-256$). The sextic is a unit at infinity in primitive coordinates, so only affine reductions matter. Reduction modulo $p^{3v_p(m)+1}$ determines all needed valuations up to the cutoff and the square class of $D_n=v^4\,2t(1-t^2)$ at a hit. The reduced point is periodic, since the group over this finite ring is finite. A period divides the least common multiple of $\operatorname{ord}(P\bmod p)\,p^{3v_p(m)}$ over these primes. Each successive reduction kernel has order p by the local parameter at the identity.

**Four independent sign choices.** For the following four primes take the tests $H_n(-p^2)\bmod4$ separately. Every one of their 16 joint sign patterns holds on an infinite arithmetic progression. This is an existence statement, without a claim of statistical independence.

| p | $d=\operatorname{ord}(P\bmod p)$ | a | $F(t_a)/p\bmod p$ |
|---:|---:|---:|---:|
|307|163|3|226|
|4241|1029|2|2691|
|6907|1151|6|873|
|631|338|67|533|

Here $F(t)=t^6-30t^4-24t^2-1$. The verifier adds P through $(d-1)P$ modulo $p^2$ with unit denominators and checks $(d-1)P=-P\bmod p$. At index a the displayed nonzero quotient gives valuation one and $2t_a(1-t_a^2)$ is a square unit. Thus the test is negative for $n\equiv a\bmod dp$, and positive for $n\equiv1\bmod dp$ since $F(0)=-1$. The four values of dp are pairwise coprime. CRT gives all 16 progressions of common step $370271654154561382204254$. On these progressions the product of the four signs gives precisely the part of W supported at the four primes. The rest can still change the answer. At P and $4P$ all four tests are positive and W differs.

## Checks and scope

The [verifier](../../code/verify/pr93_orbit/verify_unit_specialization.py) directly counts pairs for every unit D and every parameter at odd N through 101 and at 125, 243, 343 and 729. All 650,349 cases passed, as did the same number of negative-square checks, minimality and the progression certificates. The archive replay checks $n=1,\ldots,9$ and 12 by local factors using [repository data](../../data/factorizations.json) supplied via the GitHub connector. It assumes the archived prime lists, checking their products and distinctness. No full CI was run.

The unit specialization supplies a new exact test for the sign. It leaves open positive-sign infinitude on the original orbit.
