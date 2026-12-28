# Investigation of the twisted L-function L(J (x) V, s) attached to the targets Q~ (5 Dec 2026)

AI-authored (Claude, a language model), no human review. Follows `QTILDE_ORTHOGONALITY_AND_LFUNCTION_LINK_2026-12-05.md`, which left open a Gross-Zagier-type formula for a twisted L-function. **Nothing here proves or disproves such a formula; it identifies the object exactly, supplies numerical evidence on its Galois representation, and shows that the standard Heegner/CM-point mechanisms do not apply.** Numerical statements are Chebotarev averages over primes <= 10^5, not proofs.

## 1. The object (exact reformulation, proved)
Let delta = (1-t)(1+t^2) in K = Q[t]/D(t). The target Q~ = (1-t, y), y^2 = delta. Then (x, 1) = (1-t, 1) is a **K-rational point of the quadratic twist J^delta : delta Y^2 = f(X)**, because delta * 1^2 = f(1-t). It has infinite order (Addenda 59/60 and 64). The Q-linear span of the Galois conjugates of Q~ is the image of V = Ind_K^Q(chi_delta) (dimension 6, orthogonal, defined over Q); Hom_G(V, J(L)(x)Q) = J^delta(K)(x)Q (Frobenius reciprocity), so rank J^delta(K) >= 1 and
L(J (x) V, s) = L(J^delta/K, s) / (normalisation) is the L-function BSD would associate to Q~. Its character at an unramified p is chi_V(Frob_p) = sum over roots t of D in F_p of the Legendre symbol (delta(t)/p).

## 2. Numerical evidence on V (`pr92_twisted_nagao.c`, `pr92_twisted_character_analysis.py`; 9,587 primes <= 10^5)
* <chi_V, 1> = -0.008 (no invariant part, consistent with the proved orthogonality to P).
* <chi_V, chi_V> = 0.972 (about 1): **V looks irreducible of dimension 6** (a reducible V would give >= 2). The statistical error is a few percent; this is evidence, not a proof.
* <chi_V * eps_d, chi_V> in [-0.04, 0.03] for **all 15 quadratic characters** eps_d with d squarefree, d | 2*3*23 (the only primes ramified in L: Res(D,D') = -2^6 3^18 23^2, disc(g) = 3^9 * 23): V is not isomorphic to any quadratic twist of itself, so **V is not induced from any quadratic field** (not dihedral). (g has Galois group S_3 with quadratic resolvent Q(sqrt 69).)
* If V is irreducible then d = 6 and rank J(L) >= 1 + 6 = 7 (conditional on the numerical irreducibility), and BSD predicts ord_{s=1} L(J^delta/K, s) >= 1.

## 3. Why standard Heegner / Gross-Zagier-type mechanisms do not apply (structural)
* K has signature (2,2): g has one positive root (about 30.8) and two negative roots, so D has exactly 2 real roots (t = +-sqrt(30.8)). K is not totally imaginary, hence **not a CM field**; CM points / Heegner points on modular or Shimura curves are defined over ring class fields of CM fields. K is a quadratic extension of the totally real cubic field Q(s), which is real at the place s > 0 and complex at the other two, so K/Q(s) is not a CM extension either.
* Gross-Zagier, Yuan-Zhang-Zhang and their relatives give height formulas for L'(J, chi) with chi a character of a CM quadratic extension (rho dihedral, from a CM field). A 6-dimensional non-dihedral rho is outside those theorems.
So no *known* theorem produces Q~ as a Heegner-type point or gives a height formula for it. This does **not** exclude one: a formula would be a case of the Beilinson-Bloch / BSD conjectures, and nothing here tests that.

## 4. What the numerics cannot say (honest negative)
Mestre-Nagao sums S(X) = -(1/log X) sum_{p<=X} a_p chi_V(p) log p / p should tend to ord_{s=1} L(J (x) V, s) - 1/2 (V irreducible orthogonal). Computed: S_J = 0.37 at X = 10^5 (calibration, J has rank >= 1, expected 0.5); S_JV = 0.55, 0.66, 0.92, 1.02 at X = 10^3, 10^4, 3*10^4, 10^5. **This does not determine the order of vanishing**: for a degree-12 L-function of large conductor and X far below the conductor, the sum behaves like a random walk with standard deviation about 0.7 (heuristic estimate, not checked), which is as large as the gap between the candidate values 0.5 and 1.5. I stopped the extension to 6*10^5 for that reason. Determining ord_{s=1} needs the conductor of J (x) V and an approximate functional equation, neither computed here.

## 5. Bottom line
The twisted L-function is L(J^delta/K, s), V is (numerically) irreducible, 6-dimensional and non-dihedral, K is not CM. Consequently the only available link between Q~ and an L-value is the conjectural BSD/Beilinson-Bloch one; no proof route is visible, and the numerics available here cannot confirm vanishing. Nothing here bears on Problem H.

Reproduction: `gcc -O2 -o twisted_nagao code/verify/pr92_twisted_nagao.c; ./twisted_nagao 5 100000 > notes/data/pr92_twisted_nagao_1e5_output.txt` (~11 s); `python3 -I code/verify/pr92_twisted_character_analysis.py`.
