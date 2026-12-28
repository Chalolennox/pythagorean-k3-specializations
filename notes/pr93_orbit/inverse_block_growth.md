# Growth of the inverse reciprocity matrix on the first branch

PR #93. AI-assisted with ChatGPT. Proof and [exact verifier](../../code/verify/pr93_orbit/verify_inverse_block_growth.py) supplied, independent review pending.

## Rows, columns and admissible sizes

Take $t=t_n=u/v=1-x(nP)$ on $J:y^2=x^3-2x^2+2x$ with $P=(1,1)$. Set
$$
F(t)=t^6-30t^4-24t^2-1,\qquad F_n=v^6F(t),\qquad
N=|F_n|,\quad D=2uv(v^2-u^2).
$$
Use the [cross-prime sextic map](reflected_sign_rank.md). Among the distinct primes $p\equiv3\bmod4$ dividing N, put those with $(D/p)=1$ in $I_n$ and those with $(D/p)=-1$ in $J_n$. These sets label the original and reflected inert axes respectively. The full matrix
$$
C_n=((q/p))_{p\in I_n,\ q\in J_n}
$$
has shape $r_n\times c_n=(|I_n|,|J_n|)$. It need not be square. Its reverse is $-C_n^t$ by reciprocity. Shared eligible primes $1\bmod4$ form a separate summand of dimension $s_n$. The two full cubic dimensions are $s_n+r_n,s_n+c_n$.

If a nonempty square block of size d satisfies $CC^t=-I$ over $\mathbb F_3$, its diagonal gives $d=-1\bmod3$ since every entry is $\pm1$. Taking determinants gives $d$ even. Thus
$$
d=2\bmod6,\qquad d=2,8,14,20,\ldots
$$
are necessary sizes. This does not assert existence for each size. Even a full invertible inert block would still leave the parity of $s_n$.

## Unbounded total size on every progression

For every positive-step arithmetic progression of indices, every fixed nonempty open arc of the real driver, and every integer $K\ge1$, infinitely many indices on that progression visit the arc and have at least K distinct primes $3\bmod4$ at **odd depth** in N. In particular $r_n+c_n$ is unbounded on every progression. These are all actual axes, each on precisely one side.

**Proof.** First fix index parity by taking a subprogression. By the [orbit charts](uncorrected_cubics.md), $F_n=(-1)^n\bmod4$ and N is prime to 6. Hence
$$
\chi_4(N)=(-1)^n\operatorname{sgn}F(t_n).
$$
Start at any index m on the progression. Retain every inert prime divisor of $N_m$ with its exact valuation e and its orientation. This costs only finitely many congruences on the index. Indeed the denominator is a unit there. Return to $mP$ modulo $p^{e+1}$ in the good reduction group, so $t_n=t_m\bmod p^{e+1}$. This fixes $v_p(F_n)=e$ and the character of $D=v^4\,2t_n(1-t_n^2)$ modulo p. The common return indices contain a progression through m.

The real curve is connected and P has infinite order. Every such progression visits both signs of F infinitely often by irrational rotation. For instance $F(-2)<0<F(-6)$ and both parameters occur on open real arcs. Take a larger index on the return progression with opposite sextic sign. The old inert contributions to $\chi_4(N)$ are unchanged and the total has changed sign. Therefore at least one new prime $3\bmod4$ occurs to odd depth. Repeat and then take returns preserving all selected primes on the requested final arc. This proves the claim.

The induction can retain the entire earlier matrix as a submatrix at every step. With odd indices one may alternate between small neighbourhoods of $-2$ and $-6$ throughout. On both neighbourhoods $d(\pm t)>0$ since $|B/A|$ stays small. Hence [both same-parameter transfers](reflected_sign_rank.md) $R(t),R(-t)$ are positive throughout this chain. This does not prescribe the cross sign $W(t)V(-t)$.

For scale, the [driver determinant estimates](driver_determinants.md) give $v_n=B_n^2$ and $|u_n|=\Delta(1,n)=B_{n-1}B_{n+1}$ for $n>1$. Thus $\log N=O(n^2)$. With $k=r_n+c_n$ we have $k!\le N$, giving $k=O(n^2/\log n)$ for large n. This upper bound is not a prediction of typical growth.

## The first two allowed sizes occur as nested blocks

The following are two selected sets, in order.
$$
\begin{aligned}
I_*={}&(35083,44867,2725691,5227,2131,32939,111227,48539),\\
J_*={}&(128659,159671,1316743,1835131,2445463,869371,3482251,2733331).
\end{aligned}
$$
At $n_0=34565147731770439131$ only the first two rows and columns 1 and 4 are present among these 16 primes. They give
$$
C_2=\begin{pmatrix}-1&-1\\1&-1\end{pmatrix},\qquad C_2C_2^t=2I.
$$
These four directions persist on $n=n_0\bmod46670626649771166418$. On the following subprogression all sixteen primes occur with the required orientations.

```
start = 9930089634549070832533263698675588678900024343255189005509198770986952563530599
step  = 10612553131111387257815534385261354588689475909394285938761017837442683536488850
```

For $C_8=((q/p))_{I_*,J_*}$, the [verifier](../../code/verify/pr93_orbit/verify_inverse_block_growth.py) checks
$$
C_8C_8^t=8I\text{ over }\mathbb Z,\qquad C_8^{-1}=-C_8^t\text{ over }\mathbb F_3.
$$
This is a Hadamard matrix. Pairing the eight source axes and transporting the action gives four field lines on each selected space, or $3^8=6561$ solutions on each side with inverse transfers. These maps restrict the input and project the output to the selected axes. Retaining the smaller array of entries does not make its two-coordinate space invariant under the larger map.

The verifier uses the existing local tables. Each witness $(p,r,h)$ is checked by $rP=O\bmod p$, the sextic and eligibility at $hP$, and compatibility of $n=h\bmod r$. A further subprogression preserves all 16 primes and forces another 46 distinct original inert axes. Thus $r_n\ge54,c_n\ge8$ there. In particular any square inverse block covering **all** inert axes on that subprogression would have to reach at least size 56. The unbounded-total proof applies on this subprogression too.

Run `python code/verify/pr93_orbit/verify_inverse_block_growth.py` with assertions enabled. The growth proof does not give unboundedness of the smaller side, unbounded reversible block sizes or whole-space rotations infinitely often.
