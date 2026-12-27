# The uncorrected sign as a pair of reflected cubics

PR #93. AI-assisted with ChatGPT. Pointwise proof supplied, independent review pending. The identity applies to the original $nP$ branch. It does not prove positive-sign infinitude for the corrected curve.

For $t=1-x(nP)=u/v$ set $D=2uv(v^2-u^2)$, $F_n=u^6-30u^4v^2-24u^2v^4-v^6$ and $N=|F_n|$. Then N is odd, prime to 3, and $\gcd(D,N)=1$. Use
$$
A_N(a)=\#\{z\bmod N:z^3\equiv az\pmod N\}.
$$
By the [norm parity cubic](norm_parity_cubic.md) the original sign $W_n$ is $A_N(D)\bmod4$, identifying residues 1 and 3 with signs $+1,-1$. The [uncorrected sign](../uncorrected_gap_two.md) is $G_n=(-1)^n\operatorname{sgn}F_n$. Since $F_n\equiv(-1)^n\bmod4$ by the [orbit charts](boundary_reciprocity.md), we have $G_n\equiv N\bmod4$.

## The reflected cubic

Reflection $t\mapsto-t$ fixes N and changes D to $-D$. For squarefree N we have
$$
\boxed{G_n\equiv A_N(D)A_N(-D)\pmod4.}
$$
Thus the uncorrected count is the number of ordered solutions of
$$
x^3\equiv Dx,\qquad y^3\equiv-Dy\pmod N.
$$
The original count is the slice $y=0$. This statement is about the reflected congruence and makes no identification of the reflected elliptic curve's small-prime factors.

At a prime $p\mid N$ each cubic has one or three roots, all simple. For $p\equiv1\bmod4$ the two counts are equal, so their product is 1 or 9. For $p\equiv3\bmod4$ exactly one cubic has three roots and the other has one. Hence the local product agrees with p modulo 4. CRT proves the formula. The convention at modulus one is a single solution.

For general N the same argument yields $\operatorname{rad}(N)$ modulo 4, since simple roots lift uniquely. Thus precisely the primes $p\equiv3\bmod4$ of positive even valuation require a parity adjustment. For example at $N=49$, $D=1$, the two counts multiply to 3 instead of 1 modulo 4.

## Exact lift for arbitrary multiplicities

For every odd N and unit a define
$$
B_N(a)=\frac{A_{N^2}(Na)}{N},\qquad T_N(a)=A_N(a)B_N(a).
$$
The quotient is an actual count of residues $z\bmod N$ such that $z^3-Na z$ vanishes modulo $N^2$. Indeed any root modulo $N^2$ satisfies $N\mid z^2$: if $2v_p(z)<e=v_p(N)$ then $v_p(z^3-Na z)=3v_p(z)<2e$. Consequently adding a multiple of N preserves every root. Each such residue class modulo N has N lifts.

**Reciprocity.** For any unit b modulo N,
$$
\boxed{T_N(ab)T_N(a)\equiv\left(\frac bN\right)\pmod4.}
$$
In particular, $b=-1$ gives the exact uncorrected formula
$$
\boxed{G_n\equiv T_N(D)T_N(-D)\pmod4.}
$$
Equivalently the full correction $W_n G_n$ is $A_N(-D)B_N(D)B_N(-D)$ modulo 4. The two B factors are both 1 when N is squarefree.

To prove the law, fix $p^e\Vert N$ and write $m=N/p^e$. At level $p^{2e}$ the equation is $z(z^2-p^e ma)=0$. For odd e all roots have $p^e\mid z$: the smaller depths with $2v_p(z)<e$ were excluded above, and depths with $e<2v_p(z)$ require $v_p(z)+e\ge2e$. This gives $p^e$ roots. For $e=2k$ put $z=p^k w$ with w taken modulo $p^{3k}$. The remaining equation is $w(w^2-ma)=0\bmod p^k$, giving $p^{2k}A_p(ma)$ roots. Therefore
$$
B_N(a)=\prod_{\substack{p^e\Vert N\\e\ {\rm even}}} A_p((N/p^e)a).
$$
Now $A_p(a)\equiv-(a/p)\bmod4$. Replacing a by ab in a pair of A factors contributes $(b/p)$. At even depths the B factors contribute a second copy, cancelling it. The surviving product is $(b/N)$. In particular the product $B_N(D)B_N(-D)$ supplies precisely the missing even-depth signs.

