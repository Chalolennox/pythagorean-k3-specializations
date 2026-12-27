# Norm-one ranks on both original branches through n = 9

PR #93. AI-assisted with ChatGPT. Proof and finite certificates supplied, independent review pending. The ranks here are ranks of multiplicative groups, separate from Mordell–Weil ranks.

Use $t_0=1-x(nP)$ and $t_T=1-2/x(nP)$ on [the original driver](README.md). For either argument write $t=u/v$ in lowest terms, $F(t)=t^6-30t^4-24t^2-1$, $N$ the part of $|v^6 F(t)|$ prime to 6, and $\gamma(t)=2t(1-t^2)$. Fix $K=\mathbb Q(\theta)$, $F(\theta)=0$. Write $S(t)$ for **all** finite primes of K dividing $u-v\theta$, including those above 2 and 3. For a quadratic extension L of K let $r_L(t)$ be the rank of the norm-one group of L-units localized above $S(t)$ as in [the eligibility quartic](eligibility_quartic.md).

## Two choices of field

The field previously used on odd $nP$ is $L_6=K(\sqrt{-6\theta})$. Use $r_6$ for its literal rank on either branch. To count eligible primes uniformly take
$$
L_\gamma=K(\sqrt{2\theta(1-\theta^2)}).
$$
Its generator satisfies $z^{12}-109188z^8-991440z^4-186624=0$. Both quadratic extensions have signature $(2,5)$ since one real root of F exceeds 1 and the other is below $-1$, and the two radicands are positive at just the negative root. The base has signature $(2,2)$. Thus the ordinary norm-one rank is 3 in both cases. Each split prime in S adds one to the rank, independently of multiplicity, by the unit rank and norm argument in the preceding note.

Let $r_\gamma$ denote the new rank. On either branch it is exactly
$$
r_\gamma=3+\#\{p\mid N:(\gamma(t)/p)=1\}.
$$
Hence the [paper](../../paper/paper.md), root-number formula and F.53, give
$$
W_0(n)=(-1)^{r_\gamma(t_0)-3},\qquad
W_T(n)=f_T(n)(-1)^{r_\gamma(t_T)-3},
\quad f_T(n)=(-1)^{n+[n\equiv\pm2\bmod9]}.
$$
The $n=1$ values follow directly from the [local formula](../../code/root_number_formula.py). The other indices use the paper's periodic factors, checked directly through 9 below.

## Why the old field needs a correction

For $p\mid N$, the prime in S above p is unique of degree one. Indeed $\theta$ reduces to $t$ there, and the root is simple. For $p\ne23$ use the discriminant $2^6 3^{18}23^2$. At 23 the factorization is $(X-5)(X+5)(X^2+9)^2$ modulo 23, with the quadratic irreducible. Both possible rational roots are simple, so each has a unique degree-one lift by Hensel's lemma. The local radicands are units. Their quotient satisfies
$$
\left(\frac{\gamma(t)}{-6t}\right)^3
=\left(\frac{t^2-1}{3}\right)^3\equiv t^2(1+t^2)\pmod p.
$$
The driver has $x(nP)$ a square and $y^2=x(1+t_0^2)$. Also $1+t_T^2=2(1+t_0^2)/x^2$. Thus the two characters coincide on the first branch, whereas on the translate they differ by $(2/p)$, reversing the splitting test at $p\equiv3,5\bmod8$.

On the first branch no primes above 2 or 3 enter S. On the translate the primitive numerator and denominator are odd, and $t_T\equiv\pm1\bmod3$ (the order of P modulo 3 is three, with abscissae $1,1,\infty$). The following checks account for the two exceptional places.

