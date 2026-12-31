# Application of the five-gap law to the cutoff-1000 companion

2026-12-18. PR93. Exact fixed-cutoff natural-density result and necessary omitted-parity conditions. Continues original_transfer_sturmian_gap_law.md and adjacent_companion_positive_matching_budget.md. No full-sign recurrence or tail estimate, no Problem H closure. Main and PR83 untouched.

## 1. Exact companion gap alphabet in the finite-prime model

Use odd n=2m+1. Let g=1_{relative sign=-1}, u_X the positive bit of the inherited original local sign product through X, and v_X=u_X XOR g. This is the established model with exact fourth sign, not a truncation of all companion local root-number factors. The six active odd clocks at X=1000 and their three independent CRT groups are recorded in the matching-budget note. Their total period is 4588393602. Real phase is equidistributed in every fixed residue class, so the real word cell distribution is exactly independent of each finite arithmetic clock mask.

For each j<=22, using L=j+1, compute mass of pattern target=1 0^(j-1) 1 in v_X. Rather than iterating the complete period, form the mask histograms of the three CRT groups. Convolve the two smaller groups and query the first large-group histogram at target XOR realmask XOR allones XOR small-group mask. Weight these exact integer counts by the exact real cut-cell lengths. The same computation with target allzeros measures negative runs.

The actual executed rational interval certificate gives strict positivity of all gap masses j=1,...,13, exact zero for j=14,...,22, and exact zero for a length-13 all-zero block. The latter excludes *all* gaps >=14, not merely through 22. No orbit phase is at a cut. Thus the complete cutoff-1000 companion return-gap alphabet is exactly {1,2,...,13}. This is an asymptotic exact model result, not a million-index sample.

Selected per-index gap masses (rounded display):
 1  .560852219
 2  .156400022
 3  .026118316
 4  .008798429
 5  .0020177285
 8  .00000934436
 9  .000001143936
 13 .000000000029338
 17 0
 22 0.
The positive vertex density v_X is in [.7546241010672,.7546241097300]. The sum of masses with gaps in {5,8,9,17,22} is in [.0020282166889,.0020282168317], so their fraction among all positive returns is in [.0026877178489,.0026877180689]. Only about 0.26877% of cutoff-companion gaps comply with the transfer gap alphabet. In contrast the full *relative* transfer has exact alphabet {5,8,9,17,22} by previous proof. No conclusions about full absolute companion gap frequencies are inferred from this finite cutoff.

## 2. Optimal finite-block edit budget for the alphabet

For L<=20 let A_L be the language of all binary words whose successive internal one positions differ by an element of {5,8,9,17,22}; include empty and singleton words. (No length-22 zero run can occur within these blocks.) Let G_L be the exact language of length-L real transfer words from the certified angular sweep. G_L is a subset of A_L. Define d_H(w,A_L) as the minimum Hamming distance to any word in A_L. A multi-source breadth-first search on the L-dimensional hypercube, seeded by all A_L words, computes this distance exactly; similarly for G_L. All vertices reachable and every edge flips one bit, so graph distance equals Hamming distance. Average these scores of v_X blocks by the same exact CRT histogram and affine real cell lengths.

The resulting required flip fractions (mu_X,L/L), rounded values:
 L    alphabet only     full transfer language
 4    .50536875         .50536875
 8    .51312869         .51312869
 12   .52932211         .58797814
 16   .54763501         .57040049
 20   .557383427        .604633057

In particular for L=20 the alphabet-only score is exactly
 (102945241514*a+107340564412*c+75997001134*h-41911378481)
 / (20*4588393602).
Strict certified lower bound >.5573834. The 20-bit languages have cardinalities 124 (alphabet), 79 (actual real transfer). This improves the adjacent-positive matching score .3094248 when testing absence of ALL forbidden gaps rather than merely gap1. It is not claimed that the exact-language block score improves the trivial full eventual-negativity test.

Proof of tail criterion: write v for actual companion positive bit and E_X(m)=1_{v(m)!=v_X(m)}. If the actual companion has only finitely many forbidden successive positive gaps (even allowing finitely many positives total), then every sufficiently late length-L word belongs to A_L. The sum of E_X over each block is at least d_H(v_X block,A_L). Sum over all starts, so each changed bit is counted at most L times. Taking liminf yields
 liminf_N N^-1 sum_{m<N} E_1000(m) >= mu_1000,20/20 > .5573834.
Consequently an independent liminf tail discrepancy below this bound proves infinitely many forbidden companion gaps of length <=19, hence infinitely many positive original signs by the transfer theorem. It does not establish that discrepancy estimate.

If in addition the companion has the exact five-gap frequencies predicted under eventual original negativity, its positive density is gamma=.076854802329..., hence the density difference alone implies liminf discrepancy >= .754624105...-gamma=.677769303... . If eventual original negativity holds, v=g eventually, so the discrepancy is exactly the cutoff inherited original positive density rho_X=(rho_VX-gamma)/(1-2gamma)~.80087084. These latter bounds address stronger hypotheses, and are not independent tail estimates. The 55.73834% edit criterion tests the weaker alphabet-only condition.

## 3. Reproduction

Run node code/verify/pr93_companion_five_gap_application.js. Uses same prime-orbit scan, CRT group histograms, exact symbolic duplicate cuts and rational interval comparisons as prior matching certificate. Integer counts bounded by 20 times period (safely below 2^53); endpoint expressions BigInt. Direct gap-mask query avoids enormous 23-bit convolution. Executed exact mass and distance computations for L=4,8,12,16,20; also all gap sizes 1..22 and all-negative runs until 13, all assertions/inequalities as above. Float decimal displays for readability only. No new full root-number evaluation. The actual archived full companion already had positive consecutive odd indices n=5,7,9, so the absolute companion does not obey the five-gap alphabet globally, but those finite examples do not prove recurrence of violations. Independent review and full CI pending.
