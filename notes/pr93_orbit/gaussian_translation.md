# Gaussian translation and a one-step formula for the full correction

PR #93. AI-assisted with ChatGPT. Proof given, independent human review pending. On the first branch there is a recurrence driven by one rational chord parameter and one cubic count. It still requires a new arithmetic count at each step. No infinitude assertion for Problem H follows.

## Signs and spaces

Use [Gaussian descent](gaussian_cubic_descent.md) and the [reflected cubic](uncorrected_cubics.md) on $J:y^2=x^3-2x^2+2x$, $P=(1,1)$. Write $t_n=1-x(nP)=u_n/v_n$ in lowest terms, $v_n>0$, and
$$
F(t)=t^6-30t^4-24t^2-1,\quad N_n=|v_n^6F(t_n)|,\quad
D_n=2u_nv_n(v_n^2-u_n^2).
$$
Write $A_m(d)$ for the number of roots of $z^3=dz\bmod m$, including zero. Identify 1 and 3 modulo 4 with the signs $+1,-1$. The input laws are
$$
W_n\equiv A_{N_n}(D_n),\quad G_n\equiv N_n,\quad C_n=G_nW_n.
$$
The Gaussian space $Y_n$ has one fixed ternary axis at each divisor prime with $(D_n/p)=1$ and one anti-invariant axis where $(-D_n/p)=1$. Put $e(m)=\#\{p\equiv3\bmod4: v_p(m)>0\text{ even}\}$. Then
$$
C_n=(-1)^{e(N_n)}\det(\sigma\mid Y_n)
\equiv(-1)^{e(N_n)} A_{N_n}(-D_n)\pmod4.
$$
Indeed $A_{N_n}(D_n)A_{N_n}(-D_n)\equiv\operatorname{rad}(N_n)$ by simple lifting and CRT. For a space realizing the full determinant one can adjoin one anti-invariant line for each prime counted by e. Two lines at the same prime then cancel in the sign. Write $\mathcal C_n$ for the primes having odd local anti-invariant dimension after this adjustment.

## Exact overlap under translation

For every $n\ge1$ the following statements hold, at arbitrary valuations.

* No rational prime supports a nonzero Gaussian component at both $n$ and $n+1$. This remains true with the added lines. Even a prime shared by the two sextic integers contributes **zero** at both places.
* $\gcd(N_n,N_{n+2})=1$. In particular all three Gaussian spaces at consecutive positions have pairwise disjoint supports.
* No rational prime supports an original fixed axis at both $n$ and $n+3$. Thus any four consecutive original spaces have pairwise disjoint supports. The bound four is sharp. At $n\equiv-2\bmod1029$ the prime 4241 supports both eigenspaces at both $n$ and $n+4$.

Here is the certificate. For $a/b=x(hP)$ use the [addition resultant](gap_two_returns.md)
$$
B_h=(bX-a)^2Y^2-2[(bX+a)(aX+2b)-4abX]Y+(aX-2b)^2,
\quad R_h(X)=\operatorname{Res}_Y(F(1-Y),B_h).
$$
The addition formula holds projectively, so specializes at good primes even where the affine addition denominator vanishes. At a common prime $p\ge5$ the two abscissae are finite by monicity. Either abscissa X is a common root of $F(1-X)$ and $R_h(X)$ since $B_h$ is symmetric. Moreover both X and $1+(1-X)^2$ must be nonzero squares by the [driver square classes](boundary_reciprocity.md).

The verifier factors the absolute resultant with $F(1-X)$ by a checked product and recursive prime certificates. At each prime it takes the polynomial gcd and intersects with $X^p-X$ by modular powering. The surviving candidates after the square tests are as follows. Write $q=286414695690956651258188903406027$.

| h | $a/b$ | Candidate primes before square and rational-root tests, excluding 2 and 3 | After tests | $(D/p)$ at every survivor |
|---|---|---|---|---|
|1|1|7, 103, 113, 13085561|113, 13085561|$-1$|
|2|1/4|47, 947, 18637, 36997, 2325076196570957|none| |
|3|49/9|7, 71, 397, 8887, 19427, 4919, 206215327, 49831710601, $q$|206215327, $q$|$-1$|

