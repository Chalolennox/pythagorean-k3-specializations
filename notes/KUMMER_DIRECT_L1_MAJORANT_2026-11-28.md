# Direct absolute first-moment majorant

Proof given, human review pending. Builds on Addendum 27 (dc71531). Odd orders only. Conditional analytic conclusion requires Hecke GRH and uniform conductor/explicit-formula bounds; no full prime-tail claim.

For finite abelian Q and u in Q, B_d=|Q/dQ| 1_{u in dQ}, A_m=sum_{d|m} mu(m/d) B_d, C_m=A_m evaluated at u=0. For q=l^k, put n_k=|Q/l^k Q|. If A_q<0 then A_q=-n_(k-1), and n_k>n_(k-1), hence n_k>=l n_(k-1). Thus C_q=n_k-n_(k-1)>=(l-1)n_(k-1). In all cases
|A_q| <= D_q := A_q + 2 C_q/(l-1).
The negative case uses the nesting l^k Q subset l^(k-1) Q. If the exponent is below q both sides vanish.

Multiplicativity gives |A_m|<=D_m=product_{q||m}D_q, and
D_m=sum_{ab=m,(a,b)=1} A_a C_b product_{l|b} 2/(l-1).
Here A_1=C_1=1. All inequalities are pointwise.

## Mixed monomial decomposition
Assume the image at odd composite level m contains SL2(Z/m) in its linear projection and has full translation kernel J[m]^2. Primitive characters at level a and b form a single orbit of pairs by CRT and SL2 transitivity. Stabilizer of the pair has index J_2(a)J_2(b)=J_2(m). For k mod a and h mod b, the stabilizer character is the product chi_a(b_U-k a_P)^(-1) chi_b(-h a_P)^(-1), where a_P,b_U denote the two translation cocycles reduced to the relevant levels. Averaging the induced characters with coefficient 1/(ab) gives A_a C_b by the same Fourier averaging as Addendum 27. If a>1 every character is nontrivial on the translation kernel (vary U at level a); if a=1 exactly h=0 gives the trivial stabilizer character. Thus the Haar mean is 0 for a>1 and 1/m for a=1. This argument does not require determinant surjectivity.

The mixed characters have order dividing m and stabilizer field degree <=[F:Q]J_2(m). Assuming the uniform conductor and discriminant bounds of Addendum 27 extend to these characters, Hecke GRH gives
sum_{Np<=X} A_a C_b = 1_{a=1} pi_F(X)/m + O_F(m^2 sqrt(X) log^2(mX)).
Primes dividing 2m and any fixed bad primes may be omitted: |A_a C_b|<=J_2(m)<=m^2, so the omission cost is O_F(m^2 omega(2m)) if a finite-field value is defined. The fixed-level formula is only asserted away from these primes. For degree-one primes of sufficiently large residue characteristic p, p does not divide #J(F_p) by Hasse and rational 2-torsion, so terms with p|m vanish. Higher-degree primes require separate care if including their actual weights; one may restrict throughout to degree-one primes and absorb omitted higher-degree terms in the finite-level error O_F(m^2 sqrt X).

Consequently the prime sum of |A_m| is at most
pi_F(X) f(m) + O_F(m^2 sqrt X log^2(mX) product_{l|m}(1+2/(l-1))),
where f(m)=m^-1 product_{l|m}2/(l-1).
The sum of f over odd m is product_{l>=3}(1+2/(l-1)^2). For 0<eta<1 the eta-moment converges: local nonconstant factor is 2/(l-1) * l^(-(1-eta))/(1-l^(-(1-eta)))=O_eta(l^(-2+eta)). Hence sum_{m>M} f(m)=O_epsilon(M^(-1+epsilon)) for 0<epsilon<1. Error multiplier is O_epsilon(m^epsilon). For any fixed delta<1/6 choose epsilon sufficiently small that delta(3+epsilon)<1/2. Summing and dividing by pi_F(X) gives
limsup_{X->infty} (1/pi_F(X)) sum_{degree-one Np<=X} sum_{M<m<=X^delta, m odd} |A_m(p)| <= O_epsilon(M^(-1+epsilon)).
Here epsilon in the tail can be chosen independently of the error exponent. This improves Addendum 27's 1/10 cutoff and M^(-1/2+epsilon) decay without Cauchy-Schwarz.

The local inequality and mixed decomposition are algebraic. Uniform Hecke conductor estimates are not independently audited here; the arithmetic cutoff is conditional. No bound beyond X^delta, no incorporation of unbounded W_2, no C_prime=1 or Problem H conclusion. Companion replay checks finite quotient identities and mixed majorant, not analytic estimates.
