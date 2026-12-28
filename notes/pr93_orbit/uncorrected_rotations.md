# Explicit whole rotations of the uncorrected original

PR #93. AI-assisted with ChatGPT. Proof given, independent human review pending. See the [verifier](../../code/verify/pr93_orbit/verify_uncorrected_rotations.py).

## Addition including the repeated-prime coordinates

Use the [reflected count and exact lift](uncorrected_cubics.md) with $N=|F_n|$, $D=2uv(v^2-u^2)$ and $G_n=(-1)^n\operatorname{sgn}F_n$ on the original branch. For a unit a and $m=1,N$ put
$$
V_m(a)=\{x\bmod N:x^3-m\,a\,x\equiv0\bmod mN\}.
$$
Here the term subtracted is the product $m\cdot a\cdot x$. The factors have sizes $A_N(a)$ and $B_N(a)$, respectively. Set
$$
Y=V_1(D)\oplus V_1(-D)\oplus V_N(D)\oplus V_N(-D),\qquad X=V_1(D).
$$
The last two factors vanish for squarefree N. For either choice of m use
$$
x\oplus y=(x+y)\left(1-\frac{3}{2a}\cdot\frac{xy}{m}\right)\bmod N.
$$
Divide $xy$ by m as an integer, and invert $2a$ modulo N. This is ordinary ternary addition on the local three-root sets for $m=1$. For $m=N$, the lift calculation gives $N\mid x^2,y^2$, hence $N\mid xy$. To check well-definedness and linearity locally, at odd depth $p^e\Vert N$ both x and y vanish modulo $p^e$. At even depth $e=2k$, put $N=p^{2k}h$, $x=p^k u$, $y=p^k v$. The normalized u and v modulo $p^k$ solve $w^3=ha w$. Dividing the output by $p^k$ gives exactly
$$
(u+v)(1-3uv/(2ha))\bmod p^k.
$$
This is the same ternary law for the three or one simple roots and is independent of representatives. Thus Y is an explicit ternary vector space even without factoring N. The modulus-one case is trivial.

## Constructing a rotation with the least possible mixing

Assume $G_n=+1$, equivalently $\dim Y$ even by the reflected count. Make a basis separately for each of the four factors, concatenate them in displayed order and pair consecutive basis vectors. For each pair $(e,f)$ set $Je=f$, $Jf=-e$. Then $J^2=-I$ on all of Y. If needed the basis can be built without a prime list by scanning the residues in increasing order and retaining each root outside the span already generated. This is finite but expensive.

For any such rotation define $d(J)$ to be the rank of $X\xrightarrow{J}Y\to Y/X$. Then
$$
d(J)=\dim X-\dim(X\cap JX),\qquad (-1)^{d(J)}=W_n.
$$
Indeed the kernel is $X\cap JX$ because $J^{-1}=-J$. This intersection is stable under J and has even dimension. By the original sign formula $W_n=(-1)^{\dim X}$. The consecutive pairing attains the minimum
$$
\min_J d(J)=\dim X\bmod 2
$$
since it crosses the boundary of the first factor at most once. Thus when $W_n=-1$ exactly one original basis direction has to leave X in an optimal pairing. This does not say that only one vector leaves X. It also does not predict the parity without knowing the original space.

## The nine actual roots at 3P

Here $t=-40/9$, $N=307\cdot7743563=2377273841$ and $D=1093680$. Set
$$
A=1424815592,\qquad B=1459346297.
$$
Their two residue coordinates are $(41,0)$ and $(0,3556453)$, respectively. A generates the original line and B the reflected line. The nine inputs are $(aA,bB)$ for $a,b\in\{0,1,-1\}$. The map
$$
J(aA,bB)=(-bA,aB)
$$
rotates the complete space. The verifier checks every image. The crossing is unavoidable.

## An infinite family with two prescribed internal planes

Take $n=3621+8924j$, $j\ge0$, and restrict to $F_n<0$. The indices are odd, hence $G_n=+1$. Infinitely many such indices even have $-2<t_n<-1$ by the [real orbit argument](../uncorrected_gap_two.md). Indeed multiples of the non-torsion point $8924P$ are dense on the connected real group, and the sextic is negative throughout that open interval.

In the table $d=\operatorname{ord}_p P$, $r=n\bmod d$, $A^2=2t(1-t^2)$ and $B^2=-2t(1-t^2)$ modulo p.

| p | d | r | t mod p | A | B |
|---:|---:|---:|---:|---:|---:|
|197|92|33|34|76|79|
|2293|388|129|1743|850|954|

The verifier checks these rows by addition. Since both periods divide 8924, the rows persist. In the first factor let $e_p$ be supported at p with residue $v^2 A$ there, lifted uniquely to the full prime power. In the second use $f_p$ with $v^2 B$. Rotate
$$
e_{197}\mapsto e_{2293}\mapsto-e_{197},\qquad
f_{197}\mapsto f_{2293}\mapsto-f_{197}.
$$
This already acts on 81 tuples, including nine in the original slice. Complete each factor's basis, leaving the prescribed pairs intact and pairing the remaining basis vectors in factor order. The complementary dimension is even because four directions were used. The resulting action on all of Y still has minimum crossing rank. The construction guarantees an internal original plane infinitely often. Invariance of the entire original slice at infinitely many indices remains open.
