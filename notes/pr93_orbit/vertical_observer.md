# Coupled original and companion with an exact vertical check

PR #93. AI-assisted with ChatGPT (GPT-6). **Proof given, independent human review pending.** On the odd $nP$ branch the vertical law and the interval conclusions below are exact, subject to the linked transfer results. The continuous feedback gain and phase-error laws are modeling choices. Neither absolute sign is determined by the vertical product alone.

## One oscillator and two outputs

Write $h=\omega$ for the angle of $P$ in turns and $\ell$ for the [negative reference arc length](../uncorrected_gap_two.md). With $a,b,c$ from the [odd transfer](../original_transfer_sturmian_encoding.md), let $c_u=\cos(2\pi u)$. On odd indices $n=2j+1$ use the oscillator

$$
\dot X=-4\pi hY,\qquad \dot Y=4\pi hX,\qquad
(X(0),Y(0))=(\cos(2\pi h),\sin(2\pi h)).
$$

At integer time $j$, $X=\cos(2\pi nh)$. Put

$$
G=\operatorname{sgn}(c_{\ell/2}-X),\qquad
R=\operatorname{sgn}((X-c_a)(X-c_b)(X-c_c)).
$$

The second threshold is negative on $A=[a,b)\cup[c,1-c)\cup[1-b,1-a)$ in phase, ignoring endpoints which the orbit avoids. The [vertical identity](../original_orbit_nodal_transfer_density.md) and [shared correction](../genuine_common_twist_transfer_square.md) therefore give

$$
(\widetilde W_n,\widetilde V_n)=(G,RG),\qquad
(W_n,V_n)=C_n(G,RG),\qquad W_nV_n=R_n=R.
$$

The oscillator and two thresholds generate both controls and the exact relative sign. The same arithmetic input $C_n$ acts on both outputs. These are threshold degrees one, three and four in $X$ for $G,R,RG$. Each is minimal for a polynomial sign in $X$ since the required interior sign changes are distinct.

## Which error is observable?

For candidate signs $(w,v)$ the parity check is $S=R_nwv$. An error at exactly one output gives $S=-1$. An error at neither or both gives $S=+1$. A trusted $w$ reconstructs $v=R_nw$ and conversely. Without a trusted side, the failed check cannot locate the error. At a correct check the common sign may still be wrong.

For a continuous observer, on one sampling interval hold $R_n$ fixed and let $u,v$ be real estimates of the two signs. Choose $\lambda>0$ and set

$$
\dot u=-\tfrac{\lambda}{2}(u-R_nv),\qquad
\dot v=-\tfrac{\lambda}{2}(v-R_nu).
$$

In coordinates $m=(u+R_nv)/2$ and $z=(u-R_nv)/2$ this is exactly

$$
\dot m=0,\qquad \dot z=-\lambda z .
$$

At a new sample transport the estimate by $v\gets R_{n+2}R_n v$ before applying the next flow. This leaves $m,z$ unchanged at the switch. The true signs have the same transport with an extra common multiplier $W_{n+2}W_n$. Thus only the relative error decays. If the estimates are opposite after alignment the symmetric flow tends to zero and gives no decision. A trusted input can instead be held fixed with the other driven toward it.

The four possible transitions all occur in the archived sample, assuming the listed large primalities. The [verifier](../../code/verify/pr93_orbit/verify_vertical_observer.py) compares against the [base and octic rows](../period9_global_signs.csv) for odd indices 3 through 9 and uses $W_1=R_1=+1$.

| $n$ | 1 | 3 | 5 | 7 | 9 |
|---|---:|---:|---:|---:|---:|
| Original | + | − | − | + | + |
| Companion | + | − | + | + | + |
| Vertical | + | + | − | + | + |

In particular $1\to3$ changes both signs without a vertical change. The two successive vertical changes $3\to5$ and $5\to7$ come from different curves.

## Two past readings determine six control pairs

**Prediction.** If $n\ge11$ is odd and $R_{n-10}=R_n=-1$, the following holds without knowing $C$.

