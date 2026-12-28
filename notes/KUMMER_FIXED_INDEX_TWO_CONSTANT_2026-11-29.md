# Fixed residual index two: exact Haar constant and numerical support

Proof given, human review pending. Owner-executed Magma certificates; no independent rerun claimed. Problem H remains open.

## Exact finite-level calculation

For J: y²=x³−2x²+2x, P=(1,1), write I_p=#J(F_p)/ord(P). For affine action (g,a) on the 2-adic division tower of P, I_2 is the size of the cokernel of M=(g−1|a). Index exactly 2 is equivalent to all maximal minors even and at least one congruent to 2 mod 4, by Smith normal form. Thus level 4 suffices.

Put A=(x²−2)², B=4x(x²−2x+2). The quarter-point polynomial is (A²−2B²)²−4AB(A²−2AB+2B²). It is separable of degree 16, with factors
- x^8−16x^7+56x^6−96x^5+152x^4−192x^3+224x²−128x+16
- x^8+24x^6−128x^5+280x^4−256x³+96x²+16.

Each root determines the unique ordinate sign satisfying 4Q=P; the ordinate belongs to the coordinate splitting field because multiplication by 4 has rational functions over Q and y(P)=1. Differences of quarter points give the full J[4]. Owner Magma V2.30-1, seed 1779238623, reports splitting field degree 32, all sixteen quarter points verified, full torsion basis verified, 32 automorphisms, affine action verified on all sixteen points, independent quotient verification by enumerating the column span modulo 4: PASS.

| I_2 | Count | Probability |
|---|---:|---:|
| 1 | 0 | 0 |
| 2 | 20 | 5/8 |
| >=4 | 12 | 3/8 |

Of the 16 automorphisms with identity torsion action mod 2, 8 give index 2; of the other 16, 12 give index 2. Runtime 129.6s (128.349s CPU), 169.16 MB.

## Haar prediction

Using eligibility independence and full odd adelic independence from KUMMER_TWO_PRIMARY_WEIGHTED_CONSTANT_2026-11-28.md and KUMMER_ADELIC_ODD_2026-11-28.md, the marginal P-affine image over F is unchanged (eligibility independence over kE_inf follows from the noninvariance certificate for gamma). The uniform candidate translation gives E[ I 1_(U accessible) | P-affine action ]=1. The degree-24 eligibility field counts each eligible geometric point twice. Hence the predicted coefficient for index two is

c_2 = (5/16) D_odd,
D_odd = product over odd primes l of (1−(l³−l−1)/(l²(l−1)²(l+1))).

Owner product truncated at 10^6: D_odd=0.754538394211485198669894159623; predicted density I=2 =0.471586496382178249168683849765; coefficient=0.235793248191089124584341924882. These decimals are finite-cutoff approximations, not exact infinite-product values. The exact expression is the convergent Euler product.

## Numerical index decomposition (nP branch)

Owner Magma V2.30-1 seed 1779237964, all replay checkpoints through 10^6 PASS. Full support S=sum |R_p|/d_p; candidate coordinates are roots of h=x^6−6x^5−15x^4+100x³−189x²+162x−54 with gamma=2(1−x)x(2−x) a nonzero square and y²=x³−2x²+2x square. Exact BSGS membership in <P>; count both ordinate signs (weight 1 if self-negative). Exclude p=2,3,23.

| Y | S | S_2 | centered S−0.5 loglog Y |
|---:|---:|---:|---:|
| 1000 | .238411106564528 | .199195420290018 | −.727911260393505 |
| 10000 | .348215958608301 | .265060173904014 | −.761947444575622 |
| 100000 | .470037418279372 | .320242673384496 | −.751697760561656 |
| 1000000 | .559159626385042 | .362359305270371 | −.753736330852964 |

At 10^6: 78495 primes examined, 15486 eligible primes, 5123 accessible primes, 19442 eligible coordinates, 5947 accessible coordinates, 11894 residue positions. Conditional predicted total .837643787126889.

| index | eligible coords | accessible coords | accessible primes | S_k | normalized accessibility | S_k/T_k |
|---|---:|---:|---:|---:|---:|---:|
| 2 | 9184 | 4561 | 3909 | .362359305270371 | .993249129 | .684070452 |
| 4 | 2749 | 663 | 537 | .041780979345174 | .964714442 | .503234875 |
| 6 | 1520 | 268 | 251 | .027952593808313 | 1.057894737 | .535586396 |
| 8 | 2046 | 258 | 233 | .031542950825783 | 1.008797654 | .341254536 |
| 10 | 460 | 48 | 47 | .045845381265793 | 1.043478261 | 4.300049374 |
| 12 | 471 | 38 | 36 | .007581206902258 | .968152866 | 1.118286746 |
| other | 3012 | 111 | 110 | .042097208967349 | 1.105153836 | .669861870 |

T_k=sum eligible geometric point count/#J(F_p) over the stratum. Normalized accessibility is observed coordinate count divided by sum of eligible coordinate count/I_p.

Index-two slopes over successive decades 10^3–10^4, 10^4–10^5, 10^5–10^6: .228949802303151617, .247295963318156778, .231001932116406302. Unweighted arithmetic mean .235749232579238232; absolute difference from truncated Haar coefficient .0000440156118508923. This is descriptive agreement, not a confidence interval or rigorous error estimate. Eligible coordinate fraction 9184/19442 ≈ .47238; accessible fraction within index two 4561/9184 ≈ .49662.

Runtime through 10^6 38.950s. Final attempted band to 10^7 timed out at 300.1s, last printed progress p=4256261; no completed checkpoint beyond 10^6.

## Arithmetic limitation

Conjectural S_2(Y) ~ c_2 loglog Y. It suffices for harmonic divergence to prove sum 1/p over exact-index-two accessible primes diverges, since d_p=#J(F_p)/2 and Hasse. This avoids unbounded weights but still requires controlling omitted odd residual-index divisors; finite-level Chebotarev alone does not establish the infinite arithmetic density. No claim of Problem H or rank-jump resolution. Next finite calculation: index 2^r determined modulo 2^(r+1), allowing further exact local probabilities.
