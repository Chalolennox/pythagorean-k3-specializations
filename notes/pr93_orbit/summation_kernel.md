# Summation kernels inside the original cubic space

PR #93. AI-assisted with ChatGPT. Proof given, independent human review pending. See the [exact verifier](../../code/verify/pr93_orbit/verify_summation_kernel.py).

**Result.** On two explicit infinite progressions the original cubic space contains 26 disjoint copies of the nine-element addition law from $6P$ and $7P$. Summing their decoded values gives exactly $9^{25}$ actual cubic roots per output on the selected support. On one progression there is also an eligible prime where all three marked readings vanish. This gives an obstruction to exhausting the space by the marked pairs. The parity of the other primes remains open.

## Arithmetic coordinates

Use $P=(1,1)$ on $J:y^2=x^3-2x^2+2x$, $t=1-x(nP)=u/v$ in lowest terms, and
$$
N=|u^6-30u^4v^2-24u^2v^4-v^6|,\qquad D=2uv(v^2-u^2).
$$
On this branch $N$ is prime to 6. In the [original space](norm_parity_cubic.md)
$$
X_n=\{w\bmod N:w^3\equiv Dw\bmod N\}
$$
each eligible prime $p\mid N$ with $(D/p)=1$ contributes a ternary line. The roots are simple and lift uniquely at every exponent. We use [ternary addition and the three marked readings](f9_orbit_values.md) $A,B,C$ throughout. Local restriction to a set of primes means retaining those coordinates and putting zero everywhere else by CRT.

First take the [horizontal section](horizontal_vectors.md) $s(r+si)=rA\oplus sB$, where $\mathbb F_9=\mathbb F_3[i]$, $i^2=-1$. Locally orient each nonzero row by its first nonzero entry. The four possible nonzero rows are
$$
(1,0),\quad (1,1),\quad (1,-1),\quad (0,1).
$$
At a prime with $A=B=0$, use the following fixed extension of the marking. Replace $(A,B)$ there by $(C,0)$ if $p\equiv3\bmod4$ and by $(0,C)$ if $p\equiv1\bmod4$. Call the resulting vectors $A',B'$ and the section $s'$. This choice distinguishes the two witnesses below. It does not change any nonzero row or the source spaces at 6 and 7. A row with $A=B=C=0$ stays zero.

## Exact criterion for pairing

For either marking, a pair works precisely when its two rows are nonzero and distinct after normalization. Indeed its two by two matrix over $\mathbb F_3$ must be invertible. Suppose there are $v_0$ nonzero rows, the largest type has size $b$ (zero for an empty list), and there are $z_0$ zero rows. The maximum number of disjoint working pairs is
$$
m_{\max}=\min(\lfloor v_0/2\rfloor,v_0-b).
$$
Each pair needs two rows and at least one outside the largest type. If one type exceeds half, pair all others with this type. Otherwise discard one row from a largest type for an odd total, order by type in contiguous blocks and match the first half to the second half in order. No block is longer than half the retained total. This attains the bound.

Thus the minimum number left over is $z_0+\max(v_0\bmod2,2b-v_0)$. This criterion concerns disjoint pairs decoded by these readings. An abstract rotation on the whole space only requires even total dimension.

## The summation map

For any $m\ge1$ disjoint working pairs let $e_j$ be $s'$ restricted to pair $j$, and let $q_j$ read the two coordinates of a root and invert that pair's matrix. Then $q_je_k=\delta_{jk}I$ and $q_js'=I$. On the subspace $U_m$ supported on the pairs, the $e_j$ identify $U_m$ with $\mathbb F_9^m$. Define the ternary linear map
$$
S_m:X_n\longrightarrow\mathbb F_9,\qquad S_m(w)=\sum_{j=1}^m q_j(w).
$$
On $U_m$ it is field-linear for the transported action. In particular
$$
K_m=\ker(S_m|_{U_m})
=\bigoplus_{j=2}^m (e_j-e_1)(\mathbb F_9)
\cong\mathbb F_9^{m-1}.
$$
Indeed the first decoded coordinate is the negative sum of the other coordinates, which are arbitrary. For a fixed output $a$ the roots on this support are $e_1(a)\oplus K_m$. At $m=2$ the 81 ordered inputs are distinct cubic roots here and each of the nine outputs has nine preimages. Each new independent pair adds exactly one field line to the previous kernel. This iterates inside one $X_n$ and does not assume an addition law between orbit indices.