| Offset | 0 | 2 | 4 | 6 | 8 | 10 |
|---|---:|---:|---:|---:|---:|---:|
| $R$ | − | + | + | + | + | + |
| $\widetilde W$ | + | − | + | + | + | + |
| $\widetilde V$ | − | − | + | + | + | + |

Indeed write $\theta=\{nh\}$ and $v_0=3-10h$. The earlier phase is $\theta+v_0$ modulo one. The [return-gap certificate](../../code/verify/pr93_sturmian_return_gap_certificate.py) bounds the endpoints tightly enough to intersect the three arcs directly. Only the two central arcs overlap, giving

$$
\theta\in A\cap(A-v_0)=[c,1-c-v_0).
$$

The length $10h-2-2c$ is between 0.028539 and 0.028541. This is the relative frequency on **every** fixed progression of odd starts by irrational rotation. The six translates by $2ih$, $0\le i\le5$, give the table. Each lies at distance greater than 0.017 turns from either boundary of $G$. Hence even a phase estimate with error less than 0.017 turns at every slot recovers the whole reference row on these blocks. Use the exact vertical row to get the companion control without relying on an approximate phase near a transfer boundary.

Six consecutive observations ending at the present are the shortest history that can ever determine all five upcoming original control changes, when only the vertical history is supplied and the phase is unknown. By the [minimum return gap](../original_transfer_sturmian_gap_law.md), five readings contain at most one negative. The verifier finds open phase intervals giving at least two different future edge words for each of these six histories. Shorter histories inherit this ambiguity. The two endpoint readings of the six-reading history suffice in the case displayed above. This is a prediction on a subset of starts, consistent with the [global finite-window obstruction](../horizontal_symmetric_difference_private_window_obstruction.md).

Direct rational arithmetic first gives this event at $n=49$, from $39P,49P$, and checks the control table through $59P$. On the [467 progression](gap_two_loop.md) $n=172831+19033609371972s$ the first event is at $s=29$, or $n=551974671960019$. The phase is in $(0.47951257,0.47951258)$. To certify this large index, split the angular integral at one and invert its upper part as in the gap-law certificate. The resulting factors are $\sqrt2(1-(2u^2-u^4)/2)^{-1/2}$ and $2(1-(2u^2-2u^4))^{-1/2}$ on $[0,1]$. Both binomial arguments are between zero and one half. Integrate 90 terms by rational polynomial moments, with remainder at most $2^{-89}$ before the constant factors. This separates all 30 tested phases from the two interval endpoints.

## A pair of competing correction requirements

Intersect the two-reading condition with the 467 progression. In negative-sign bits the six known corrections are $k=011001$. Write $h_{\rm tail}$ for the six negative bits of the correction over primes greater than 467, including inert valuation parity. Let $\Delta$ take consecutive XORs.

$$
w=001001\oplus h_{\rm tail},\qquad
v=101001\oplus h_{\rm tail}.
$$

Consequently

$$
\Delta w=01101\oplus\Delta h_{\rm tail},\qquad
\Delta v=11101\oplus\Delta h_{\rm tail}.
$$

This leaves just one of the twelve [previously necessary words](gap_two_loop.md) for a constant original sign on these blocks. The two candidate words differ in their first bit. Every other word forces a sign change on **both** curves. If $W$ is negative throughout, $h_{\rm tail}=110110$, a repetition of `110`. If $W$ is positive throughout, $h_{\rm tail}=001001$. Both require equal tail signs across the three pairs at index difference six. Failure of even one equality forces both original signs within the block. This is a local repetition requirement, without an assertion of period three along the whole sequence.

## An abstract input for the repeated word

Let $j$ count steps of two from a block start. A single frequency with a constant term gives an exact binary **change input** at integer samples,

$$
u(t)=\frac23\big(1-\cos(2\pi t/3)\big),\qquad
b_j=u(j+1),\qquad b_{j+1}=b_j\oplus u(j).
$$

Indeed the samples of $u$ cycle through $0,1,1$, and those of $b$ through $1,1,0$. Equivalently $b_{j+2}=b_j\oplus b_{j+1}$ with $b_0=b_1=1$. The smooth signal satisfies $u''+(2\pi/3)^2(u-2/3)=0$. Only its integer samples are bits. Initializing the same change input with $b_0=0$ gives the complementary word $001001$. This ambiguity matches the common sign left undetermined by the vertical check.

