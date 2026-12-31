For E_t with A=(1-t²)/(1+t²), B²=1-A², j=1728*4A³/(4A³+27B²). On -1<A<1 the function A³/(1-A²) is strictly increasing (derivative A²(3-A²)/(1-A²)²); equality of finite j implies equality of this function and hence s=±t. Endpoints A=±1 give j=1728 and are exceptional; only finitely many orbit indices attain them. For distinct positive indices t_n=t_m impossible since x(nP)=x(mP) implies nP=±mP and P nontorsion. Reflection t_m=-t_n requires x(nP)+x(mP)=2. The biquadratic function field Q(x)(sqrt(x(x²-2x+2)),sqrt((2-x)(x²-2x+2))) is geometrically degree4 since squareclasses independent over algebraic closure (unique branch at 0 and 2). Branch union 0,2,1+i,1-i,infinity; inertia2 at each (over algebraically closed constants local unit squareclasses trivial). Riemann-Hurwitz 2g-2=-8+10=2, genus2. Faltings gives finitely many rational points on smooth projective normalization, hence finitely many reflected orbit pairs, excluding finite exceptional singular affine points. Thus distinct-index Q-isomorphism between arbitrary quadratic twists of E_t cannot yield infinite horizontal transfer edges. Does not exclude nontrivial isogenies, independent root-number equalities or mixed constant control compatibility. Symbolic proof, no numerical computation or independent review. Main and PR83 untouched.

## Exact rational intersection under the sign reflection

PR #93. AI-assisted with ChatGPT. Proof supplied, independent human review pending. This sharpens the finiteness statement above for $t\mapsto-t$. The torsion translation $t\mapsto(t+1)/(t-1)$ is a different map.

Let $J:y^2=x^3-2x^2+2x$, $P=(1,1)$, $T=(0,0)$ and $t(Q)=1-x(Q)$. For the set $S$ of finite parameters of **all** rational points of $J$,
$$
S\cap(-S)=\{-1,0,1\}.
$$
In particular, for $S_+=\{t(nP):n\ge1\}$ the intersection is exactly $\{0\}$. Among positive indices $t(mP)=-t(nP)$ holds only for $m=n=1$.

**Proof.** Write $f(t)=(1-t)(1+t^2)$. If $y^2=f(t)$ and $z^2=f(-t)$ with $y,z\in\mathbb Q$, then $|t|\le1$ and
$$
1-t^2=\left(\frac{yz}{1+t^2}\right)^2.
$$
Suppose $0<|t|<1$ and write $t=u/v$ in lowest terms with $v>0$. Then
$$
(v^2y)^2=v(v-u)(v^2+u^2).
$$
The right side is an integer square. The last factor is coprime to $v$ and has gcd at most two with $v-u$, since reducing modulo $v-u$ gives $2u^2$. Hence every odd prime occurs in $v^2+u^2$ to even exponent. Thus $1+t^2=e b^2$ for rational $b\ne0$ and $e\in\{1,2\}$.

Consequently $1-t^4=e c^2$ for some nonzero rational $c$. The positive legs $1-t^4$ and $2t^2$ have hypotenuse $1+t^4$ and area $e(tc)^2$. Scaling the sides by $1/|tc|$ gives a rational right triangle of area 1 or 2, impossible by Fermat's noncongruence theorem for 1 and 2. See [Keith Conrad, The Congruent Number Problem, Example 3.4 and Appendix B](https://kconrad.math.uconn.edu/blurbs/ugradnumthy/congnumber.pdf). This rules out the entire open range except zero.

**Branches.** The remaining points are explicit.

| $t$ | $(x,y)$ | Points of $J$ |
|---:|:---|:---|
| $0$ | $(1,\pm1)$ | $\pm P$ |
| $1$ | $(0,0)$ | $T$ |
| $-1$ | $(2,\pm2)$ | $T\pm P$ |

Indeed $T+P=(2,-2)$. The point $P$ has infinite order. For instance $2P=(1/4,-5/8)$ gives orders 3 and 4 for $P$ after good reduction at 3 and 5 respectively. A finite order would be divisible by 3 by the first reduction, whereas its 3-primary part would inject at 5. Thus no multiple of $P$ equals $T$. The endpoint pair occurs on the translated branch only when the index zero for $T$ is included. The octic companion excludes both endpoints. If projective parameters are included, the identity of $J$ gives the additional fixed parameter $\infty$ at index zero.

**The genus-two curve.** For $y\ne0$ put $r=z/y$. Then $t=(r^2-1)/(r^2+1)$ and $Y=y(r^2+1)^2/2$ give a birational model
$$
Y^2=(r^2+1)(r^4+1).
$$
Conversely every finite rational point of this model recovers $y=2Y/(r^2+1)^2$ and $z=ry$. The classification gives precisely $(0,\pm1)$, $(1,\pm2)$ and $(-1,\pm2)$, together with the two rational points at infinity on the smooth completion. The latter map to $t=1$.

Thus the [rational-circle reflection argument](pr93_orbit/off_driver_counts.md) cannot produce even a single distinct positive-index pair on the original branch. This does not exclude other maps or coincidences of root numbers.
