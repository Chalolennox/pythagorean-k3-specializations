# Review of `PRIMITIVE_GCD_LATTICE_FROBENIUS_TAIL_2026-12-04.md` (commits 398d096..0355a9a)

AI-authored (Claude), no human review. Original nP branch only (J: y²=x³−2x²+2x, P=(1,1)). **Nothing here proves Problem H, the existence of a universal covering index, or any bound on the generic large-order tail.** Code: `code/verify/pr92_survivor_cutoff_check.py`, `code/verify/pr92_nontorsion_split_primes_check.py` (stdlib only); outputs in `notes/data/pr92_survivor_cutoff_output.txt`, `notes/data/pr92_nontorsion_split_primes_output.txt`.

## 1. Verdict by section

| Section | Status after my check |
|---|---|
| §1 first-obstruction table | **Replays.** The owner's `pr92_first_obstruction_lattice_audit.py` runs (stdlib, 0.2 s) and passes its own assertions; my independent code (own marking loops, no reuse) reproduces all four rows at cutoff 10⁶: (21,31,47,28), (316,489,194,109), (3203,5893,903,538), (32132,65559,2308,1330) for X=10²…10⁵, and the lattice columns by the owner's script. |
| §2 primitive gcd reduction | **Correct, but it gives no gain** (see 2 below). The rough-d bound is correct and only logarithmic. |
| §3 lattice formulation, T_short, T_rect | **Correct** (Minkowski plus the same denominator-norm count as my Proposition A of 3 Dec; the independence step is checked in 3 below). |
| §4 shortest-vector rigidity | **Correct** (det(v,w)=a+bm is a nonzero multiple of r, so ‖w‖ ≥ r/√(m²+1)). |
| §5 prime cutoff | **Correct but trivial** (T ≤ 24π(Y)). |
| §5 rough-order Frobenius sieve | **Not verified in its analytic input**; local ingredient and logic checked (4 below). |

## 2. The primitive gcd reduction is an identity with no saving

For fixed d the primes of exact P-order r=gd are disjoint for distinct g, and H*(g,d) | rad C_d, so ∏_g H*(g,d) | rad C_d and log H_X(d) ≤ log C_d ≪ d². Hence T(X,D) ≪ D³/log X: exactly the owner's earlier bound, not a new one. What the note's "open sufficient hypothesis" (a power saving η>0 in Σ_{d≤D} log H_X(d)) really asks for is explicit: H_X(d) is the product of the primes of exact V-order d with **X < r_p ≤ dX** (g=r/d ≤ X is the divisibility g | m ≤ X; gd>X). A saving is therefore the statement that most primes of C_d have ord(P) > dX, a P-index statement of the same type as the P3/4 gap in `KUMMER_ZQ_REDUCTION_AND_EXPONENT_GAP_2026-12-03.md`. Applying the lattice count to such primes does not help: the relation lattice of (P,V) has determinant r ≤ dX, so the short vector has norm² ≲ dX and the mass (dX)² exceeds d². The rough-d count (d with smallest prime factor > D^ε is O(D/log D)) is standard and gives T ≪ D³/(log D log X); at D=X^{1/3}(log X)^{1/2} this is O(X/√log X), a logarithmic gain only.

## 3. Non-torsion without conjugacy, and the independence step

