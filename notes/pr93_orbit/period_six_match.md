# Recurrence of the five observed odd-index bits

PR #93. AI-assisted with ChatGPT (GPT-6). Proof given, independent human review pending. The model and finite-prime results are unconditional. Recurrence for the actual all-prime correction remains open.

Put $n=2j+1$, $j\ge0$. The [initial-zero oscillator](vertical_observer.md) gives the target

$$
p_j=[j\equiv2\bmod 3]\oplus(j\bmod2)=(011100)^\infty_j .
$$

Write $c_j=[C_n=-1]$ for the actual correction bit and $\widehat c_j$ for the [fitted correction](nine_flow.md). The archived sample, with its large-prime assumptions, establishes `01110` through $9P$. It does not establish the sixth bit at $11P$. The following results distinguish a single match, the five-bit word and a whole period.

## Actual correction and positive signs

Let $G_n=-\operatorname{sgn}F_n$ on odd indices and $R_n=W_nV_n$. Then $W_n=G_n(-1)^{c_j}$ and $V_n=R_nW_n$. Define the match indicator $M_j=[c_j=p_j]$ and the comparison sign $Z_j=G_n(-1)^{p_j}$. We have

$$
W_n=(2M_j-1)Z_j.
$$

There is a simple two-position test. Since $p_{j+3}=1-p_j$,

$$
C_n=C_{n+6}\quad\Longleftrightarrow\quad M_j+M_{j+3}=1.
$$

Thus infinitely many equal pairs at lag six suffice for infinitely many matches. If matches are finite then the actual bits eventually follow the exact complement `100011` in the given phase, forcing $C_{n+6}=-C_n$ for every sufficiently large odd $n$. The lag relation alone does not force this particular complement.

On each of the six classes of $j\bmod6$ the same real rotation is equidistributed, and $p$ takes each value on three of the classes. Therefore $Z$ takes each sign with density $1/2$, even on conditioning on either value of $R$. This uses the [real transfer on odd indices](../original_orbit_nodal_transfer_density.md). The conclusions are as follows.

* If either $W$ or $V$ is eventually constant, or has one sign with density one, individual matches have density exactly $1/2$.
* If matches occur only finitely often, or even with density zero, both curves have positive-sign density $1/2$. In fact the pair frequencies in order $(++,+-,-+,--)$ are $((1-\gamma)/2,\gamma/2,\gamma/2,(1-\gamma)/2)$ with $\gamma$ the [opposition density](../original_transfer_sturmian_gap_law.md) on odd indices. Outside matches the pair equals $(-Z,-RZ)$. **Conditional consequence.** Zero match density would suffice for positive-sign infinitude. The density hypothesis remains open.
* More quantitatively, if $m_N$ and $w_N$ are the match and original positive fractions in the first $N$ odd positions, then $|w_N-1/2|\le\min(m_N,1-m_N)+o(1)$. Compare $W$ separately with $-Z$ and $Z$. The same estimate holds for the companion.

For the full observed word, whenever $c_j\ldots c_{j+4}=01110$, the signs at the endpoints are $W_n=G_n$ and $W_{n+8}=G_{n+8}$. These controls cannot both be negative. In fact the displacement by $8P$ has distance $\|8\omega\|>\ell$ by the [negative-return calculation](../odd_negative_returns.md). Hence

$$
c_j\ldots c_{j+4}=01110\quad\Longrightarrow\quad
W_n=+1\ \text{or}\ W_{n+8}=+1.
$$

Infinitely many such blocks would establish infinitely many positive original signs. Under eventual negativity no sufficiently late such block exists, even though individual matches would still have density one half.

## Exact recurrence in the fitted model

