# Two linear representatives of the eligibility symbol

PR #93. AI-assisted with ChatGPT (GPT-6). Proof given, independent human review pending. The identities below concern all positive $n$ on the original $nP$ branch. They give an arithmetic characterization of both switching points of the [nine-point model](nine_flow.md). They do not prove this model predicts every original sign.

## Statement

Write $x=x(nP)$, $t=1-x=u/v$ in lowest terms with $v>0$. Define

$$
F_n=u^6-30u^4v^2-24u^2v^4-v^6,\quad N=|F_n|,\quad
A=2uv(v^2-u^2),\qquad U=v-2u,\quad V=-v-u .
$$

Here $V$ is a linear form, distinct from the companion curve. Let $\operatorname{odd}(m)$ remove only the power of two and retain the sign. Jacobi symbols with denominator one equal one.

**Forward identity.** The following three symbols agree on the whole orbit.

$$
\boxed{\left(\frac{A}{N}\right)=\left(\frac{U}{N}\right)
=\left(\frac{V}{N}\right)=\epsilon_n,\qquad
\epsilon_n=(-1)^{[2\mid n]+[3\mid n]}.}
$$

In fact $U,V$ are the only primitive signed forms $av+bu$ with $\max(|a|,|b|)\le2$ representing this sequence for all $n$. This specifies the search class explicitly. The choice of height bound is a restriction, with no uniqueness claim for arbitrary height.

**Reverse identity.** Although $(UV/N)=1$, reversing the roles gives the exact [model correction](nine_flow.md)

$$
\boxed{\left(\frac{F_n}{|\operatorname{odd}(UV)|}\right)
=(-1)^n\operatorname{sgn}(UV)=\widehat C_n.}
$$

Indeed $U=v(2x-1)$ and $V=v(x-2)$. The zero loci are $x=1/2$ and $x=2$. Conversely, requiring these two zeros for a threshold symmetric in $r=(x-1)/(x+1)$ gives $|r|=1/3$. The reversed numerator is the **signed** sextic.

## Local arithmetic

The square-class map for the rational point of order two gives $x(nP)$ square since $x(P)=1$. Thus $v$ and $v-u$ are coprime squares. The [dyadic charts](../original_orbit_nodal_transfer_density.md) give $u\equiv0\bmod8$, $v$ odd for odd $n$, and $4\mid v$, $u\equiv-1\bmod4$ for even $n$. In particular

$$
F_n\equiv(-1)^n\bmod8,\qquad -V=2v-(v-u)\equiv(-1)^{n+1}\bmod8.
$$

At 3 the abscissae for $n=1,2,0\bmod3$ are $1,1,\infty$. Thus $3\nmid F_nUV$, and $(-V/3)=\lambda_n=(-1)^{[3\mid n]}$. At infinity use $v\equiv0$ and $v-u$ a nonzero square. Also $\gcd(A,N)=1$ from evaluation at $u=0,v=0,u=\pm v$ and the exclusions at 2 and 3.

At 7 the abscissae in residues $1,2,3,4,5,0\bmod6$ are $1,2,0,2,1,\infty$. At finite points use $U=v(2x-1)$, and at infinity use $U=2(v-u)-v$. This gives

$$
\left(\frac{U}{7}\right)=(+,-,-,-,+,+)\ \text{in that order}=\epsilon_n.
$$

In particular $7\nmid U$. The key evaluations are

$$
2^6F(1/2)=-567=-7\cdot9^2,\qquad F(-1)=-54=-6\cdot3^2.
$$

Reducing $F_n$ at the odd primes of $U$ and $V$ consequently gives square classes $-7$ and $-6$, respectively. The factor $v^6$ is a unit there. These evaluations also give $\gcd(F_n,UV)=1$ by the exclusions just proved. The two forms are coprime since a common prime would divide 3. The $x=1/2$ boundary has an additional restriction. Every odd prime $p\mid U$ has $2$ square since $x=1/2$ in the residue field, and then $5$ square since $y^2=5/8$. The prime 5 itself is excluded by the first test. Over the reals the boundary lifts to $(1/2,\pm\sqrt{10}/4)$, so no rational sample lies on it.

