# Rational-conic allocation sieve and reflection symmetry (2026-12-08)

AI-authored deduction, independent review pending. Continues ROOT_PARITY_RATIONAL_CONIC_COMPATIBLE_NORM_LAW and ROOT_PARITY_QUADRIC_PRIMITIVE_MULTINORM. Original nP comparison. No finiteness or infinitude claim for target translation.

## 1. Local allocation on rational base

For r=a/b, t=2ab/(b²-a²), let P(a,b)=a^12+90a^10b²+111a^8b^4-468a^6b^6+111a^4b^8+90a²b^10+b^12. It equals minus the homogeneous F before dividing out gcd(2ab,b²-a²)^6. For primitive a,b and p>=5, p!=23 dividing P, all a,b,b²-a² are units. By previous rational-conic identity the target forbidden test is (-3/p)=(2t/p)=-1, with second character equal to (ab(b²-a²)/p). No exceptional places in this test. This is the exact criterion for reduced eligible norm translation, not a global conic-solubility assumption. Support-primitivity forces allocations of inert-in-one-field prime powers to the other field. Both-split primes can be allocated freely, subject to global norm conditions.

Fresh container SymPy expanded P(r,1), checked irreducibility over Q and factored its exact discriminant absolute value =2^90*3^36*23^4. Thus all good roots simple. Let K=Q(rho) for P(rho,1)=0, d=rho(1-rho²). The three squareclasses -3,d,-1 are independent in K. Witnesses (p,t,r roots; characters -3,d,-1):
307,132,78 or122; +,+,-;
631,489,327 or384; +,-,-;
599,502,235 or469; -,+,-;
83,33,26 or67; -,-,-;
4241,1061,1414 or4238; -,-,+.
Fresh Python modular computation confirmed the r roots, P residues (first four rows by direct evaluation, last row by t=1061, D(t)=0 mod4241 from archived 2P), Euler characters, and primality is elementary trial division or existing archive. Simple roots yield degree-one places of K. The last three bit vectors 101,111,110 are independent over F2. Hence K(sqrt(-3),sqrt(d),i)/K is degree 8. In particular the two primary classes are independent.

Let h_p be the number of forbidden roots r mod p, namely P(r,1)=0 with (-3/p)=(r(1-r²)/p)=-1. The prime ideal Chebotarev theorem in the fixed extension of K gives
 sum_{p<=Z} h_p/p = (1/4) log log Z + O(1).
Indeed each root corresponds to a degree-one prime of K outside finite bad primes, Frobenius in the specified one of four character classes; prime ideals of residue degree>=2 contribute bounded harmonic mass. Weighted sum h_p log(p)/p=O(log Z) also follows from h_p<=12. This is fixed-field Chebotarev, NOT accessibility in the elliptic orbit.

## 2. Rigorous large-sieve bound on rational conic

Let S(H) be number of primitive nondegenerate integer pairs |a|,|b|<=H passing actual norm translation. At good p remove residue pairs a=r b, b!=0, for each forbidden root. There are h_p(p-1) such pairs, so w_p=h_p(p-1)/p². Finite small primes may be omitted. By the standard two-dimensional large sieve (apply the additive large sieve on a square box to rational frequency vectors with squarefree common denominator <=Q; the separation is at least 1/Q² in sup norm), the count avoiding these sets is bounded by
 S(H) << (H+Q²)^2 / L(Q),
 L(Q)=sum_{squarefree m<=Q} product_{p|m} w_p/(1-w_p)
with primes of the good sieve. For clarity, the lower bound on Fourier mass at each squarefree denominator follows by tensoring the local projection onto mean-zero functions: take the local centered indicator of the forbidden set, equal to -w_p on allowed residues, with L² norm w_p(1-w_p); its inner product with the counted measure is fixed. Tensor and Cauchy-Schwarz gives the product w_p/(1-w_p) times S(H)^2 in the primitive frequency block. Summing and applying the large sieve gives the displayed inequality.

