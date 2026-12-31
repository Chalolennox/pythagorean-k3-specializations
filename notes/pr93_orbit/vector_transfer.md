# Transferring vectors between the original and its companion at the same index

PR #93. AI-assisted with ChatGPT. Proof given, independent human review pending. See the [7P verifier](../../code/verify/pr93_orbit/verify_7p_vector_transfer.py). The maps are on the two constructed cubic spaces. No map between rational points of the elliptic curves is implied.

## Split transfer

Use the [companion cubic](companion_cubic.md). At fixed n on the original branch let X and Z be the ternary root spaces
$$
x^3=Dx\bmod N,\qquad z^3=bz\bmod M,
\qquad M=N'H,\quad b\equiv D\bmod N',\quad b\equiv1\bmod H.
$$
Here $N'$ is N with at most one eligible prime power removed, and H is squarefree and coprime to N. Put $\delta=[N'\ne N]$, $h=\omega(H)$. By CRT we have
$$
X=U\oplus A,\qquad Z=U\oplus B,\qquad
\dim A=\delta,\quad B=\bigoplus_{p\mid H}\mathbb F_3.
$$
U is the entire common cubic modulo $N'$. The coordinates on B are the residues $0,1,-1$. The transfer theorem gives $R_n=W_nV_n=(-1)^{h+\delta}$.

**If $R_n=+1$**, there is a split ternary injection $\iota:X\to Z$ fixing every common coordinate, with a retraction $\pi$ and a complement $E=\ker\pi$ admitting an $\mathbb F_9$ action. Indeed, when $\delta=0$, include U and project back. When $\delta=1$, h is odd and positive. Identify A with any one of the h lines of B by sending a chosen nonzero generator to 1. Use that line for the missing coordinate in the injection and reverse the identification in the retraction. The remaining $h-\delta$ directions are even in number. This exceptional replacement depends on choices.

Conversely such a splitting with an even-dimensional complement implies $R_n=+1$. In particular
$$
\boxed{|Z|=|X|\,9^{(h-\delta)/2}\quad(R_n=+1).}
$$
At two negative signs X and Z are both odd-dimensional over $\mathbb F_3$. Only the complement in this splitting has a guaranteed field action.

When no coordinate is removed the maps are explicit even without any basis choice:
$$
e=H(H^{-1}\bmod N)\bmod M,\qquad
\iota(x)=ex\bmod M,\qquad\pi(z)=z\bmod N.
$$
For $N=1$ take the zero section. The idempotent e is 1 modulo N and 0 modulo H. Thus $\pi\iota=I$, the section is linear for ternary addition, and every x has precisely $3^h$ lifts.

## Intertwining field actions and translations

**If $W_n=V_n=+1$**, start with any rotation $J_X^2=-I$ on X. Pair the remaining directions in E and rotate each pair to define $J_E$. Extend by
$$
J_Z(\iota x\oplus u)=\iota J_X x\oplus J_E u,\qquad u\in E.
$$
This gives
$$
J_Z^2=-I,\qquad J_Z\iota=\iota J_X,\qquad\pi J_Z=J_X\pi.
$$
Thus both maps are $\mathbb F_9$-linear for the compatible actions. An arbitrary preselected action on Z need not preserve the image. The literal translation $\tau_x(z)=z\oplus\iota(x)$ satisfies
$$
\boxed{J_Z\tau_x J_Z^{-1}=\tau_{J_X x}.}
$$
This separates the linear map taking vectors between spaces from translation inside Z. For each fixed complement coordinate u, the translates of $\iota(X)$ form the affine copy $\iota(X)\oplus u$.

## The complete instance at 7P

At $t=-1471207920/119924401$ the two original axes are supported at 346414885467478394713 and 1504836637469463028067. The twist contributes
$$
H=3\cdot2239\cdot39023\cdot53346345974059387
=13983010360738397605438017.
$$
No coordinate is removed. The verifier proves the prime products with FLINT, takes the [marked basis](f9_orbit_values.md) on X and pairs the four new coordinates in the displayed order. Writing $i^2=-1$, this gives
$$
\mathbb F_9\longrightarrow\mathbb F_9^3,\quad a\longmapsto(a,0,0),
\qquad\pi(a,b,c)=a.
$$
All nine source vectors have 81 lifts each. The verifier checks all 729 rotations, every section and projection identity, and the translation identity on all $729\cdot9$ input pairs. The section has the residue formula above.

## What persists infinitely often

The complete configuration at 7P occurs as a **subspace** at infinitely many indices with $R_n=+1$. Indeed keep the two indicated original primes and four twist primes. At the original primes keep the reduction of $nP$ fixed at that of $7P$. At each twist prime keep the valuation of d fixed and keep N a unit. These are open conditions at $7P$ by continuity of the rational functions there (d is finite and nonzero). At the exceptional prime keep N a unit as well. Each finite local neighborhood contains a coset of an open subgroup of the compact local elliptic group, hence the conditions persist on one progression through 7. Take its step even and restrict to an open real neighborhood of $7P$ with $d>0$. This leaves infinitely many indices by [real density](../original_orbit_nodal_transfer_density.md) and forces $R_n=+1$.

The indicated two original axes and four extra axes then still support the same split line-to-three-space map, using the new residues. Orders of the remaining factors and the parity of the remaining original dimension are uncontrolled. The argument does not prove simultaneous positive signs infinitely often.
