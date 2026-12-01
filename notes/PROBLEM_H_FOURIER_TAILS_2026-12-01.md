# Problem H: second-order synchronization (2026-12-01)

Owner Magma V2.30-1 runs, nP branch only. Numerical evidence, not a parity theorem.

## Results
B | active | mean | independent variance | actual variance | signed Fourier correction | absolute Fourier correction
---|---:|---:|---:|---:|---:|---:
1000 | 8 | .238411106564528 | .224462727191775 | .220984808377546 | -.003477918814229 | .005618100729692
10000 | 74 | .348215958608301 | .333984478951720 | .332738644048495 | -.001245834903225 | .008270813445323
100000 | 642 | .470037418279372 | .455702882417048 | .462009968978460 | .006307086561413 | .020003693495993
1000000 | 5123 | .559159626385042 | .544817732717414 | .551574249341470 | .006756516624055 | .021365566883445
10000000 | 43693 | .635668155628983334 | .621325384268749197 | .628123776877336545 | .00679839260858734814 | .0215162614142224280

Pairwise CRT through 10^6: 13,120,003 pairs; 7,354,734 coprime; 7,479,640 independent; 2,249,070 positive; 3,391,293 negative; 3,337,771 incompatible. Positive covariance mass .033436648081919846824, negative -.030058389769892162282; absolute .063495037851812009105. CPU 42.190 s, seed 2498857119. Exact rational replay through 10^4.

PH benchmark through 10^6: 15,486 exact support comparisons, 30 brute checks, noncyclic test PASS; 5947 accessible coordinates, 11894 positions. BSGS CPU 14.430, PH 3.150, common 4.870; speedups 4.581 and 2.406. Seed 1779402986.

Full compact run through 10^7: 664576 examined, 131581 eligible primes, 165866 eligible coordinates, 51070 accessible coordinates, 102140 positions. 204921 denominators, 158881 singleton, 46040 shared. 353 direct Ramanujan replays, all partitions and historical assertions PASS. CPU 144.760 s, wall 145.7 s, memory 125.66 MB, seed 2498851574. Earlier verbose run seed 1779403701 passed global checks but output truncated.

## Tail partitions, B=10^7
L | active | mean | actual variance | independent variance | tail signed | tail absolute | cross signed | cross absolute | L1 change
---|---:|---:|---:|---:|---:|---:|---:|---:|---:
1000 |43685|.397257049064455318|.396967776650769656|.396862657076973734|.000105119573795921867|.00378459787413333990|.0101711918490208823|.0179643579312685649|.0211308822945025401
10000|43619|.287452197020682100|.287202275637207479|.287340905317029025|-.000138629679821546522|.00148533711383931083|.00818285719163389459|.0145964669473522398|.0155576979830023464
100000|43051|.165630737349611015|.165630598519126752|.165622501851701757|.00000809666742499506511|.000204391304107538118|.000483209379749723083|.00246082122200833327|.00251989537801113849
1000000|38570|.0765085292439414603|.0765150048070746180|.0765076515513349915|.00000735325573962652324|.0000302460956723039520|.0000345227287923525350|.000877288527272641375|.000888317396612004825

Latest decade tail+cross bound .000907534622944945328; correlation .0000840233174535278229. Previous decade tail absolute .00013921563176459540, cross absolute .00212386382972355107. Empirical ratios .21726 and .41306; not proven rates. Full absolute above m=10000: .0000132388090107460301; latest tail above cutoff .00000423768858969708969; cross above cutoff .00000589418265228378866. Dominant m=51,17,3,2,39 corrections respectively .00539837060778436967,.00228698394568051486,-.00183513072938868093,-.00142231789813693658,.00119398033593893000.

## Identities and limits
For support A_p modulo d_p, c_p(a,m)=sum_{r in A_p} exp(2 pi i a r/m)/d_p when m divides d_p, zero otherwise. Primitive denominator energy E_m=sum_{gcd(a,m)=1}|sum_p c_p|^2, diagonal D_m=sum_p sum_a |c_p|^2, correction Delta_m=E_m-D_m. Parseval gives variance=sum E_m, independent variance=sum D_m. Ramanujan kernel R_m(k)=sum_{v|gcd(m,k)} v mu(m/v). Sparse histogram inversion uses the same population m|d_p for all divisors v of m. Cross X_m=E_m(full)-E_m(early)-E_m(tail). Exact L1 change sum |Delta_m(B)-Delta_m(L)| <= sum |Delta_m(tail)|+sum |X_m|. Conditional statement: geometric decay of decade endpoint L1 changes implies convergence along endpoints by completeness and triangle inequality (proof given, human review pending); arbitrary bounds require within-decade control. Fixed-frequency convergence plus uniform frequency-tail tightness is another sufficient condition. Neither is proved. Near-Poisson first two moments do not imply parity cancellation. Truncated parity cancellation itself would not establish the untruncated global sign law. Arithmetic support and weighted-tail obstacles remain open.

Review clarification: Delta_full = Delta_early + Delta_tail + X pointwise. Absolute masses are not additive. Above m=10000 the early absolute mass is at least 0.0000132388090107460301 - 0.00000423768858969708969 - 0.00000589418265228378866 = 0.00000310693776876515175; its exact value is not recorded here. No discrepancy follows from comparing full mass with only tail and cross.
