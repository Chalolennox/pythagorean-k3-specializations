# Reverse vector transfer from an arbitrary companion rotation

PR #93. AI-assisted with ChatGPT. Linear algebra proof and [finite tests](../../code/verify/pr93_orbit/verify_reverse_transfer.py) supplied, independent review pending.

## What the input must supply

At an index with $R_n=+1$ use the [split vector transfer](vector_transfer.md) for the original and [companion](companion_cubic.md) cubic spaces X and Z over $\mathbb F_3$. It gives $\pi:Z\to X$, a section $\iota$, and an even-dimensional kernel $E=\ker\pi$. Suppose we are given **any** linear $J:Z\to Z$ with $J^2=-I$. We require no rotation or sign as input on X.

A literal descent $\pi J=K\pi$ exists exactly when $JE=E$. The naive compression $\pi J\iota$ can even be zero when X is nonzero. We prove two alternatives in all cases.

1. Keep J and the original projection on the lifted vectors. Construct a section S with $\pi S=I$ and $JS=SK$ for a rotation K on X. A modified projection can then intertwine on all of Z.
2. Keep the original projection on all of Z. The minimum rank of a change from J to a rotation descending through this projection is exactly $\operatorname{rank}(\pi J|_E)$.

These facts remove the compatibility condition as a separate obstacle if changes of the indicated kind are allowed. They do not prove existence of J. Since $V_n=R_n W_n$, existence of J at these indices already implies $W_n=+1$ by signs.

## A formula for K

Let $E_0=E\cap JE=\ker(\pi J|_E)$. This subspace is J-stable, hence even-dimensional. Choose $E=E_0\oplus U$, put $Bu=\pi Ju$ for $u\in U$, and write $L=B(U)$. The map B is injective. Thus
$$
r=\dim L=\dim U=\dim E-\dim E_0
$$
is even. Choose a left inverse $\lambda:X\to U$ of B and pair a basis of U to give $T^2=-I$ on U. These choices can use just the columns $\pi Je$ for a basis of E, retaining independent columns and using independent rows to build the left inverse. All operators below use ternary addition. Set $A=\pi J\iota$, $P=B\lambda$ and define
$$
\boxed{K=(I-P)A+BT\lambda.}
$$
The part $(I-P)A$ is independent of the input section since a change of lift changes A only by a map into L.

Indeed $E+JE$ is J-stable and projects onto L. Thus J induces a rotation on $Z/(E+JE)\simeq X/L$. In the splitting $X=L\oplus\ker\lambda$ the second component of K on any vector is precisely this quotient action. The first component is $BT\lambda$, the rotation on L transported from U. Therefore $K^2=-I$. In particular $K$ can be evaluated on x using the projected companion rotation and the auxiliary columns, without pairing a basis of X.

## Keeping the companion rotation

For $x=Bu+y$, $y\in\ker\lambda$, let
$$
s(y)=\iota y-\lambda A y,\qquad
S(x)=Ju+Tu+\tfrac12\big(s(y)-J s(Ky)\big),
$$
where U is included in Z. We have $\pi s(y)=y$ and $\pi J s(y)=(I-P)Ay=Ky$. Thus $\pi S(x)=Bu+y$. Also $J(Ju+Tu)=JTu-u$ and $KBu=BTu$. On the second summand the averaging formula gives $JS=SK$ because $J^2=K^2=-I$. Consequently
$$
\boxed{\pi JS=K,\qquad JS=SK.}
$$
The original projection need only commute on this new copy of X. To intertwine everywhere with J unchanged, put $\rho=(\pi-K\pi J)/2$. Direct substitution gives $\rho S=I$ and $\rho J=K\rho$. Division by 2 is valid over $\mathbb F_3$.

## Keeping the projection and minimizing the change of J

Write $\phi=\lambda\pi:Z\to U$. Define
$$
J'=J+(T-J)(\phi J-T\phi),
$$
where $T-J$ denotes the difference on U with values in Z. Then
$$
\pi J'= (I-P)\pi J+BT\lambda\pi=K\pi.
$$
To check the square, decompose Z as
$$
Z=U\oplus JU\oplus W,\qquad W=\ker\phi\cap\ker(\phi J).
$$
Indeed $\phi u=0$, $\phi Ju=u$ for $u\in U$, so each z has components $\phi Jz$, $J\phi z$, and the remainder in W. The new map acts as T on U, sends $Ju$ to $JTu$, and agrees with J on the J-stable W. Hence $(J')^2=-I$.

The change has rank at most r because it factors through U. For any descending operator D, $\pi(D-J)|_E=-\pi J|_E$ has rank r. This proves optimality even among all linear changes that make the projection intertwine. Also $J'$ and J agree on the section S constructed above.

## The 7P example with zero compression

Use the [certified CRT coordinates](vector_transfer.md) on the 729 companion vectors at 7P. Write $(x,u,v)$ in three ternary pairs. The first pair is in the marked original basis, and the remaining pairs are the four new directions in increasing prime order. Let $T(a,b)=(-b,a)$ and take
$$
J(x,u,v)=(u,-x,Tv),\qquad\pi(x,u,v)=x.
$$
This J exchanges the original pair with the first extra pair. It is defined without using an original rotation. Every zero-padded lift projects to zero after J. Yet
$$
S(x)=(x,Tx,0),\qquad JS(x)=S(Tx).
$$
Here $K=T$ and $\rho(x,u,v)=(x-Tu)/2$. Keeping $\pi$ instead, the optimal replacement is $J'(x,u,v)=(Tx,Tu,Tv)$, differing from J by rank two.

The verifier replays the source certificate, tests the mixed rotation on all 729 companion vectors and checks a separate eight-dimensional example with nonzero proper leakage subspace L on all 6561 vectors. These are tests of the formulas. The general proof is above.