At lag one the surviving abscissae are 26 at 113 and 7272617, 10303508 at 13085561. Both primes are $1\bmod4$, so $-D$ is also nonsquare. At lag three both candidates are $3\bmod4$ and only the fixed-axis exclusion is claimed. These are necessary tests, with no presumption of actual subgroup membership. For sharpness at lag four the verifier checks $[1028]P=-P\bmod4241$ and the eligible hit at $2P$. Negation preserves the abscissa and 4241 is split.

## The rational driving recurrence

Let $m_n$ be the negative slope of the line through **P** and $nP$, using the tangent at 1. In t-coordinates the line is $y=1+m_nt$. Substitution gives
$$
-t\big(t^2+(m_n^2-1)t+2m_n+1\big)=0.
$$
After deleting P, the other two intersections are $nP$ and $-(n+1)P$ with multiplicities. Thus the quadratic has roots $t_n,t_{n+1}$. At $nP$ the preceding line passes through $-nP$, giving $(m_{n-1}+m_n)t_n=-2$ for $n\ge2$. Multiplication with the next relation gives
$$
\boxed{m_1=-1/2,\quad m_2=-13/6,\qquad
m_{n+1}=\frac{4}{(2m_n+1)(m_n+m_{n-1})}-m_n\quad(n\ge2).}
$$
The initial values follow from the tangent and $2P=(1/4,-5/8)$. No $t_n$ vanishes for $n>1$ since P has infinite order.

## One cubic for the transition

Take $i=n,j=n+1$. For $m_n=a/b$ reduced use
$$
Q(T)=AT^2+BT+C=b^2T^2+(a^2-b^2)T+b(2a+b).
$$
Alternatively take $i=n-1,j=n+1$ for $n\ge2$. With $a/b=x(nP)$ the addition formula gives
$$
Q(T)=(a-b)^2T^2+2b(a+b)T+b(b-4a).
$$
In both formulas Q is primitive. In the second, a common divisor prime would divide $a-b$, then divide 4 by the middle coefficient, but the constant is odd when a and b are odd. The leading coefficient is positive. Hence by Gauss's lemma $Q=(v_iT-u_i)(v_jT-u_j)$ exactly.

Form the positive integer M and the integral pseudo-remainder
$$
M=|\operatorname{Res}_T(Q,F)|=N_iN_j,\qquad
A^5F(T)\equiv rT+s\pmod{Q(T)}.
$$
Starting with $L=M$, repeatedly divide L by $\gcd(L,r)$ until the gcd is one. Put $H=6rs$. Then
$$
\boxed{\frac{C_j}{C_i}\equiv L A_L(H)
\equiv (-1)^{e(L)}A_L(-H)\pmod4.}
$$
The count at modulus one is one. In particular $C_1=+1$ and the first formula requires neither the two separate factorizations nor a squarefreeness test. Computing the count directly can be very expensive. For the centered two-step version $L=M$ always.

**Proof.** For $p\mid M$, at any hit the denominator $v_k$ is a unit, so $rt_k+s=0\bmod p$ for $k=i$ or j. If $p\mid r$ then $p\mid s$. When A is a unit this implies $Q\mid F\bmod p$. Both roots then hit. If $p\mid A$ and one position hits, exactly one denominator vanishes modulo p, so $B\ne0\bmod p$. The leading remainder coefficient reduces to $(-B)^5$ by pseudo-division, a contradiction. Conversely at a shared prime with two distinct reduced t-values, r vanishes. At a shared prime with equal t-values and r nonzero the same coefficient H below works and both components are trivial.

