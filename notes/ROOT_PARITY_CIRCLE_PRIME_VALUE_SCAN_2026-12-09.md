# Explicit neutral circle points: polynomial prime scan

AI-authored, independent review pending. Continues 793ed25 and fef582a. Finite computation, not infinitude or an orbit-intersection result.

For k>=1 set v=12k, t=1/v, F=v^6+24v^4+30v^2-1, gamma=2v(v^2-1). By the established Jacobi identity (gamma/F)=-1, a prime F is neutral. For composite F the weaker sufficient and necessary condition for full-support neutrality is that each distinct prime divisor q of F has Euler character -1 for gamma. F is coprime to 6 and gamma. A Jacobi symbol of -1 alone is not sufficient for composite F.

## Executed Python/SymPy scan
For k=1..100000 evaluated sympy.isprime(F). Counts at 100,1000,10000,100000: 6,93,726,5672. First six indices 3,24,32,46,52,100; largest 99971, F=2980792153252338173279938047567257567. No matching OEIS sequence located by search; not a comprehensive database absence claim.

Certification: deterministic SymPy isprime below 2^64, and recursive Pocklington above that bound. For each n, factorint(n-1,limit=L); accumulate q^e from proven prime factors q of n-1 for which some a in 2..39 satisfies a^(n-1)=1 mod n and gcd(a^((n-1)/q)-1,n)=1. If accumulated product Q satisfies Q^2>n, certify. First pass L=1000, witnesses 2..29, all 5672 candidates, 48 certified. Second pass L=20000, witnesses 2..39, first 709 candidates considered before time limit, 545 certified cumulatively. Further certification while checking composite scan added 10 distinct prime values, total 555 proven, 5117 BPSW probable primes. Largest certified index 71971, F=414985286115434447296799699239577567. No claim that all probable primes are proved. Reproducible method rather than archived individual Pocklington witness trees.

## Composite scan
Full factorint for k=1..500: 45 prime/PRP values, 39 composite neutral candidates, total 84. After certifications 44 of those prime values and all 39 composites proved neutral (one prime candidate remains probable).

For k=1..10000, first sieve primes 5<=p<3000, excluding classes k mod p where F=0 and gamma^((p-1)/2)=1 mod p. Reject 4378, leaving 5622. For remaining k use factorint(F,limit=3000): reject 499 by identified eligible prime or PRP factor; 4216 unresolved composite cofactors; 726 prime/PRP and 181 composite candidates with complete prime/PRP factorization and all characters -1. Union with initial full factorization scan yields 726 prime/PRP and 205 composite candidates. Verify factor products exactly and Euler characters of each factor. Recursive Pocklington with limit=20000 certifies 544 of 726 prime values in this neutral scan, 193 of 205 composite values; remaining 182 prime and 12 composite candidates have unproved prime factors. Prime certifications across the two scans overlap but not identically; combined prime count 555 as above. Partial factorization scan is not exhaustive for neutral composites.

Thus across both scans there are 748 distinct certified neutral parameters (555 prime values plus 193 composite values), and 5129 additional candidates (5117 prime/PRP values plus 12 composite candidates). All k distinct. Examples: k=6, F=7*1373*14562397; k=10, F=47*1481*42969257; k=104, F=7*47*1753*4153*1577445847; k=9648, F=19^4*18479781929597225862646799, all prime factors certified in scan and each gamma character -1. Composite values do not need to be squarefree; in fact Omega(F) is odd whenever neutral, by Jacobi identity.

Actual scans executed locally. No inference of infinitude. Main and PR83 unchanged.