## Proof in both directions

Quadratic reciprocity now gives, with $D=|\operatorname{odd}(U)|$,

$$
\left(\frac{F_n}{D}\right)
=\left(\frac{-7}{D}\right)
=\left(\frac{D}{7}\right)
=\operatorname{sgn}(U)\epsilon_n .
$$

Here $(2/7)=1$ and $(-1/7)=-1$. Similarly $|V|\equiv\pm1\bmod8$ gives

$$
\left(\frac{F_n}{|V|}\right)
=\left(\frac{-6}{|V|}\right)
=\left(\frac{|V|}{3}\right)
=-\operatorname{sgn}(V)\lambda_n.
$$

Multiplying proves the reverse identity since $-\epsilon_n\lambda_n=(-1)^n$.

For clarity, let $o=[n\text{ odd}]$, $f=[F_n<0]$ and for a signed nonzero $L$ put $c=[L<0]$, $j=[\operatorname{odd}(L)\equiv3\bmod4]$. Ordinary reciprocity, including the signs of the arguments, gives

$$
\left(\frac{L}{N}\right)=(-1)^{oj+fc}
\left(\frac{F_n}{|\operatorname{odd}(L)|}\right).
$$

Indeed $(2/N)=1$ and the indicators for $N$ and $|\operatorname{odd}(L)|$ being $3\bmod4$ are $o+f$ and $j+c$ modulo two. The sign exponent is $c(o+f)+(o+f)(j+c)+f(j+c)=oj+fc$ modulo two.

For $L=U,V$, a negative $L$ implies $-1<t\le1$ and hence $F_n<0$. Thus $fc=c$. For $U$ we have $oj=0$ by the odd-index chart. For $V$ we have $oj=o$. Substituting the two reverse evaluations gives $(U/N)=\epsilon_n$ and $(V/N)=-(-1)^o\lambda_n=\epsilon_n$.

Finally $A=(-2u)Vv(v-u)$ and $v(v-u)$ is square. For $n>1$ take $L=-u$ in the signed formula. Then $F_n\equiv-v^6\bmod |\operatorname{odd}(u)|$, so the reverse symbol is $(-1)^{j+c}$. Also $fc=c$ since $u>0$ implies $0<t\le1$. For even $n$ the odd integer $-u$ is $1\bmod4$, and for odd $n$ we have $o=1$. In both cases $(o+1)j=0\bmod2$, giving $(-u/N)=1$. This proves the remaining equality, also consistent with [combined sextic reciprocity](../combined_sextic_reciprocity.md). At $n=1$ use $N=1$ directly.

## Scope and checks

The [verifier](../../code/verify/pr93_orbit/verify_boundary_reciprocity.py) uses exact rational addition and Jacobi symbols. Of the sixteen primitive signed pairs of height at most two, just $(1,-2)$ and $(-1,-1)$ survive the first six indices. This finite exclusion together with the proof above establishes the stated classification. It checks the identities through $36P$ without factoring the large sextics.

The forward equality concerns the product of local characters with multiplicity. It does not identify the individual eligible primes. Already at $5P$ the local symbols of $(A,U,V)$ at 2851 are $(-,+,-)$ and at 12281 are $(+,-,-)$. Both primes divide $F_5$. The reversed symbol uses a support disjoint from $F_n$. Showing that it equals the **actual** common correction beyond the observed coincidences is a separate problem.

There is a genuine auxiliary-curve realization. Put $B:y^2+y=x^3-x^2-7x+10$ as in the [common-twist square](../genuine_common_twist_transfer_square.md) and $b_n=-F_nUV$. The abscissae modulo 11 are $1,3,\infty$ on this subgroup, so $U,V$ are units at 11, including at infinity by coprimality of $u,v$. The same holds for $F_n$. Hence $W(B^{(b_n)})=-\operatorname{sgn}b_n=\widehat W_n$. Twisting this curve further by $q_n=(-1)^{n+1}C_{p_*,n}d_n$ from the common-twist square yields the fitted companion $\widehat V_n$ with the exact relative sign. This realizes the model for every index including the exceptional correction. It does not identify $B^{(b_n)}$ with the original family.