If $T_m$ is supported on all remaining eligible primes, then
$$
\ker S_m=K_m\oplus T_m,\qquad S_ms'=mI.
$$
In particular for $m=26$, $-S_m$ is a left inverse of $s'$ and
$$
X_n=s'(\mathbb F_9)\oplus K_{26}\oplus T_{26}.
$$
For $3\mid m$ the diagonal section instead maps to zero. The kernel formula still holds and $e_1$ is always a section of $S_m$.

## Two simultaneous progressions

Impose $n\equiv r\bmod q$ for every tuple $(p,q,r,t_p)$ in ROWS of the [48-period verifier](../../code/verify/pr93_orbit/verify_whole_action_returns.py) and the following four rows.

| $p$ | $q=\operatorname{ord}_p(P)$ | $r$ | $t_p$ |
|---:|---:|---:|---:|
|307|163|3|132|
|1483|761|50|846|
|2131|1031|388|1690|
|823|426|215|816|

Finally choose either $n\equiv5$ or $n\equiv3023\bmod3348$. The verifier computes both CRT solutions and the common step. It checks the orders by repeated addition through the first occurrence of $-P$, and checks each local parameter and eligibility. Every resulting progression meets $t<-1$ infinitely often since $J(\mathbb R)$ is a connected circle and $P$ has infinite order.

The 52 prescribed primes give counts $(13,17,13,7)$ for the four original nonzero types in the order above. Sort within each type by increasing prime and pair slot $j$ with $j+25$ for $1\le j\le25$. These pairs already work with $A,B$ alone. The other two primes, 823 and 61681, give the 26th pair after the extension by $C$.

For clarity, with $\gamma=2t_p(1-t_p^2)$ and $w^2=1-t_p\bmod p$, the third reading uses $1+(3/w)Z$ in the local algebra $Z^2=-\gamma/3$. Raise this unit projectively to $(p-(-\gamma/3\mid p))/3$, using the Legendre symbol. For the resulting line $1+rZ$ the normalized reading is $(\gamma/3)r$. Changing the sign of $w$ negates it. The following are the exact witnesses for zero rows of the original pair.

| $p$ | $q$ | $n\bmod q$ | $t_p$ | $w$ | $A/v^2$ | $B/v^2$ | $C/v^2$ for the listed $w$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
|823|426|215|816|255|0|0|669|
|61681|15413|15349|20322|321|0|0|33531|
|6653|3348|3023|3572|1485|0|0|0|

At residue 5 modulo 3348 the prime 6653 is ineligible. At residue 3023 its axis is present and invisible to all three readings. In particular **any** disjoint pairing using the extended rows leaves at least this axis behind on that progression, regardless of the other primes. On the selected 52 axes augmented only by the possible 6653 axis, the kernel sizes are exactly $9^{25}$ and $3\cdot9^{25}$ respectively. These counts refer to roots supported on the specified primes. Unspecified support can vary between progressions.

Finally $W_n=(-1)^{\dim_{\mathbb F_3} T_{26}}$ on both progressions. The construction proves even growth of the paired part and isolates a genuine extra ternary line. It neither forces opposite global signs nor excludes a different pairing involving that line.

Run `python code/verify/pr93_orbit/verify_summation_kernel.py` from the repository root with assertions enabled. The verifier checks both signs of each square root, every pair matrix, all sums of two labels, and the 50 ternary basis columns of the selected kernel.
