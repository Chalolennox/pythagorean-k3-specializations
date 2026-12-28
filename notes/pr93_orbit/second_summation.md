# A second summation on the original orbit and a complete family of order readings

PR #93. AI-assisted with ChatGPT. Proof given, independent human review pending. See the [exact verifier](../../code/verify/pr93_orbit/verify_second_summation.py).

**Results.** Two fixed additional readings give 13 simultaneous field lines entirely on axes missed by the three earlier readings. These coexist with the [previous 26 lines](summation_kernel.md) on explicit infinite progressions. More generally every original cubic root is the reading of a single member of a one-parameter family. This establishes completeness of the varying family and leaves the parity of its dimension open.

## One integer parameter reaches every root

Use the original branch $t=u/v=1-x(nP)$, with $P=(1,1)$ on $y^2=x^3-2x^2+2x$, $a^2=v-u$, $b^2=v$, $c^2=u^2+v^2$, and
$$
F(t)=t^6-30t^4-24t^2-1,\qquad N=|v^6 F(t)|,\qquad D=2uv(v^2-u^2).
$$
Let $X_n$ be the ternary space of solutions of $x^3=Dx\bmod N$. Use the [marked vectors](f9_orbit_values.md) $A,B,C$. Denote by $I_n$ the coordinate subspace supported at eligible primes where all three vanish. Here eligibility means $p\mid N$ and $(D/p)=1$. Each eligible prime contributes one axis regardless of its valuation. Both marked quadratic orders are imaginary on $t<-1$. The local formulas below work on the whole original branch.

In the second algebra $s_2^2=-6u(v+u)$ use
$$
g(k)=v+k s_2,\qquad G(k)=v^2+6k^2u(v+u).
$$
For $k\bmod N$ with $\gcd(G(k),N)=1$, write $C(k)$ for its [cubic reading](order_pair_rotation.md), so $C(1)=C$. This notation denotes vectors at fixed index $n$, separate from the root-number correction.

**Theorem.** As $k$ varies over these admissible residues,
$$
\{C(k)\}=X_n.
$$
In particular the subfamily vanishing outside the invisible axes has image exactly $I_n$.

**Proof.** At an eligible prime put $w=a/b$, $\gamma=2t(1-t^2)=D/v^4$ and $Z^2=-\gamma/3$. Locally $Z=(ab/3)s_2/v^2$, so $g(k)/v=1+(3k/w)Z$. The coefficient runs over the entire residue field. The projective unit group is cyclic of order
$$
h=p-\left(\frac{-\gamma/3}{p}\right)=p-\left(\frac{-3}{p}\right).
$$
Indeed it is the multiplicative group of the quadratic residue algebra modulo scalars, either a split torus or the quotient of the quadratic field's units by ground-field units. Here $p\ge5$ and $6\mid h$. Raising to $h/3$ gives each of its three cubic classes $h/3$ times. A resulting class $1+rZ$ reads as $(\gamma/3)r$ in units of $v^2$. These three outputs are the simple cubic roots at $p$.

The affine chart with unit norm omits exactly the projective unit $[Z]$. Its order is two, so its output is zero. Consequently the exact numbers of admissible slopes modulo $p$ for zero and for the two nonzero roots are respectively
$$
h/3-1,\qquad h/3,\qquad h/3.
$$
All three are positive. Choose the local slope for each prescribed root, and take $k=0$ locally at every ineligible prime. The Chinese remainder theorem combines these choices into one integer. Lifting its residue to higher powers preserves admissibility and each root lifts uniquely by simplicity. This establishes the theorem, including $N=1$ by triviality.

**Pairing consequence.** For any list of $d$ invisible axes, group the first $2\lfloor d/2\rfloor$ in pairs. Prescribe two roots, one supported on the first member of each pair and one on the second, with all selected entries nonzero. The theorem gives two integers realizing them simultaneously across the list, one integer per root. Their restrictions give a field line on each pair. Thus the varying family realizes a maximal pairing, with at most one axis left over. This argument chooses slopes after specifying support. It supplies no independent reason why $d$ should be even.

An alternative intrinsic construction orders admissible residues by least nonnegative representative, keeps the readings in $I_n$ and retains each successive vector outside the preceding span. Completeness makes this a basis. Pairing consecutive basis vectors again leaves exactly $d\bmod2$ when $d=\dim I_n$. No efficiency claim is made.

## Two fixed readings for a simultaneous second summation

