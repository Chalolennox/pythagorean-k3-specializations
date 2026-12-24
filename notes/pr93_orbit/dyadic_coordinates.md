# Orbit addition at every dyadic precision

**Proof given, independent human review pending.** AI-assisted with ChatGPT (GPT-6). The numerical checks below are finite observations.

Let $J:y^2=x^3-2x^2+2x$ and $P=(1,1)$. For $Q\in\langle P\rangle$ define

$$
\Phi_k(Q)=z(2Q)/2\bmod 2^k,\qquad z=-x/y,\quad z(O)=0.
$$

The argument $2Q$ lies in the formal group because $2P=(1/4,-5/8)$ has $z=2/5$ and reduces to the identity. In particular the division by two is integral at 2.

## An exact addition law

Use the chart $[z:-1:w]$ with $w=-1/y$. Then

$$
w=z^3-2z^2w+2zw^2.
$$

This defines an odd integral power series $w(z)$ starting with $z^3$. For even $z$ iteration from zero converges 2-adically since the difference of outputs is divisible by twice the difference of inputs. For parameters $z,t$, set $u=w(z),v=w(t)$. The line through them is $w=sZ+h$ with

$$
s=\frac{t^2+tz+z^2-2(t+z)u+2u^2}{1+2t^2-2t(v+u)},\qquad h=u-sz.
$$

Subtract the two curve equations and take the formal divided difference to obtain this formula. It specializes to the tangent at $t=z$. Substitution of the line into the cubic gives leading coefficient $1-2s+2s^2$ and quadratic coefficient $-2h(1-2s)$. The third intersection is the negative of the sum, and negation changes the sign of the parameter. Thus for $z=2a,t=2b$ the law is

$$
a\boxplus b=a+b-h\frac{1-2s}{1-2s+2s^2}\pmod{2^k},
\qquad
\Phi_k(Q+R)=\Phi_k(Q)\boxplus\Phi_k(R).
$$

Both denominators are odd. This includes inverse pairs and the identity. Computing the correction term needs only $2a,2b$ modulo $2^k$, since the division by two has already been performed symbolically.

## Kernel and precision

Before division the sum parameter is $z+t$ plus integral terms of degree at least three. For even nonzero $z$, doubling increases its valuation by exactly one, since $3v_2(z)>1+v_2(z)$. An odd multiple preserves the valuation by the same expansion. Starting with $2P$ gives

$$
v_2(z(2nP))=1+v_2(n)\quad(n\ne0).
$$

Hence two labels agree exactly when their indices agree modulo $2^k$. The labels form a cyclic group of order $2^k$ under $\boxplus$. The compatible family over all $k$ separates all rational multiples of $P$. No fixed finite label can do so. On $O,P,\ldots,NP$, $\lceil\log_2(N+1)\rceil$ bits suffice and are minimal by counting. For 64 bits the period in $n$ is exactly $2^{64}$.

## Where ordinary integer addition stops working

We have $s$ of order at least two and $h=-zt(z+t)$ up to terms of degree at least five. The fraction multiplying $h$ differs from 1 by a multiple of $s^2$. Thus

$$
a\boxplus b\equiv a+b+8ab(a+b)\pmod{32}.
$$

The product $ab(a+b)$ is even. Since $\Phi_k(P)=1/5\bmod 2^k$ and $1/5\equiv13\bmod32$, ordinary addition works through four bits. For five bits the increment from $n$ to $n+1$ is $13+8n(n+1)$ modulo 32 by reduction modulo four. Summing, or checking the difference and the initial value, gives for all integers $n$

$$
\Phi_4(nP)=13n\bmod16,\qquad
\Phi_5(nP)=13n+16\binom{n+1}{3}\bmod32.
$$

The binomial coefficient is odd just for $n\equiv2\bmod4$ by inspection of the three consecutive factors. At $2P$ the five-bit label is 10 whereas $2\cdot13=26$. Four bits are maximal for ordinary linearity in this particular parameter. Other coordinates, including the index itself, can have a different addition law.

## Exact checks and sign information

The [sample check](../../code/verify/pr93_orbit/orbit_sample.py) computes

$$
t_{12}=\frac{715261479620720863226721359}{772197012066820054261251600}.
$$

The reduced numerator and denominator of $-x(24P)/(2y(24P))$ reduce to $(12,1)$ modulo 16. The labels are `1100` and `11100` at four and five bits. [orbit64.py](../../code/verify/pr93_orbit/orbit64.py) compares all nonnegative sums with $i+j\le64$ to rational addition and checks the [nine-point CSV](../data/pr93_orbit64.csv). Its final column samples 64 consecutive odd-index changes from the [designated correction](correction_translation.md), earliest first. The preceding binary column displays a single local coordinate, most significant bit first.

At $n=1,17,33,49$ the common label `1101` has control pairs $(+,+),(-,-),(+,+),(+,-)$ respectively. Each of the three pairs holds on an open real arc by continuity. Every odd residue class at every fixed precision visits each arc infinitely often by irrational rotation. The fourth pair $(-,+)$ is impossible on odd indices because $F>0$ forces $t<-\sqrt{30}$ and then $d>0$. In particular, eventual $W=-1$ would require both correction signs in every such class. Even the finite five-prime change is not determined by $\Phi_{64}$, as $1$ and $1+70\cdot2^{64}$ give different changes at identical labels.
