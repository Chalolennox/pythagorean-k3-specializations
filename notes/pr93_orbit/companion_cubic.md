# A single cubic and a relative class kernel for the actual companion

PR #93. AI-assisted with ChatGPT. Proof given, independent human review pending. This uses the [orbit transfer](../original_orbit_nodal_transfer_density.md), the [exceptional local formula](../full_circle_nodal_transfer.md) and the [original count](norm_parity_cubic.md). It gives a constructed class kernel for the sign, with no assertion of a canonical Selmer interpretation or positive-sign infinitude.

## Turn the transfer into a change of modulus

On the original branch let $t=1-x(nP)=u/v$, $N=|u^6-30u^4v^2-24u^2v^4-v^6|$, $D=2uv(v^2-u^2)$. Put
$$
A=(1-t^2)/(1+t^2),\quad B=2t/(1+t^2),\quad X=144-6B/A,\quad d=X^3+4AX-8B.
$$
The companion is $E_t^{(d)}$, equivalently $E_{-t}^{(-d)}$. Write $W_n,V_n$ for the original and companion root numbers and $R_n=W_nV_n$. With $p_*=767397887$ we have
$$
R_n=(-1)^{n+1}\operatorname{sgn}(d) C_{p_*}(t).
$$

For reduced $d=h/k$, $k>0$, define $L=|hk|/64$. This is an odd integer. In fact the orbit charts give $t\in8\mathbb Z_2$ at odd indices and $1/t\in4\mathbb Z_2$ at even indices. Hence $B\in8\mathbb Z_2$, $A\equiv(-1)^{n+1}\pmod4$ and $8\mid X$ in $\mathbb Z_2$. Thus
$$
d/64=(X/4)^3+9A-B/2\equiv(-1)^{n+1}\pmod4.
$$
Multiplying by the odd square $k^2$ gives $R_n=(-1/L)C_{p_*}(t)$, where the first factor is the Jacobi symbol.

Let H be the product of the primes $p\nmid N$ with $p\equiv3\bmod4$ and $v_p(L)$ odd. Include 3 when the test holds. At every $p\mid N$ other than $p_*$ the nodal-square calculation makes d a unit, so $\gcd(H,N)=1$.

Start with $N'=N$. If $t\equiv719407763\bmod p_*$, put $e=v_{p_*}(d)>0$. Remove the full $p_*$-power from N to form $N'$ exactly when e is even and the unit $d/p_*^e$ is a nonsquare modulo $p_*$. Indeed the combined local factor $(-1)^e C_{p_*}$ on that residue is +1 for odd e and the unit's quadratic character for even e. This residue is a sextic root with $2t(1-t^2)$ a nonzero square, so the deletion removes one eligible axis. Off that residue, $C_{p_*}=1$. When $p_*\nmid N$ the prime is already tested in H like any other prime. At any other sextic residue modulo $p_*$, d is a unit.

It follows that
$$
R_n=(-1)^{\omega(H)+[N'\ne N]}.
$$

## The cubic and the class group

Set $M=N'H$ and choose the least positive b with
$$
b\equiv D\pmod{N'},\qquad b\equiv1\pmod H.
$$
Define $Z_n=\{w\bmod M:w^3=bw\}$. Each new prime supplies the three simple roots $0,1,-1$, including at 3. The count at the retained primes agrees with the original. Hence
$$
\dim_{\mathbb F_3} Z_n=\dim X_n+\omega(H)-[N'\ne N],
\qquad V_n=(-1)^{\dim Z_n}.
$$
Ternary addition is $(x+y)(1-3xy/(2b))$ modulo M, with the zero space at $M=1$.

For an actual relative class group take $s^2=-3b$ and
$$
K_n^{\rm comp}=\ker\big(\operatorname{Pic}(\mathbb Z[Ms])\longrightarrow
\operatorname{Pic}(\mathbb Z[s])\big).
$$
The [order-kernel description](quadratic_order_roots.md) applies because the larger order has only the units $\pm1$. At $p^a\Vert M$ its local model is the units in the quadratic algebra modulo $p^a$, modulo scalars. A unit $U+Vs$ has scalar cube exactly when $3V(U^2-bV^2)=0$. At $p\ne3$, U must be a unit by reduction modulo p. At 3 this follows from the norm, and $3\mid M$ implies $v_3(M)=1$ and $b=1\bmod3$.

Normalize to $1+rs$. For $p\ne3$ the condition is $r(1-br^2)=0$, equivalent to $w^3=bw$ with $w=br$. Conversely each such r has unit norm, equal to 1 or 4 locally. At 3 every r works and every w solves the cubic. On each three-element factor multiplication of lines gives ternary addition because inversion sends r to its negative. Thus
$$
Z_n\simeq K_n^{\rm comp}[3],\qquad
\boxed{V_n=+1\iff K_n^{\rm comp}[3]\text{ admits an }\mathbb F_9\text{ action}.}
$$
The action is on the entire 3-torsion space and need not extend to higher torsion. The chosen kernel depends on the encoding. The original kernel alone gives the companion criterion without reversal precisely when $R_n=+1$.

## Examples

At $2P$, $N=23\cdot4241$, $D=168$ and only 4241 is eligible. The twist gives $H=3\cdot7\cdot19\cdot1259\cdot3511$. Thus $M=172038466900293$, $b=99360887724337$, with $3^6=729$ solutions. Pair the axes $(4241,3),(7,19),(1259,3511)$ and rotate each by $(x,y)\mapsto(-y,x)$ in ternary coordinates. At $12P$, $R_{12}=-1$ and the [verified original sign](../../code/verify/pr93_orbit/verify_12p_reflection.py) is negative, so the companion admits the action. This does not identify its dimension with that of the plain reflection.

The [verifier](../../code/verify/pr93_orbit/verify_companion_cubic.py) checks the dyadic calculation and transfer through 12, the full 2P count, the exceptional residue and local sign cases, and small local group laws. It does not compute the full companion modulus at 12.
