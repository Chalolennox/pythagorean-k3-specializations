# The correction sequence at all dyadic precisions

**Proof given, independent human review pending.** AI-assisted with ChatGPT (GPT-6). The finite replay is an observation. This argument concerns the coordinates in [dyadic coordinates](dyadic_coordinates.md) and makes no assumption about eventual signs.

Write $\phi(n)=z(2nP)/2$ in $\mathbb Z_2$, $q=\phi(1)=1/5$, and

$$
D(n)=\phi(n)-qn,\qquad
b_j(n)=\left\lfloor\frac{D(n)\bmod 2^{j+1}}{2^j}\right\rfloor .
$$

Remainders are least nonnegative. These bits are the digits of the **additive difference**. They need not coincide with the bitwise XOR of the two labels because addition has carries. The earlier reference $13n$ gives exactly the same difference through six bits. Beyond that, $\phi(n)-13n=D(n)-64n/5$.

## The first two bits overlap

For every integer $n$,

$$
\Phi_6(nP)\equiv13n+
\begin{cases}
0& n\text{ odd},\\
8n& n\text{ even}
\end{cases}\pmod {64}.
$$

Consequently $b_4$ is the indicator of $2\bmod4$ and $b_5$ the indicator of $4,6\bmod8$. Starting at $n=1$, the words are `01000100` and `00010100`, repeated. Both are one on the entire class $6\bmod8$, of density $1/8$. In particular $13\cdot6+48\equiv62\bmod64$.

The root-sign correction $C_n=W_n\widetilde W_n$ is separate. In the [archived sample](../data/pr93_orbit_replay.txt), $2P$ and $6P$ have the fifth correction bit set and $\widetilde W=-1$ at both. Their signs $W=-1,+1$ give $C=+1,-1$ respectively. Thus the low bit can occur with either sign correction. On the odd branch $b_4$ and $b_5$ vanish identically.

## An exact valuation law

For every $n\ne0,\pm1$,

$$
\boxed{v_2(D(n))=3+v_2(n(n-1)(n+1)).}
$$

The three exceptional differences vanish. More strongly, each of the functions

$$
f_0(m)=D(2m)/16,\qquad f_\pm(m)=D(4m\pm1)/64
$$

satisfies $v_2(f(x)-f(y))=v_2(x-y)$ for distinct integers $x,y$. Each therefore induces a permutation modulo every power of two. The normalized **differences** still have this property if the reference slope is changed to 13, since this adds a function whose differences are divisible by $4(x-y)$. The exact valuation formula above uses $q$, for which all three functions vanish at zero.

### Proof from the group law

The divided law in the [coordinate proof](dyadic_coordinates.md) factors as

$$
a\boxplus b=a+b+8ab(a+b)U(a,b),\qquad U(a,b)\equiv1\pmod4.
$$

Indeed, the intercept $h=w(z)-sz$ vanishes for $z=0$, $t=0$ and $t=-z$ since $w$ is odd. In the integral power series ring it is divisible by $zt(z+t)$, with quotient starting at $-1$ and no linear term by oddness. The other multiplier $(1-2s)/(1-2s+2s^2)$ starts at 1 and has no linear term. Substituting $z=2a,t=2b$ proves the congruence for the unit, even when the leading product is highly divisible by two.

First, $\phi(m)/m\equiv1\bmod4$ for nonzero $m$. For odd $m$ this follows from the four-bit law. Doubling multiplies this quotient by $1+8\phi(m)^2U(\phi(m),\phi(m))$. Now

$$
\frac{D(2m)}{16m}
=\frac{D(m)}{8m}+\frac{\phi(m)^3}{m}U(\phi(m),\phi(m)).
$$

For odd $m$ the first term vanishes modulo four by the five-bit law and the second is $1\bmod4$. For even $m$ the second term vanishes modulo four. Induction on $v_2(m)$ therefore gives $D(y)/(8y)\equiv1\bmod4$ for every nonzero even $y$. This proves the six-bit formula.

For any $x$ and nonzero even $y$ subtract the two linear references in the addition law to get

$$
\frac{D(x+y)-D(x)}{8y}
=\frac{D(y)}{8y}+\phi(x)\frac{\phi(y)}{y}
  (\phi(x)+\phi(y))U(\phi(x),\phi(y))
\equiv 1+x(x+y)\pmod4 .
$$

For even $x$ the right side is 1 modulo four. For odd $x$ and $4\mid y$ it is 2 modulo four. The valuations of the differences are thus respectively $3+v_2(y)$ and $4+v_2(y)$. This proves the three distance identities. Taking the base points $0,1,-1$ gives the boxed formula, since for odd $n$ precisely one of $n-1,n+1$ has valuation one.

## Which sequence is this?

* **One fixed bit.** For each $j\ge4$ the least period of $b_j(n)$ is $2^{j-2}$. A shift by that period preserves the bit by the difference formula. A half-period takes $n=0$ to an even index of difference valuation exactly $j$, so fails. This also proves minimality since the least period divides any period.
* **Several bits at one index.** In each of the three normalized classes, every choice of the lowest $k$ bits occurs exactly once per $2^k$ successive $m$. In particular distinct bits need not be exclusive. This is a statement about simultaneous digits at one index, with no independence assertion across shifts.
* **First active bit.** Number bits from one. At $2m$ its position is $5+v_2(m)$, and at $4m\pm1$ it is $7+v_2(m)$ for $m\ne0$. The offsets for positive $m$ are the ruler sequence $0,1,0,2,0,1,0,3,\ldots$. Their parity is the period-doubling word `0100010101000100` continuing indefinitely. Indeed $a_{2m-1}=0$ and $a_{2m}=1-a_m$, giving the substitution $0\mapsto01,\ 1\mapsto00$. This word is aperiodic. For any proposed period $p>0$, take $m=2^{v_2(p)+1}$. Then $v_2(m+p)=v_2(p)$, reversing parity. Arbitrarily large odd multiples of that $m$ give the same obstruction to eventual periodicity.

## Comparison with the earlier rotation and prime words

Every fixed normalized residue modulo $2^k$ singles out exactly one progression in its own class. The same holds for a complete low-bit word of the normalized correction. Along that progression the [real phase](../original_transfer_sturmian_encoding.md) is still an irrational rotation. The relative frequency of visits to each fixed real interval is its length. On the odd branch this applies to the three control pairs. Furthermore the [designated five-prime change](correction_translation.md) has odd period in odd slots. By CRT, within either odd class every normalized residue occurs together with every phase of that finite prime word at the product frequency. Intersecting again with a real interval multiplies the frequency by its length, since the combined congruence is still a progression.

This gives an exact joint law for these three observables. The unexamined prime contribution in $C_n$ is absent from that law. Aperiodicity of the first active position alone cannot settle the absolute root signs.

[Finite verification](../../code/verify/pr93_orbit/verify_dyadic_corrections.py) checks rational additions through 64, the valuation formula through 16,385, periods for weights $2^4$ through $2^{14}$, and permutations through 12 normalized bits for both slopes.
