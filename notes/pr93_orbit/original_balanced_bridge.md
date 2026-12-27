# Comparing the original family with the balanced congruent twists

PR #93. AI-assisted with ChatGPT. Proof supplied, independent review pending. Work on odd $n>1$ with the [orbit conventions](README.md). Write $E=E_t$, $t=t_n=u/v$, $F=F(t)$, $F_n=v^6F$, $J_0=t(1-2t)(-1-t)$, $H=FJ_0$ and $\mathcal E(h):Y^2=X^3-h^2X$. Write $Z(h)=W(\mathcal E(h))$. The [balanced family note](balanced_congruent_twists.md) gives the table for Z and conditional equidistribution of the unit. The new results are an exact comparison for every common twist, a balanced twist of the original with the same j-invariant, and a test for the untwisted sign using two fixed polynomial twists.

## 1. Dyadic comparison for every twist

For $t\in8\mathbb Z_2$, the 3-adic Tate modules of E and $E_0:y^2=x^3+4x$ are isomorphic as representations of the local Galois group at 2. To see this, take a flex $(r,z)$ of $E_0$ of order three over a finite Galois extension of $\mathbb Q_2$, and put $s=(3r^2+4)/(2z)$. Then $3r^4+24r^2-16=0$ and $s^2=3r$. Writing $r=2a$ gives $3(a^2+1)^2=4$, so $v_2(a)=0$, $v_2(a^2+1)=1$, $v_2(z)=2$ and $v_2(s)=1/2$. Use the very same change of variables on both curves,
$$
x=4X+r,\qquad y=8Y+4sX+z.
$$
The equation for E becomes
$$
Y^2+sXY+(z/4)Y=X^3+\frac{4(A-1)}{16}X+\frac{4r(A-1)-8B}{64}.
$$
Here $A=(1-t^2)/(1+t^2)$ and $B=2t/(1+t^2)$. Since $v_2(A-1)\ge7$ and $v_2(B)\ge4$, both extra coefficients vanish in the residue field. The common reduction $Y^2+\overline{(z/4)}Y=X^3$ is smooth. The semilinear descent maps on the two good models are given by the same change of variables composed with its Galois conjugates. They extend over the valuation ring by minimality and agree after reduction. Prime-to-2 torsion specializes equivariantly, giving the claimed representation comparison. See [Dokchitser, Dokchitser and Morgan, Tate module and bad reduction](https://arxiv.org/abs/1809.10208), Theorem 1.5 and the good reduction case.

The quotient of $E_0$ by $(0,0)$ is $y^2=x^3-16x$, isomorphic to $\mathcal E(1)$. Its degree-two isogeny is invertible on the 3-adic Tate module. Tensoring both representations by any quadratic character now gives
$$
w_2(E^{(h)})=w_2(\mathcal E(h)).
$$
This accounts for the dyadic sign even at ramified twists.

## 2. Exact discrepancy on the original sextic

For any nonzero rational h, put $h_p=h/p^{v_p(h)}$ and $\gamma=2t(1-t^2)$. Then
$$
\boxed{W(E^{(h)})=Z(h)
 \prod_{\substack{p\ge5,\ p\mid F_n\\v_p(h)\ {\rm even}}}
 \left[-\left(\frac{\gamma h_p}{p}\right)\right].}
$$
The two real signs agree. At 3 both bases have good reduction. At any odd prime of common good reduction the local twist sign is 1 for even valuation and $(-1/p)$ otherwise. At a hypotenuse prime $p\mid u^2+v^2$ the latter integer is a square on this orbit and $p\equiv1\bmod4$. The original has good or $I_0^*$ reduction up to quadratic twist and all its twist signs there are 1. At the sextic the original reduction is multiplicative with split character $(\gamma/p)$. Odd depth of h gives $(-1/p)$ on both sides, and even depth gives the displayed ratio. These are the same local formulas as [three comparisons](../three_joint_corrections.md) and [the full-circle transfer](../full_circle_nodal_transfer.md), using [Desjardins, Root number of twists of an elliptic curve](https://doi.org/10.5802/jtnb.1112). The identity includes negative valuations of h.

At $h=1$, $Z(1)=1$ and the product is the whole original sign. At $h=H$ it reduces to
$$
W(E^{(H)})=Z(H)
\prod_{\substack{p\ge5\\0<e_p=v_p(F_n)\ {\rm even}}}
\left[-\left(\frac{-2(1-2t)(F_n/p^{e_p})}{p}\right)\right].
$$
Indeed $J_0$ is a unit at every sextic prime by [boundary reciprocity](boundary_reciprocity.md), and $\gamma J_0=-2t^2(1-t)(1+t)^2(1-2t)$ with $1-t$ square. In particular squarefree $F_n$ gives exact agreement after the H twist. The product here ranges over **all** positive even valuations. A bound limited to eligible even valuations does not suffice.

**Exact balanced twist with the original j-invariant.** Put $M=\prod_{p\ge5,\ 0<e_p\ {\rm even}}p$. Choose $c\in\{1,3,5,15\}$ with $cM\equiv1\bmod8$. Neither 3 nor 5 divides $F_n$ (at 5 check that F has no root, with monic leading term). Then $h'=HcM$ has odd valuation at all sextic primes. As $cM>0$ is a dyadic square,
$$
W(E^{(h')})=Z(H).
$$
This is balanced on every fixed real interval. The construction uses the factorization of $F_n$ and preserves the j-invariant. It does not give balance at $h=1$. Replacing $h'$ by $h'd$ with the ordinary companion parameter gives $Z(H)\operatorname{sgn}d$ because d is a dyadic square and a unit square at every sextic prime on the odd branch, by the [exceptional prime exclusion](../original_orbit_nodal_transfer_density.md) and the nodal factorization. In fact the same d transfer holds after any common h by the boxed formula.

## 3. Two fixed polynomials representing disagreement with the untwisted original

Define
$$
Q_a=(2J_0/9)^2-aH,\quad a=1,2,\qquad W_a=W(E^{(Q_a)}),\quad W=W(E).
$$
At every sextic prime $Q_a$ is a nonzero square modulo p. Thus the product in section 2 at $Q_a$ is exactly the one at 1, so $W_a=W Z(Q_a)$. Since $v_2(J_0)=v_2(t)\ge3$,
$$
Q_a/(-aH)=1-4J_0/(81aF)\equiv1\bmod8.
$$
In particular the twists are nonzero. On the canonical $I_-$, $F>0$, $t<-1$ and $J_0<0$, hence $H<0$. On $I_+$ the [angle bounds](quadratic_model_interval_calibration.md) give $0<x<2$, so $|t|<1$, $|J_0|\le6$ and $|F|\ge1$. In both cases $Q_a$ has the sign of $-aH$. Therefore $|Q_a|/|aH|$ is a dyadic square. The congruent curve depends on the absolute squareclass, and the root-number table gives
$$
\boxed{W_1=W Z(H),\qquad W_2=W Z(2H)\qquad (I_+\cup I_-).}
$$
Thus $W_1$ measures the exact mismatch of the original with the previous balanced model. These polynomials require no prime-factor choices.

On **any** fixed real phase interval, the two ratios $(W_1 W,W_2 W)$ take each of the four sign pairs with limiting frequency $1/4$. Partition by the real signs of $Q_1,Q_2,H$. These only change the signs of the two outputs by fixed factors on each piece. On each dyadic stratum of the balanced family proof the signed odd unit w of H is uniform modulo 8, independently of the real phase. The sign pair for H and 2H is, up to fixed signs and coordinate order, $(\chi_4(w),\chi_4(w)\chi_8(w))$. These distinguish all four units. The pair uniformity is about ratios to W. It implies that each two of the three actual original-family twist signs $W,W_1,W_2$ disagree with frequency $1/2$. All three signs agree with frequency $1/4$, so mixed signs occur with frequency $3/4$.

## 4. A test for the original and its limitation

Let $\mu_N$ be the conditional empirical distribution of $(W_1,W_2)$ on any such interval and $\nu$ the uniform law on the four pairs. Then for either sign $\sigma$,
$$
\Pr_N(W=\sigma)\ \ge\ \|\mu_N-\nu\|_{\rm TV}-o(1).
$$
Indeed couple the pair with $-\sigma(W W_1,W W_2)$ at the same index. They differ exactly when $W=\sigma$, and the latter pair has law tending to $\nu$. A nonzero limsup discrepancy in any cell suffices for both original signs infinitely often. In particular if original positives have density zero, the two polynomial twists must be jointly uniform on every such interval. This implication does not reverse. A stronger direct balance criterion on the canonical intervals is equality up to $o(1)$ of the two conditional positive frequencies of $W_1$ on the classes $Z(H)=+1,-1$, since these classes each have weight $1/2$ and $W=W_1 Z(H)$ there.

There is no established deviation of $\mu_N$ from uniformity or proof of the conditional equality. The twists $Q_a$ preserve the original unknown sextic product. The relative distributions alone permit an arbitrary choice of the common sign.

## Checks

Run the [verifier](../../code/verify/pr93_orbit/verify_original_balanced_bridge.py) with Python 3.10+ and SymPy. Symbolic flex and boundary identities and exact rational checks at the 48 odd points from 3 through 97 passed. The small comparison using the archived factorization assumptions gives

| n | W | Z(H) | $W_1$ | $W_2$ |
|---:|---:|---:|---:|---:|
| 3 | - | - | + | - |
| 5 | - | - | + | + |
| 7 | + | - | - | - |
| 9 | + | - | - | - |

Twisted signs in this table are formula evaluations. No independent root-number engine or full CI was run. The local execution used the helper and archived rows supplied directly from the GitHub connector.