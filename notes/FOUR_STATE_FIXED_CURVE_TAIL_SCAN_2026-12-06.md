# Fixed four-state elliptic curve: scan beyond the construction cutoff (2026-12-06)

Owner asks what happens at the next higher prime without changing the curve. Exact Python local execution on the previously uploaded four_state_qrt.py (same CRT coefficients and seeds as code/verify/four_state_qrt.py). No coefficient changes. For p>149 through 10000 enumerate all roots of D in F_p and filter by gamma=2t(1-t²) square. For primes with eligible roots, reduce the elliptic model E and R2 and Q from the previous construction. All such reductions in the range have integral coefficients and seed coordinates, nonzero b, and nonsingular cubic; no unresolved prime. Start R1=R2-Q; walk entire coset by Q until returning to R1. Verify period equals order Q. At O the parameter has pole and no sextic hit; elsewhere t=X/b. Independently compare the predicted local activation with all six exact rational iterates already computed. This gives exact periodic support for each added prime, with valuation irrelevant.

## First failure of truncated lock

p=151: period 74, eligible root 14 in class 2, no coset hit.
p=157: roots 19,138 both ineligible.
p=163: period 168, eligible root 115 in class 2, no hit.
p=167,173,179,181,191,193: no eligible roots.
p=197: period 211, eligible roots 34,163, both class 1. Only 34 accessible, indices 24 and 207 mod211 (index 1 is the first seed t1=.7500000000001315). Thus B=193 lock holds for all n, but B=197 truncated sign is +1 precisely at those two residues. At n=24 the base state is --- and toggling class 1 produces +--. This is not a proof that the full root number is positive: omitted primes may compensate.

First ten additional active primes, period, hits (index,t,component):
197 211 (24,34,1),(207,34,1)
229 239 (145,177,1),(236,177,1)
239 237 (34,165,1),(182,165,1)
307 158 (64,132,3),(94,132,3)
397 145 (65,298,2),(144,298,2)
433 457 (11,170,1),(115,170,1)
509 490 (93,221,1),(457,221,1)
521 486 (22,507,2),(152,507,2)
547 566 (47,284,2),(139,284,2)
557 527 (153,52,3),(183,293,3),(338,293,3),(368,52,3)

## Finite-window parity results

For n=1..100000 XOR the tail hits above 149; baseline parity always -1. Count positive truncated signs. B, additional active primes, count, first positive index:
151 0 0 none
157 0 0 none
163 0 0 none
173 0 0 none
200 1 947 24
300 3 2581 24
500 6 5460 11
1000 20 10602 11
3000 53 15543 1
10000 151 19658 1

At p=1151, period 1155, t1=468 mod1151 is eligible class 1. The 151 active tail clocks in range are from an exhaustive prime scan with no skipped eligible-root primes. Counts for n<=100000 are exact finite-window measurements, not densities over joint period or full root-number evaluations. Further tail could still cancel. No rank conclusion. The reconstruction script uses the existing repository replay as dependency; combined replay has not been separately executed here; actual local source and exact finite-field computation were executed. Independent review pending. Main and PR83 unchanged.
