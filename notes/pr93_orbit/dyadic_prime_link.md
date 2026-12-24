# A dyadic bit in two local factors of the root-sign correction

**Proof given, independent human review pending.** AI-assisted with ChatGPT (GPT-6). The finite reduction tables are checked by [complete enumeration](../../code/verify/pr93_orbit/verify_dyadic_prime_link.py). No global sign assumption is used.

Work at odd indices on the $nP$ branch with the [transfer notation](README.md). The coordinate difference and the arithmetic correction are

$$
D(n)=z(2nP)/2-n/5,\qquad C_n=W_n\widetilde W_n=V_n\widetilde V_n.
$$

Define $b(n)=(D(n)\bmod128)/64$. By the [valuation law](dyadic_corrections.md), $D(n)$ is a multiple of 64 and

$$
(-1)^{b(n)}=\chi_8(n)=(-1)^{(n^2-1)/8}.
$$

Indeed $b=0$ on $\pm1\bmod8$ and $b=1$ on $\pm3\bmod8$, including $D(\pm1)=0$. This uses the reference $n/5$. Replacing it by $13n$ complements this bit at odd indices.

## How a coordinate bit enters a local sign

At $p\equiv1\bmod4$, the prime cannot belong to the inert set $\mathcal I_n$. Its factor in $C_n$ is exactly $C_{p,n}=(-1)^{\mathbf1_{p\in\mathcal A_n}}$, regardless of the positive valuation. The eligibility test uses $t=1-x(nP)$ modulo $p$. If $nP$ reduces to infinity the homogeneous sextic is a unit by monicity. Otherwise, at a sextic zero the symbol is $(2t(1-t^2)/p)$, since the homogenizing factor is a fourth power.

If the order of $P$ modulo $p$ is $r=2^s u$ with $u$ odd, every eligible residue $a\bmod r$ imposes two simultaneous conditions, $n\equiv a\bmod 2^s$ and $n\equiv a\bmod u$. The first is determined by the dyadic coordinate at precision $s$. For a fixed odd class modulo four it is also determined by the normalized correction modulo $2^{s-2}$ when $s\ge2$, by the permutation law. The second is independent of any fixed power-of-two congruence by CRT. This explains both the coupling for some even orders and the absence of this coupling for the [five odd-period prime changes](correction_translation.md).

The verifier adds $P$ from the first multiple to $-P$ modulo each prime and checks the projective x-coordinate independently. The complete table follows.

| Prime | Order | Indices modulo order | $t$ | Eligibility symbol |
|---:|---:|---|---:|:---:|
| 1229 | $616=8\cdot77$ | 137, 479 | 39 | $+1$ |
| 1229 | 616 | 287, 329 | 176 | $-1$ |
| 9749 | $1624=8\cdot203$ | 83, 1541 | 1156 | $+1$ |

Thus the exact local formulas on odd indices are

$$
\begin{aligned}
C_{1229,n}=-1 &\iff b(n)=0\ \text{and}\ n\equiv\pm137\pmod{308},\\
C_{9749,n}=-1 &\iff b(n)=1\ \text{and}\ n\equiv\pm83\pmod{812}.
\end{aligned}
$$

For instance each lift of $137\bmod308$ to modulus 616 is either 137 or 445. The former has $b=0$, the latter $b=1$. The two negative local factors are mutually exclusive at a single index. The other primes in $C_n$ have no such common exclusion established here.

## Exact correlation at the two selected primes

Put $B_n=C_{1229,n}C_{9749,n}$ and $R_n^{*}=C_n B_n$. Average over odd indices. Among the $154$ residues with $b=0$ modulo 616, exactly two make $B=-1$. Among the $406$ residues with $b=1$ modulo 1624, exactly two make $B=-1$. The means and the signed coefficient follow from one common period of 17,864 indices.

$$
\mathbb E[B\mid b=0]=75/77,\qquad
\mathbb E[B\mid b=1]=201/203,\qquad
\mathbb E[B\chi_8]=\tfrac12(75/77-201/203)=-18/2233.
$$

The means are unchanged on restricting the real phase to any fixed positive-length interval, because each residue progression is equidistributed on the real circle. This is a coefficient for $B$. The full product $C=B R^*$ may have a different coefficient, or its limiting coefficient may fail to exist.

## Exact simultaneous switches at gap two

Take $n=4141+8932k$, $k\ge0$. The residues determining the two positions are

| $k$ | $n\bmod616$ | $(n+2)\bmod1624$ | $(b(n),b(n+2))$ | $(B_n,B_{n+2})$ |
|---|---:|---:|---|---|
| even | 445 | 895 | $(1,0)$ | $(+1,+1)$ |
| odd | 137 | 83 | $(0,1)$ | $(-1,-1)$ |

The other prime is inactive at each position by the complete table. Both signs reverse together, with no shared contributing prime. Consequently

$$
(C_n,C_{n+2})=(-1)^k(R_n^*,R_{n+2}^*),\qquad
C_n C_{n+2}=R_n^* R_{n+2}^* .
$$

The local change is invisible in the horizontal product. This cancellation also holds in the same-index vertical product since both curves have the same $C$. On any open arc fixing both original controls, both parities of $k$ recur infinitely often. In particular, on the [two-positive-control arc](finite_patterns.md) the original signs equal the displayed correction pair. Eventual negativity would require $R_n^*=R_{n+2}^*=(-1)^{k+1}$ there for all sufficiently large $k$. The calculation does not determine that remaining pair.

For a finite check that $b$ alone cannot determine $C$, the [archived sample](../data/pr93_orbit_replay.txt) has $b(7)=b(9)=0$ but $C_7=-1$ and $C_9=+1$, with the primality premises described in the [index](README.md).