In the real phase $z=\{n\omega\}$ with $\omega=q(P)$ and $q(x)$ the [normalized elliptic integral](../original_transfer_sturmian_encoding.md), put $b=q(2)=1/2-\omega$ and $a=q(1/2)$. The model bit is one exactly when $x<1/2$ or $x>2$, equivalently $\|z\|<b$ or $\|z\|>a$. No rational orbit point hits either threshold. As for $Z$, the phase is equidistributed on every class of $j\bmod6$, so individual matches have density exactly $1/2$.

For aligned starts $j\equiv0\bmod6$, i.e. $n\equiv1\bmod12$, the following three conditions are equivalent.

1. The first five model bits are `01110`.
2. The first six model bits are `011100`.
3. $3-a-8\omega<z<a$.

In this interval the seventh bit is one, while the target requires zero. Both aligned words thus have relative start density

$$
2a+8\omega-3=0.09600436854857636\ldots
$$

among $n\equiv1\bmod12$. For example $n=1,133,265$ are model starts. Over all possible starting phases $j\bmod6$ the exact maximum lengths of consecutive matches are $6,5,4,3,2,7$, respectively. The model cannot follow the target indefinitely.

For the interval proof the [verifier](../../code/verify/pr93_orbit/verify_period_six_match.py) sorts the translated cuts $b,a,1-a,1-b$ shifted by $-2k\omega$ for $0\le k<8$ modulo one. Equal affine forms are merged before sorting. The value at zero initializes the words, then each boundary flips its associated bits. The matching cells for lengths five and six are contiguous with endpoints $3-a-8\omega$ and $a$. Every open cell recurs by irrational rotation. For rational certification, use the [angle bounds](vertical_observer.md) and
$a=1/2-(1-2\omega)I(1/\sqrt2)/(2I(1))$ where $I(U)$ integrates $2/\sqrt{z^4-2z^2+2}$ from 0 to $U$. Rescaling to $[0,1]$ permits 72 binomial terms with a tail bounded by $2^{-71}$ before the common prefactor. The displayed decimal is numerical. The verifier proves $0.09600436854<2a+8\omega-3<0.09600436856$.

## A different result at every finite prime cutoff

For every fixed $B\ge3539$ the correction retaining all primes through $B$ realizes **every eight-bit word** on positive arithmetic progressions of starts $n\equiv1\bmod12$. In particular it can match the eight-bit target `01110001`, which is impossible in the fitted model. This also works if primes through 467 are omitted. This is a smaller-window version of the [untwisted construction](../untwisted_256.md).

Assign the primes $1483,1811,2131,2267,2339,2851,3083,3539$ to offsets $0,2,\ldots,14$ in order. For each prime $p$ the verifier checks that $p\equiv3\bmod4$, that its reduction order $r$ is prime and that all sixteen primes $p,r$ are distinct and prime to 12. It walks the whole orbit to select an eligible or ineligible hit at one slot with no hit at the other seven. The [transcript](../data/pr93_orbit_replay.txt) gives the residues. It checks differing values of $F$ modulo $p^2$ one period apart at the selected hit. Thus translation by $rP$ has formal depth one and the target is simple. On fixing the residue modulo $r$, the valuation is the distance in $p$-adic digits to a unique lift of the zero. Indeed at each depth the next digit has an invertible affine effect after division by the current power of $p$, by formal multiplication and the nonzero derivative.

To see that additional retained primes cannot prevent the choices, take a profinite start satisfying the stated congruences and set the eight selected $p$-adic coordinates at their lifted zeros. All other retained primes can be kept away from exact zeros simultaneously. At any such prime $q$ the zero set in the free coordinates has empty interior: keeping the order class fixed, one may vary the $q$-adic coordinate in every open neighborhood, moving through infinitely many points in the formal group as $P$ is nontorsion. There are only finitely many target points. Avoid the finite union of closed zero sets and choose a cylinder freezing every other contribution. Vary each selected coordinate at greater depth to attain either parity of valuation. Inertness makes the correction toggle regardless of eligibility. All choices now hold on ordinary arithmetic progressions by CRT. The progression depends on the cutoff. No passage to the infinite product is justified.