No reset is necessary across block starts. Each $n_s=172831+19033609371972s$ is $1\bmod6$. At $m=n_s+2j$ the required negative-sign bit for the all-negative original is therefore

$$
b^*(m)=[3\nmid m+1]=\frac23\big(1-\cos(2\pi(m+1)/3)\big).
$$

There is also an elliptic realization of this input. On $J$ modulo 3, $2P=(1/4,-5/8)\equiv(1,2)=-P$, so $P$ has order three. Thus $b^*(m)=[(m+1)P\ne O\bmod3]$. This test uses the oriented point since $P$ and $-P$ have the same abscissa but distinct outputs. In particular this period-three extension cannot agree on all signed indices with a function of $t_m$ alone, which is even in $m$. Its specified values on the triggered blocks remain consistent. The prime 3 serves as a reference clock here. No equality with the actual product over primes above 467 is assumed.

## Comparison with the computed odd indices through 9P

Starting at $n=1$ uses the same residue modulo six as the block starts. This compares the proposed extensions outside the specified trigger. It does not test a triggered six-slot block. Use the [archived replay](../data/pr93_orbit_replay.txt) with its large-prime assumptions and write 1 for a negative correction.

| Odd index | 1 | 3 | 5 | 7 | 9 |
|---|---:|---:|---:|---:|---:|
| Correction through 467 | 0 | 0 | 0 | 0 | 0 |
| Remaining correction | 0 | 1 | 1 | 1 | 0 |
| Initial bit 1 | 1 | 1 | 0 | 1 | 1 |
| Initial bit 0 | 0 | 0 | 1 | 0 | 0 |

The [odd-orbit census](../data/pr93_dyadic_levels.csv) gives only one sextic hit through 467 on these indices. At $3P$, 307 is eligible, inert and occurs to exponent one, so the two membership bits cancel. The remaining bits thus equal the full correction bits. The initial-zero extension matches three positions, the initial-one extension two. Neither fits. Indeed the observed edge word `1001` complements the common predicted edge word `0110` at every step. Equivalently the data equal the initial-zero extension XOR $j\bmod2$ for $n=2j+1$ through $j=4$. This finite observation makes no prediction at $11P$.

## Repeat the phase-tracking experiment on both outputs

Keep the actual common correction fixed on the two sides of a comparison. This isolates the effect of replacing the phase $\theta$ by $\theta+d$. The common sign cancels in each error test. If $0<|d|<1/500$ is constant, the neighborhoods crossed at the two $G$ boundaries and six $R$ boundaries are disjoint by the verified endpoint separations. The exact asymptotic proportions on any fixed odd progression are therefore

| Phase-induced errors | Frequency | Vertical check |
|---|---:|---|
| Neither | $1-8\lvert d\rvert$ | passes |
| Companion alone | $6\lvert d\rvert$ | fails |
| Original alone | $0$ | fails if it occurs |
| Both | $2\lvert d\rvert$ | passes |

Thus for these small shifts the check detects three quarters of erroneous pairs and the repair $v=R_nw$ removes every single-output error. The remaining common errors are invisible. This fraction is specific to the small phase-shift model. An independent error in $C_n$ alone is always invisible.

The [numerical experiment](../data/pr93_orbit_replay.txt) repeats the [previous models](phase_tracking.md) on six slots of each of 10000 blocks on the 467 progression. It uses initial error 0.1 turns and unit gain. These offsets can initially exceed the small-shift range. The numbers are phase-only comparisons at 45 and 70 digits, with no evaluation of large unknown prime products. In the exponential model both outputs eventually agree with the exact-phase controls by the same elliptic logarithm argument, since the additional transfer boundaries are also fixed algebraic points and the orbit avoids them. In the cubic model the convergent-grid proof applied separately at a $G$ and an $R$ boundary gives infinitely many undetected common errors and infinitely many detected companion-only errors, each of density zero on a fixed slot. No law for the actual correction follows from the model.