* At 2 the cubic $g(s)=s^3-30s^2-24s-1$ has just one odd residue root, simple, lifting to $s\equiv7\bmod16$. The component with $\theta\equiv1$ in the residue field is $\mathbb Q_2(i)$, with $\theta=ia$, $a^2=-s$, $a\equiv3$ or $5\bmod8$. The radicand $-6\theta$ divided by $(1+i)^2$ is $-3a$, a square up to sign over $\mathbb Q_2$ and hence a square here. But $\gamma(\theta)=4i a(1-s)/2$ is four times i times a rational dyadic unit. A purely imaginary square $(b+ic)^2$ requires $b=\pm c$, so its imaginary coefficient has odd valuation. Thus the prime splits only in $L_6$.
* At 3, $g(1+3(z-1))/27=z^3-12z^2+12z-3$ is Eisenstein. The cubic field locally is totally ramified of degree three, and $s=\theta^2$ is a square there by $s\equiv1$ in the residue field. Exactly one sign of $\theta$ is selected by t. Both radicands have normalized valuation three there since $s-1=3(z-1)$ and $z-1$ is a unit. Neither extension splits.

Here the first-branch parity at 2 follows from the [boundary charts](boundary_reciprocity.md), and $t_T=(t_0+1)/(t_0-1)$. Consequently $r_6=r_\gamma$ on $nP$. On $nP+T$ the **original field** gives the alternative exact law
$$
W_T=f_T\,(-1)^{r_6(t_T)-4}\left(\frac{2}{\operatorname{rad} N}\right).
$$
The symbol counts distinct primes. Through 9 all the stripped N are squarefree. Omitting primes over 2 and 3 from S lowers the displayed translated $r_6$ by one and changes none of the other rank columns.

## Results

| n | $r_6(t_0)=r_\gamma(t_0)$ | $W_0$ | $r_6(t_T)$ | $r_\gamma(t_T)$ | $f_T$ | $W_T$ |
|---:|---:|---:|---:|---:|---:|---:|
|1|3|+|4|3|−|−|
|2|4|−|5|4|−|+|
|3|4|−|6|3|−|−|
|4|4|−|4|4|+|−|
|5|4|−|5|5|−|−|
|6|5|+|7|4|+|−|
|7|5|+|6|5|+|+|
|8|4|−|5|4|+|−|
|9|3|+|7|6|−|+|

## Pairing the ranks

For the same n the two sets of prime ideals in K are disjoint. Above 2 and 3 only the translate can contribute. At a shared prime above $p\ge5$ both t values would be finite and equal, so $t_0^2-2t_0-1=0\bmod p$. The absolute resultant with F is $8\cdot7\cdot103$. The only common residues are 4 at 7 and 66 at 103. Both make $1+t_0^2$ a nonsquare, impossible. Thus inside $L_\gamma$ the two norm-one groups intersect exactly in the ordinary norm-one units, of rank three. Localizing at the union gives rank $r_\cup=r_\gamma(t_0)+r_\gamma(t_T)-3$, hence
$$
W_0 W_T=f_T(-1)^{r_\cup-3}.
$$
This determines the relative sign from the union rank, without a claim of independence or an asymptotic conclusion.

## Verification

Run [verify_both_norm_ranks.py](../../code/verify/pr93_orbit/verify_both_norm_ranks.py) using Python 3.10+, SymPy and assertions. All 18 rows passed. The exact primitive sextics agree with the [archive](../../data/factorizations.json) after stripping 2 and 3 for n from 2 to 9. Both stripped values at 1 equal 1. The verifier proves primality of all 46 distinct listed factors used here. For each candidate m it recursively proves every prime divisor q in a checked complete factorization of $m-1$. A witness a for each q satisfies $a^{m-1}=1\bmod m$ and $\gcd(a^{(m-1)/q}-1,m)=1$. Therefore every prime divisor of m has multiplicative group order divisible by the full q-part of $m-1$ for every q, forcing m prime. Trial division handles the base cases. SymPy supplies factor candidates and polynomial computations. The run used the repository archive supplied directly by the GitHub connector. Root numbers were checked against the local formula, without an independent root-number engine or full CI.
