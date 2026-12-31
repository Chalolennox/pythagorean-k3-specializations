# Controlled/uncontrolled correction-prime intersections

2026-12-21. Exact modular certificate and conditional tail table. Independent review pending. Continues correction_endpoint_exact_finite_prime_means.md (B=1100). Define E_p={n:p in K_n}. Distinct prime labels are disjoint as subsets of K, but their occurrence sets E_p can overlap or be nested; hence finite correction products and the tail cannot be assumed independent.

## 1. General intersection rule
For split p=1 mod4, E_p is exactly the eligible orbit residue classes modulo o_p=ord(P mod p). For inert p=3 mod4, on sextic hit classes E_p requires a specified valuation parity (even for eligible; odd for ineligible). Base classes n=r mod o_p and n=s mod o_q are compatible iff r=s mod gcd(o_p,o_q), then they specify one class modulo lcm(o_p,o_q). If needed one must refine p-adic depths to account for order factors involving valuation primes. Examples below include absence, independence conditional on parity, and exact containment.

For q=1229 (split), modular enumeration gives o_q=616, eligible residues 137,479, with ineligible roots at 287,329. Thus E_q has density 2/616 and lies in odd n, disjoint from E_23 (even n) and E_149 (even n). With p197 (split, order92, residues33,59), two compatible pairs mod gcd(616,92)=4 occur, hence dens(E_197 intersect E_1229)=2/lcm(92,616)=1/7084. This is twice the unconditional product of marginal densities, though conditional on odd n the pair is independent.

## 2. Stronger exact containment across cutoff
For q=1367 (prime, inert), o_q=690, the only sextic hit classes are n=98,592 mod690, t=853 mod1367, both ineligible. Direct exact rational multiplication gives v_1367(x(690P))=-2, v_1367(y(690P))=-3, and D'(853)=1130 mod1367. Thus conditional valuation distribution at those hits is geometric, and E_1367 consists of odd valuation there. Its density is
    rho=2/690 * 1367/1368=1367/471960=0.00289643190100856...
Every such n lies in n=±98 mod230, because 690=3*230. For p23, [10]P has formal depth1, hence n mod230 determines t mod529 on a fixed nonidentity residue class. Exact rational [98]P has t=271 mod529 and v23(F)=1 (check D(271) divisible by23 but not529). The inverse point has same t. Therefore at both classes n=±98 mod230, v23(F)=1. Since t mod23=18 is ineligible, 23 belongs to K. Consequently E_1367 is a subset of E_23 at ALL indices, not only in mean. In particular dens(E_23 intersect E_1367)=rho.

This example also shows adding an individual higher prime can increase, not decrease, the mean of the controlled product. For cutoff B=1100, compute E(C^B | E_1367) by averaging the controlled CRT factors conditional on n=98,592 mod690, on which p23 factor is exactly -1. The joint modulus H=lcm(2652,690)=304980 allows 884 such residue classes. For other factors use same rational conditional expectations as correction_endpoint_exact_finite_prime_means.md, with gcd(H,o_p). The 1367-adic valuation digit is independent of the controlled clocks (1367 divides none of their orders), so imposing its odd valuation does not change this conditional average. The rational result is
    E(C^1100 | E_1367)=-9671430535617358295920/12879100216482743522097=-0.7509399238341051...
    Mean(C^1100*(-1)^[1367 in K]) - Mean(C^1100)
      =-2*rho*E(C^1100 | E_1367)
      =661042277109446439526132/151960503454279890817222503
      =+0.004350092702268081...
Thus adding ONLY q1367 to the B=1100 set raises the mean from .497176104397... to .501526197100... . This is not the mean at contiguous cutoff B=1367, since intervening primes were not included; it demonstrates nonmonotonicity under general set inclusion and failure of independence.

Reproduce: enumerate <P mod q> with group law as previous notes, test D and gamma at each t. For exact depth multiply P over rationals using binary method. For conditional mean, copy active raw list from previous note, omit p23 and start m=-1 in its CRT loop; restrict n in [0,H) to n%690 in (98,592); use gcd(H,o) and divide sum by 884. All needed formal depths and eligibility residues of other controlled primes certified in previous note.

## 3. Exact conditional joint distribution of controlled parity and entire uncontrolled tail
Let X=C^1100 and Y=C*C^1100. Under eventual W=-1, C=-(-1)^n f(n omega). Write e=Mean(X|even)=.1805149583555178..., o=Mean(X|odd)=.81383725043906..., mu=-fhat(0)=.5922653741610511... . Finite local clocks independent of real phase, so for a,b in {+1,-1}
    dens(X=a,Y=b) = [(1+a e)(1+ab mu)+(1+a o)(1-ab mu)]/8.
Numerical table rows X=+,-; columns Y=+,-:
    .327407168063648   .421180884134996
    .078819115865004   .172592831936352
All entries conditional on eventual negativity. In particular among all indices the tail must be odd with density .593773716071348; the negative-negative intersection density .172592831936352 is forced and not a product of unconditional marginals. Under eventual positive W exchange the Y columns. These are necessary full-tail intersections, not proof of their actual values. Individual q intersections can be computed exactly, but simultaneous control of the infinite parity tail cannot follow from pairwise intersections alone.
