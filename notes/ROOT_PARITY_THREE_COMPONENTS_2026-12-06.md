# Three-component parity systems: opposite-root pairing and canonical splitting classes (2026-12-06)

AI-authored deduction and finite replay, independent review pending. Follows ROOT_PARITY_SIX_ROOT_COMPONENTS_2026-12-06.md and JOINT_BRIDGE_CUBIC_NORM_2026-12-05.md. Owner requests three instead of six components. No result on eventual root-number parity or Problem H.

## Root-pair model
D(t)=g(t^2), g(s)=s^3-30s^2-24s-1. Pair the six roots by opposite signs; write beta_i=alpha_i^2. F(u,v)=product_i(u^2-beta_i*v^2). With the fixed local places of the six-channel construction let C_i=S_{alpha_i}S_{-alpha_i}. Then W=f product_i C_i. Each eligible prime is assigned to exactly one pair at any index, independent of multiplicity. The cubic splitting field suffices for local pair labels. Its roots are still Galois conjugate (g irreducible by rational-root test and discriminant 3^9*23 nonsquare, so group S3). Labels cannot be treated as canonical. Eight binary states instead of 64, with four of each product sign. Each transition preserving W/f changes zero or two pair signs; this is a necessary and sufficient Boolean condition, not a dynamical restriction or Markov law. For f=+1 eventual W=-1 confines to the four odd states. The pairing projection forgets whether zero or two signs change within a pair.

## Label-free alternative
For each good p|F, t=u/v mod p is a sextic root, nonzero. There are three possibilities for the number of rational roots of (g,D) modulo p: (1,2),(3,2),(3,6). Proof: the cubic has a rational root s=t^2; remaining roots are either an irreducible quadratic or both rational. In the latter case their product is 1/s, a square, so both are squares or both nonsquares. Exclude p=2,3,23. The cubic discriminant character d=(69/p) distinguishes one from three cubic roots. If d=+1, set a2^2 and a3^2 equal to the remaining two cubic roots and choose a2*a3=1/t. Then (a2+a3)^2=30-t^2+2/t is nonzero (distinct squared roots). If both squares a2+a3 is rational, if neither square Frobenius negates both, hence their sum is not rational and the square is nonsquare. Thus the second Legendre symbol distinguishes (3,2) from (3,6). These local splitting types already occur in the prior cubic norm/second-character work; the new organization is a canonical three-bit state model with distinct-eligible support and a factored-data replay. Define each sign as (-1)^number of distinct eligible primes of that type. Their product is W/f. Unlike root-pair signs these are canonical under Galois relabeling, but they label populations of primes, not individual algebraic roots. No valuation parity simplification is asserted.

## Replay
Used exact BigInt rational recurrence t_1=0,t_2=3/4,t_(n+1)=(2t_n-4)/t_n^2-t_(n-1), product checks against archived data/factorizations.json, modular root and eligibility tests, and the two splitting characters. All nine complete original-branch rows (n=2..9,12) agree with known W. No new primality proofs; reuse archived certified factors. Component order (1,2),(3,2),(3,6), signs:
2 -++ -
3 ++- -
4 -++ -
5 ++- -
6 --+ +
7 --+ +
8 -++ -
9 +++ +
12 ++- -
n10,11 remain incomplete. Small sample does not exclude any state or prove transition restriction. Python reconstruction accompanying this note is not separately executed; exact BigInt replay performed in connector environment. Main and PR83 untouched.
