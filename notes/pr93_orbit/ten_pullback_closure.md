# 10P closure attempt: driver pullbacks and marked nodal points

**Pointwise update:** The owner supplied the remaining factorization and [the full 10P transfer is now certified](ten_full_transfer.md). The formerly unresolved signs and matrix at this index are settled; this note is retained as the historical conditional argument.

PR #93. AI-assisted with ChatGPT. Exact [pullback verifier](../../code/verify/pr93_orbit/verify_ten_pullback_closure.py) supplied. Independent human review pending. **The actual 94-digit Q and the matrix C^t C remain unresolved.** The computations below close specific proposed factorization routes, not the parity problem.

## The full x-coordinate multiplication-by-ten pullback is irreducible

Let f(Z)=F(1-Z), where F(t)=t^6-30t^4-24t^2-1. The verifier uses the division polynomials of J: y^2=Z^3-2Z^2+2Z and exactly factors the homogeneous x-line pullbacks of f under [2] and [5] over Q. Their degrees are 24 and 150, and each is irreducible. The original f is irreducible of degree six.

Here is why these two checks suffice for the full [10] pullback, without factoring a degree-600 polynomial directly. Fix any root Z0 of f and K=Q(Z0). Over an algebraic closure choose a point R with x([10]R)=Z0 and let K10=K(x(R)). Then K10 contains x([5]R) and x([2]R), since multiplication x-coordinate maps are rational functions. Over K these two elements have degrees 4 and 25 respectively by the two certified irreducibilities over Q (their fields contain Z0). Thus [K10:K] is divisible by 4 and 25, and hence by 100. The degree of the x-line multiplication-by-ten map is 100, so [K10:K]=100. The full pullback has degree 600 and is irreducible. This excludes a rational-polynomial splitting of the entire x-line pullback as a means of decomposing the integer at the given generator. It does not exclude integer factors of the value, other covers, or number-field-sieve methods.

The verifier also checks that the degree-12 pullback under the dual 2-isogeny x-map (Z^2+4Z-4)/(4Z), and the degree-12 pullback under the rational parametrization t=2Z/(1-Z^2) of t^2+1 square, are irreducible. The latter is applicable at 10P because v, v-u, and u^2+v^2 are exact squares. Both multiplication formulas reproduce x(10P) from the actual x(2P) and x(5P). No nontrivial algebraic factor was obtained by these substitutions.

## Marked points on the actual nodal reductions

Write t=u/v as in the previous notes, q=3B/A, and let R_Q=Z/Q. The denominators used below are units in R_Q. Modulo Q the original cubic satisfies
$$
 X^3+4AX-8B=(X-q)^2(X+2q).
$$
For a smooth nodal point at X=x, put w=Y/(x-q). Then w^2=x+2q and the normalized multiplicative coordinate is g=(w+s)/(w-s), with s^2=3q. For a point rational over the residue field and away from the node, g is in the split or nonsplit torus according to the class of 3q. Its Lucas trace is
$$
 g+g^{-1}=2(x+5q)/(x-q).
$$
The marked original point has x=2. On the actual companion at t the distinguished x is 144-2q, so w^2=144 and w can be chosen as 12. The reflected companion uses -q and x=144+2q. These give three concrete Lucas parameters modulo Q; their values and the unit conditions are verified in the linked script. In particular each Lucas discriminant is a unit.

Extra finite experiments, using integer modular arithmetic and the actual Q, produced no proper gcd:
- For each of the three marked nodal traces, a Lucas order test multiplied by the product of prime powers up to 15,000,000, then tested every prime in the stage-two range up to 500,000,000 in batches. Stage-one and final gcds were one, no proper factor reported.
- On the actual driver, a Jacobian-coordinate scan of 1P through 200000P, checking both sextic branches and denominator gcds modulo Q, found no proper gcd. A separate smooth-order test on P with prime powers through 10,000,000 also gave gcd one.
- 54 further Suyama Montgomery ECM curves used B1=1,000,000 and B2=75,000,000 (18 curves each, random seeds 21349001, 21349002, 21349003), no factor reported. These are limited unsuccessful searches, not a lower bound on the least prime.

These exact finite failures do not certify semiprimality, squarefreeness, the assumed 30-digit bound, or any round-trip entry.

## Direct closure computation

The [PARI/GP closing script](../../code/verify/pr93_orbit/close_ten_round_trip.gp) is included to evaluate the actual matrix once an integer factorization engine completes. It explicitly checks that the factor product is Q and proves the primality of each listed factor via isprime before evaluating C^t C and W10. It requires no semiprime or 30-digit hypothesis. PARI/GP is not installed in the current executor, so this script is supplied but has not been executed there.

For a special number field sieve, the already known small-coefficient algebraic polynomial is f0(T)=T^6-30T^4-24T^2-1 and the rational polynomial is vT-u, with common root u/v modulo Q. Their resultant is the known N. This is a valid special-form polynomial pair to investigate in an installed NFS implementation; no such implementation was available locally or run. No assertion about performance is made.

The necessary missing output remains an independently certified evaluation of the actual Q-supported transfer, not another restatement of the target. 
