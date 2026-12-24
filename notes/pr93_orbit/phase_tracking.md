# Continuous-time description of the gap-two control

PR #93. AI-assisted with ChatGPT (GPT-6). Proof given, independent human review pending. The reference and required compensation are exact. The two tracking laws below are **models** for comparison. Neither law has been derived for the omitted prime product.

## Exact sampled system

Use turns as the phase unit and put $\omega=0.29567987352534367\ldots$ for the angle of $P$ and $\ell=0.20386731291947445\ldots$ for the length of the [negative reference arc](../odd_negative_returns.md). These constants denote the real integrals in the linked note. Put

$$
f(\theta)=\cos(\pi\ell)-\cos(2\pi\theta),\qquad G(\theta)=\operatorname{sgn}f(\theta).
$$

On the full odd subsequence, $\dot\theta=2\omega$, $\theta(0)=\omega$, with phase modulo one. At each integer $j$, $G(\theta(j))=\widetilde W_{2j+1}$ exactly since the negative arc is centered at zero. The two coordinates $(\cos(2\pi\theta),\sin(2\pi\theta))$ obey a linear harmonic oscillator. Taking a sign is a nonlinear observation.

For the [six-position test](gap_two_loop.md), use the separate time variable $s$ counting whole blocks along

$$
n_s=a+Ms,\qquad a=172831,\quad M=19033609371972.
$$

Set $\theta(0)=a\omega$ and $\dot\theta=\nu=\{M\omega\}$ on the circle. The six slots of a block use phase offsets $\beta_i=2i\omega$, $0\le i\le5$. The known correction signs through 467 are $K=(+,-,-,+,+,-)$, with change bits `10101`. Denote by $H_i(s)$ the actual remaining correction signs at integer samples. The edge signs required for a constant original sign within the block are

$$
D_i(\theta)=K_i K_{i+1}G(\theta+\beta_i)G(\theta+\beta_{i+1}),\qquad 0\le i<5.
$$

Indeed the **actual** error satisfies

$$
W_{n_s+2i}W_{n_s+2i+2}
= D_i(\theta(s))H_i(s)H_{i+1}(s).
$$

One mismatch gives both original signs. Perfect edge agreement leaves the common sign of the six vertices undetermined. For a prescribed common sign $\sigma$, the unique vertex assignment is $H_i^*=\sigma K_i G(\theta+\beta_i)$.

One oscillator thus supplies all five required edges. Each is the sign of a trigonometric polynomial of degree two, by multiplying the two shifted copies of $f$. The degree is minimal for a single trigonometric-polynomial threshold in this phase. Its sign has four distinct changes per turn since the adjacent negative arcs have disjoint closures. A nonzero degree-one trigonometric polynomial has at most two zeros per turn. Density of the sampled phases preserves the obstruction to a lower degree.

## Two attracting error laws with different sampled behavior

Consider a tracker with phase $\phi=\theta+d$, where $d$ is a signed error on a real lift. Give its five outputs the signs $D_i(\phi)$. At a threshold choose either sign consistently. The reference samples never lie on a threshold. This postulates access to phase error and is a mathematical comparison system.

For $\lambda>0$, compare

$$
\dot d=-\lambda d,\quad d(t)=d_0 e^{-\lambda t},
\qquad
\dot d=-\lambda d^3,\quad d(t)=\frac{d_0}{\sqrt{1+2\lambda d_0^2t}}.
$$

Both attract $d=0$. For $V=d^2/2$, the derivatives are $-\lambda d^2$ and $-\lambda d^4$ respectively. They have different consequences for the sampled signs.

### Exponential error gives only finitely many mismatches

Each threshold corresponds to a fixed algebraic point $Q$ on $J:y^2=x^3-2x^2+2x$ with $x=1+r$, where $r$ is the positive root of $F(t)=t^6-30t^4-24t^2-1$. The two signs of $y$ give the endpoints. They are algebraic and have irrational $x$ by the rational root test. Every integer multiple of $P$ is rational and avoids both endpoints.

