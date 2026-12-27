# A quartic lift of reversed boundary reciprocity to the original family

PR #93. AI-assisted with ChatGPT. Proof supplied, independent review pending. This note gives identities at individual odd indices, with no averages or cutoffs. They determine relative signs. They do not settle the absolute original sign.

## Statement

Use the [original conventions](README.md) and [boundary reciprocity](boundary_reciprocity.md). For odd $n\ge1$ write $t=u/v=1-x(nP)$ and use the rational forms
$$
U=1-2t,\quad V=-1-t,\quad B=UV,\quad F=t^6-30t^4-24t^2-1,\quad F_n=v^6 F.
$$
Here B is the boundary product, not the circle ordinate. The integral boundary product is $v^2 B$. Put $W(h)=W(E_t^{(h)})$ for a nonzero rational h. Define
$$
\begin{aligned}
L(t)&=12t^2-3t+4,\\
K(t)&=8634t^4+129t^3+6815t^2+40t+272,\\
D(t)&=B(t)K(t).
\end{aligned}
$$
Then for **every** common quadratic twist h,
$$
\boxed{W(hD)W(h)=-\operatorname{sgn}(B)
=\left(\frac{F_n}{|(v-2u)(-v-u)|}\right).}
$$
The right side is exactly the old quadratic model correction. This realizes that reversed Jacobi symbol as a relative sign on the original family itself, including after twisting by the ordinary companion parameter. It does not assert that the model equals the original correction $C_n$.

## The two boundary factors separately

For $p\ge5$ dividing $F_n$, both U and V are units by boundary reciprocity. On this orbit $1-t$ is a square by descent and $1+t^2$ is a square by the driver equation $y^2=(1-t)(1+t^2)$. Both are units at such p. Using
$$
(t^2-1)^3=27t^2(1+t^2)+F,\qquad t^2-1=(1-t)V
$$
gives $[V]=[3]$ in $\mathbb F_p^\times/\mathbb F_p^{\times2}$. In particular **at each prime**, $[B]=[3U]$ and the original eligibility class $[2t(1-t^2)]=[-6t]$. The remaining class of B can vary.

The quartic is obtained by choosing a quadratic multiplier with the top two degrees cancelling:
$$
\boxed{K=B L^2-288F.}
$$
In fact with leading coefficient 12 the coefficient of degree five forces the linear coefficient of L to be $-3$. The constant 4 gives the dyadic property below. No prime under consideration divides L. The resultant of F and L is $71\cdot732833$. The only common roots modulo these two primes are respectively 55 and 567702, and in each case $1+t^2$ is a nonsquare, impossible on the orbit. Thus
$$
[K]=[B],\qquad D\equiv(BL)^2\ne0\pmod p.
$$
Over the reals K is positive, being
$t^2(8634t^2+129t+6813)+(2t^2+40t+272)$ with both quadratics strictly positive. For $t\in8\mathbb Z_2$, $K\equiv16\bmod128$ since the linear and quadratic terms reduce to $64(t/8+(t/8)^2)$ modulo 128. Hence K is a dyadic square. Also $U\equiv1$, $V\equiv-1$ modulo 8.

To conclude, the [common-twist bridge](original_balanced_bridge.md) gives for any g that is a unit at the sextic primes
$$
\frac{W(hg)}{W(h)}
=\frac{Z(hg)}{Z(h)}
\prod_{\substack{p\mid F_n\\ v_p(h)\ {\rm even}}}
\left(\frac{g}{p}\right),
$$
where $Z(h)$ is the root number of $y^2=x^3-h^2x$. In particular $3UK$ and $3V$ are square units at every sextic prime. Their signed dyadic odd parts are 3 and 5 modulo 8, respectively. The [congruent curve sign table](balanced_congruent_twists.md), with $e=v_2(h)$, now yields
$$
\boxed{
\frac{W(3UKh)}{W(h)}=(-1)^e\operatorname{sgn}U,\qquad
\frac{W(3Vh)}{W(h)}=-(-1)^e\operatorname{sgn}V.}
$$
The two multipliers have even valuations at 2. Their product is $9D$. Applying the two formulas successively proves the claimed identity for D, including ramified h. For an alternative direct check, the signed dyadic odd part of D is 7 modulo 8, on which both rows of the table have sign $-1$.

## Exact obstruction to using the raw boundary product

For any h define
$$
\Delta_n(h)=\frac{W(hK)}{W(h)}
=\prod_{\substack{p\mid F_n\\v_p(h)\ {\rm even}}}
\left(\frac{3U}{p}\right).
$$
Indeed K is positive and a dyadic square, so its Z ratio is one. The raw boundary formula is
$$
\frac{W(hB)}{W(h)}=-\operatorname{sgn}(B)\Delta_n(h).
$$
For $h=1$ the [forward Jacobi identity](boundary_reciprocity.md) gives $(B/|F_n|)=1$ using the rational unit convention. Thus the product of $(3U/p)$ over odd valuations is 1. With $M=\prod_{p:\ 0<v_p(F_n)\ {\rm even}}p$ one obtains
$$
\boxed{\Delta_n(1)=\Delta_n(F)=\left(\frac{3U}{M}\right).}
$$
The denominator-one symbol is 1. The raw formula is therefore exact for squarefree sextics and, more generally, precisely when the displayed symbol is positive. This is a criterion for the transfer by B, not a squarefree criterion for the sign of the original curve. The quartic removes this obstruction from the transfer without determining M.

## A nontrivial local obstruction on an infinite progression

At 83 the order of P is 39. The sextic hits at indices $12,27$ modulo 39 have $t=33$ and $(B/83)=-1$. The hits at $16,23$ have $t=51$ and $(B/83)=+1$. There are no other hits. Consequently for every h, on the odd indices
$$
\Delta_n(83h)\Delta_n(h)=
\begin{cases}
-1 & n\equiv\pm12\bmod39,\\
+1 & \text{otherwise}.
\end{cases}
$$
In particular on the first classes the raw boundary transfer cannot agree with the reversed symbol for both h and $83h$. The corrected transfer works for both.

There is even a fixed progression where 83 occurs in M with negative character. At $n_0=3849=27+49\cdot78$,
$$
F(t_{n_0})\equiv78\cdot83^2\pmod{83^3}.
$$
The calculation adds $40P$ and $38P$ successively 49 times to $27P$ modulo $83^3$, with only unit denominators. As $39P$ reduces to the identity, $39\cdot83^2 P$ lies in the third formal neighborhood by the formal group law. Hence every $n=3849+78\cdot83^2 k$ for $k\ge0$ is odd and has $v_{83}(F_n)=2$ and $(3U/83)=-1$. Other even-valuation primes may still cancel this factor at $h=1$.

[Verifier](../../code/verify/pr93_orbit/verify_quartic_boundary.py) with Python 3.10+, SymPy and assertions. Symbolic calculations, the excluded residues, the dyadic table, 33 odd specializations through 65 and the lift at 83 passed. The run used the repository helper supplied via the GitHub connector. No independent root-number engine or full CI was run.
