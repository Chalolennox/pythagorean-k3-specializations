# Determinants on the actual driver

PR #93. AI-assisted with ChatGPT. Proof and [exact checks](../../code/verify/pr93_orbit/verify_driver_determinants.py) supplied, independent human review pending.

## Every bounded range occurs only finitely often

Let $J:y^2=x^3-2x^2+2x$, $P=(1,1)$, $T=(0,0)$ and $w_n=(u_n,v_n)$ the primitive pair with $v_n>0$ for $t_n=1-x(nP)$. Put $B_n=\sqrt{v_n}>0$. For $1\le m<n$,
$$
\boxed{\Delta(m,n)=|\det(w_m,w_n)|=B_{n-m}B_{n+m}.}
$$
Indeed [paper F.54–55](../../paper/paper.md) gives the reduced denominator $v_n=\psi_n(P)^2$ and Ward's identity for the cross difference. For the branch $nP+T$, translation sends $x$ to $2/x$. Its primitive column is $(-u_n-v_n,v_n-u_n)$ since $u_n,v_n$ have opposite parities and $x(nP)>0$. Thus the absolute determinant on that branch is exactly $2\Delta(m,n)$.

The denominator estimate of [Everest and Shparlinski, Lemma 2.1](https://arxiv.org/pdf/math/0404129#page=4) applies since $P$ has infinite order. Their full denominator is $B_n^2$. Writing $c>0$ for the leading coefficient of $\log B_n$, it gives
$$
\log B_n=c n^2+O(n),\qquad
\log\Delta(m,n)=2c(n^2+m^2)+O(n).
$$
This is uniform for $1\le m<n$. Thus the determinant tends to infinity as the larger index grows, even if both indices are selected freely. In particular only finitely many pairs can have determinant below any fixed bound. This concerns reduced columns on a single branch.

The example $3743$ from [fixed determinant returns](fixed_determinant_returns.md) is impossible even once. Reduction at 19 has first denominator hit 11, so $19\mid B_j$ implies $11\mid j$ and $B_{11}\mid B_j$. Thus
$$
19\mid\Delta(m,n)\ \Longrightarrow\ 173735193013=B_{11}\mid\Delta(m,n).
$$
The first hit and exact integer are checked by rational addition. On the translated branch every determinant is even.

## How sparse must a divisibility chain be?

Recall $\gcd(B_i,B_j)=B_{\gcd(i,j)}$. For each prime $p$ and $e\ge1$, the points reducing to the identity to depth at least $e$ form a subgroup of the formal group. The criterion is $p^e\mid B_i$ since the formal parameter $-x/y$ has valuation $v_p(B_i)$ at a pole. Thus the corresponding indices form a subgroup of $\mathbb Z$, proving the assertion prime power by prime power. Equivalently at 2 one may use the explicit valuation in paper F.22.

Consecutive determinants are $B_{2n+1}$. Two successive ones are coprime. More generally for step $d$ the determinants for $(n,n+d)$ and $(n+d,n+2d)$ have gcd $B_d B_{\gcd(2n+d,2d)}$, bounded for fixed $d$.

Suppose $m<n<k$ and $\Delta(m,n)\mid\Delta(n,k)$. This is necessary if $w_k=a w_n-b w_m$ with integer coefficients. Put $s=m+n$. Then $B_s\mid B_{k-n}B_{k+n}$. If neither index on the right is divisible by $s$, strong divisibility gives
$$
B_s\ \bigm|\ B_{\gcd(s,k-n)}B_{\gcd(s,k+n)}.
$$
Both gcds are at most $s/2$, so the logarithm of the product is at most $cs^2/2+O(s)$, less than $\log B_s$ for large $s$. Hence eventually $s\mid k-n$ or $s\mid k+n$. In the first case $k\ge m+2n$. In the second $k+n>s$ forces $k+n\ge2s$. In particular
$$
\boxed{k\ge n+2m,\qquad n+k\ge2(m+n).}
$$
The index sums therefore at least double at every sufficiently late step in an increasing divisibility chain.

**Sharpness.** Along $n,2n,4n$ the bound is attained. The determinants $\Delta(n,2n)=B_nB_{3n}$, $\Delta(2n,4n)=B_{2n}B_{6n}$ and $\Delta(n,4n)=B_{3n}B_{5n}$ have the required divisibilities. Both coefficients of $w_{4n}$ in the basis $w_n,w_{2n}$ are integers by Cramer's rule. The first three absolute determinants of the doubling chain are $3,3444,555768661249200$.

## The determinant does not by itself transport a field line

Write $F(t)=t^6-30t^4-24t^2-1$ and $N_n=|v_n^6 F(t_n)|$. On the original branch,
$$
\gcd(N_n,\Delta(n,2n))=1.
$$
Indeed a common prime $p$ is at least 5 and cannot divide $B_n$. It divides $B_{3n}$, so $nP$ reduces to a nonzero point of order 3. Its abscissa must be a common root of $F(1-x)$ and $g=3x^4-8x^3+12x^2-4$, the third division polynomial. Their resultant is $2^6\cdot19\cdot797\cdot7351$. At these three odd primes the only respective common roots are $18,219,4295$. At each, $x^3-2x^2+2x$ is a nonsquare. The [verifier](../../code/verify/pr93_orbit/verify_driver_determinants.py) checks all three exclusions. This rules out the [equal-residue transport](root_parameter_transport.md) along doubling. It does not exclude common primes reached at different sextic roots.

Conversely one can preserve inherited directions on a sparser growing chain. Given $m<n$, choose $k>n$ such that the primitive projective pair at $k$ agrees with that at $n$ modulo $\Delta(m,n)N_n$. Such $k$ exist on a progression. At each prime power in this modulus the parameter map $J(\mathbb Q_p)\to\mathbb P^1(\mathbb Q_p)$ is continuous including at poles. The prescribed residue neighbourhood of $nP$ contains a translate of an open formal subgroup of finite index by compactness. Take the common multiple of the finite periods. Then $\Delta(m,n)\mid\Delta(n,k)$ and also $\Delta(m,n)\mid\Delta(m,k)$, since $w_k$ is a unit multiple of $w_n$ locally. Thus the integer recurrence holds, and every old eligible axis transfers to $X_k$. This construction iterates. If starting at an odd $n$ with positive twist, one may retain odd indices and a positive-twist real neighbourhood at every step by density of the progression on the connected real circle. Then [the two signs agree](joint_square_counts.md). The parity of newly acquired eligible axes is still uncontrolled.

Run `python code/verify/pr93_orbit/verify_driver_determinants.py` with assertions enabled. The checks include all 1,128 pairs with indices through 48 on each branch. Neither determinant growth nor the inherited subspaces prove positive-sign infinitude.
