# Exact adjacent-positive companion matching obstruction at cutoff 1000

2026-12-18. PR93. Proof given (independent review pending) of a tail-discrepancy criterion; no full-sign recurrence claim. Builds on original_transfer_sturmian_gap_law.md, nodal_companion_million_index_cutoff_model.md and nodal_companion_gap2_support_resolved_transfer.md. Main and PR83 untouched.

## 1. Adjacent-positive matching rather than individual pair count

Reindex n=2m+1. Let v_m=1_{W(V_tn)=+1}, and v_X(m)=1_{V_X(n)=+1} where V_X is the inherited original local-sign product through prime X multiplied by the exact real transfer on odd indices, as in the archived scanner. Put E_X(m)=1_{v_X(m) != v_m}; this is the omitted eligible-prime parity flip, not the number of omitted primes.

For a length-L binary word w, let M(w) be the maximum number of vertex-disjoint adjacent 11 edges. Equivalently M(w)=sum floor(run length/2) over maximal runs of ones. A greedy left-to-right adjacent pairing attains the maximum: pair the first two ones in each run, skip them, and iterate.

For every start m, every edge of an optimal truncated matching either survives as an adjacent full-companion positive pair or includes at least one endpoint with E_X=1. Since matching edges are disjoint,

 M(v_X[m:m+L]) <= sum_{j=0}^{L-1} E_X(m+j) + sum_{j=0}^{L-2} v_(m+j)v_(m+j+1).

Sum this inequality over *all* starts m<N, not just disjoint length-L blocks, to avoid any restriction on starting residues. Each error can appear at most L times, each full positive edge at most L-1 times. Thus with N' = N+L,

 (1/(L-1)) [ N^-1 sum_{m<N} M(v_X[m:m+L]) - L N^-1 sum_{m<N'} E_X(m) ]
 <= N^-1 sum_{m<N'} v_m v_(m+1).

For fixed X,L the first average has exact limit mu_X,L by finite residue classes and irrational equidistribution. Consequently if full adjacent positive pairs occur only finitely often, liminf_N N^-1 sum_{m<N} E_X(m) >= mu_X,L/L. Conversely if limsup tail discrepancy < mu_X,L/L, the full adjacent positive pairs have strictly positive lower density (and by the prior disjoint real-arc law at least one original positive per full positive pair). This condition controls only a signed parity discrepancy, not all omitted prime hits. No independence assumed.

## 2. Exact fixed-cutoff natural-density certificate

At X=1000 the complete eligible finite-field orbit scan finds the same eight active primes and 24 hits as the archived scanner. On odd n=2m+1 exactly six remain. The m-residue hit clocks are:

 p    period  residues
 83   39      11,13,25,27
 197  46      16,29
 307  163     1,18,144,161
 547  51      20,30
 631  169     33,135
 823  213     105,107

The clocks partition into independent CRT groups {83,547,631,823}, {197}, {307} with periods 611949,46,163 (pairwise coprime). Their total period 4588393602 is never enumerated directly. For a block of L indices, enumerate each group's parity masks on its own period, then XOR-convolve the three integer histograms. This accounts for all correlations within and between the clocks exactly, not a Bernoulli model. Counts fit exactly in binary64 integers (all at most L*4588393602 for tested L<=20).

For the real mask g, use the previously certified a,c,h intervals (outward rounded to denominator 10^12). Sort the exact affine cuts e_j-2kh modulo one, 0<=k<L, with exact symbolic coincidences. Sweep the 5L+1 cells, flipping the coordinates of the real g mask at each cut. Each clock residue class is equidistributed on the real circle by irrationality, so the real cell lengths and the finite clock histogram combine by an exact product. For each cell, take the integer histogram average of the greedy matching score of the complement of the local parity mask XOR the real mask. Multiply by cell length and sum, obtaining the exact affine expression for mu_X,L. All interval comparisons and resulting bounds use integer arithmetic, BigInt for affine endpoints. The final display decimals are for readability.

## 3. Executed results

 L    mu_(1000,L)/L enclosing interval (display)
 2    [0.2804261063455, 0.2804261130144]
 4    [0.2872353608754, 0.2872353670535]
 8    [0.2979192750738, 0.2979192823256]
 12   [0.3037538364215, 0.3037538435851]
 16   [0.3072107818733, 0.3072107890430]
 20   [0.3094248772654, 0.3094248844218]

For L=20 the exact expression is

 mu_(1000,20)/20 =
 (68985225836*a + 59808366740*c + 105164592016*h -44377300648)
 / (20*4588393602).

In particular, the strict lower bound 0.3094248 follows from the rational enclosures. If adjacent full companion positives are eventually absent, more than 30.94248% (liminf >= the strictly larger certified constant) of odd indices must be flipped relative to the cutoff-1000 model. The elementary disjoint-2-block test gives only 28.04261% by comparison. More precisely for upper tail discrepancy e<0.3094248 and full adjacent-pair lower density q, q >= (20/19)(0.3094248-e)>0.

This is an exact natural-density criterion for the fixed cutoff, not a finite-prefix extrapolation. It does not establish e<0.3094248. In particular it does not solve the full adjacent positivity question or Problem H. Support privacy/resultants only restrict joint divisors, not the sign of each private parity contribution. The original positivity objective can also use a weaker tail condition than this stronger adjacent-positive objective; do not claim that this matching threshold improves every earlier absolute-sign criterion.

Verification: executed the complete small-prime orbit scan, CRT histograms, exact rational interval sweeps and scores for L=2,4,8,12,16,20 in JavaScript. Reproduction code code/verify/pr93_adjacent_companion_matching.js, no external dependencies. Uses previously verified rational intervals from code/verify/pr93_sturmian_return_gap_certificate.py. Full CI and independent human review pending.
