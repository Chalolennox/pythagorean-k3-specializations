# Joint rotation and growth on the rational circle

PR #93. AI-assisted with ChatGPT. Proof and [finite checks](../../code/verify/pr93_orbit/verify_circle_joint_rotation.py) supplied, independent review pending. Height means $\max(|u|,v)$ for primitive $t=u/v$, $v>0$. Omit $t=\pm1$. The companion is the octic twist at the same parameter. These are auxiliary ternary spaces, and this note gives no density on the elliptic orbit.

## Which rotation?

Use $X$ from [circle readings](circle_readings.md), with the 2 and 3 parts removed from the sextic modulus. Write $a=\dim_{\mathbb F_3}X$. Extend the [joint counting model](joint_square_counts.md) to all these parameters by setting
$$
T=\{q\text{ prime}:q\equiv3\bmod4,\ v_q(d)\text{ odd}\},\qquad
h=|T|,\quad B_T=\mathbb F_3^T,\quad Z=X\oplus B_T.
$$
This includes negative valuations and the prime 3. Treat coordinates as distinct copies even at an exceptional overlap. Here $d=s^3+4As-8B$, $s=144-6B/A$, $A=(1-t^2)/(1+t^2)$ and $B=2t/(1+t^2)$. A rotation is a ternary linear operator with square $-I$, giving multiplication by $i$ over $\mathbb F_9$.

* A rotation on $X\oplus Z$ exists exactly for even $h$. For the two copies of $X$ take $(x,y)\mapsto(-y,x)$ and pair the remaining $h$ axes. This works for odd $a$ too.
* A rotation preserving each summand exists exactly for even $a$ and even $h$. Use the same action on the two copies of $X$, so inclusion and projection intertwine. Necessity follows by restricting the field action to each summand.
* If both individual dimensions are odd, any rotation must mix the two spaces. One mixed pair suffices, by leaving a single line in each after internal pairing.

The [joint square-count theorem](joint_square_counts.md) gives positive lower density for each of these four rows, in charts where the local prefactors agree with the counting model. Thus there are infinitely many separate compatible actions with arbitrarily large dimensions. These examples illustrate the distinction.

| $t$ | $a$ | $a+h$ | $2a+h$ | Combined action | Separate actions |
|---:|---:|---:|---:|:---:|:---:|
| $3/50$ | 2 | 4 | 6 | yes | yes |
| $-3/50$ | 1 | 5 | 6 | yes | no |
| $3/8$ | 2 | 5 | 7 | no | no |
| $-3/8$ | 1 | 6 | 7 | no | no |

## Exact joint law of the two parity tests

Let $W,V$ denote the root numbers and $R=WV$. On the whole circle the raw test $S=(-1)^h$ and $R$ need separate treatment. Let $d_2=2^{-v_2(d)}d$ be the signed odd unit, $\eta=\chi_4(d_2)$ with $\chi_4$ the odd character modulo 4. By prime factorization and [nodal transfer](../full_circle_nodal_transfer.md),
$$
S=\operatorname{sgn}(d)\eta,\qquad
R=\operatorname{sgn}(d)C_2C_3C_P,\qquad P=767397887.
$$
To represent both actual signs on the entire circle one can adjoin a single axis to $X$ when the original local prefactor $W(-1)^a$ is negative. Call this space $\widehat X$. Set $\widehat Z=\widehat X\oplus B_T\oplus\mathbb F_3^{[SR=-1]}$. The two dimension parities now encode $W,V$ exactly. This is one explicit convention for local sign corrections. The corrected combined test is $R=1$ and the corrected separate test is $W=V=1$.

Here is the calculation of the discrepancy. For $j=0,2,4,6\bmod8$ the [local formulas](../full_circle_nodal_transfer_density.md) give the following rows.

| Chart | $\eta$ | $C_2$ | Conditional mean of $\eta C_2$ |
|:---|:---:|:---:|---:|
| $j=t$ even | $+,-,+,-$ | $+,+,-,-$ | 0 |
| $j=1/t$ even | $-,+,-,+$ | $-,+,-,+$ | 1 |

Indeed $d/64$ is congruent to $1-j$ or $-1-j$ modulo 8 respectively. On the remaining unit chart write $A=2^k a_2$ with $k\ge2$ and $a_2$ odd. Then $\eta=\chi_4(-3B/a_2)$ changes sign under reflection, while $C_2$ depends only on $k,a_2$ and is unchanged. Thus $\eta$ and $\eta C_2$ have zero conditional mean there. Each chart has mass $1/3$. Independence of local and real conditions and the means of the other factors are proved in the linked density note. With $\gamma$ the height mass where $d<0$ and $\delta=(1-1/(2(P+1)))/(P+1)$ we obtain
$$
\mathbb E S=0,\qquad
\mu=\mathbb E R=\frac7{108}(1-2\gamma)(1-2\delta),\qquad
\nu=\mathbb E(SR)=\frac7{36}(1-2\delta).
$$
For signs $e,f$ the limiting density of $S=e,R=f$ is $(1+f\mu+ef\nu)/4$.

