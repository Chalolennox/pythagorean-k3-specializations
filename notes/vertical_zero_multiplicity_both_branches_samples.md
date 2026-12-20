# Auxiliary 2-adic zero multiplicities, both orbit branches and curves

2026-12-20. AI-derived; independent review pending. These are vanishing orders of the local Euler-factor functions of vertical_torsion_bernoulli_valuation_slope.md, NOT analytic ranks of elliptic curves. No unproved rank-infinitude conclusion.

## Shared sextic

Let N=|F| with factors 2 and 3 removed (on m=864k+3 this is |F|/54), gamma=2t(1-t^2). The common nodal multiplicity m_F=#{p|N:(gamma/p)=+1}. At all archived complete samples the exceptional 767397887 does not divide F; the explicit nodal square-unit identity (and original local formula) makes this multiplicity identical for E and the companion. Note the pure Euler-factor multiplicity uses the constant 1 for the empty product at n=1, even at gamma=0. The companion at P+T is undefined.

Computed every complete entry of data/factorizations.json on PR93 via exact BigInt rational elliptic addition; strip factors 2,3 from the independently evaluated F, compare N to archive and remove all powers of archived primes until remainder 1. Compute eligibility by Euler criterion on integer numerator 2uv(v^2-u^2). No new primality certificates for archived primes. Also computed r4 and eta for each entry.

    branch n : m_F r4 eta omega
    nP 1 : 0 0 0 0
    nP 2 : 1 2 1 2
    nP 3 : 1 1 2 2
    nP 4 : 1 2 1 2
    nP 5 : 1 3 2 3
    nP 6 : 2 3 3 4
    nP 7 : 2 3 3 4
    nP 8 : 1 2 1 4
    nP 9 : 0 4 4 5
    nP 12: 3 4 3 7
    nP+T 1 : 0 0 0 0
    nP+T 2 : 1 0 1 1
    nP+T 3 : 0 2 2 3
    nP+T 4 : 1 2 1 2
    nP+T 5 : 2 0 2 2
    nP+T 6 : 1 3 2 3
    nP+T 7 : 2 2 4 5
    nP+T 8 : 1 3 2 4
    nP+T 9 : 3 1 2 4
    nP+T 10: 4 2 4 5
    nP+T 11: 3 1 4 6

Missing: nP 10,11 and nP+T 12, archive incomplete. Formula m_F=r4+eta mod2 verified throughout. Original sign is (-1)^m_F on nP and needs the wild prefactor on nP+T. See direct_nodal_companion_both_branches_through9.md; its original and companion tame signs agree at shared sextic primes in the 17 defined samples.

## Companion private contribution (one natural extension)

For p>=5 outside F, hypotenuse primes are split mod4 and neutral; negative private local factors correspond to p=3 mod4 with odd v_p(d). Let j be their NUMBER. The twist parameter has rational squareclass [-U H] with U=u+v (both branches since (v-u)(u^2+v^2) is a square on the original branch and product of two twice-squares on translated branch; v>0), where H is homogenization of the octic N(t) of full_circle_nodal_transfer.md. Thus use |U| and |H|, strip 2,3 and common primes of F; factor separately and add exponents before taking parity. Define m_V=m_F+j as the vanishing order of the **extended** auxiliary product obtained by multiplying one simple-zero factor for each private negative tame local factor. It is not the original shared product, and not a central analytic rank. Parity of j is computable without factors, via the normalized odd part of |num(d)|den(d) after stripping 2,3 and primes of F.

Executed SymPy factorint(limit=20000) on the two cleaned integer factors of each entry; verified reconstruction of the factorization, gcd of the cleaned U,H=1, and checked primality by isprime (deterministic below 2^64, probable above). The following table records j if all factors returned prime or probable prime, otherwise a lower bound from known primes plus exact parity, conditional on the probable primalities. No new certificates for >64-bit factors. Star marks a completed probable factorization including >64-bit primes.

    n     nP j / m_V              nP+T j / m_V
    1     0 / 0                    undefined
    2     4 / 5                    0 / 1
    3     1 / 2                    0 / 0
    4     2 / 3                    1 / 2 *
    5     2 / 3 *                  1 / 3 *
    6     >=2 even / >=4 even      3 / 4 *
    7     >=3 odd / >=5 odd        >=2 even / >=4 even
    8     4 / 5 *                  1 / 2 *
    9     >=2 even / >=2 even      >=4 even / >=7 odd
    10    unavailable              >=3 odd / >=7 odd
    11    unavailable              >=6 even / >=9 odd
    12    >=6 even / >=9 odd       unavailable

The incomplete composites in order (nP6,nP7,nP+T7,nP9,nP+T9,nP+T10,nP+T11,nP12) have 49,62,73,109,120,136,182,209 digits. Brief GNU factor attempts on the first three timed out; no claim of complete private support. Exact companion global root number additionally uses the local factors at 2,3 and infinity, not just m_V. No changes to main or PR83.
