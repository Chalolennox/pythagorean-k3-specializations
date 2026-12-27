# Reciprocity for a quadratic chord against the sextic

PR #93. AI-assisted with ChatGPT. Pointwise proof supplied, independent review pending. The reciprocity statement holds even for chords with nonsplit quadratic, with one explicit defect. On the first orbit it gives a period-three character and a fixed quadratic-field comparison for the actual transition. Neither distinct-prime parity nor infinitude of positive signs is decided.

## Statement

Use the [negative chord slope](gaussian_translation.md) $m=a/b$, in lowest terms with $b>0$ even. For now the slope need not come from the orbit. Set
$$
F(T)=T^6-30T^4-24T^2-1,\qquad
Q(T)=AT^2+BT+C,\quad (A,B,C)=(b^2,a^2-b^2,b(2a+b)).
$$
Use the **signed** resultant and integral pseudo-remainder
$$
M=\operatorname{Res}_T(Q,F),\qquad A^5F(T)\equiv rT+s\pmod Q.
$$
Assume $3\nmid M$. Normalize by
$$
\delta=\gcd(r,s),\qquad R=r/\delta,\quad S=s/\delta,\quad
J=M/\delta^2,\quad N=|J|.
$$
This removes a square of the common content. It differs from removing all powers of common primes in the earlier cubic computation.

Then $\gcd(6RS,N)=1$ and the following Jacobi symbols hold:
$$
\boxed{\left(\frac R N\right)=-\operatorname{sgn}M,\qquad
\left(\frac S N\right)=-\operatorname{sgn}M\,(-1)^{[113\mid a-b]}.}
$$
In particular
$$
\boxed{\left(\frac{6RS}{N}\right)=
(-1)^{[3\nmid b]+[113\mid a-b]}.}\tag{1}
$$
The 113 defect occurs, for example, at $a/b=341/2$. It cannot occur when Q splits over the rationals since at the exceptional slope Q reduces, up to scaling, to $T^2+3$ modulo 113 and $(-3/113)=-1$.

## The original orbit

On $J_{\rm base}:y^2=x^3-2x^2+2x$ let $P=(1,1)$ and $t_i=1-x(iP)=u_i/v_i$ in lowest terms. The line $y=1+m_nt$ through P and $nP$ (tangent for $n=1$) gives
$$
Q=(v_nT-u_n)(v_{n+1}T-u_{n+1}),\quad
M=F_n F_{n+1},\quad F_i=v_i^6F(t_i).
$$
Thus $b^2=v_nv_{n+1}$. By the [orbit charts](boundary_reciprocity.md) exactly one denominator is even and $3\mid v_i$ precisely when $3\mid i$. We have $3\nmid M$. Consequently the exact forward law is
$$
\boxed{\left(\frac R N\right)=\left(\frac S N\right)=G_n G_{n+1},
\qquad \left(\frac{6RS}{N}\right)=(-1)^{[n\equiv1\bmod3]}.}\tag{2}
$$
Here $G_i=(-1)^i\operatorname{sgn}F_i$ is the uncorrected sign. The last character also follows from multiplying the period-six characters once the common valuations have been accounted for. The two individual symbols and the nonsplit defect require more information.

### Actual signs

Define a fixed integer coefficient and the positive even-depth support
$$
B_6(N)=\prod_{p\mid N}-\left(\frac6p\right),\qquad
E=\prod_{\substack{p\mid N\\2\mid v_p(N)}}p.
$$
Use products over distinct primes, with empty product 1. Then
$$
\boxed{\begin{aligned}
W_n W_{n+1}&=B_6(N)\left(\frac{RS}{E}\right),\\
C_n C_{n+1}&=\left(\frac{-1}{N}\right)B_6(N)\left(\frac{RS}{E}\right).
\end{aligned}}\tag{3}
$$
Thus the variable quadratic character of the chord is needed only at primes of positive even valuation. The fixed coefficient counts with a minus exactly the primes $1,5,19,23\bmod24$. Equivalently it is the [mod-three zeta coefficient](gaussian_zeta.md) on ordinary integers with the single fixed quadratic field $\mathbb Q(\sqrt6)$ and primes 2 and 3 excluded. To see this, use $Z$ with coefficient 1 at integers prime to 6 and $T$ with coefficient $\sum_{d\mid m}(6/d)$ there in equation (1) of that note. These are integer norm counts in the quadratic case. The previous need to distinguish ideals over a given rational prime is absorbed by the comparison factor in (3) for the pair.

