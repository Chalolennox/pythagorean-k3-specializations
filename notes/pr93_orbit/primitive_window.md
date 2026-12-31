# What the primitive-point assumption needs to supply

PR #93. AI-assisted with ChatGPT (GPT-6). **Proof given, independent human review pending.** The middle-range inequality below is a sufficient hypothesis and remains **open**. The numerical interval bounds a limit of finite tests.

Use $J,P,J',R$, the protected prime sets $\mathcal B_s$ for $s\ge6$, and $S_0=\{2,3,5,7,11,13,23\}$ from the [isogeny argument](ruler_isogeny.md). Write $I_p=[J'(\mathbb F_p):\langle R\rangle]$. On $\mathcal B_s$ one has $v_2(\operatorname{ord}_p P)=s$, all $S_0$ tests hold, and $I_p=1$ implies an eligible odd-orbit hit. Write $\beta_s=\operatorname{dens}(\mathcal B_s)>0$.

## A sufficient bound using just one range of factors

Let $Y=10^6$, $Z(X)=X^{2/3}\log\log X$ for large $X$, and let $M_s(X)$ count primes $p\le X$ in $\mathcal B_s$ for which $I_p$ has a prime divisor in $(Y,Z(X)]$. Count each such $p$ only once. For a set of primes $\mathcal A$, write $\mathcal A(X)$ for its count through $X$. If $\mathcal P$ denotes the primitive primes, then

$$
\limsup_{X\to\infty}\frac{(\mathcal B_s\cap\mathcal P)(X)}{\mathcal B_s(X)}
\ \ge\ b(Y)-\liminf_{X\to\infty}\frac{M_s(X)}{\mathcal B_s(X)},
\qquad b(10^6)>0.9849001 .
$$

Consequently it would suffice to get a lower limit **strictly below 0.9849001 for arbitrarily large fixed levels**. The subsequences of $X$ may depend on $s$. This requires neither a full density formula nor a uniform saving in $s$. Conversely, if there are only finitely many accessible primes at a fixed such level, at least $b(Y)$ of the protected primes in lower relative density must have an index divisor in that window. The same conclusion holds if the accessible primes have zero relative upper density there.

This uses just the union bound. The fraction passing all tests up to $Y$ tends to $b(Y)$ by the finite calculation below. Among those primes, every failure is accounted for by $M_s$ or the negligible large range. The bound allows overlaps with the small failures. Taking the indicated upper and lower limits proves the inequality.

## Removing the finite affine-image exceptions

We first prove that $R$ is indivisible in $J'(\mathbb Q)$ at every odd prime. It suffices to show the same for $P$ since $\psi(R)=P$. For a nontorsion rational point $T$ of $J$, write $x(T)=a/b>0$ in lowest terms and $H=\max(a,b)$. The duplication pair is

$$
(u,v)=((a^2-2b^2)^2,\,4ab(a^2-2ab+2b^2)).
$$

There is no common odd prime divisor. Indeed such a prime could not divide $ab$, and $a^2=2b^2$ and $a^2-2ab+2b^2=0$ would force $a=2b$, a contradiction. For odd $a$ the numerator is odd, while for even $a$ it has 2-adic valuation two. Thus the gcd divides four. The larger coordinate before cancellation is at least $H^4/4$ by considering $a\ge2b$, $b\ge2a$ and the intervening region. In the middle region use $4ab\ge2H^2$ and $(a-b)^2+b^2\ge H^2/4$. Both coordinates are at most $8H^4$. Therefore, with $h(T)=\log H$,

$$
4h(T)-\log16\le h(2T)\le4h(T)+\log8.
$$

Use $\lambda(T)=\lim_j4^{-j}h(2^jT)$, twice the usual canonical height, which is quadratic by Silverman, *The Arithmetic of Elliptic Curves*, VIII.9. Telescoping yields

$$
h(T)-(\log16)/3\le\lambda(T)\le h(T)+(\log8)/3 .
$$

If $P=[\ell]T$ with $\ell\ge3$, then $h(P)=0$ gives $h(T)\le(\log16)/3+(\log8)/27<\log3$. The possibilities for $x(T)$ are $1/2,1,2$. The first would require $y^2=5/8$, impossible over the rationals. The last two give $\pm P$ and $\pm P+(0,0)$, impossible by the [infinite order of P](reused_prime_patterns.md). This proves the claim.

## Exact local proportions

By the full linear images and independence in the [preceding proof](ruler_isogeny.md), all $\ell\notin S_0$ now have full affine image. The rule for primitivity in the affine group is the elliptic primitive-point rule of [Jones, Pappalardi and Stevenhagen, Section 2](https://arxiv.org/pdf/2304.03964). Set $q=\ell$. A linear part with no fixed nonzero vector always passes. The identity always fails. Exactly $(q+1)(q^2-q-1)$ linear parts have a one-dimensional fixed space. Choose the line and a matrix fixing it pointwise, excluding the identity. For each such matrix, exactly $1/q$ of the translations give an affine fixed point, hence failure. Thus the failure proportion is

$$
f_q=\frac{1+(q+1)(q^2-q-1)/q}{|\mathrm{GL}_2(\mathbb F_q)|}
=\frac{q^3-q-1}{q^2(q^2-1)(q-1)}
<\frac1{q(q-1)}.
$$

For every fixed $s\ge6$ the relative finite-test density inside $\mathcal B_s$ is

$$
b(Y)=\prod_{\substack{q\le Y\text{ prime}\\q\notin S_0}}(1-f_q).
$$

The [verifier](../../code/verify/pr93_orbit/verify_primitive_window.py) uses integer rounding outwards at every factor with scale $10^{18}$. The 78,491 factors through one million give

$$
0.984900107879554157\le b(10^6)\le0.984900107879632647.
$$

Since $\sum_{n>Y}1/(n(n-1))=1/Y$, one has $b(Y)(1-1/Y)\le b(\infty)\le b(Y)$ for integral $Y$. In particular $0.9848991<b(\infty)<0.9849002$. These are relative proportions among the protected primes only. The summable bounds apply to the finite-test limits. They do not bound the union of failures with $q$ growing with $X$.

## Removing the very large index factors unconditionally

Fix $s\ge6$. Suppose $p\le X$ lies in $\mathcal B_s$ and $q>Z(X)$ divides $I_p$. Then $q$ is odd. Since $R$ generates the 2-primary component and the isogeny has kernel of order two, $\operatorname{ord}_p(R)=2\operatorname{ord}_p(P)$. Write $\operatorname{ord}_p(P)=2^s t$ with $t$ odd. By Hasse,

$$
t\le T_X=\frac{(\sqrt X+1)^2}{2^{s+1}Z(X)}.
$$

The prime $p$ divides the denominator of $x([2^s t]P)$ because that multiple reduces to the identity. The logarithm of this denominator is at most $4^s t^2(\log8)/3+(\log16)/3$ by the height bounds. Summing over $1\le t\le T_X$ bounds the sum of $\log p$ for the indicated primes by $O_s(X/(\log\log X)^3)$ for large $X$. Discarding $p\le\sqrt X$ and dividing by $(\log X)/2$ for the remainder gives $o(X/\log X)$ primes. Since $\beta_s>0$, their relative proportion tends to zero. Any factor tending to infinity in place of $\log\log X$ suffices, by monotonicity and the same estimate.

The full Lang–Trotter density prediction for $(J',R)$ still suffices by the earlier argument. The one-window test asks for less information about primitive primes, but remains a substantial analytic problem. It concerns accessibility, with no implication by itself for the remaining sign cancellation.
