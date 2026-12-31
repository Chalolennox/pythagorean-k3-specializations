# Reflection from outside into the driver

PR #93. AI-assisted with ChatGPT. Proof and [integer checks](../../code/verify/pr93_orbit/verify_reflection_into_driver.py) supplied, independent review pending.

Write $H(t)=(1-t)(1+t^2)$, $J:y^2=x^3-2x^2+2x$, $P=(1,1)$, $T=(0,0)$ and $t_n=1-x(nP)$. Reflection from a rational parameter $s$ into the rational driver requires precisely $H(-s)=(1+s)(1+s^2)$ to be a rational square. To identify a specific branch we exhibit the multiple explicitly. There is no requirement that $H(s)$ be square. For example, every $t_n<-1$ comes from $s=-t_n>1$ with $H(s)<0$.

Use the [circle cubic](circle_readings.md) with $N=|u^6-30u^4v^2-24u^2v^4-v^6|_{6'}$ and $D=2uv(v^2-u^2)$ for primitive $t=u/v$. Reflection fixes $N$ and negates $D$. At an eligible prime $p\equiv1\bmod4$ choose $i_p^2=-1$ and lift to the full prime power. Multiplication by $i_p$ is an isomorphism of the two local ternary lines, taking the two generators to opposite generators. At $p\equiv3\bmod4$ exactly one orientation has a line. Consequently the maximal subspace transportable by invertible maps at the same primes is the direct sum over the common eligible primes $p\equiv1\bmod4$. For an even number of selected common axes choose a rotation on their span and conjugate it by this map. Multiplication by $i_p$ goes *between* cubics. It does not itself give a field action on one ternary axis.

## An explicit field line entering the original branch infinitely often

The old [seed](root_parameter_transport.md) $-7/6$ has residues 2 at 19 and 163 at 197. Modulo 19 both $H(2)=14$ and $H(-2)=15$ (as residues) are nonsquares. Thus neither orientation of the old determinant class can hit the driver. At 197, $H(163)=110\bmod197$ is a nonsquare, but the reflected residue 34 occurs at $33P$.

Keep the 197 direction and replace 19. A new rational seed is
$$
c=6664/43341,\qquad N(c)=197\cdot20873\cdot2553511248073562429309.
$$
At both $c$ and $-c$ exactly 197 and 20873 are eligible. The entire space $X(c)$ has nine roots. Neither sign of $c$ itself is on the driver since $v_3(H(\pm c))=-3$. The following are certified return data. Here $rP=O$ modulo $p$.

| $p$ | $c\bmod p$ | $r$ | $h$ | $hP\bmod p$ | $\sqrt{D(c)}$ | $i_p$ |
|---:|---:|---:|---:|---:|---:|---:|
| 197 | 163 | 92 | 33 | $(164,49)$ | 79 | 14 |
| 20873 | 10565 | 5171 | 1749 | $(10566,17564)$ | 87 | 3425 |

For every $n=436113+475732j$, $j\ge0$, the two congruences $n=h\bmod r$ hold. Thus $s_n=-t_n$ agrees with $c$ at both primes. Moreover $H(s_n)$ is nonsquare modulo 197, so $s_n$ is outside the driver for **every** such index. Reflection sends it exactly into the original branch.

Write $X(t;S)$ for the subspace supported on $S=\{197,20873\}$. We obtain
$$
X(c)\ \xrightarrow{\ \sim\ }\ X(s_n;S)\
\xrightarrow{\ \sim\ }\ X(t_n;S)\ \subseteq\ X(t_n).
$$
For the first arrow use the [local scaling](root_parameter_transport.md) by $(v_n/43341)^2$ modulo each prime, then lift uniquely. For the second use the reflected map above. Equivalently send a seed root $z$ to $i_p(v_n/43341)^2z\bmod p$, lift to the actual depth and put zero elsewhere. In local coordinates $z=(79a,87b)$ with $a,b\in\mathbb F_3$ the rotation $(a,b)\mapsto(-b,a)$ transports all nine roots. The congruence lift from $c$ to $s_n$ and the exact reflection from $s_n$ to $t_n$ are distinct steps.

The indices are odd. By [orbit transfer](../original_orbit_nodal_transfer_density.md) and [joint square counts](joint_square_counts.md), on the real interval $-2<t_n<-3/2$ the two signs agree and the extra companion dimension is even. Indeed $|B/A|<12/5$ there, so the twist multiplier is positive. The progression visits the interval infinitely often by irrational rotation on the connected real curve. On these visits the transported rotation extends to the selected plane plus the entire extra companion summand. The [integer recurrence construction](driver_determinants.md) can also be iterated inside this progression and interval by intersecting the return conditions with $k\equiv n\bmod475732$.

The remaining requirement for separate whole actions on those visits is precisely even dimension of $X(t_n)/X(t_n;S)$. We have no parity bound on that quotient. In particular the whole seed is transported, but there may be additional roots at both $s_n$ and $t_n$.

## Exact whole spaces with changed support on the translated branch

Set $t=1-x(7P+T)=1351283519/1591132321$. Then
$$
H(t)=(32329270637102/63468677152369)^2,\qquad H(-t)\notin\mathbb Q^{\times2}
$$
by the odd unit at 2 for the latter. The eligible sets after removing the 2 and 3 parts are
$$
S(-t)=\{23,138886167672809043791\},\qquad
S(t)=\{238858259,210834378622780780591\}.
$$
Both original cubic spaces have exactly nine roots. The parameter reflects directly onto the translated branch. The common support is empty. One may identify their two ordered bases by choice, but no nonzero direction transfers at its own prime. This example concerns the raw cubic spaces only, without an assertion about the translated branch's local root-number prefactors.

Run `python code/verify/pr93_orbit/verify_reflection_into_driver.py` with assertions enabled. The verifier uses only the standard library and proves the large prime checks by full-order certificates.
