# Gap-2 allocation entropy and simultaneous-return obstruction

Continues translated_sextic_local_information_loss_entropy.md,
translated_companion_correction_gap_rank_and_deleted_prime.md, and
translated_simultaneous_correction_gap2_witness.md. Same progression
\(m=864k+3\), same normalized companion correction \(C_V=-g_H C_O\).
AI-derived; independent review pending.

## 1. Conditional allocation entropy

Under eventual W=-1 let Z(k) label who starts a negative-return gap
of length 2: O (original only), V (companion only), or N (neither).
Simultaneous starts are forbidden because the two negative
correction sets are disjoint. The exact gap-two return masses give
\[
p_O=2\delta-2c,\quad
p_V=-3+2(a-b+c)+6\delta,\quad p_N=1-p_O-p_V.
\]
Numerical illustration: (.138688765,.075865033,.785446202).
Thus H(Z) is approximately .951185286 bits per sampled starting index
(single-block entropy, not entropy rate).

Reveal the exact three-octic-sign block \(B=(1_{g_H(k+j)=-1})_{j=0}^2\).
The exact interval sweep, performed in
code/verify/pr93_companion_correction_gap_rank.js, gives the
following joint masses for the only B values with nontrivial
allocation uncertainty:

| B | O | V | N |
| --- | --- | --- | --- |
| 000 | 2a | -1+2a+2delta | 0 |
| 010 | -2a-2c+2delta | -2-2b+2c+4delta | 2-4delta |

For all six other B values only N occurs.
In particular B=111 has measure \(4b+2\delta-2>0\), and all
three forced correction signs are positive on that sector.
Table entries are affine lengths of cells; positivity and ordering
are certified using the exact phase box from the earlier note.

By Shannon's formula,
\[
H(Z\mid B)\simeq0.435266078\text{ bits}.
\]
All ambiguity is contributed by the two displayed rows.
For every fixed finite-prime observer Y (correction factors at
arbitrary fixed finitely many lags), \((Z,B)\) under the hypothesis
is real-phase data, independent of Y by finite local equidistribution
and fixed-prime valuation truncation. Hence
\[
H(Z\mid B,Y)=H(Z\mid B)>0.
\]
But Z is known exactly from B and the full three-bit original
correction block, by vertical transfer. Thus the full correction
has to furnish this strictly positive extra conditional information
even when the exact three transfer signs are disclosed. This is
stronger than using the allocation entropy without side information.
Revealing the entire infinite octic language is different: it can
determine the real phase, so no analogous positive entropy is
claimed with all those lag coordinates known.

The local finite observations do not determine the full-product
limiting distribution. Entropy here is not additive over primes;
no limit exchange or positive entropy rate is claimed.

## 2. Literal p=83 correction cannot independently generate gap 2

The earlier p=83 table gives four F hits per 13 residues, 0,1,11,12,
with 1,11 eligible and 0,12 ineligible. Simple regular lifting
gives the first p-adic digits of their square-hit parameters j
on k=h+13j:
   h=0: 7; h=1:81; h=11:12; h=12:24.
These follow from the archived homogeneous values F(h) mod 83^2
and slopes (13,65,72,30), solving the four linear congruences.
The correction bit is negative on eligible even-depth hits or
ineligible odd-depth hits. A negative gap-two start for the
literal single-prime correction must be at h=11 or h=12:
- h=11: the first negative requires j=12 mod83; the positive
  middle point at h=12 requires even depth, j=24 mod83.
- h=12: the positive middle point at h=0 (next cycle) requires
  j+1=7 mod83, while the negative endpoint at h=1 (next cycle)
  requires j+1=81 mod83.
Both impossible. This is exact, and concerns the literal local
correction, not the truncated original-root model multiplied by
the full real carrier.

## 3. Exact fixed-cutoff simultaneous gap-two probability

For the inherited original sign truncated through 1000, use
the seven archived eligible clocks in
translated_middle_companion_bias_cutoff.md, grouped into the
six pairwise coprime period groups
(83,673), 397,491,617,811,907.
Their three-bit hit-mask histograms in binary order 0,...,7 are
  87,26,22,4,26,0,4,0 (period 169),
  46,1,1,0,1,0,0,0 (period 49),
  235,2,2,0,2,0,0,0 (period 241),
  149,2,2,0,2,0,0,0 (period 155),
  391,2,2,0,2,0,0,0 (period 397),
  467,2,2,0,2,0,0,0 (period 473).
Exact XOR convolution by CRT gives
\(\Pr(W_X=(+,-,+))=870154334756/58087565190655\).
In the all-negative octic block B=111, g_F=-1 at all three
points, so this pattern is precisely simultaneous negative
gap-two returns in both sextic-relative corrections constructed
from W_X and the exact real carriers. The B=111 sector is
independent of the finite eligible clocks. Therefore
\[
\Pr(\text{simultaneous gap 2 at cutoff 1000})
=\frac{870154334756}{58087565190655}(4b+2\delta-2)
\simeq0.00191397054.
\]
On every such start at least one local sign entry would need to
change to remove the forbidden full pattern on an eventual
negative original tail (indeed both positive W_X endpoints must
change under that particular hypothesis). This is a necessary
tail obligation, not an unconditional bound on its capacity.
A specific simultaneous example survived all primes through
one million in the previous note. Neither its actual full sign
nor recurring full simultaneous returns have been established.

All exact interval allocation coefficients, histogram convolution
and numerical entropy evaluation were executed. The interval
certificate has been updated accordingly. No empirical root
number extrapolation, independence across arbitrary primes, or
proof of positive-sign infinitude is claimed.
