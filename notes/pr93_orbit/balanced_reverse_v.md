# Both signs when the two tail frequencies sum to one

PR #93. AI-assisted with ChatGPT. Proof given, independent human review pending. Uses the [two-interval bounds](opposite_interval_cutoff.md), [reciprocity comparison](reciprocity_tail_comparison.md) and [auxiliary twist formula](../genuine_common_twist_transfer_square.md).

## Keep the difference of the frequencies

For $W=G B T$ on odd indices use the two opposite G intervals of common length $\ell$, with $q_\pm=\Pr_N(T=-1\mid I_\pm)$. Assume the controlled prefix B has limiting negative frequency b on both intervals. Write $S=q_++q_-$, $D=q_+-q_-$ and $m=1-2b$. For either $\sigma=\pm1$ one has

$$
\Pr_N(W=\sigma)\ \ge\ \ell\max\{|1-S|,\ |m-\sigma D|\}-o(1).
$$

Indeed for a positive sign the two interval lower bounds add to $|1-b-q_+|+|b-q_-|$ up to $o(1)$, and for a negative sign they add to $|b-q_+|+|1-b-q_-|$. Apply $|x|+|y|=\max(|x+y|,|x-y|)$. Thus even for $S\to1$ a common-prefix gap between $|D|$ and $|m|$ forces both signs on positive upper density. For positivity alone it suffices that $D$ fails to converge to m. If the positive density tends to zero then necessarily $(q_+,q_-)\to(1-b,b)$. This is only a necessary condition. The bounds retain the information in the earlier separate inequalities.

## Reverse V as an actual elliptic example

Let $V=-v-u=v(x-2)$, $L=(-1)^{[3\mid n]}$ on odd n and $R_V=(F_n/\lvert V\rvert)=-L\operatorname{sgn} V$ by [boundary reciprocity](boundary_reciprocity.md). Use $R_V$ as the correction to $G=-\operatorname{sgn}F_n$. The resulting sign is realized on the auxiliary curve

$$
E_n^*=B_0^{(-L F_n V)},\qquad B_0:\ y^2+y=x^3-x^2-7x+10.
$$

Indeed F and V are units at 11 by the subgroup calculation in the linked notes, and the conductor-121 twist formula gives $W(E_n^*)=L\operatorname{sgn}(F_n V)=G R_V$. This is a sequence of twists with the periodic factor L, equivalently a fixed twist formula on each odd residue class modulo six.

On the canonical pair $I_-$ near phase zero and $I_+=I_-+8\omega$ we have $R_V=-L$ on $I_-$ and $R_V=L$ on $I_+$. Thus $W(E_n^*)=L$ throughout both. Irrational rotation on each residue class gives conditional positive density $2/3$ and negative density $1/3$ on each. With empty prefix the tail frequencies are $(q_+,q_-)=(1/3,2/3)$. For every fixed cutoff they still sum to one because the prefix times L has identical limiting frequencies on both intervals. This example has both signs even at exact equality in the sum test.

On the entire odd orbit write $b_0=q(2)=1/2-\omega$. The sign differs from L exactly on $\ell/2<\|n\omega\|<b_0$, of measure $2b_0-\ell$. The total positive density is therefore
$$
2/3-(2b_0-\ell)/3=0.59840901999\ldots .
$$

## Nonempty prefix at 191

Take the reversed V product over prime divisors of V, with character $(-6/p)$. The first nontrivial odd-index prime is 191, with order 52 and hit residues 25 and 27. The existing [five-position verifier](../../code/verify/pr93_orbit/verify_reciprocity_tails.py) includes this witness. Re-enumeration at all primes from 5 to 191 with $(-6/p)=-1$ finds no earlier odd hits. At 51P the abscissa is $1+177\cdot191$ modulo $191^2$ and the ordinate is $-1$ modulo 191. This proves depth one at 52P. The two simple hits give odd valuation with conditional probability $191/192$.

Hence $b=(2/26)(191/192)=191/2496$. The prefix is independent of L on the odd branch by CRT since $3\nmid52\cdot191$. At this cutoff
$$
q_+=(1+b)/3=2687/7488,\qquad q_-=4801/7488,\qquad
m=1057/1248,\quad D=-m/3.
$$
The sum bound vanishes while the difference bounds are $4m\ell/3$ for positive and $2m\ell/3$ for negative signs. The direct interval computation above is stronger.

## Implication for the original curve

For the original correction through 83 the odd-index negative prefix frequency is $b=1/819$ by the [first nonlinear calculation](first_nonlinear_interval_margin.md). Even if its remaining tail sum tends to one, zero positive density would require $q_+\to818/819$ and $q_-\to1/819$ for this particular prefix. The V example does not establish either frequency for the original arithmetic tail. The original sign question remains open.

Checks executed with Python standard-library modular arithmetic for the V support through 191 and depth at 52P. Both elementary max identities were also checked on rational grids with denominators 10 and 20. No full repository CI or independent review.
