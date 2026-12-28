# Horizontal vector transport and maximal simultaneous control runs

PR #93. AI-assisted with ChatGPT. Proof given, independent human review pending. See the [exact verifier](../../code/verify/pr93_orbit/verify_horizontal_vectors.py). This note concerns the original nP branch. A horizontal map uses chosen arithmetic coordinates. It is not induced on residues by elliptic addition alone.

## The map

Write $X_j$ for the [original cubic space](norm_parity_cubic.md) and $Z_j$ for its [companion](companion_cubic.md). Let $W_j,V_j$ be the two signs, $R_j=W_j V_j$. The sign identity
$$
V_jV_k=R_jR_k W_jW_k
$$
holds at all indices. For vectors, [paper F.57(a)](../../paper/paper.md) gives disjoint eligible prime sets for consecutive indices. Hence any linear map from $X_j$ to $X_{j+1}$ in which each output prime only uses the same input prime is zero.

Use instead the [two marked order readings](order_pair_rotation.md) $A_j,B_j$ in $X_j$. When independent, these give
$$
s_j:\mathbb F_9\longrightarrow X_j,\qquad r+si\longmapsto r A_j\oplus s B_j.
$$
Here $i^2=-1$ and coefficients are ternary. The image $L_j$ is a ternary plane, hence a line for the chosen field action. Pick two witness primes where the two rows of readings have rank two. Extract the two local ternary coordinates and invert that matrix to give $q_j:X_j\to\mathbb F_9$ with $q_js_j=I$. All this works at repeated prime factors by unique lifting. Define
$$
H_{k\leftarrow j}=s_k q_j,\qquad
H_{\ell\leftarrow k}H_{k\leftarrow j}=H_{\ell\leftarrow j}.
$$
This is an isomorphism of marked lines respecting multiplication by i. On the ambient ternary spaces its rank is two and the round trip is the projector $s_jq_j$. A whole-space field action need not exist. The construction depends on the markings and, away from the lines, the selected witness primes.

At $6P$ and $7P$ both lines are the [entire spaces](f9_orbit_values.md). With the local bases there, the source coordinates of $rA_6\oplus sB_6$ are $(r+s,r)$ and the target coordinates are $(r-s,r+s)$. The forward map and inverse are therefore
$$
H_{7\leftarrow6}(x,y)=(-x-y,x),\qquad
H_{6\leftarrow7}(u,v)=(v,-u-v).
$$
The verifier checks the two factorizations, the marked coefficients, all nine roots and all 81 addition identities. This instance is for the original spaces. At 6 the corrected companion has negative sign.

## An infinite family of three consecutive positions

There are infinitely many centers n for which the marked horizontal maps are defined at $n-1,n,n+1$ and **both uncorrected signs are positive in all three positions**. This length is maximal. To exhibit them, start with
$$
n=14141012092460933197474104599724124
+15747226645105116470563775717906544\,j,\qquad j\ge0.
$$
Use $P=(1,1)$ on $J:y^2=x^3-2x^2+2x$, $t_m=1-x(mP)$. The rows give offset h, prime p, order of P, index residue $k=(n+h)\bmod\operatorname{ord}_p(P)$, $t_k$ and the two normalized local readings. The verifier checks each order and residue and that the step is a multiple of the order.

| h | p | Order | k | t | A | B |
|---:|---:|---:|---:|---:|---:|---:|
|−1|2851|1451|48|768|917|1934|
|−1|4003|2003|222|2054|662|0|
|0|307|163|3|132|118|118|
|0|1483|761|50|846|1430|0|
|1|6907|1151|6|2893|5218|5218|
|1|2131|1031|388|1690|934|0|

With A as the local basis each pair of rows has the form $(1,\pm1),(1,0)$. The determinant is $\mp1$, so both rows remain independent throughout the progression.

The central index is even. By the [orbit transfer theorem](../original_orbit_nodal_transfer_density.md), $p_*=767397887$ has period $r=47965488$ for P modulo $p_*$. Our progression satisfies $n\equiv12930364\bmod rp_*$. Reduction modulo $p_*^2$ is fixed since the reduction kernel from level two to one has order $p_*$. Direct addition in the verifier gives
$$
t_n\equiv719407763\bmod p_*,\qquad
d(t_n)\equiv352088650\,p_*\bmod p_*^2.
$$
Here d is the companion twist from the linked theorem. The [exceptional factor](../full_circle_nodal_transfer.md) is therefore $-1$ at n. No sextic coordinate is deleted since the valuation is odd. At both odd neighbors the exceptional factor is $+1$.

Now restrict to a sufficiently small punctured real neighborhood of the identity for $nP$. This leaves positive natural density by equidistribution on the progression. At the center $t_n$ tends to $-\infty$, so $F(t_n)>0$ and $d(t_n)>0$ since the limiting twist is $144^3-4\cdot144$. At either neighbor the parameter tends to 0, where $F=-1$ and $d=144^3+4\cdot144>0$. Therefore at all three indices m,
$$
G_m=(-1)^m\operatorname{sgn}F(t_m)=+1,\qquad
R_m=(-1)^{m+1}\operatorname{sgn}d(t_m)\,C_{p_*}(t_m)=+1.
$$
Both matched control signs $G_m,R_mG_m$ are positive. Four consecutive positions would include two even indices separated by two, forbidden by the [gap-two theorem](../uncorrected_gap_two.md).

## Compatibility with vertical transfer

At each of these three indices use the [vertical injection and retraction](vector_transfer.md) $i_j:X_j\to Z_j$, $\pi_j:Z_j\to X_j$. Set
$$
H^Z_{k\leftarrow j}=i_k H_{k\leftarrow j}\pi_j.
$$
Then $H^Z_{k\leftarrow j}i_j=i_k H_{k\leftarrow j}$ and $\pi_k H^Z_{k\leftarrow j}=H_{k\leftarrow j}\pi_j$. The same composition law follows from $\pi_j i_j=I$. These identities on the corrected spaces are ternary, and are field-linear on their transported lines.

For the [uncorrected pair](uncorrected_companion_rotations.md), extend $s_j$ by zero in the common correction block and $q_j$ by ignoring that block. Extend the vertical maps by the identity there. Both uncorrected spaces are even-dimensional. Rotate the marked line, extend over the even-dimensional kernel of the extended $q_j$, then transfer the rotation vertically over the even-dimensional extra complement. For these choices all displayed maps on the full uncorrected spaces are field-linear. They still have only one field dimension of horizontal image. This gives a commuting pair of horizontal and vertical transfers on a maximal run without implying whole-space rotations on the corrected family.
