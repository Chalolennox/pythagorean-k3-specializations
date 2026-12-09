# Both branches, first nine indices: exact neutrality masses

AI-authored; independent review pending. Continues aace6b96. Actual GitHub connector read of main/data/factorizations.json and exact JS BigInt rational elliptic group arithmetic. Verified all 18 factor products after removing powers of 2 and 3 from |F|, and Euler characters for all archived prime factors, including 23. Archived complete primality labels inherited, not independently re-proven this turn. No new neutral index. Main and PR83 unchanged.

For t=u/v in lowest terms, F=u^6-30u^4v²-24u²v⁴-v^6; at each listed prime p>=5 dividing F, v is a unit and gamma=2t(1-t²) has same square character as 2uv(v²-u²). Exact mass sum p^-2 over eligible p (character +1). Recomputed coordinates using J:y²=x³-2x²+2x, P=(1,1), T=(0,0). All distinct prime factors in these rows have multiplicity1 outside2,3.

n,branch,t,eligible primes,mass:
1,nP,0/1,none,0
1,nP+T,-1/1,none,0
2,nP,3/4,4241,5.5598548677724735e-8
2,nP+T,-7/1,823,1.4763873981477244e-6
3,nP,-40/9,307,1.0610192150579848e-5
3,nP+T,31/49,none,0
4,nP,-561/400,4372373,5.2307696159278096e-14
4,nP+T,161/961,5982317269,2.794223341710347e-20
5,nP,34440/34969,12281,6.630290198320666e-9
5,nP+T,-69409/529,32079199;21478240030528002427,9.717464633365248e-16
6,nP,-2047837/2965284,6907;42860533277935211047396357,2.0961438729431613e-8
6,nP+T,-917447/5013121,10786212765010455097276823633,8.59531969384984e-57
7,nP,-1471207920/119924401,346414885467478394713;1504836637469463028067,8.774698148757035e-42
7,nP+T,1351283519/1591132321,238858259;210834378622780780591,1.7527479791061397e-17
8,nP,365693412159/729931009600,55102940955616303821050453,3.293445208664944e-52
8,nP+T,-1095624421759/364237597441,8456963754372181,1.3982056781807398e-32
9,nP,360706316862320/1115133122044881,none,0
9,nP+T,-1475839438907201/754426805182561,83;412824010409;472497673951447,1.4515894904920887e-4

Each branch has two zero masses including degenerate n1, one nondegenerate exact neutral (9P and 3P+T). Prime cutoff100000: nP survivors 1,4,7,8,9; translated survivors 1,3,4,5,6,7,8. Thus eight of twelve finite-cutoff survivors are false positives on this small sample. Actual masses at 6P+T and 8P especially small; no inference of density. For 6P+T the single eligible prime is 10786212765010455097276823633, other prime factors 163 and307191923 ineligible. For 8P single eligible prime 55102940955616303821050453.

## Branch-specific finite-level coefficients

The theorem aace6b96 certifies all levels for nP, not automatically nP+T. For translated branch the division targets are R'_k=Q-T-kP. If m odd, [m]T=T, hence V->V+T is a Galois-equivariant bijection between translated and original m-division torsors. All odd levels therefore have exponent1/2 on both branches. For m=2, actual local SymPy factorization at degree-one place p7,t3,y6 of eligible field L, Q-T=(6,4), Q-T-P=(3,6), gave irreducible quartics N-rD2 for r=6,3 respectively, with N=(x²-2)²,D2=4x(x²-2x+2). Hence translated level2 is transitive for both k mod2; coprime-degree lemma extends to twice every odd level. Higher translated dyadic levels not certified here. Direct scan at p7 and83 of degree4/8/16/32 isogeny polynomials revealed that p83 does not give the same degree4->8 pullback witnesses for translated R'_k as it did for original branch; this is failure of the specific certificate, not proof of decomposition. At p7 all k mod8 give irreducible level2 quartics and some degree8->16 final-step pullbacks, but first steps not certified by that place. Do not infer full translated all-depth theorem from original one.

The logarithmic pole coefficient is an average over rational primes at fixed division level, not a formula for any individual orbit index. Actual orbit exposure asymptotic and large-prime control remain open on both branches. The exact data above come from existing complete factorizations, not prediction from the half exponent. The observed 18-point neutrality rate cannot estimate the limiting density reliably.