Thus removal affects only common primes, all split with both cubics trivial by the lag-one table. In particular $M/L\equiv1\bmod4$. At every retained hit, $t_k\equiv-s/r$ is nonzero and
$$
[H]=[6rs]=[-6t_k]=[D_k]\quad\text{in }\mathbb F_p^\times/\mathbb F_p^{\times2}.
$$
The last equality follows from $((t_k^2-1)/3)^3=t_k^2(1+t_k^2)$ modulo p and the driver square condition. In particular H is a unit modulo L. By simple lifting the two ternary eigenspaces over L for H are isomorphic, prime by prime, to the respective direct sums at i and j. At a nonshared prime one can lift a square root of $H/D_k$ and scale the roots. At a shared prime there is only zero. No inert prime is shared, so $e(L)=e(N_i)+e(N_j)$. This establishes both versions of the formula. The same multiplier applies to the [companion correction](companion_gaussian_descent.md), since the transfer multiplies both the corrected and uncorrected signs equally.

As a check, the first transition has $Q=4T^2-3T$, $M=97543=23\cdot4241$. Both primes give an anti-invariant axis, so $C_2/C_1=+1$. At the transition from 31 to 32, $23^2\Vert L$ and $(-H/23)=1$. The extra line cancels that local anti-invariant contribution. This local check does not assign the entire sign at 32.

## What any fixed translation window misses

There is a stronger obstruction than the zero overlap at one step. Fix a finite set of distinct integer offsets, any progression of starts, any nonempty open real arc for $nP$, a finite set of excluded primes and a positive integer k. One can find a subprogression on which **each** offset has at least k odd-valuation inert primes outside the exclusion set, each absent at every other offset. Infinitely many starts there also meet the real restriction. These primes give isolated one-dimensional Gaussian components before the even-depth adjustment.

**Proof.** Enlarge the exclusions to contain all primes that could divide two positions, a finite set by [disjointness of translates](reused_prime_patterns.md). Fix the start parity. Work on the current progression and choose one offset h. Pick a sufficiently large start and freeze all local factors at the excluded primes by passing to a subprogression through that start. This is possible by continuity at a nonzero homogeneous sextic value and reduction of the driver modulo sufficiently high prime powers. The same applies at any previously selected primes.

On every progression $G_{n+h}=(-1)^{n+h}\operatorname{sgn} F(t_{n+h})$ takes both signs infinitely often. Indeed the real group is a circle, P has infinite order and the real sextic has opposite signs near P and near the identity. Choose a start giving G opposite to the frozen product of the excluded inert factors. There must be a new inert prime of odd valuation. Freeze it, add it to the exclusions, and iterate across all slots. Only at the end impose the open real arc by density. This argument permits a different finite progression for every k.

**Conditional sharpening for the correction itself.** If $W$ is eventually negative, the same assertion holds with primes in $\mathcal C_{n+h}$ in place of odd-valuation inert primes. Use $C=-G$ at late starts and freeze the excluded correction factors instead. The resulting primes can include even-depth contributions. This version is conditional because the unconditional construction could select eligible inert primes of odd depth, which cancel from C.

Consequently a linear map from a fixed window of the other Gaussian spaces into the target, preserving rational-prime components, misses at least k independent target directions on the constructed progression. Adding any operator of rank less than k still cannot make it surjective. Under eventual negativity the same holds for the adjusted anti-invariant spaces alone. This leaves open relations between different primes and scalar sign recurrences. In particular the cubic formula does not eliminate the distinct-prime parity problem.

## Verification

Run [verify_gaussian_translation.py](../../code/verify/pr93_orbit/verify_gaussian_translation.py) with Python 3.10+, SymPy and assertions. The [rank verifier](../../code/verify/pr93_orbit/verify_both_norm_ranks.py) supplies recursive primality checks. The three resultants, the sharpness witness, a local common-prime removal example, the rational transitions and paired identities through index 33, and the archived sign checks through 9 passed. Checks used the helper and archive. No independent global root-number engine was run.


**Observed on replay.** With SymPy 1.14.0 and python-flint 0.9.0, the former factor-list conversion failed at lag three. The squarefree rational-root gcds here have degree at most two. The verifier now checks that bound and uses the quadratic formula modulo each odd prime. It checks every root by substitution and requires as many distinct roots as the degree. Both backends give the same surviving roots.
