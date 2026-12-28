# Two cubic planes at 6P and 7P and their simultaneous returns

PR #93. AI-assisted with ChatGPT. Proof given, independent human review pending. See the [exact verifier](../../code/verify/pr93_orbit/verify_sum_transport.py).

**Result.** We construct a linear map $X_6\oplus X_7\to X_n$ of rank four on an infinite progression. On another progression with $n=13k$ it factors through two planes at $6kP$ and $7kP$. All 81 sums are distinct. Elliptic addition supplies the indices. The map requires additional choices of marked elements and a local divisibility test. Its rank at $k=1$ remains unknown.

## Distinguishing the source coordinates

On $J:y^2=x^3-2x^2+2x$ take $P=(1,1)$ and $t=1-x(nP)=u/v$ reduced with $v>0$. Write
$$
N_n=|u^6-30u^4v^2-24u^2v^4-v^6|,\quad D_n=2uv(v^2-u^2),\quad
X_n=\{w\bmod N_n:w^3=D_nw\}.
$$
Use [ternary addition](f9_orbit_values.md). Each distinct eligible prime $p\mid N_n$, meaning $(D_n/p)=1$ in Legendre notation, gives one line over $\mathbb F_3$. The three roots lift uniquely to its full power by simplicity. Every other prime contributes only zero.

Use the [two marked readings](order_pair_rotation.md). Locally put $\gamma=2t(1-t^2)$, $z^2=-\gamma/3$ and $h=p-\left(\frac{-\gamma/3}{p}\right)$. Raise the projective units
$$
1+\frac{9t}{(t^2-1)^2}z,\qquad 1+\frac{3}{1-t}z
$$
to $h/3$. For each resulting line $1+r z$ the normalized reading is $(\gamma/3)r$, denoted respectively by $A_p,B_p$. Multiplication by $v^2$ gives the corresponding cubic root. These local formulas work on either real arc. Since $\gamma=D_n/v^4$ is a square at an eligible prime, reciprocity gives $h=p-(\frac{-3}{p})$, divisible by 3, with $9\mid h$ exactly when $p\equiv\pm1\bmod9$.

Where $A_p\ne0$, orient the line by $v^2 A_p$. The table gives all eligible primes of the two source spaces from the verified archived factorizations.

| Label | Condition | Source | Prime |
|---:|:---|:---|---:|
|1|$B_p=A_p,\ 9\nmid h$|$6P$|6907|
|2|$B_p=0$|$6P$|42860533277935211047396357|
|3|$B_p=-A_p$|$7P$|346414885467478394713|
|4|$B_p=A_p,\ 9\mid h$|$7P$|1504836637469463028067|

The ratio $B_p/A_p$ alone assigns the same type to the first and fourth directions. The divisibility test distinguishes them. This identifies $X_6\oplus X_7$ with $\mathbb F_3^4$ in the displayed order.

## Map and rank

For $c=(c_1,c_2,c_3,c_4)$ define $\iota_n(c)$ at every prime of label j by the root $v^2c_j A_p\bmod p$, using representatives $0,1,-1$. Set every other coordinate to zero, including those with $A_p=0$. Lift and combine by CRT. Every coordinate is linear for ternary addition. The four columns have disjoint supports, hence
$$
\dim\operatorname{im}\iota_n=\#\{\text{labels occurring at }n\}.
$$
For example $n=319972+204873396j$, $j\ge0$, realizes all four. In label order the witnesses $(p,\operatorname{ord}_p(P),n\bmod\operatorname{ord}_p(P),t\bmod p)$ are
$$
(6907,1151,1145,2893),\quad(83,39,16,51),\quad
(149,84,16,20),\quad(307,163,3,132).
$$
Whenever all four occur, transfer the [source rotations](f9_orbit_values.md) by
$$
i\cdot\iota_n(x,y,z,w)=\iota_n(-x-y,-x+y,-w,z).
$$
The coefficient matrix squares to $-I$ over $\mathbb F_3$, making the image a plane over $\mathbb F_9$. No extension to the whole target is asserted.

## Simultaneous realization at additive triples

Take
$$
k=153958425441043+9516928653032482500j,\qquad j\ge0.
$$
Here $d=\operatorname{ord}_{J(\mathbb F_p)}P$ and $r=sk\bmod d$. The verifier checks each order by addition, each residue and reading, and divisibility of s times the step by d. Thus all rows persist simultaneously.

| s | Label | p | d | r | $t_{sk}\bmod p$ |
|---:|---:|---:|---:|---:|---:|
|6|1|6271|1556|1378|1880|
|6|2|83|39|12|33|
|7|3|2551|1250|1051|1827|
|7|4|307|163|160|132|
|13|1|3541|1780|439|844|
|13|2|1483|761|711|846|
|13|3|2393|595|379|1544|
|13|4|5851|2865|364|5022|

Thus $U=\iota_{6k}(\mathbb F_3^2\oplus0)$ and $V=\iota_{7k}(0\oplus\mathbb F_3^2)$ are planes over $\mathbb F_3$. Define
$$
(\iota_{6k}(x,y,0,0),\iota_{7k}(0,0,z,w))
\longmapsto
\iota_{13k}(x,y,0,0)\oplus\iota_{13k}(0,0,z,w).
$$
The first four witnesses recover the input coefficients and the last four recover them from the sum. This establishes injectivity on $U\oplus V$ and compatibility with the two rotations. Reading the four source witness coordinates on arbitrary source vectors extends the map to a surjection from $X_{6k}\oplus X_{7k}$ onto the same image, possibly with kernel.

Even requiring $t_{6k},t_{7k},t_{13k}<-1$ leaves infinitely many triples. Indeed $J(\mathbb R)$ is a connected circle since the cubic has only one real zero. The progression of $kP$ is dense because P has infinite order. Take a circle coordinate in $\mathbb R/\mathbb Z$ sending O to 0. Since x has a pole at O and is nonnegative on the real locus, choose $0<\epsilon<1/2$ so $0<|z|<\epsilon$ implies $x(z)>2$. For $0<|z|<\epsilon/13$ the representatives $6z,7z,13z$ all have absolute value strictly between 0 and $\epsilon$, without wraparound. Thus all three parameters are below $-1$ simultaneously. On every further progression of k with nonzero step, the step times P remains nontorsion. Equidistribution gives this sufficient set relative frequency $2\epsilon/13$ on that progression.

## The literal sum at k = 1

Direct rational addition gives
$$
t_{13}=-35835470767481143270522944407880/16949389944733468621450121921449,\qquad
\gcd(N_6N_7,N_{13})=1.
$$
A linear map acting separately at each rational prime must therefore vanish. The label map can mix primes. To have rank four at 13 it would require all four labels there.

Write $N_{13}=2131\cdot1067500141\cdot750866994169\cdot R$. The three displayed primes are ineligible and coprime to R. The 166-digit R is composite by a base-2 Fermat witness and $(D_{13}/R)=-1$ in Jacobi notation. Thus R contains at least one ineligible prime to odd exponent. Even an abstract injection requires at least five distinct prime factors of R, including four eligible ones. Whether this condition holds is unresolved.

Finally the [original sign](norm_parity_cubic.md) at the simultaneous returns is $(-1)^{\dim X_{13k}-4}$. The parity of the complementary dimension remains open.