For L(Q), let z=Q^eta with fixed sufficiently small eta>0. Expand product_{p<=z}(1+w_p/(1-w_p)). The normalized weights are independent Bernoulli selections with inclusion probability w_p. Expected log of the chosen squarefree integer m is sum w_p log p=O(log z); choose eta so expectation <=(1/2)log Q. Markov then leaves at least half the product weight on m<=Q. Chebotarev sum w_p=(1/4)log log z+O(1) and sum w_p² converges, so L(Q)>> (log Q)^(1/4). Choose Q=floor(sqrt(H)), obtaining S(H)<<H²/(log H)^(1/4). Counting primitive pairs in a sector representing distinct r or t changes only constant multiplicities. The entire rational conic has asymptotically positive constant times H² primitive pairs in such a sector; translation successes have relative density zero. No lower bound or finite total count. The proof is direct local-support large sieve, not an application requiring a smooth proper model or full norm Hasse principle. Related literature: Loughran--Smeets, Fibrations with few rational points, arXiv:1511.08027 (abstract/metadata and search snippets), and Browning--Loughran, Sieving rational points on varieties, arXiv:1705.01999 (abstract). No detailed PDF read claimed.

## 3. Reflection law and simultaneous success

P even in a and t->-t preserves F and first character. Second character is multiplied by (-1/p). At p=5 mod12 (inert -3, split -1), forbidden status unchanged. At p=11 mod12 (inert -3, inert -1), exactly one sign fails at every hit. Thus a pair t,-t both passes iff F has no good prime 11 mod12, and every p=5 mod12 hit has second character +. The forbidden union for simultaneous success in K(sqrt(-3),sqrt(d),i) has 3 of 8 Frobenius classes: (-3,-1)=(-,-) with either d, or (-3,-1,d)=(-,+,-). By independence proved above, the harmonic weight is 3/8. The same large sieve proof gives S_pair(H)<<H²/(log H)^(3/8). This is a new comparative law; does not assert one sign always passes (a p=5 mod12 common-inert hit obstructs both, e.g. 4241 at t=3/4). Also multiple p=11 mod12 hits may obstruct opposite signs.

## 4. Exact finite cutoff experiment

Executed Python NumPy and SymPy scan on 0<|a|<b<=500, gcd=1, 152230 signed pairs. All primes 5<=p<=10000 except23, evaluate P mod p for every r, count four character classes, remove each forbidden line. For each reported cutoff:
pmax | roots ++,+-,-+,-- | surviving individual | surviving both signs (count signed pairs)
97 | 2,2,4,4 | 144994 | 137758
997 | 38,38,28,28 | 134742 | 126522
4999 | 171,157,181,139 | 128601 | 117156
9973 | 304,284,311,277 | 126260 | 113972
Last harmonic weights sum h_class/(p+1) respectively .23779567845609073,.25071568575272035,.2080063216643529,.18661098769003498. These are finite cutoff survivor counts (upper bounds for full successes), NOT complete factorization counts, and not directly comparable to the fully factored H=20 sample as densities of actual successes. No new successful orbit n. Source code/verify/rational_conic_allocation_sieve.py records executed loop.

## 5. Restriction back to original orbit

All local allocation and reflection criteria hold at each nP. But the orbit is an extremely sparse subset of the rational-conic height box; the large sieve on a,b gives no asymptotic upper bound in n beyond trivial ones. Even the simultaneous reflection experiment is not an orbit-preserving involution: if both t and -t come from J(Q), they lift to the fiber product of y²=(1-t)(1+t²) and y'²=(1+t)(1+t²). Distinct branch sets {1,±i,infty} and {-1,±i,infty} have union size five, giving genus 2 of normalized degree-four cover by earlier branch classification. Faltings gives only finitely many such rational t. Therefore the sign-pair law is useful for comparison but cannot recur as a two-sign operation on the actual orbit infinitely often. To transfer logarithmic sparsity to indices would need estimates for the distribution of nP modulo varying primes, including accessibility and order correlations. No new claim for H or unrestricted norm recurrence. Main and PR83 unchanged.