## How the pairing works

Each local three-root choice can be labelled $0,+1,-1$, respecting negation. After the normalization above, the combined set of solutions counted by $T_N(D)T_N(-D)$ is a product of such three-element sets and singletons. At odd depth a prime $1\bmod4$ contributes zero or two three-element factors, and a prime $3\bmod4$ contributes one. At even depth the same rule applies twice with the respective coefficients D and $mD$, so the total is even. The number of three-element factors is therefore even exactly when $G_n=+1$.

In that case pair the three-element factors and apply $(a,b)\mapsto(-b,a)$ simultaneously on each pair. Squaring this map is simultaneous negation. Every nonzero tuple lies in a four-cycle, so the nonzero opposite pairs themselves pair off. This construction can use local coordinates and need not preserve the original slice. At $3P$ for instance each cubic contributes one three-element factor. The rotation exchanges the axes. The original slice has three solutions although the full product has nine.

The [gap-two exclusion](../uncorrected_gap_two.md) proves that at least one of the combined counts at any two consecutive odd indices $n,n+2$ is 1 modulo 4. The corresponding claim for the original slice does not follow.

## Pairing the opposite pairs inside the original cubic

**Observation for Problem H.** Write $X_n=\{z\bmod N:z^3=Dz\}$. If an algebraic symmetry pairs the nonzero pairs $\{z,-z\}$ with one another, with no pair left fixed, for infinitely many n, then Problem H follows. Indeed each matched pair of pairs accounts for four roots, leaving zero alone. The symmetry must act **inside** $X_n$. The rotation at $3P$ above uses the reflected cubic and fails that requirement.

A precise sufficient condition is a map $J_n:X_n\to X_n$ with
$$
J_n^2(z)=-z.
$$
It is a permutation since its fourth power is the identity. It commutes with negation and fixes zero, the unique self-opposite root. Every nonzero orbit has length four, since N is odd. At $6P$ the nine original roots admit such a pairing. At $3P$ the three original roots cannot.

In fact $X_n$ has an explicit vector space structure over $\mathbb F_3$. For $N>1$ use
$$
x\oplus y=(x+y)\left(1-\frac{3xy}{2D}\right)\pmod N.
$$
The denominator is a unit. On each local three-root set $\{0,r,-r\}$ this gives $r\oplus r=-r$, $r\oplus(-r)=0$ and zero as identity, exactly ternary addition. Singleton factors are trivial. CRT proves the assertion, with the zero space for $N=1$. Thus a linear $J_n$ exists exactly in even dimension: pair basis vectors and rotate as above for sufficiency, and use the four-cycle count for necessity. Choosing a basis and pairing it after establishing even dimension only restates the parity test. The open target is a construction on infinitely many indices that does not assume this parity.

**Restriction on a formula for the symmetry.** When $X_n$ is nontrivial, no single-variable polynomial modulo N can realize $J_n$. More generally any map respecting reduction modulo every prime power exactly dividing N would induce a map on each local root set, because each local root lifts to a global tuple by CRT. On any three-root factor the induced map would square to the transposition exchanging the nonzero roots. This is impossible since a square of a permutation is even. This also excludes rational formulas with unit denominators on all roots. A successful quarter-turn in the nontrivial case must mix information between prime-power components.

## Checks

All N here are squarefree by the [verified archive through 9](both_norm_ranks.md). Counts via local factors are:

| n | $A_N(D)$ | $A_N(-D)$ | product | $G_n$ |
|---:|---:|---:|---:|---:|
|1|1|1|1|+|
|2|3|9|27|−|
|3|3|3|9|+|
|4|3|9|27|−|
|5|3|27|81|+|
|6|9|27|243|−|
|7|9|27|243|−|
|8|3|9|27|−|
|9|1|81|81|+|

[Python verifier](../../code/verify/pr93_orbit/verify_uncorrected_cubics.py), standard library with assertions. The nine rows and 158 direct small-modulus checks passed, including mixed prime powers, odd and even depths and the failure of the unlifted formula at 49. The run used the repository factor archive supplied directly by the GitHub connector. No new large factorization or full CI was run.