When all positive valuations in N are odd, (2) gives
$$
W_n W_{n+1}=(-1)^{\omega(N)+[n\equiv1\bmod3]}.
$$
At squarefree N this equals $\mu(N)(-1)^{[n\equiv1\bmod3]}$. The even-depth term is real. At the step from 31 to 32, $23^2\Vert N$, $(6/23)=1$ and $(RS/23)=-1$. This asserts a local discrepancy, without assigning the entire transition at 31.

**Proof of (3).** The identity
$$
b^{10}J=AS^2-BRS+CR^2\tag{4}
$$
proved below forces $-S/R$ to be a root of Q at every $p\mid N$. At such a prime $b$ is a unit. If $p\nmid\delta$, the pseudo-remainder shows this root hits F. If $p\mid\delta$, both roots hit. By [the local square-class law](both_norm_ranks.md) the eligibility character at the selected root is $(6RS/p)$, since $[6RS]=[-6t]$ there. Where only one endpoint hits, this gives precisely its local sign $-(6RS/p)$. A shared prime is 113 or 13085561 by [the lag-one certificate](gaussian_translation.md). Both are split in the Gaussian ring and ineligible at both endpoints, so the paired local sign is 1, including when the entire prime is removed. If retained, either selected hit also gives $-(6RS/p)=1$. This proves the pair sign is $\prod_{p\mid N}-(6RS/p)$. By (2), $(RS/N)=1$, hence the product of $(RS/p)$ over prime divisors of odd valuation is 1. This proves the first line. The second follows from $C_i=G_i W_i$ and $G_nG_{n+1}=(-1/N)$.

## Proof of the general law

### Content and units

Multiplying the two pseudo-remainders at the quadratic roots and using $M=A^6F(t_1)F(t_2)$ gives $A^5 M=As^2-Brs+Cr^2$. Direct reduction gives
$$
s=-CV-b^{10},\quad
V=B^4-3AB^2C+A^2 C^2-30A^2(B^2-AC)-24A^4.
$$
In particular $V\equiv1\bmod8$, $r\equiv-1\bmod4$, and $M\equiv-1\bmod8$ by expansion. Modulo every prime dividing b, $r\equiv-a^{10}$ and $M\equiv-a^{12}$. Thus $\gcd(b,\delta M)=1$, $\delta^2\mid M$ and (4) follows. Neither R nor S can vanish. For s the rational root test on $s(a,1)$ leaves only slopes $\pm1/2,\pm3/2$ with even denominator, and none vanishes.

The verifier gives
$$
|\operatorname{Res}_a(r(a,1),s(a,1))|=2^6 3^{13}\cdot113\cdot13085561.
$$
Because b is a unit at content primes, the resultant Bezout identity gives $\delta\mid113\cdot13085561$. Both primes are $1\bmod8$. The common roots in $a/b$ are 1 modulo 113 and $-3806996$ modulo 13085561 respectively. The symbols of C there are $-1,+1$, so
$$
(C/\delta)=(-1)^{[113\mid a-b]}.
$$
If a prime divides R and J, (4) forces it to divide S. If it divides S and J, it divides C, impossible by $s=-CV-b^{10}$ and the unit b. Hence $\gcd(6RS,N)=1$.

### The R symbol

