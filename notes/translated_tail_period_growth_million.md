# Translated prime-tail period growth through one million

2026-12-19. AI-derived; independent review pending. Same sequence
Q_k=(864k+3)P+T, L=58087565190655, as
translated_tail_period_obstruction.md. Let U_X be the product of
eligible clocks 1000<p<=X, and H_X the full remaining tail p>X.
If the full tail above 1000 is eventually L-periodic, then for every
a mod L, H_X(a+Lj) is eventually a fixed sign times U_X(a+Lj).

## Complete scan

Adapted the prior BSGS polynomial-root scanner to the translated coset
by computing eligible targets Q, and solving Q-(3P+T)=k[864]P in
J(F_p). Exact order of [864]P computed by BSGS, and independently
certified minimal with prime-factor division tests; every hit checked
by scalar multiplication. The p=23 case uses a direct finite walk.
All primes through 1,000,000 scanned: 15,486 candidate primes excluding
23, 2,799 active eligible clocks, total 5,346 hit residues. Through
10,000, 35 active; through 100,000, 347 active. A separate 13-prime
direct-walk replay includes the largest active primes 999683,999907,
and exactly matches the BSGS output. The entire prior 10,000 scan
is also independently compared.

## Stronger period divisor without coprimality of complete periods

For p let d_p be its reduction period in k, g_p=gcd(d_p,L) and
u_p=d_p/g_p. On k=a+Lj, p clock has period u_p and number h_p(a)
of negative residues equal to the number of its hit residues
congruent to a mod g_p. For a prime q, let e=max_p v_q(u_p).
If this maximum is uniquely attained at p and h_p(a) is not
divisible by q, then q^e divides EVERY eventual period of U_X on
that progression. Proof: if h is an eventual period without q^e,
it is a genuine period of the cyclic finite product. Take the
lcm of h and all u_other. The product and every other clock are
invariant under this shift, hence p is invariant too. Since the
shift lacks q^e, the negative residue count of p in u_p slots is
divisible by q, contradiction. This works even if whole periods
are not coprime. It yields forced period divisors by multiplying
distinct q^e. Test all classes by checking every possible
h_p(a) mod q, or one class a=52, or existence of any class. The
last gives a divisor of the lcm of all coset periods, and hence of
h_global/gcd(h_global,L) if H_X has global eventual period h_global.

Exact results (number of factors, decimal digits):
 cutoff       all classes     class52     lcm across classes
 10,000       16,48           20,55       25,65
 100,000      120,434         136,482     170,586
 1,000,000    808,3811        924,4287    1195,5378
The previous 43-digit every-class certificate at X=10,000 used only
whole isolated periods. This improvement uses unique maximal powers.
At 1m the largest prime factor certified is 498577. These are lower
divisors, not necessarily exact minimal periods. They are exact
integers; digit counts use integer products, not floating logs.

## Scalable certified lower bounds on predictor error and fixed-lag flip

Let B=lcm(L, gcd(d_p,d_q) over distinct p,q). For k=a mod B,
write v_p=d_p/gcd(d_p,B). Residual v_p are pairwise coprime (only a
unique highest exponent of each prime can survive). Therefore the
conditional clock means multiply exactly, including clocks fixed
by B. For each p let c_p(a)=min(number of admissible negative residues,
v_p minus that number). It depends only on a mod g'_p=gcd(d_p,B).
The conditional disagreement with ANY B-periodic sign predictor is
at least
  [1-prod_p(1-2 c_p(a)/v_p)]/2.
It follows also for L-periodic predictors since L divides B. By
Bonferroni this is at least sum_p c_p(a)/v_p -
2 sum_{p<q} c_p(a)c_q(a)/(v_p v_q).
Integrate over a mod B by CRT. Single terms are sum(c_p)/d_p;
pair terms count compatible residue pairs with integer weights
c_p c_q, divided by v_p v_q lcm(g'_p,g'_q). The verifier uses
directed integer rounding at scale 10^15 (lower for single terms
and upper for pair terms), giving certified rational lower bounds.
The same bound for U_X(k)U_X(k+L), replacing hit sets by symmetric
differences, bounds actual lag-L flips. Factors active on every B
class also give a uniform lower bound on each L coset by multiplying
their worst conditional means.

Cutoff     predictor avg >=       lag-L flips >=     predictor every L class >=
10,000     0.058356597058475      0.109646602017625   0.029610811093303
100,000    0.063097055979591      0.117776038952077   0.037840929166559
1,000,000  0.043393689754397      0.082676696483201   0.032743663296176

These are rigorous but not tight. The degradation at 1m is a loss
of certificate quality due to increasingly shared period factors
when conditioning on B. It is NOT a proven decrease of actual
disagreement. At 10,000 the preceding exact predictor error and
flip density were 0.05847473585109853 and 0.11057076313283042.

## Independent uniform CRT sampling (diagnostic, not exact)

Sampled 100,000 uniform residues in the common period by drawing
independent residues modulo the relevant maximal prime powers.
A second independent draw conditional on the same residue modulo
L measures the mean square conditional predictor mean. Evaluated
both k+L and this second draw. Fixed PRNG seed 20261219; no sampling
of enormous rational coordinates. The estimates:
 cutoff        odd U_X      L-lag flip    same-L-class pair flip
 10,000        .09525       .10975        .10864
 100,000       .18908       .25812        .25655
 1,000,000     .23654       .32624        .32590
For exact pair flip probability f, optimal L-predictor disagreement
lies in [(1-sqrt(1-2f))/2,f] by Cauchy-Schwarz and |m|>=m^2.
Plugging in Monte Carlo estimates (not rigorous confidence bounds)
gives lower endpoints .05764,.15111,.20496 respectively. Thus the
finite-tail diagnostics suggest increasing incompatibility, despite
the weaker certified bound at the largest cutoff. No inference of
monotone convergence, all-prime parity, or full-tail aperiodicity.

## Reproduce

g++ -O3 -std=c++17 code/verify/pr93_translated_tail_cutoff_bsgs.cpp -o scan
./scan 1000000 > clocks.csv
python code/verify/pr93_translated_tail_large_bounds.py clocks.csv
g++ -O3 -std=c++17 code/verify/pr93_translated_tail_crt_sampling.cpp -o mc
./mc clocks.csv 100000

All executed locally. Raw clocks reproducible from the complete
scanner; no huge rational factorizations or CI. The exact period
escalation does not alone contradict eventual L-periodicity:
remaining primes can in principle have arbitrarily large
compensation periods. Need a genuinely independent bound or
period obstruction for the full omitted tail. Main and PR83 unchanged.
