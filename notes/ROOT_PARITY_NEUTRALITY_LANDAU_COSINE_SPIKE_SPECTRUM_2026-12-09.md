# Landau cosine spikes for the elliptic exposure zeta fields

AI-authored; independent review pending. User proposed using the nontrivial-zero cosine waves in the Riemann zeta visualization. Continues b0ddd20, 93cd25a and ed36b6b. This is a fixed-level explicit-formula consequence, not an actual infinite-tail result. Actual local Python finite group enumeration for nine selected good primes. No numerical Dedekind zeros computed; the table gives exact arithmetic target coefficients, not a zero-side numerical reconstruction. Main and PR83 unchanged.

For branch epsilon and fixed m, define Z_m=product_(k mod m) zeta_{L_mk^epsilon}, each field degree24m² by previous transitivity. Good p away from m and fixed bad set, number of degree-one primes summed over k equals 2m W_m^epsilon(p), W_m=I_m C_m. For general integer n, define B_m(n)=1/(2m) sum_k Lambda_{L_mk}(n), where Lambda_F(p^a)=log p sum_{prime ideals over p with residue degree f|a} f. Then -(1/(2m)) Z'_m/Z_m = sum B_m(n)n^-s for Re s>1. B_m(p)=W_m(p) log p; B_m(p^a) includes higher residue degree and repetitions, not merely W_m(p). Generalized Landau fixed-x formula from logarithmic derivative contour (equivalently smoothed Weil explicit formula): for fixed x>1 sum over 0<Im rho<=U x^rho = -U/(2pi) Lambda_F(x)+o_{F,x}(U), multiplicities counted, Lambda_F(x)=0 off prime powers. Thus
 S_m,U(x)=-(pi/(mU)) sum_{k,rho,0<Im rho<=U} Re(x^(rho-1/2))
 tends to B_m(x)/sqrt x for fixed x>1. Under GRH each term is cos(Im rho log x); without GRH must retain x^(Re rho-1/2). At p the limit W_m(p) log p/sqrt p. To convert to exposure multiply by sqrt p/(N_p log p). Pole/gamma terms matter in finite smoothed reconstruction, but vanish in the normalized fixed-x limit away from x=1. Heights are not uniform in p,m; no claim of finite spectral resolution or actual zero estimates.

Actual prime targets: W_m stabilizes pointwise when exp(G/H)|m, with limit W=I|R_p|, so iterated limit (first U->infty fixed m, then m=j!->infty at fixed p) yields W log p/sqrt p. No interchange for aggregate prime sums, no proved zeros or functional equation for exp(2 F(s,0)); F is a prime-only Dirichlet series, not log of a proved global meromorphic Euler product.

Branch contrast: use signed zeros from Z_m^1/Z_m^0 (zeros of denominator negative; cancellation if common). Spectrum at p is (W_m^1-W_m^0)log p/sqrt p. Odd m division schemes isomorphic by rational T translation, so Z_m exactly equal and all spectra cancel. Even m potentially nonzero. To isolate primitive order r>1, use rational meromorphic product product_(e|r) Z_e^( (r/e) mu(r/e) ); logarithmic derivative normalized by 2r yields sum_(e|r) mu(r/e) B_e. Pole order at1 cancels by sum mu=0. Prime spike = C_r(p)log p/sqrt p. Signed spectrum of zeros and poles, not necessarily zeros alone. Similar signed difference for two levels isolates missing finite-level weights, but not uniform infinite transfer.

Exact local enumeration, p,N,d,C_ambient,W2_0,W2_1,W_full0,W_full1:
83,78,39,6,8,4,8,4
149,168,84,2,4,0,4,0
197,184,92,2,4,0,4,0
307,326,163,4,8,0,8,0
547,510,51,2,4,0,20,0
631,676,338,2,4,4,4,4
673,676,169,4,0,16,0,16
757,712,356,4,8,0,8,0
823,852,426,4,8,8,8,8.
Computed G by enumerating x,y; H by iterating P; H2=H+2G; eligible Q by D(t)=0, Euler test gamma and ordinate square; branch1 test Q+T. At547 W2=4 and W=20, so full spike five times level2; m10 captures it. At673 level2 already full W1=16 while W0=0. Prime83 level2 heights 3.88025 and1.94012; at307 2.61479 and0; at547 1.07824 and0 (full original5.3912); at673 0 and4.01615. These encode reduction primes and accessibility weights, NOT neutral orbit indices. To identify exact neutral n, still need all eligible prime congruences n mod d_p (spikes alone only encode counts and weighted exposure, not residues). A separate orbit-index Fourier spectrum could use the periodic residue filters; ordinary prime logarithm spikes do not show n=9 as neutral. Next feasible calculation: actual zeros of degree24 base field L and degree96 level2 fields, reconstruct normalized cosine curves with cutoff U and compare to independently known arithmetic target and prime powers. No suitable number-field zero software installed in current local runtime (gp/sage/magma/cypari2 unavailable). No new neutrality or tail proof.