Modulo $|R|$, (4) makes J a unit square since b is a unit. We have $R\equiv-1\bmod4$ and $J\equiv-1\bmod8$. For positive J quadratic reciprocity yields $(R/N)=-1$ for either sign of R. For negative J we have $N\equiv1\bmod4$, so $(R/N)=(N/|R|)=(-1/|R|)$. Here R is negative. Indeed negative M requires two real intersections, necessarily with $t\le1$ by $(1-t)(1+t^2)=(1+mt)^2$. On that half-line F has just one real zero, negative, with positive sign to the left and negative sign to the right (Descartes' rule on $t^2$, and $F(1)<0$). Thus the divided difference r of $A^5F$ at these two roots is negative. This yields $(R/N)=+1$.

### The S symbol by reciprocity of Hilbert symbols

The slope $-1/2$ has $C=0$ and is checked directly from $(M,r,s)=(97543,-31149,-1024)$. Otherwise put $l=2a+b$, $d=S/b$. This d is an integer since $b\mid s$ and $\gcd(b,\delta)=1$. Also $(b/N)=1$. Indeed 2 has symbol 1, and at every odd prime dividing b, J is minus a unit square. For $J>0$ the sign from reciprocity cancels this minus because $N\equiv3\bmod4$. For $J<0$, N is a square there and $N\equiv1\bmod4$.

For each place of the rationals form the product of quadratic Hilbert symbols
$$
P_v=(J,d)_v(C,d)_v(b,l)_v(C,-\delta)_v.
$$
Its product over all places is 1. We give the local reductions explicitly.

* At an odd prime dividing b we have $\delta d\equiv-l a^8$ and l a unit. At an odd prime dividing l we have $\delta d\equiv-b^9$ and b a unit. In either case d is a unit, and the last three symbols multiply to 1 by the odd-prime formula. The first contributes $(d/p)^{v_p(N)}$.
* Away from $2bl$, if $p\mid d$, (4) shows J is C times a unit square modulo p, and the first two symbols cancel. If $p\nmid d$, their product is $(d/p)^{v_p(N)}$. The third is 1 and the fourth contributes $(C/p)^{v_p(\delta)}$. Thus the product over odd primes is $(d/N)(C/\delta)$.
* At 2, J has square class $-1$ and $\delta$ is a square. Furthermore
$$
\frac{d}{-l}=\frac{V+b^{10}/C}{\delta}
$$
is a norm from the quadratic algebra with square root of $-C$, since V is a dyadic square and the numerator is the norm of $\sqrt V+(b^5/C)\sqrt{-C}$. Therefore
$$
P_2=(-C,-l)_2(b,l)_2(C,-1)_2=(-1,-1)_2=-1
$$
by bilinearity and $C=bl$.
* At infinity $P_\infty=\operatorname{sgn}J$. To check the only delicate case $JC<0$, one has $d<0$. If $C<0<J$, the roots straddle zero, the positive root is at most 1, and both F values are negative. Their linear interpolant is negative at zero. If $J<0<C$, both roots are negative, the divided difference is negative, and extrapolating from the larger root to zero again gives a negative intercept. When $JC>0$ the first two symbols already multiply to 1.

It follows that $(S/N)=(d/N)=-\operatorname{sgn}(M)(C/\delta)$. Finally $M\equiv-a^3(a+b)^9\bmod3$. Since $3\nmid M$, this is $-1$ when $3\mid b$ and $+1$ otherwise. From $J\equiv-1\bmod8$ quadratic reciprocity gives $(6/N)=-(M/3)$, proving (1).

## Reproduction

Run [verify_chord_reciprocity.py](../../code/verify/pr93_orbit/verify_chord_reciprocity.py) with Python 3.10+, SymPy and assertions. The verifier checks the pseudo-division and resultant identities, both content primes, 16231 admissible slopes with $|a|\le400$, $2\le b\le200$, extra exceptional slopes, 65 successive orbit chords, all eight archived transitions through 9, and the local discrepancy at 23. The sample uses the [certified archive](both_norm_ranks.md). No full CI or independent global root-number computation was run.
