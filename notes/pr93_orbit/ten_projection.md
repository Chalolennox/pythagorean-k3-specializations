# The unconditional nine-root descent at 10P

**Pointwise update:** The owner supplied the remaining factorization and [the full 10P transfer is now certified](ten_full_transfer.md). The formerly unresolved signs and matrix at this index are settled; this note is retained as the historical conditional argument.

PR #93. AI-assisted with ChatGPT. Proof and [integer verifier](../../code/verify/pr93_orbit/verify_ten_projection.py) supplied. This is a selected-original result. It does not determine the whole original root number.

Use the exact [uncorrected product model](uncorrected_tower.md) $U=X\oplus Y\oplus E_0$, with $X=\{z:z^3=Dz\bmod N\}$ and $Y=\{z:z^3=-Dz\bmod N\}$. At $10P$,
$$
 t=-5801645105015653917/178248417060236644,\quad
 N=547\cdot2557\cdot12323894684537\cdot Q,
$$
where Q is the [archived 94-digit composite](../../data/factorizations.json). The signed homogeneous sextic is positive, so $G_{10}=+1$ exactly and $\dim U$ is even. No assumption of squarefreeness is needed.

## Explicit projection without factoring Q

Take $p=547$, $q=12323894684537$ and $M=pq=6741170392441739$. Both p and q are eligible and occur to depth one. Put $H=N/M$. Since $\gcd(M,H)=1$, the CRT idempotent
$$
 e=6575906209616403 H\bmod N
$$
is 1 modulo M and 0 modulo H. Multiplication by e preserves the cubic and its ternary law: it is identity at the two specified primes and zero at the other local components. Thus
$$
 \pi_S:U\longrightarrow X_S=eX,\qquad(x,y,z)\longmapsto ex
$$
is a surjective ternary-linear projection with a section.

Two concrete basis roots modulo M are
$$
 A=1762316939888791,\quad B=6399011399557351 .
$$
Their local coordinates are $(211,0)$ and $(0,2910058282648)$, where the two nonzero ordinates square to D modulo their respective primes. The nine roots of $X_S$, as residues modulo N, are $e(aA+bB\bmod M)$ for $a,b\in\{-1,0,1\}$. Because the supports are disjoint, ordinary addition of the two labelled generators in this expression agrees with the ternary cubic operation. Rotate $(a,b)$ to $(-b,a)$.

The kernel of $\pi_S$ has even dimension since $\dim U$ is even and $\dim X_S=2$. Choose a basis of the kernel and pair successive basis vectors. Together with the displayed rotation on the image of the section this gives a whole $\mathbb F_9$ action on U descending to $X_S$. This proves existence independently of **every** factor of Q. The projector and target rotation are explicit; writing the chosen full kernel rotation in prime coordinates would require knowing those coordinates.

## Whole original criterion

For $\pi:U\to X$, the remaining parity is different. Write $Q=\prod_\ell\ell^{e_\ell}$, and let $a_Q$ count its distinct prime divisors at which D is a square. Then $W_{10}=(-1)^{a_Q}$ since the known original dimension is two. The integer Jacobi computation gives
$$
 (D/Q)=+1,\quad (-D/Q)=-1,\quad Q=3\bmod4 .
$$
Thus the number of ineligible Q-primes at odd depth is even. More explicitly,
$$
 a_Q\equiv \omega(Q)+\#\{\ell\mid Q:e_\ell\text{ even},\ (D/\ell)=-1\}\pmod2.
$$
In particular if Q is squarefree, the whole descent reduces to evenness of $\omega(Q)$. These formulas do not prove that parity; composite does not imply semiprime. A certificate of $a_Q$ even, by any method, would suffice without a full factorization. The positive uncorrected sign alone only gives even parity of the total original plus correction dimension.

Run `python code/verify/pr93_orbit/verify_ten_projection.py` with assertions enabled. The script uses trial division for the three known primes and verifies the product, compositeness witness, coprimality, nine exact roots, idempotent and Jacobi data using integers.
