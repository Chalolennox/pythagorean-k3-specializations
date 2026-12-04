# Side experiment: retrospective rational witnesses for eligible-prime support (4 December 2026)

AI-authored computational observation, independent review pending. This is a side experiment, not a proof of Problem H, a new section of the canonical paper, or a factorization-free algorithm.

## Setting and method

J: y²=x³−2x²+2x, P=(1,1), T=(0,0). For rational t=a/b in lowest terms, b>0, define Phi(a,b)=a^6−30a^4 b²−24a² b^4−b^6, N=|Phi| with powers of 2 and 3 removed, and S(t)={p>=5 : p|Phi and (2ab(b²−a²)/p)=+1}. Preserve S exactly, not the full prime factorization, valuations, the local 2/3 signs, or membership in the orbit.

Data: the 19 fully factored C2 members recorded in paper/paper.md, F.31, F.32 and F.38. These are n=2..9 on both branches, 10P+T, 11P+T and 12P. The original coordinates are reconstructed by exact rational group addition; supplied factors are divided out exactly, a missing final cofactor is recovered by division, and all factors are subjected to SymPy isprime. The original eligibility characters are recomputed. No new factorization of the unknown original orbit values is claimed.

For each p in the known S, enumerate all roots rho of D(t)=t^6−30t^4−24t²−1 mod p with (2rho(1−rho²)/p)=+1. Combine root choices by CRT into r modulo M=product(S). The lattice {(a,b): a=r b mod M} has determinant M. Gauss-reduce its basis and enumerate coefficient pairs in [-5,5]^2. Keep primitive pairs with positive denominator; check all required primes explicitly. Order by max(|a|,b), then N, and search for strictly smaller height and N. Remove required prime powers from N and factor the residual with SymPy factorint(limit=2000). Reject unresolved composites and any extra eligible prime. First passing candidate is reported. Empty S has witness 0. Bounded search; not an exhaustive minimum-height or minimum-N proof.

Reproduction: python code/verify/pr92_rational_witness_search.py (requires SymPy). Recorded output: notes/data/pr92_rational_witness_search_output.txt. The output includes a SymPy deprecation warning about modular integer comparisons. Source and log archived from the completed chat experiment; no new independent rerun or CI result claimed here.

## Results

| Member | Original N digits | Retained/reduced N digits | Witness if improved |
|---|---:|---:|---|
| 2P | 5 | 5 | — |
| 2P+T | 3 | 3 | — |
| 3P | 10 | 6 | 3/7 |
| 3P+T | 10 | 1 | 0 |
| 4P | 18 | 18 | — |
| 4P+T | 16 | 16 | — |
| 5P | 29 | 13 | -158/67 |
| 5P+T | 27 | 27 | — |
| 6P | 41 | 41 | — |
| 6P+T | 39 | 39 | — |
| 7P | 55 | 55 | — |
| 7P+T | 56 | 56 | — |
| 8P | 73 | 73 | — |
| 8P+T | 71 | 44 | -9417101/27690688 |
| 9P | 91 | 1 | 0 |
| 9P+T | 91 | 86 | 185617946390673/25519736877200 |
| 10P+T | 113 | 113 | — |
| 11P+T | 135 | 93 | 1204428626154394/1055121342626271 |
| 12P | 163 | 74 | -1070722119633/909200136899 |

Eight of 19 improved (six nonempty signatures, two empty); sum of decimal digit counts 1046 to 764, reduction 282 digits (26.96%). This aggregate is a descriptive size statistic, not a measured factorization speedup. All eleven unchanged cases had zero candidate factorization attempts under the height and N filters in the recorded bounded search. No nonexistence conclusion follows.

For 12P the signature is {83,18397,3022285517285783321}. The reduced N is their product times 5466524953807969080324983645338439263495570605569, an ineligible probable prime. Original 163 digits, reduced 74. The log gives other residual factors and height ratios. Large factors accepted by SymPy isprime are probable primes (not all supplied with rigorous primality certificates); support equality is subject to that qualification.

## Scope and next question

The elementary bound M<=|Phi(a,b)|<=56 H^6 gives H>= (M/56)^(1/6) for every witness. A generic two-dimensional reconstruction scale sqrt(M) suggests N of size M^3, but this is only a heuristic for primitive vectors with no extra eligible primes. The experiment uses known S as input, so cannot directly reduce the cost of discovering S at an unfactored orbit member. Unknown members 10P,11P,12P+T and other families are not claimed tested. The rational witnesses generally need not lie on C2 and do not by themselves preserve the global root number; use the original orbit member's local factor if using the parity of S. A factorization-free construction or identity using elliptic addition remains open. No canonical paper or PR83 changes.
