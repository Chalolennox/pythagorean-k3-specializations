# Translated middle progression: exact cutoff bias and required compensation

2026-12-18. Continues translated_middle_norm_slip_density.md. AI-derived; independent review pending. Only the same progression m=864k+3 on Q_m=mP+T is studied. No absolute sign infinitude asserted.

## 1. Exact sign definitions

On this progression f=-1 for the original fixed-place factor by the triple theorem. Let E_X(k)=product over primes 5<=p<=X of (-1) when p divides F_m and gamma(t_m)=2t_m(1-t_m²) is square mod p, otherwise +1. These are DISTINCT eligible-prime signs, not valuation-weighted signs; p=23 is ineligible. Set W_X=-E_X and V_X=R_m W_X with the EXACT relative law R_m=-sign(d_m). Thus
    V_X=sign(d_m) E_X.
Write a=0.07685480232922639... for the exact real agreement measure given by translated_middle_norm_slip_density.md, and b_X for the mean of E_X over k. Since the finite E_X is periodic and the real rotation irrational on every residue class,
    mean W_X=-b_X,
    mean V_X=(1-2a)b_X.
This is exact real/finite-residue independence, not an independence approximation between primes or between full signs.

## 2. Complete conditional prime clocks and exact CRT means

For each p<=10000 scan all rational roots of D(t)=0 mod p obeying the eligibility test, then walk the translated reduction cycle Q=T+nP from n=0 until Q=T returns. If the period is r and the hit residues are H, the active clock in k has period d=r/gcd(r,864), with residues k mod d such that (864k+3) mod r belongs to H. Infinity is not a discriminant hit since homogeneous D is monic. All p>=5 are good for J. The exact active lists from a C++ scan and independent Python scan agree; there are 35 through 10000. At 1000 there are seven:
```
p    r    d   hit residues
83   39   13   1,11
397  196  49   34
491  241  241  111,212
617  155  155  48,93
673  169  169  2,49,93,140
811  397  397  244,255
907  473  473  41,409
```
For example the 83 and 673 hits have disjoint residues mod13; their joint mean is 109/169, not the product of their separate means. The remaining five periods at X=1000 are pairwise coprime and coprime to 169, giving
    b_1000=(109/169)(47/49)(237/241)(151/155)(393/397)(469/473).
For general cutoff, factor each active clock period d. Split it as q*u, where q is supported on prime factors appearing in at least two different clocks and u is supported on private factors. Conditional on a residue x mod q, the clock mean is (u-2h(x))/u, where h(x) is its number of negative residue slots mapping to x. All private factors are independent by CRT. For each shared prime take uniform residues modulo its largest power among clock periods; these variables are mutually independent by CRT. The product of the integer weights u-2h(x) is a finite tensor factorization over these shared residue variables. Sum one shared variable at a time, multiplying its incident factors first; divide by its domain size and by the product of all private moduli. The included verifier uses object-integer tensors for these products and sums, so even very large count products remain exact. This handles all dependencies without enumerating the immense common period. Exact rational results:
```
1000   4827441307131/8298223598665
2000   429749055104053149/800156210501272625
5000   74222979628686953282992692076102977141/151842944661759490642341041727721535065
10000  323917266194944094010007515712531582206035516411768691421132379175/676241784563924726053927393351410043432071971096126133487351582243
```
The truncated original positive frequencies (1-b_X)/2 are respectively .2091280290, .2314592767, .2555929260, .2605018844. At X=10000, b_X=.47899623121310453... and mean V_X=.4053699098804494..., not .8462903953415472... required under eventual W=-1.

## 3. Rigorous conditional threshold and the unresolved estimate

Let e_X be the upper density, in k, of full vs truncated companion sign discrepancies. Since V=R W and V_X=R W_X, these discrepancies are exactly the original full vs truncated discrepancies and occur iff the omitted eligible-prime parity is negative. For every K, |mean_K V-mean_K V_X| <= 2 times discrepancy fraction. Consequently
    limsup mean V <= (1-2a)b_X + 2 e_X.
Any independently established e_10000 < (1-2a)(1-b_10000)/2
    = .2204602427305489... 
excludes the extreme positive bias. This threshold is defined exactly in terms of a,b_X; decimal is approximate. The more direct positive-original-density target is weaker:
    liminf fraction(W=+1) >= (1-b_X)/2 - e_X.
Thus e_10000 < .2605018843934477... suffices for positive lower density of original positives on this progression (the exact rational threshold is (1-b_10000)/2).

Under eventual W=-1 the discrepancy fraction is not merely bounded below: it converges to (1-b_X)/2 on the progression and on EVERY fixed positive-measure real subarc, conditional on that subarc, because eventually the full W is constant and the truncated product is periodic. At cutoff 10000, the required unconditional (in k) discrepancy masses in the agreement and opposition regions are a*(1-b_X)/2=.02002082083145... and (1-a)*(1-b_X)/2=.24048106356200..., respectively. They have opposite effects on the companion mean. The requisite correction cannot be confined to the small real agreement arc. Proving an upper discrepancy density in the opposition region below its required mass alone suffices to contradict eventual W=-1.

No bound on actual e_X follows from the modular scanner, exact CRT independence of finite clock residues, or previously established support disjointness. In particular the increase of truncated positive frequencies with cutoff is a finite observation, not a convergence proof or monotonicity theorem. The unknown tail consists of precisely the common inherited eligible parity; no additional control of the already exact twist norm can bypass it.

## 4. Reproduction

python code/verify/pr93_translated_middle_cutoff_mean.py

The scan and rational contraction were executed separately locally before writing the combined verifier. An independent C++ orbit walk gave identical 35 active clocks. No full-sign factorization at large indices, independent CAS/human review or full CI. The result is a region-specific quantitative target, not a solution to the absolute bias question.