For $n=a+Ms+2i$, distance on the circle to an endpoint of phase $\theta_Q$ is $|n\omega-\theta_Q-m|$ for a nearest integer $m=O(s+1)$. Multiplying by the fixed real period gives a nonzero linear form in two fixed elliptic logarithms and the period. Apply S. David's lower bound in the form of [N. Tzanakis, Section 7, Theorem 7.1](https://users.math.uoc.gr/~tzanakis/Papers/Ellqua-v2.pdf#page=29). One takes a number field containing both points, coefficients $n,-1,-m$ and denominators one. The field and heights are fixed. The rational change $X=4x-8/3$, $Y=8y$ gives the short model $Y^2=X^3+(32/3)X+1280/27$ and sends $P$ to $(4/3,8)$, also used in [Example 7](https://users.math.uoc.gr/~tzanakis/Papers/Ellqua-v2.pdf#page=28). Normalization by the real period absorbs the coordinate scale.

Thus for all large $s$, with a fixed $C>0$, the minimum distance over all six slots and both endpoints is bounded below by

$$
\exp\left(-C\log s\,(\log\log s)^4\right).
$$

This exceeds $|d_0|e^{-\lambda s}$ eventually. The tracker therefore agrees with every reference vertex threshold and all five required edge outputs from some sample onward. The argument also works for any error $O(\exp(-c s^\gamma))$ with $c,\gamma>0$. We do not estimate the starting index.

### Cubic damping gives infinitely many mismatches of density zero

Assume $d_0\ne0$. The twelve threshold locations $\pm\ell/2-\beta_i$ are distinct by the [certified six-slot partition](../../code/verify/pr93_orbit/verify_gap_two_loop.py). For sufficiently small $|d|$, crossing one changes just one vertex and hence at least one edge. As $d(s)\to0$, equidistribution bounds the upper density of mismatches by the measure of arbitrarily small fixed neighborhoods of those thresholds. That density is zero.

For infinitude take a continued-fraction convergent $p/q$ of the irrational $\nu$. On $q\le s<2q$ the phases form a translated grid of spacing $1/q$ perturbed by less than $1/q$ per point. Indeed subtract the common starting phase at $q$ and use $|\nu-p/q|<1/q^2$. The minimum magnitude $m_q$ of the phase error in that block is of order $q^{-1/2}$. Just before one chosen threshold in the direction of the error, take the interval of distances between $m_q/4$ and $m_q/2$ from that threshold. Every sample in the interval crosses that boundary, and no other one for large $q$. The grid bound gives at least $qm_q/4-O(1)$ such samples, tending to infinity. In particular there are arbitrarily late mismatches, even though their density vanishes.

The same proof works if $d(s)\to0$ has eventually fixed sign and $q\min_{q\le s<2q}|d(s)|\to\infty$ along an unbounded sequence of convergent denominators. It covers fixed-sign errors comparable to $s^{-\gamma}$ with $0<\gamma<1$. No sharp dichotomy at power one is claimed.

## Relation to the actual arithmetic

For a candidate phase tracker define the residual edge signs

$$
R_i(s)=H_i(s)H_{i+1}(s)\,D_i(\phi(s)).
$$

Then the exact original edge is $R_i(s)D_i(\phi(s))D_i(\theta(s))$. The residual is the unmodeled prime input. The two stability results tell us what would happen with $R_i(s)=+1$ eventually. Under cubic damping with $d_0\ne0$ this would give infinitely many original signs of each kind. Under exponential damping it would give eventual within-block agreement, which alone cannot fix the absolute signs. There is no proof that the arithmetic realizes either tracker. In particular, initial convergence of an experimental phase estimate would not distinguish the two behaviors.

The [numerical check](../../code/verify/pr93_orbit/verify_phase_tracking.py) uses $d_0=0.1$ turns and $\lambda=1$, counts blocks with at least one wrong edge and repeats at 45 and 70 decimal digits. It also checks the coordinate transformation symbolically and the reference against the first thirteen odd rational multiples. The [replay](../data/pr93_orbit_replay.txt) reports model outputs only. The proof of eventual agreement is independent of this numerical run.
