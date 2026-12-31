# Exact period-L obstruction and compensation-period multiplication for the translated eligible tail

2026-12-19. AI-derived; independent review pending. Continues
translated_variable_lag_prime_vector_switches.md and
translated_middle_companion_bias_cutoff.md. Same orbit m=864k+3,
Q_k=mP+T, W_k=- product of all eligible prime signs.
Let S be the eligible product through 1000, of period L=58087565190655.
Write all-prime tail T=U H, U the eligible product for 1000<p<=10000,
H the product for p>10000. Under eventual W=-1, T=S eventually.
We test the hypothesis of eventual L-periodicity of T even without specifying S.

## 1. Exact sharp L-periodic predictor error

Complete modular scan gives 28 tail clocks (scan(10000) excluding p<=1000).
A clock has period d_p and negative residues h in H_p. For a fixed
coset k=a mod L, define g_p=gcd(d_p,L), u_p=d_p/g_p. The conditional
hit fraction is |{h in H_p:h=a mod g_p}|/u_p. All conditional means
depend only on a mod A=lcm_p(g_p)=35035, since the conditional distribution
of k mod the common tail period is uniform over residues congruent to
a mod A. The u_p are pairwise coprime except 1511/9619 (gcd 5) and
4339/9587 (gcd 17). For a coupled pair p,q with h_a and j_a admissible
negative residue counts, let c_a count pairs of admissible residues
compatible modulo gcd(d_p,d_q). Their conditional sign-product mean is
  1-2 h_a/u_p-2 j_a/u_q+4 c_a/lcm(u_p,u_q).
All separate groups are independent by CRT on k=a+Lj. Multiply the
26 group means to get m(a)=mean(U | k=a mod L). Enumerating only
35035 residues gives exact rational numbers.

For ANY L-periodic +/-1 predictor P, the disagreement on one L-coset
is (1-P(a)m(a))/2, minimum (1-|m(a)|)/2. All the minima can be achieved
by P(a)=sign(m(a)); this is sharp, not merely a lower bound.

Results (exact rational verifier):
  averaged optimal disagreement = 0.05847473585109853...
  least conditional disagreement across every L-coset =
      0.03084678986464612... (at a=0 modulo 35035);
  largest conditional disagreement across L-cosets =
      0.14149929458956065... (at a=52 modulo 35035).
These are computed full-cycle densities, not finite index samples.
If T is eventually L-periodic, H must disagree with + or - exactly
as needed to turn U into that predictor; hence for EVERY coset k=a
mod L both signs of H occur with lower relative density >=3.0846789%,
and at k=52 mod L both signs occur with lower relative density
>=14.1499294%. The overall upper-tail odd density is at least 5.8474735%,
regardless of which L-periodic T is proposed. The stronger global
threshold under specified T=S at cutoff 10000 was already computed
in translated_middle_companion_bias_cutoff.md; the new result is
uniform over arbitrary period-L predictors and on individual cosets.

## 2. Exact lag L

Replace H_p by its symmetric difference with H_p-L mod d_p. The same
calculation gives the density of U(k) != U(k+L):
   0.11057076313283042...
within k=52 mod L: 0.24992634375486059...
minimum over all L-cosets: 0.05999266299318767...
Under eventual L-periodicity of T, the FULL omitted tail H must have
exactly these same lag-L disagreement densities, not merely meet
a union bound. Thus H must synchronize the flip pattern on nearly
one fourth of all edges in the specific residue class 52. The
equations are exact pointwise for all sufficiently large k.

## 3. Forced multiplication of compensation periods

Among 28 tail clocks, fourteen have period d prime to L and to
every other reduced period u_q, with gcd(d,|H_p|)=1:
 (p,d)=(2011,331),(3407,439),(3539,1787),(3547,193),
 (3779,1871),(4603,2309),(4871,1231),(4931,2423),(5101,317),
 (5227,2633),(5737,1447),(7159,1777),(8803,4391),(9349,1151).
On EVERY progression k=a+Lj each of these clocks has minimal
period d: its negative count is coprime to d, so no proper divisor
can be a period. As d is odd, no translation can negate the entire
clock (iterate the translation around its odd-length cycle).
The independent CRT coordinate of this clock in U therefore cannot
be canceled by any other clock: if U has period h in j, then the
clock ratio at shift h must be a constant in its independent
coordinate; that constant is +1, and d divides h.
Consequently the period of U(a+Lj) is divisible by the product
   P = 7004681679371859757891744931557535317134127
(a 43-digit integer), for every a. Under eventual L-periodicity of
T, H(a+Lj)=constant*U(a+Lj) eventually. Hence EVERY eventual period
of H restricted to each such progression is a multiple of P.
An eventual period of a genuinely periodic finite function is
a period on its full cycle, justifying transfer of the divisor bound.

This is a necessary multiplication of the compensation period, not
a proof that the full tail cannot have period L: primes >10000 could
synchronize with the prescribed larger period. The precise remaining
challenge is proving they cannot reproduce these lag flips or period
factors. No interchange of prime cutoff and orbit limits, no assumed
independence for unscanned primes, no full-sign factorization.

Verification: code/verify/pr93_translated_tail_period_obstruction.py
uses the exact complete modular scan and rational contractions.
The scan, sharp predictor calculation, lag L calculation and
period product were executed locally; no CI or independent review.
Main and PR83 unchanged.