| Combined rotation tests | Corrected yes | Corrected no |
|:---|---:|---:|
| Raw yes | 31.415372% | 18.584628% |
| Raw no | 21.693150% | 28.306850% |

Hence the combined rotation rate is exactly $1/2$ for the raw count and approximately $53.10852236\%$ for the corrected spaces. These are agreement rates of the two individual parities. Neither gives the density of simultaneous positive root numbers.

## Joint dimension growth and correlation

For uniform primitive pairs of height at most $H$, write $L=\log\log H$. We claim
$$
\frac{(a,h,a+h,2a+h)}{L}
\ \longrightarrow\ (1/2,3/2,2,5/2)
\quad\text{in probability},
$$
and
$$
\frac1L\operatorname{Cov}\begin{pmatrix}a\\a+h\end{pmatrix}
\longrightarrow
\begin{pmatrix}1/2&1/2\\1/2&2\end{pmatrix}.
$$
In particular the dimension correlation tends to $1/2$. The same limits hold for the corrected dimensions since the corrections are uniformly bounded. The growth in probability passes to every positive-lower-density subset, including the four separate parity classes. We make no conditional covariance claim.

**Prime supports.** Write $d=64G(t)/((t^2-1)^3(1+t^2))$ with $G$ the [displayed octic](../full_circle_nodal_transfer.md). The verifier checks the identity, irreducibility modulo 43, $G(-1)=-54$, $G(1)=54$, $G(0)<0$, and the nonzero resultants with the sextic and $1+t^2$. The octic field has a real embedding, so it does not contain $i$. For $p\equiv3\bmod4$ the hypotenuse factor cannot vanish on a primitive pair. Outside a fixed finite set of primes the transfer support therefore consists of odd-depth hits on the two lines $u=\pm v$ and the homogeneous octic. They are mutually disjoint at each such prime and disjoint from the original sextic roots there.

Let $a_p$ count eligible original roots modulo $p$, and $b_p$ count the transfer roots ignoring depth, zero for $p\equiv1\bmod4$. The respective means over primes are $1/2$ and $3/2$. For the first see [circle readings](circle_readings.md). Each line contributes $1/2$. For the octic, the mean number of roots over all primes is one by irreducibility, Chebotarev and the fixed-point count on embeddings. The compositum of the octic field with $\mathbb Q(i)$ has degree 16 and also has mean one degree-one prime. Away from finitely many primes, its degree-one prime count is twice the octic root count for $p\equiv1\bmod4$ and zero otherwise. Thus the octic contributes $1/2$ on primes $3\bmod4$, averaged over all primes. This uses [Chebotarev, Theorem 28.9 and Remark 28.12](https://math.mit.edu/classes/18.785/2021fa/LectureNotes28.pdf#page=6).

**Moment calculation.** Truncate at $Y=H^{1/6}$, omitting fixed bad primes. For either root set of size $r_p$ the probability of a hit is $r_p/(p+1)+O(\log H/H)$. At depth at least two the main term is $r_p/(p(p+1))$ by simple lifting. For two distinct primes and either depth choice the probabilities have product main term with the same absolute error. To verify uniformity, for a single specified slope class modulo $m=p^e$ or $p^e q^f$ with $e,f\in\{1,2\}$, require $v$ coprime to $m$. Insert Möbius inversion for primitivity. Only divisors $j$ coprime to $m$ remain. After division by $j$, count $v$ coprime to $m$ by inclusion-exclusion and $u$ in one residue class. The count is
$$
\sum_{\substack{j\le H\\(j,m)=1}}\mu_{\rm Mob}(j)
\left(\frac{2H^2\varphi(m)}{j^2m^2}+O(H/j+1)\right).
$$
Normalize by the primitive count $2H^2/\zeta(2)+O(H\log H)$ and extend the main sum to infinity. This gives the claimed local probabilities after summing boundedly many root classes. Omitting the two excluded rational slopes has negligible effect.

For the depth-one hit counts (including deeper hits), partial summation gives expectations $(1/2+o(1))L$ and $(3/2+o(1))L$. Variances have the same leading terms since squared local probabilities sum to $O(1)$ and the accumulated off-diagonal error is $O(Y^2\log H/H)$. The covariance of the two counts is $O(1)$ since at a common prime the events are disjoint and the products of their probabilities are summable. The number of hits of depth at least two below $Y$ has bounded second moment by the same product estimates and convergence of $\sum p^{-2}$. Above $Y$ the number of distinct prime divisors is uniformly bounded by the polynomial height bounds. Restoring actual odd valuations, large primes and finite exceptions therefore changes each count by a quantity bounded in second moment. Cauchy-Schwarz makes the resulting covariance errors $o(L)$. This proves the displayed limits by linearity and Chebyshev. The dimension correlation concerns the auxiliary spaces and does not give a sign correlation.

Run `python code/verify/pr93_orbit/verify_circle_joint_rotation.py` with assertions enabled. The finite checks cover algebraic identities, dyadic formulas on a bounded sample and the four examples. The limiting claims follow from the proof.
