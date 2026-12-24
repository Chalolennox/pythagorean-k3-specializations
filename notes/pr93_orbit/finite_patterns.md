# Six norm returns and twelve twin-prime slots

**Proof given, independent human review pending.** AI-assisted with ChatGPT (GPT-6). The supporting local enumerations are finite observations. Use the [index](README.md) for the transfer conventions.

## What the norm vector measures

For an odd index write $U=u+v$ and

$$
H=v^8(t^2-1)^3(1+t^2)d(t)/64,\qquad e=v_3(H).
$$

Here $H$ is the homogeneous octic, with coefficients listed in [the six-return verifier](../../code/verify/pr93_orbit/verify_six_norm_returns.py). For positive odd $a$ put $\eta(a)=(-1)^{(a-1)/2}$. This sign counts modulo two the primes $3\bmod4$ of odd valuation. The vector is

$$
(\eta(|F_n|),\eta(|U|),(-1)^e,\eta(|H|/3^e)).
$$

As $u\equiv0$ and $v\equiv1\bmod4$ on the odd branch, $F_n,U,H$ reduce to $3,1,3\bmod4$. Thus the vector equals
$(-\operatorname{sgn}F_n,\operatorname{sgn}U,(-1)^e,-(-1)^e\operatorname{sgn}H)$.
A positive coordinate permits an even number of inert primes.

Use the normalized real phase $\{n\omega\}$ with $\omega$ as in the [rotation calculation](../original_transfer_sturmian_encoding.md). Intersect the 64 CRT classes in the verifier with phase $(0.54,0.55)$. Each intersection has positive density by irrational rotation. The verifier uses the existing angular bounds in [the rotation certificate](../../code/verify/pr93_sturmian_return_gap_certificate.py) and [negative returns](../../scripts/verify_odd_negative_returns.py). At offsets 8 and 12 the distance to phase zero is below 0.1015, inside the positive-sextic arc. At the other four it lies between $1/2-\omega$ and the boundary corresponding to the positive root of the octic near $t=0.95865$. In particular $d>0$ at all six positions.

| Offset | 0 | 4 | 8 | 12 | 16 | 20 |
|---|---|---|---|---|---|---|
| $e$ | 2 | 4 | 1 | 1 | 4 | 2 |
| Full vector | ++++ | ++++ | ---+ | ---+ | ++++ | ++++ |
| Both control signs | + | + | − | − | + | + |
| No odd-valuation inert prime through 10,000 across the three factors | yes | yes | no | no | yes | no |

The check walks the complete reduced orbit for each prime from 5 through 10,000 and verifies the required depths for $U,H$, including the separate 3-adic calculation. All sextic hits in this range are eligible split primes. The six independent choices are 2293, 4133, 3541, 197, 4637 and 6701, in column order. Thus every **truncated** correction word occurs with the same inert data. The full correction under eventual $W=-1$ would have to be `--++--`. This places an explicit requirement on the unexamined factors for each of the 64 choices.

## The shortest step within the odd branch

Let $a=1/2-\omega$. The [gap-two verifier](../../code/verify/pr93_orbit/verify_twin_gap_two.py) bounds the real integral by integer intervals, obtaining $0.203<a<0.206$. The condition $U>0$ requires phase in $(a,1-a)$, since the points with $x=2$ are $T\pm P$. The phase step is $-2a$ modulo one. A wrapped step out of this interval cannot land back in it immediately. Therefore three successive positive $U$ would require starting phase above $5a$ and below $1-a$, impossible. Two consecutive all-positive vectors do occur. For phase $(0.640,0.650)$ both distances from zero are in $(a,2a)$, so $1/4<x<2$, $F_n<0$, $U>0$ and $H<0$. For $n\equiv17\bmod 2\cdot3^6$ the two octic depths are 2 and 4. These are strict conditions, compatible with each class below.

## A fixed set of 24 primes

The twelve pairs in [the local table](../../code/verify/pr93_orbit/orbit_local.py) begin with $(128657,128659)$ and $(159671,159673)$. Each pair consists of actual twin primes dividing the sextic at its assigned position $n+2j$, $0\le j<12$. The indices themselves need not be prime. The verifier checks each assigned normalized value $F(t_{n+2j})\equiv p\bmod p^2$ and excludes that prime at all eleven other slots. Switching the inert member changes eligibility while preserving valuation one. A period $r$ with $[r]P=O\bmod p$ gives period $pr$ modulo $p^2$ by the formal group. Direct CRT combination with the 3-adic condition produces **4,096 distinct classes** giving all twelve-bit eligible words. For adjacent odd sextics the disjointness above 3 also follows from the [lag-two resultant](../twin_cutoffs_lag_two.md), replayed here.

Let $B$ be the sign from just these 24 primes, and $T=W B$ the remaining sign. The following are exact statements about $-B$. They become necessary statements about $T$ on all sufficiently late blocks if $W$ is eventually negative.

* On any window of length at most 115 in odd slots, every word with at most sixteen plus signs is possible. With seventeen plus signs it is possible exactly when their positions are not all congruent modulo three. More plus signs are impossible. In particular every length-17 word occurs and the only missing length-18 word is all plus.
* On the constructed 4,096 classes, in slots $-114$ through $6812$ inclusive, the positive slots are precisely both endpoints, the chosen positive slots in $0,\ldots,11$, and slot 1268 if and only if slot 1 is positive. Choosing all central signs negative gives a return gap of **6,926 odd slots**.

For the first claim, [verify_tail_patterns.py](../../code/verify/pr93_orbit/verify_tail_patterns.py) enumerates eligible residues in the coordinate $(n-1)/2$. Seventeen primes are active and the least repeated-hit separation is 115, attained at 159673. Thus each can supply at most one hit. Fourteen periods are independent of all the others. The remaining three share pairwise gcd 3. Prime 2391091 allows hits at residues 0 or 2 modulo 3, and 2725691 and 2733331 allow only residue 1. By choosing the starting residue one can assign two targets of one residue and a third of a different residue. Any unused prime can avoid the entire window. With seventeen targets this is feasible precisely when more than one residue occurs, by pigeonhole. With fifteen or sixteen targets, the one or two extra positions can always be assigned. The CRT supplies all required placements. For the second claim the same verifier translates each hit set through the longer window and takes symmetric differences for every choice. These results give no upper bound for return gaps of the full correction.