Instead of adapting the slopes to every new index, fix the following pair, chosen after comparing small coefficients. Subtraction uses the ternary group law.
$$
U=C(4)\ominus C(6),\qquad V=C(10)\ominus C(11).
$$
These four elements are admissible everywhere on the original branch. For each $k$, the only possible exceptional primes divide $\operatorname{Res}_t(F,1+6k^2t(1+t))$ since $v$ is a unit modulo $N$. The verifier certifies the following complete lists by multiplication and trial division.

| $k$ | Prime divisors of the resultant |
|---:|:---|
|4|3833, 10712028617|
|6|642163, 8426106907|
|10|617, 16493, 246359420221|
|11|23, 239, 5549017, 258162769|

At each prime the polynomial gcd is linear and its root makes at least one of $1-t,1+t^2$ a nonsquare. Both must be squares since they equal $(a/b)^2,(c/v)^2$. This excludes all exceptions.

The first pair has particularly simple normalized coordinates. The displayed $w$ specifies one choice of local square root. Reversing it negates both readings.

| $p$ | Order of $P$ | $n$ modulo order | $t$ | $w$ | $U/v^2$ | $V/v^2$ |
|---:|---:|---:|---:|---:|---:|---:|
|6653|3348|3023|3572|1485|3345|0|
|29387|14577|13190|15078|4579|0|3271|

All of $A,B,C$ vanish on both axes. The restrictions of $U,V$ identify their direct sum with the additive group of $\mathbb F_9$, taking $U$ to 1 and $V$ to $i$ where $i^2=-1$.

### Simultaneous witnesses

Retain all 52 primes and congruences of the first summation, including 823. These are the 48 rows in ROWS, three in EXTRA and the condition $n\equiv215\bmod426$ from the [first verifier](../../code/verify/pr93_orbit/verify_summation_kernel.py). Use the branch $n\equiv3023\bmod3348$ for 6653. Impose all rows of DATA in the [verifier](../../code/verify/pr93_orbit/verify_second_summation.py) except 421633. Each row specifies $(p,t,w,d,r)$ and imposes $n\equiv r\bmod d$. The verifier checks the exact orders by repeated addition, eligibility, the square roots and both choices of their signs. It gives the following disjoint pairs of previously invisible axes.

| First | Second | First | Second |
|---:|---:|---:|---:|
|6653|29387|42901|177211|
|88771|198349|180883|221077|
|219889|353767|303143|385897|
|398117|52691|24473|102667|
|52937|254827|61723|372523|
|82997|373207|329111|396919|
|382649|426331| | |

After normalizing each row by its first nonzero entry the counts for $(1,0),(1,1),(1,-1),(0,1)$ are $(7,6,6,7)$. The two rows of every pair are independent. On pair $j$ restrict $rU\oplus sV$ to obtain $e_j(r+si)$ and decode by the inverse matrix $q_j$. As in the first summation, on the selected space $H$,
$$
H\cong\mathbb F_9^{13},\qquad S=\sum_{j=1}^{13}q_j,\qquad
\ker(S|_H)=\bigoplus_{j=2}^{13}(e_j-e_1)(\mathbb F_9)\cong\mathbb F_9^{12}.
$$
The diagonal section splits $S$ since $13=1$ in characteristic three. Each output has exactly $9^{12}$ preimages on this support. The earlier 52 axes are disjoint from $H$. On their combined support the two summations together therefore have kernel $\mathbb F_9^{25}\oplus\mathbb F_9^{12}$ and output $\mathbb F_9^2$.

### An independent extra axis

Finally append either $n\equiv0$ or $87183\bmod105569$. This period is coprime to every preceding period. The verifier solves both combined systems and prints their common step and starts. Both progressions meet $t<-1$ infinitely often by density of the infinite-order rotation on the connected real circle.

At residue zero, $nP$ reduces to the identity at 421633, so $v=0\bmod421633$ and $N$ is a unit there. At residue 87183 the same prime is eligible with $t=89999$ and $w=\pm102139$. All five readings $A,B,C,U,V$ vanish there. The local slope 2 has unit norm and a nonzero reading there, so the varying family recovers this axis. The theorem permits taking that slope locally and zero everywhere else.

Writing $T_n$ for all eligible axes outside the 78 selected ones gives
$$
X_n\cong \mathbb F_9^{26}\oplus\mathbb F_9^{13}\oplus T_n
\quad\text{as ternary spaces},\qquad W_n=(-1)^{\dim_{\mathbb F_3}T_n}.
$$
The extra axis lies in $T_n$ on the second progression. Other unprescribed primes can change, so the two full signs need not be opposite. Positive-sign infinitude is open.

Run `python code/verify/pr93_orbit/verify_second_summation.py` with assertions enabled. The verifier also checks the exact slope multiplicities by exhaustion at the first three primes in DATA. The general formula follows from the projective group argument above.
