# Joint square counts for the original and its octic companion

PR #93. AI-assisted with ChatGPT. Proof given, independent review pending. On the driver there are infinitely many indices with exactly one square count. Off the driver all four ordered pairs occur with positive lower density by height, even with arbitrarily large lower bounds on both counts. These statements have different scopes.

## Which count does the companion use?

Write $t=u/v$ in lowest terms, $v>0$, and use
$$
N=|u^6-30u^4v^2-24u^2v^4-v^6|,\qquad D=2uv(v^2-u^2),\qquad
A(t)=\#\{z\bmod N:z^3=Dz\}.
$$
We work below where $N$ is prime to 6 and the original small-place prefactor is 1. Thus $A(t)=3^a$ and $A(t)\equiv W(t)\pmod4$, with W the original global root number. Use $d=s^3+4A_0s-8B_0$ with $A_0=(1-t^2)/(1+t^2)$, $B_0=2t/(1+t^2)$ and $s=144-6B_0/A_0$. Write V for the sign of the twist by d and $R=WV$.

In the cases used below, all nonexceptional, take the [companion model](companion_gaussian_descent.md)
$$
T(t)=\{q\equiv3\bmod4:v_q(d)\text{ odd}\},\qquad
A_c(t)=A(t)3^{|T(t)|},
$$
where q runs over primes, including 3 and counting poles. This is the number of simultaneous choices for the original cubic and $z_q^3=z_q\bmod q$ for each transfer prime. The twist is a square unit on the original sextic modulus. Merely replacing D by $Dd$ there leaves the count unchanged. The extra equations encode the additional local signs. The cardinality is specific to this auxiliary model.

The sign of $A(t)A_c(t)$ modulo four is $(-1)^{|T(t)|}=R(t)$, checked below on the off-driver classes. Thus
$$
\boxed{R=-1\ \Longleftrightarrow\ \text{exactly one of } A(t),A_c(t)\text{ is square}.}
$$
The [reflected cubic](uncorrected_cubics.md) has $A(t)A(-t)\equiv\operatorname{rad}(N)\pmod4$. The companion and reflection have the same square status exactly when $R=(-1/\operatorname{rad}(N))$. They can differ even on the driver. At $5P$, $t=34440/34969$, both original and reflected counts are nonsquares, while $R=-1$ gives a square companion count.

## On the actual orbit

At odd indices on $nP$ the [orbit transfer](../original_orbit_nodal_transfer_density.md) gives $R=\operatorname{sgn}d=(-1)^{|T|}$. At $5P$ the rational d is strictly negative, hence also on a real open arc. Every progression of odd indices visits this arc infinitely often by irrational rotation. This proves joint opposite square status on every such progression, without sieving any sextic values.

Take in particular the [reciprocity progression](reciprocity_rotation.md) with 26 certified eligible axes and 13 certified transfer axes. The congruence checks there hold on the entire progression, before selecting the positive-transfer arc. Selecting the negative arc instead gives infinitely many indices with
$$
A(t_n)\ge3^{26},\qquad A_c(t_n)\ge3^{39},\qquad A(t_n) A_c(t_n)\equiv3\bmod4 .
$$
This does not distinguish which count is square. In particular it does not establish infinitely many simultaneous squares or original positives on the driver.

## Off the driver: all four ordered pairs

Fix any open interval $I\subset(0,1/2)$ and integer $k\ge0$. For each of the four ordered pairs of square/nonsquare statuses there are $\gg_{I,k} H^2$ rational parameters $t$ of height at most H, $|t|\in I$, realizing that pair with $A(t), A_c(t)\ge 3^k$. Both t and its reflection lie outside the rational driver. Equivalently every ordered sign pair $(W,V)$ occurs with this lower bound.

**Two residue classes.** Start with positive $u/v\in I$. Use either of
$$
(u,v)\equiv(3,8)\pmod{48}\quad\text{or}\quad
(u,v)\equiv(3,2)\pmod{48}.
$$
Also impose $(u,v)\equiv(0,1)\bmod 767397887$ so neither sign hits the exceptional residue. Retain squarefree N. In both classes the sextic is negative, $N\equiv7\bmod8$, and $3\nmid N$. In the second class $v^2\equiv4\bmod8$ and the terms beyond $u^6$ vanish modulo 8 as in the first. The driver equation $y^2=(1-t)(1+t^2)$ has odd 2-adic valuation on the right for both signs, namely $-9$ or $-3$ respectively.

For $t=\pm u/v$ we have $A_0>0$, $|B_0/A_0|<4/3$ and $s>136$, so $d>0$. The [original local formula](../../code/root_number_formula.py) gives $w_3=1$ in both classes, and the [full-circle transfer](../full_circle_nodal_transfer.md) has $C_3=C_{p_*}=1$. The dyadic checks are:

| v mod 48 | $j=1/t\bmod8$ | $(A_0,B_0)\bmod16$ | $w_2$ | $(2/(u^2+v^2))$ | $C_2=R$ |
|---|---|---|---|---|---|
| 8 | 0 | $(15,0)$ | $-1$ | $+1$ | $-1$ |
| 2 | 2 or 6 | $(7,4)$ or $(7,12)$ | $+1$ | $-1$ | $+1$ |

The original prefactor $-w_2w_3(2/(u^2+v^2))$ is therefore 1 throughout. The transfer space also gives the correct sign directly: $v_2(d)=6$ and $d/64\equiv-1-j\bmod8$. Since d is positive, the odd part of the product of its reduced numerator and denominator is congruent to this same unit modulo four. It is 3 modulo four in the first row and 1 in the second. Thus $(-1)^{|T|}=R$ as claimed.

**Pairing.** Squarefreeness gives $A(t)A(-t)\equiv N\equiv3\bmod4$. In the first row $R(t)=R(-t)=-1$, so the two orientations yield $(+,-)$ and $(-,+)$. In the second row $R(t)=R(-t)=+1$ and the two orientations yield $(+,+)$ and $(-,-)$. No prediction of which orientation gives which sign is required.

**Abundance.** Apply exactly the [off-driver sieve](off_driver_counts.md) to each class in a disk of slopes in I. The input is Greaves's theorem as stated in [Lemke Oliver and Thorne, Lemma 6.2](https://arxiv.org/pdf/1810.04018#page=13). The excluded prime and the primes 2 and 3 give units, and every other prime can be avoided by the extra residue $(1,0)$ there. For the bound $3^k$ first force k distinct additional simple sextic hits of depth one where both reflected characters are squares, using the primitive-element argument in that note. This gives the required lower bound on both orientations of the original count, and the companion count dominates it. Squarefreeness forces primitive parameters. The height bound is unchanged by reflection.

## Exact examples

| t | $A(t)$ | $A_c(t)$ | $(W,V)$ |
|---|---:|---:|---|
| $3/8$ | 9 | 243 | $(+,-)$ |
| $-3/8$ | 3 | 729 | $(-,+)$ |
| $3/50$ | 9 | 81 | $(+,+)$ |
| $-3/50$ | 3 | 243 | $(-,-)$ |

These examples avoid the exceptional residue directly. The sufficient extra congruence at the exceptional prime is only used for the sieve. The [verifier](../../code/verify/pr93_orbit/verify_joint_square_counts.py) checks the table, two further orientations and the $5P$ counterexample to unconditional reflection agreement. Python 3.10+, SymPy and assertions. The test uses the repository local formula and the transfer law, without an independent global root-number engine or full CI.
