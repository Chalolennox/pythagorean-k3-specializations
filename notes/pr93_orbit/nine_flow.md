# One continuous flow for the original and companion through 9P

PR #93. AI-assisted with ChatGPT (GPT-6). Independent review pending. This is a **finite fit of the common sign** on the $nP$ branch. The driver and the relative-sign calculation are exact. The readout uses a single fixed threshold selected from the sample. The archived original signs assume primality of the listed large factors.

## Model

Time $s$ advances one integer per addition of $P=(1,1)$ on $J:y^2=x^3-2x^2+2x$. Use

$$
\kappa=\int_0^1\frac{dz}{\sqrt{1-2z^2+2z^4}}
=1.19350047131850136\ldots .
$$

Solve the autonomous equations

$$
\dot r=\kappa v,\quad
\dot v=\kappa(-1+4r+3r^2-10r^3),\qquad
(r(1),v(1))=(0,-1).
$$

At $s=n$ set $r_n=r(n)$, $t_n=-2r_n/(1-r_n)$ and $p_n=(-1)^n$. If a continuous parity state is wanted, solve $\ddot p=-\pi^2p$ with $p(1)=-1,\dot p(1)=0$. The observed values are $p(n)=p_n$.

Use the sextic $F(t)=t^6-30t^4-24t^2-1$ and the [transfer function](../original_orbit_nodal_transfer_density.md)

$$
A=\frac{1-t^2}{1+t^2},\quad B=\frac{2t}{1+t^2},\quad
X=144-6B/A,\quad d(t)=X^3+4AX-8B .
$$

At the sample indices the controller is

$$
G_n=p_n\operatorname{sgn}F(t_n),\qquad
R_n=-p_n\operatorname{sgn}d(t_n),\qquad
\widehat C_n=p_n\operatorname{sgn}(9r_n^2-1),
$$

$$
\boxed{\widehat W_n=G_n\widehat C_n,\qquad
\widehat V_n=R_n\widehat W_n.}
$$

The first factor is the [matched control](../genuine_common_twist_transfer_square.md). The second is the exact vertical law here, including the parity factor required for **even** $n$. At $n\equiv\pm12930364\bmod47965488$ one must additionally include the exceptional local factor at 767397887. The [implementation](../../code/verify/pr93_orbit/verify_nine_flow.py) rejects those classes. The third factor is the fitted common correction. The two outputs satisfy the exact transfer check even when the fit misses both signs.

## Why the ODE gives the elliptic orbit

Put $r=(x-1)/(x+1)$ and $v=-4y/(x+1)^2$. Then

$$
v^2=Q(r)=(1-r^2)(1-2r+5r^2),\qquad
\tfrac12Q'(r)=-1+4r+3r^2-10r^3.
$$

The flow preserves $v^2-Q(r)$ and stays on the compact real oval through $(0,-1)$. The regular coordinates at infinity are $(1,0)$, so the ODE passes through the identity without a pole. Away from turning points it gives $dx/ds=-2\kappa y$, hence constant velocity in the elliptic integral coordinate. The time from infinity to $P$ on the positive sheet is

$$
\frac{1}{2\kappa}\int_1^\infty\frac{dx}{\sqrt{x^3-2x^2+2x}}=1
$$

by $x=1/z^2$. Translation invariance of the elliptic differential now gives the point $nP$ at every integer time. This is the same real rotation as in the [odd observer](vertical_observer.md), sampled twice as often.

## How the threshold was obtained

For the original signs at $1\le n\le9$, label each observation by $W_n\operatorname{sgn}F(t_n)$. In the variable $|r_n|$ all negative labels precede all positive ones. The full open interval of exact separating thresholds for this sample is

$$
\frac{2047837}{7978405}<\tau<\frac{365693412159}{1094168607041}.
$$

Its endpoints are the observations at $6P$ and $8P$. We chose $\tau=1/3$ for the rational factorization

$$
9r^2-1=\frac{4(2x-1)(x-2)}{(x+1)^2}.
$$

Thus the fitted original flips the sign of $F$ precisely on $1/2<x<2$. One boundary coincides with the transfer pole $t=-1$. In the [octic representation](../full_circle_nodal_transfer.md) $d=64H(t)/((t^2-1)^3(1+t^2))$, set $F_*=(1-r)^6F(t)$ and $H_*=(1-r)^8H(t)$. Since $t^2-1=(3r-1)(1+r)/(1-r)^2$, the factor $3r-1$ cancels from the companion sign. This gives the equivalent direct readouts on the samples

$$
\widehat W_n=\operatorname{sgn}((9r_n^2-1)F_*),\qquad
\widehat V_n=-p_n\operatorname{sgn}((3r_n+1)F_*H_*).
$$

The pole alignment motivates the particular threshold within the fitting interval. [Boundary reciprocity](boundary_reciprocity.md) gives a separate arithmetic characterization of the two factors and an exact Jacobi formula for the fitted sign. Agreement with the original root number at all indices remains open.

## Reproduction

| $n$ | $r_n$ rounded | $G_n$ | $\widehat C_n$ | $R_n$ | $\widehat W_n$ | $\widehat V_n$ |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 0 | + | + | + | + | + |
| 2 | −0.600000 | − | + | − | − | + |
| 3 | 0.689655 | + | − | + | − | − |
| 4 | 0.412197 | − | + | − | − | + |
| 5 | −0.970196 | + | − | − | − | + |
| 6 | 0.256672 | − | − | − | + | − |
| 7 | 0.859824 | − | − | + | + | + |
| 8 | −0.334220 | − | + | − | − | + |
| 9 | −0.192936 | + | + | + | + | + |

Run `python3 -B code/verify/pr93_orbit/verify_nine_flow.py` from the repository root. The fourth-order Runge–Kutta solver uses 512 steps per unit of time, without orbit points or root signs as inputs. At integer times through 12 its two states agree with exact rational coordinates to within $10^{-7}$ and every readout matches the rational evaluation. The verifier also checks the algebraic identities symbolically. For indices 2 through 9 both outputs agree with the [archived base and octic rows](../period9_global_signs.csv). The original is recomputed from [factor data](../../data/factorizations.json). At $P$ the empty original support and transfer give $(+,+)$.

The same rule gives $(-,+)$ at $12P$, consistent with the archived original sign and the exact transfer. This sample lies outside the fitting set and was already known. The outputs $(+,-)$ at $10P$ and $(+,+)$ at $11P$ are unverified model values. There is no assertion that the fit holds beyond the checked data.

For all indices where the exact transfer is supplied, a single residual input $E_n=W_n\widehat W_n$ restores the true pair via $(W_n,V_n)=E_n(\widehat W_n,\widehat V_n)$. On the nine samples $E_n=+1$. A shared error $E_n=-1$ is invisible in the vertical product. Deriving this residual from independent arithmetic information remains the open issue.
