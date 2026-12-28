# The uncorrected companion and the two individual rotations

PR #93. AI-assisted with ChatGPT. Deductions from the transfer and real-density results, independent review pending. All densities below are natural densities on the original nP branch. The spaces encode signs, with no assertion of a canonical group attached to the auxiliary elliptic curves.

## The same complementary space on both sides

Use X and Z for the original and [actual companion](companion_cubic.md) cubic spaces at a fixed index. Write $G=\widetilde W$, $H=\widetilde V$ for the signs of the two [matched controls](../genuine_common_twist_transfer_square.md), so $H=RG$ where $R=WV$. In the notation of [lifted ternary addition](uncorrected_rotations.md), define
$$
B=V_1(-D)\oplus V_N(D)\oplus V_N(-D),\quad
Y=X\oplus B,\quad \widetilde Z=Z\oplus B.
$$
These are actual finite ternary spaces even at repeated prime powers. The last two summands of B are zero when N is squarefree. The reflected count gives $G=(-1)^{\dim Y}$. Hence
$$
(-1)^{\dim B}=WG=C,\qquad
(-1)^{\dim\widetilde Z}=VC=RG=H.
$$
Thus the uncorrected companion admits a full rotation exactly when $H=+1$. The common summand B represents the same correction for both controls. This construction uses the cubic encoding of the actual companion. It does not identify the companion with the plain reflection.

Whenever $R=+1$, the [split injection](vector_transfer.md) and retraction extend by the identity on B. The complement is unchanged. In particular, a whole rotation on Y can then be transferred to $\widetilde Z$. To descend from a positive uncorrected space to its corrected quotient by B requires even $\dim B$ for a compatible rotation to exist. If this holds, pair a basis of B and a basis of the quotient separately, or use [reverse transfer](reverse_transfer.md) with kernel B. If B is odd-dimensional, both corrected signs reverse relative to the corresponding controls.

At $3P$ the original and companion have dimensions 1 and 3. The twist-only primes are 3 and 31. The reflected line gives $\dim B=1$, so the two uncorrected dimensions are 2 and 4. At $7P$ the [verified dimensions](vector_transfer.md) are 2 and 6, and the [reflected count](uncorrected_cubics.md) gives $\dim B=3$. The uncorrected dimensions are 5 and 9. These illustrate the two directions of simultaneous reversal.

## Exact distribution

Let $F(t)=t^6-30t^4-24t^2-1$, and use d from the [nodal transfer](../full_circle_nodal_transfer.md). Let $a$ be the [Haar mass of $F>0$](../uncorrected_gap_two.md), $b$ the [Haar mass of $d<0$](../original_orbit_nodal_transfer_density.md), and $c=1-a-b$. The two arcs are disjoint. Indeed $F>0$ on the orbit implies $t<-\sqrt{30}$, where $|2t/(1-t^2)|<1$, so the input $144-6B(t)/A(t)$ exceeds 138 and d is positive. Here $A(t),B(t)$ denote the unit-circle functions.

Write $\epsilon=C_{p_*}$ for the exceptional local sign. Its negative set is contained in the even indices and has unconditional density
$$
\delta=\frac{2}{47965488}\left(1-\frac1{2\cdot767397888}\right).
$$
By the orbit transfer proof, the real distribution is Haar on each of the odd, even nonexceptional and even exceptional-sign subsets, using finite local approximations and the vanishing tail. Their masses are $1/2,1/2-\delta,\delta$. We have
$$
G=(-1)^n\operatorname{sgn}F,\qquad H=-\epsilon\operatorname{sgn}(Fd).
$$
The resulting signs in the three real regions are

| Index class | $F>0$ | $d<0$ | Remaining region |
|---|---|---|---|
| Odd | $--$ | $+-$ | $++$ |
| Even, $\epsilon=+1$ | $+-$ | $--$ | $-+$ |
| Even, $\epsilon=-1$ | $++$ | $-+$ | $--$ |

Multiplying by the class and region masses gives the exact column. **Observed** decimals are quadrature estimates only. No deduction uses a rounded value.

| $(G,H)$ | Exact density | Approximation |
|---|---|---:|
| $++$ | $c/2+\delta a$ | 0.359638950876 |
| $+-$ | $(a+b)/2-\delta a$ | 0.140361049124 |
| $-+$ | $c/2+\delta(b-c)$ | 0.359638915589 |
| $--$ | $(a+b)/2+\delta(c-b)$ | 0.140361084411 |

In particular the uncorrected companion admits an individual rotation with density $c+\delta(1-2c)$. On $R=+1$ the conditional density of two individual rotations is
$$
\frac{c/2+\delta a}{1/2+\delta(1-2b)}
\approx0.719277850989.
$$
The remaining agreement indices have no individual rotations. **Observed numerical inputs.** The approximations use $a\approx0.20386731291947445$ and $b\approx0.07685480232922639$ from real quadrature, without certified error bounds. These frequencies apply to the uncorrected spaces only.

For a direct infinitude argument, odd indices with $-3<t<-2$ give $++$ and odd indices with $-8<t<-7$ give $--$. Both intervals have positive real measure and recur on every fixed odd-index progression. In particular this applies to the progression $3621+8924j$ of the two prescribed planes in the rotation note. On the first interval, the given uncorrected original rotation extends to the full uncorrected companion while retaining the prescribed planes. No assertion about the parity of the remaining corrected dimensions follows.