The owner's argument (completely split primes 2621, 93491) is correct and I replayed it: #J(F_2621)=2680, #J(F_93491)=94022 (direct count), gcd=2; D has six roots with x(x²−2x+2) a nonzero square, so all twelve targets are F_p-rational. Since a torsion point reduces injectively at an unramified odd prime of good reduction, its order divides 2. **I checked more:** none of the twelve targets Q and none of the 24 points Q±P has order ≤2 mod either prime, so all 36 are of infinite order, and this does not use Galois conjugacy of the twelve points. This supersedes my p=83 argument of the previous review (Proposition 1 there needed conjugacy) and removes the dependence of the owner's weighted family bound on F.57(g) for the non-torsion of V=Q±P. The independence of P and V (aP+bV=O ⇒ a=b=0) still uses an automorphism σ with σ(Q)=−Q fixing P, i.e. F.57(g); it is not needed for the T_rect/T_short counts only if one allows the (a,b) with a relation to be treated separately, which the note does not do. The lattice counts themselves are fine: the number of (a,b,V) with a²+b² ≤ Z is O(Z), each denominator has log-norm O(Z), and primes are ≥ X, so T_short(X,Z) ≪ Z²/log X; with Z=√X this is O(X/log X). Data: among the 1330 coprime tail witnesses at X=10⁵ none has shortest squared length ≤ √X (the two smaller cases at X=100…10⁴ have m small), so this family is empty in the data.

## 4. Rough-order sieve: what I verified

Local ingredient: the proportion of g∈GL₂(F_l) with eigenvalue 1 (equivalently l | det(1−g)=N_p) is exactly (l²−2)/((l−1)(l²−1)) (checked by brute force for l=3,5,7,11,13), so the sieve weight is w_l = 1/l+O(1/l²) as claimed. The logic is right: if P⁻(r_p)>z and P⁺(I_p)≤K, no prime in (K,z] divides N_p, giving the count ≪ Y log(2K)/(log Y log Q) once Zywina's Theorem 3.3 supplies the large-sieve bound with Q ≤ (log Y)^{1/25} (unconditional) or Y^{1/23} (GRH). I could not fetch the paper (blocked), so the exponents 1/25 and 1/23, the "p.21" input and the error term O(Q^{11}√Y log Y) are **not checked**. With these the unconditional output is only a (log log X)^{-ε} saving, because Q ≤ (log Y)^{1/25} caps log Q at log log Y. The useful observation is the automatic small index: r_p>X and p ≤ Y give I_p ≤ 2Y/X ≪ polylog X when Y=X·polylog; that is correct.

## 5. Data addition: the survivors do not stabilise with the prime cutoff

The note warns that the first-obstruction counts depend on the cutoff. Here is how (my code; "first r>X" is 0 when the cutoff equals X because a prime p ≤ X has r_p<X):

| X | cutoff 10³ | 10⁴ | 10⁵ | 3·10⁵ | 10⁶ |
|---|---|---|---|---|---|
| 100: survivors | 56 | 37 | 26 | 24 | 21 |
| 1000: survivors | 586 | 470 | 374 | 344 | 316 |
| 10⁴: survivors | – | 4827 | 3802 | 3478 | 3203 |
| 10⁵: survivors | – | – | 38222 | 35117 | 32132 |
| 1000: first r>X | 0 | 48 | 136 | 166 | 194 |
| 10⁴: first r>X | – | 0 | 350 | 636 | 903 |
| 10⁵: first r>X | – | – | 0 | 523 | 2308 |

So survivors lose about 15–20% per decade of p at every X tested, and the tail (obstruction first at r>X) is growing, not converging. For any fixed X only finitely many primes can obstruct (heights), so the counts do converge eventually, but the data give no sign of a positive limiting survivor density at these cutoffs, and no sign against it either: the table is about p ≤ 10X at X=10⁵, where nothing asymptotic can be inferred (the note's remark "all 1330 witnesses have p ≤ 10X" is vacuous there, since 10X equals the data cutoff).

## 6. Bottom line

The new deductions are correct as far as I can check, and they cover further sparse or restricted families (rough central orders up to a logarithm, short relation lattices, small-index rough orders). The generic regime (d=e=r_p, coprime m, p ≫ X·polylog) is still governed only by the height bound ≈X³/log X, and §2 shows that the "primitive gcd" route reduces to a P-index statement equivalent in difficulty to the open P3/4 gap. No new unconditional power saving, no change to ER, universal covering or Problem H.
