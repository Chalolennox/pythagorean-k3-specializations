# Known-source round trip at 10P: an independent rank criterion

**Pointwise update:** The owner supplied the remaining factorization and [the full 10P transfer is now certified](ten_full_transfer.md). The formerly unresolved signs and matrix at this index are settled; this note is retained as the historical conditional argument.

PR #93. AI-assisted with ChatGPT. Proof and exact [verifier](../../code/verify/pr93_orbit/verify_ten_round_trip.py) supplied. Independent human review pending. The actual round-trip matrix is not evaluated here; no claim of a positive original sign at 10P.

Use [the preceding conditional inverse transfer](ten_jacobi_transfer.md). The actual cofactor Q is a 94-digit composite; its known original complement has dimension two. Suppose, **as a hypothesis**, every prime divisor of Q exceeds 10^30. Then Q has at most three prime factors counted with multiplicity, and its hidden eligible dimension a is in {0,1,2,3}. This does not assume squarefreeness or semiprimality.

## A test entirely on the known source plane

Take the two genuine reflected companion poles r1=3, r2=1367, with their independently chosen quarter-turn. Let L_Q be the transfer from their two signed coordinates to the original Q-supported summand. In any local signed basis its matrix C has rows
$$
 ((r_1/p),(r_2/p))\qquad(p\mid Q,\ (D/p)=1).
$$
Every entry is a sign. The reverse used here is the transpose C^t with the reciprocity sign adjustments from the preceding note; it need not be the unadjusted reverse Legendre matrix. Define the round trip on the **known** plane
$$
 M=C^t C,\qquad
 M_{ij}=\sum_{p\mid Q,\ (D/p)=1}(r_i r_j/p)\quad\bmod3.
$$
The matrix is unchanged by changing signs of the hidden basis vectors. In particular
$$
 M_{11}=M_{22}=a\bmod3.
$$
Consequently M=-I implies a=2 under the size hypothesis. Because M is invertible, C has rank two, hence exhausts the entire hidden target. Then C is square, C^{-1}=-C^t and the independently given source action transfers to the entire hidden plane. Joining the known two-plane of the preceding construction gives whole descent at 10P (81 original solutions). This implication does not assume that Q is semiprime. It also applies to a possible repeated-factor case with two distinct eligible primes.

More generally, M11=1 implies W10=-1, M11=2 implies W10=+1 (but without a separate rank test if only the diagonal is known). If M11=0, a=0 or 3. The first column of C is zero exactly when a=0, since all entries are nonzero. Thus an independent evaluation of one diagonal and, in the zero case, one zero-column test suffices to determine the parity. The stronger evaluation M=-I supplies surjectivity as well.

## Why the already known Jacobi fingerprint is insufficient

The prior exact Jacobi values (3/Q)=-1, (1367/Q)=+1 determine column **products**, not the sums in M. To check this limitation at the actual size scale, the verifier supplies two synthetic squarefree 94-digit composites, each with all prime factors exceeding 10^30. They use the actual D at 10P. They match the actual Q in every Jacobi symbol on the list
$$
 -1,D,3,7,79,1367,1831,2143,2351,3271,547,2557,12323894684537.
$$
The eight listed small transfer primes are verified genuine poles or odd-valuation numerator places of the actual reflected d. The last three are the known sextic factors of N. These fingerprints therefore include more than just the two symbols originally used.

The first synthetic composite has two 47-digit primes, with eligible row signatures (+1,+1), (-1,+1) on (3,1367). Its round trip is -I and rank two. The second has three 32-digit primes, all eligible and all with row signature (-1,+1). Its round trip is zero (three identical row outer products cancel modulo 3) and rank one. Their hidden dimensions have opposite parity. Five primalities are certified by Pocklington, based on a Lucas-Lehmer certificate for 2^61-1.

These are **countermodels to inference from the Jacobi fingerprint and size bound alone**. They are not factors of Q, nor orbit values, and give no counterexample to actual orbit-specific identities. Additional arithmetic information about the actual Q is needed to evaluate M. In particular M=0 does not itself certify an empty hidden target.

## Parity readout from two concrete forward values

There is also an exact extraction method if one can evaluate the two forward columns as actual cubic root residues z,w modulo Q, instead of only certifying their abstract form. At each eligible p^e, both roots are nonzero and have label signs (3/p),(1367/p) in the same signed basis. At every ineligible p^e both vanish. Thus
$$
 E=Q/\gcd(z,Q),\qquad
 E_+=\gcd(z-w,E),\qquad E_-=\gcd(z+w,E).
$$
The integer E contains exactly the eligible prime powers, and its coprime factors E+, E- partition them according to the signs (4101/p)=+1,-1. This follows from the uniqueness of the simple lifts and from the fact that 2D is a unit. In particular E+E-=E.

Under the size hypothesis, if E is a proper divisor of Q, or both E+ and E- are nontrivial, every nontrivial integer that needs its number of distinct prime factors counted has at most two factors with multiplicity. Primality and exact-square tests then suffice: prime or square of a prime counts one, composite nonsquare counts two. No general factorization is required. E=1 is the empty-target case.

The exceptional unresolved case is E=Q with only one nontrivial sign part. The actual Jacobi (4101/Q)=-1 forces that part to be E-, and Omega(Q) odd. As Q is composite and Omega(Q)<=3, it has exactly three factors counted with multiplicity; its prime cube is excluded by an exact cube-root test. Squarefree Q then gives negative sign, while a repeated factor gives two distinct eligible directions. More forward columns can partition the hidden primes further unless their signatures remain proportional.

In the two-distinct-prime all-eligible case, actual forward evaluation is especially strong: the two gcds **recover both hidden primes**. Thus an explicit forward transfer algorithm in that case would solve the factorization as a byproduct. The earlier symbolic inverse certificate does not produce these concrete root residues. This explains why actual evaluation is harder than certifying matrix compatibility conditionally.

The verifier exhausts all sign-row patterns for hidden dimension at most three, verifies the synthetic fingerprints and prime certificates, and demonstrates the gcd readout using actual synthetic cubic root residues. No actual hidden residue or round-trip entry is claimed. The new sufficient target is M=-I, or an independent parity evaluation by the diagonal/zero test, not another assumption about the count of prime factors.
