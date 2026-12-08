# Review of the central-order commits of 4 Dec 2026 (c34cd85 .. 6862c29)

Scope: `ORDER_SIEVE_CENTRAL_TAIL_2026-12-04.md`, `STRUCTURED_CENTRAL_ORDER_TAIL_2026-12-04.md`, the archived replays and the three scripts `pr92_order_redundancy_density_audit.py`, `pr92_central_order_resultants.py`, `pr92_central_order_34.py`. Authored by Claude, no human review. Original nP branch only (J: y²=x³−2x²+2x, P=(1,1), t_n=1−x(nP), D(t)=t⁶−30t⁴−24t²−1). **Nothing here proves Problem H, the existence of a universal covering index, or any bound on the generic large-order tail.**

## 1. Verdict

| Claim of the owner | Status after my check |
|---|---|
| G(x)=Res_z(h, quad) is the degree-12 monic polynomial printed; G(x(mP))≡0 mod p whenever a neighbour of m is eligible and mP≠O | **Confirmed.** Resultant recomputed by interpolation of exact 8×8 Sylvester determinants at 13 integers (plus 3 check points for the degree); `h(1−t)=D(t)` identically; 1120 instances (all p<4000, all F_p-rational targets, both signs) vanish. |
| P3=ψ₃-polynomial, P4 = x-polynomial of exact 4-torsion | **Confirmed** (ψ₃ from the general formula; ∏_u((x²−2)²−4u·f)=¼·P4² over the three 2-torsion roots u). |
| R3, R4 and their complete prime factorizations | **Confirmed.** Both resultants recomputed (Bareiss, 16×16 and 18×18); the claimed prime powers multiply to \|R\| exactly and every factor passes a deterministic Miller–Rabin (12 prime bases 2..37, valid below 3.18·10²³; all factors are below 1.2·10¹⁹). |
| Classification: exact central order 3 obstructs only p=83 (classes 13,26 mod 39) and p=74101 (classes 12416,24832 mod 37248); order 4 never; orders 1, 2 never | **Confirmed**, by my own code (own polynomial gcd, root finding mod p, Tonelli–Shanks, group law, Hasse-interval BSGS for p=217133753689, #J=217133883360, r=9047245140). The two order-4 elements of ⟨P⟩ there have x=43999543359; the only eligible central x is 30743307967 (not in ⟨P⟩). |
| Same classification from independent data | **Confirmed.** From my own order-side data (all 5123 accessible primes ≤10⁶): central orders 1,2,4 give nothing, order 3 gives exactly p=83, 74101 with exactly those classes. These are also visibly the residues 13, 26 ∈ B(39)=A₈₃±1={11,13,15,17,22,24,26,28}. |
| Exact CRT formula, δ₄₅₀=14066286604565175/24577563816974168=0.57232…, max conditional density 119784000/143169583 (96 classes, incl. c=19) | **Confirmed** (exact Fractions, from my own B(r) built from my class data; formula validated against brute force on the orders {39,51,84,92}: 141905/213486 both ways). Pairwise coprimality of the d_r is correct (only the unique strict maximal exponent survives dividing by L). |
| Order 510 (p=20353) is dominated by order 51 | **Confirmed** (A={194,316}, B mod 51={9,11,40,42}=B(51)). |
| Prime-order theorem δ_q=δ_{q−1}(1−\|B(q)\|/q) | **Correct** as stated (0∉B(s) because the neighbours of mP=O are ±P, t=0, D(0)=−1≠0; earlier composite orders are coprime to q). |
| Weighted family bound T_S(X,D) ≪ D²·#(S∩[1,D])/log X, unconditional | **Proof checked, correct** (details in §3). |
| Squarefull / k-th power / s²\|d / Rankin smooth thresholds (4/11, 3/8, 2/5, 1/2; example 0.99) | **Arithmetic confirmed**, Rankin inequality and the sum Σ_{v≤D/U}Ψ(D/v,y) step checked (numerical sanity on Ψ(10⁵,30)=5158≤39124, squarefull count 2027 vs 2.173√D). |
| GRH partial bound for the 2q subsystem (Zywina) | **Not re-derived.** I could not fetch the paper text here (page blocked by the allowlist); search snippets only confirm that GRH upper bounds of Koblitz shape x/log²x are known (Cojocaru for t=1; Zywina's generalization with a parameter t). The derived consequences (Σ_{q>R} b/q ≪ 1/log R, positive CRT density of that subsystem) are correct *given* that bound. |

Provenance caveats the owner states are accurate: the consolidated `pr92_central_order_34.py` needs SymPy, which is not installed in my environment (and installs are blocked), so I did not execute the owner's file; instead `code/verify/pr92_central_order_34_independent.py` (stdlib only) reproduces every printed output of `pr92_central_order_34_replay.txt` and `pr92_redundancy_central_tail_replay.txt` that I checked (output archived in `notes/data/pr92_central_order_34_independent_output.txt`, runtime ≈ 100 s).

Not replayed by me: the "FIRST …/SAMPLE 344 342 1580" first-obstruction table and the 9 prime-order witnesses in the redundancy replay (prime side up to 2.2·10⁵), and the sextic/central-order-2 prime 18637 beyond the resultant factorization (R2 = 2¹²3⁶18637² confirmed).

## 2. Small precision remarks on the owner's text

1. "Non-torsion of all translated targets V" uses F.57(g) (the twelve D-points are Galois-conjugate under a group containing an element with σQ=−Q). The same dependency enters every bound below. I add an independent non-torsion argument for the D-points themselves (Proposition 1), which still uses conjugacy of the twelve points but not the sign element.
2. The bound uses C_d (non-primitive parts). Using only the primitive part for exact order d gives the same exponent; the constant improves by 1/ζ(3) (Σ_{e≤D}J₂(e)≈D³/(3ζ(3))), irrelevant to every conclusion.
3. "For large X" hides that the exceptional primes (bad reduction, ramification of K, p | disc D = ±2⁶3¹⁸23²) are a fixed finite set with bounded r_p, so they cannot occur once X exceeds their orders; this is correct but should be said once.
4. The central-order classification is sharp as written (it only classifies exact orders 3 and 4). The data show the next small central orders do occur (table in §4), so no pattern "small central orders never obstruct" exists; the statement proved is the *density-zero* tail bound, not emptiness.

## 3. Proof audit of the weighted family bound

Let V be the 24 points D̃±P (D̃ the twelve geometric targets), K a fixed Galois field containing them. Suppose r_p>X, p outside the fixed exceptional set, m∈[2,X], and a neighbour (m±1)P is eligible, so (m±1)P≡Q̃ (some prime 𝔭|p; Hensel lifts the root t of D and both y-signs lie among the twelve points). Then mP≡Q̃∓P=:V∈V and d=ord(mP mod p)=ord(V mod 𝔭). So dV≡O mod 𝔭, hence 𝔭 divides the denominator ideal of x(dV), whose norm is a factor of C_d, and log C_d ≤ [K:Q]·Σ_V h(x(dV)) ≪ d² (h(x(dV))=d²h(x(V))+O(1) with uniform O(1)). Hasse: p ≥ r_p−2√r_p ≫ X; each p with r_p>X obstructs ≤24 values m∈[2,X] since |A_p|≤12 and X<r_p. Counting primes: ≤ log C_d/ log X ≪ d²/log X per d. Summing gives the stated D³/log X, and the weighted version Σ_{d∈S}d²/log X. Each step is correct. The Rankin/smooth refinements only evaluate Σ_{d∈S, d≤D} d² ≤ D²#S.

## 4. Additions

**Evidence table (my data, p ≤ 10⁶, 5123 accessible primes).** Pairs (p, exact central order d≤40 with an obstructed class): d=3: p=83,74101; d=5: 21611; d=13: 83; d=17: 547, 201119; d=22: 11519; d=23: 197, 464557; d=24: 4021; d=25: 2179, 2551; d=28: 149, 7517; d=31: 6653; d=34: 20353; d=39: 83 (generic). d=1,2,4 and all other d≤40 have none. So obstructions with *small* central order are sparse but not absent, consistent with the C_d count (≈ d²/log p primes). Reproduce: `python3 code/verify/pr92_central_order_34_independent.py crosscheck`.

**Lemma 2 (d·e ≥ r).** If an obstruction at m uses the neighbour n=m±1, put g=gcd(m,r), g′=gcd(n,r), d=r/g, e=r/g′ (e = order of the eligible target nP mod p). Since gcd(m,n)=1, g and g′ are coprime divisors of r, so gg′ | r and de = r²/(gg′) ≥ r. Hence an obstruction with r_p>X has max(d,e)>√X. (Checked on 376 central/target pairs from the data: no violation.)

**Proposition 1 (the twelve D-points have infinite order; uses F.57(g) conjugacy).** At p=83, ord(P)=39 and the eligible classes are a=12,16,23,27 with exact orders 13,39,39,13 (computed). K is unramified at 83 (83∤disc D; y²=x(t²+1)=(1−t)(t²+1) has norm(1−t)=D(1)=−54 and norm(t²+1)=8, units at 83) and J has good reduction at 83, so reduction is injective on all torsion. If one D-point had finite order n, all twelve conjugates would, and all their reductions mod primes above 83 would have the same order n; but orders 13 and 39 occur. Contradiction. ∎ (This avoids the sign-element argument; it needs only that the twelve points are conjugate.)

**Proposition 2 (eligible-target order tail, unconditional, same proof as §3 with the twelve D-points in place of V).** For C′_e := ∏_{Q̃} Norm(den x(eQ̃)) we have log C′_e ≪ e². For X large and E≥1,
#{ n≤X : ∃ p with r_p>X, nP eligible mod p, ord(nP mod p) ≤ E } ≪ E³/log X.
With E=X^{1/3} this is O(X/log X). It is the "target-side" twin of the owner's central-order bound and equally short; it bounds first obstructions too. It does not improve the exponent 1/3.

**What the two bounds do and do not give.** Together with Lemma 2: outside a set of ≪X/log X integers, every large-order obstruction (r_p>X, m≤X) has d>X^{1/3} and e>X^{1/3}, i.e. gcd(m,r_p)<r_p/X^{1/3} and gcd(m±1,r_p)<r_p/X^{1/3}. The typical m is coprime to r_p, so d=e=r_p, far beyond any of these ranges. The generic tail therefore stays untouched: counting it needs a bound on the number of primes p>X with some (m±1)P ≡ Q̃ (mod 𝔭), m≤X, whose only known bound is the height bound ≈X³/log X, too large by X². This is exactly the same barrier as the P-only/Z_q gap recorded in `KUMMER_ZQ_REDUCTION_AND_EXPONENT_GAP_2026-12-03.md`.

## 5. Bottom line

The owner's new results are correct as far as I can check: the exact central-order-3/4 classification, G, the resultants, the CRT density and the unconditional structured-order tail bounds all replay. They are bookkeeping about the rare structured part of the order-side sieve. Neither they nor my small additions (Lemma 2, Propositions 1, 2) bear on the large generic obstructions; the existence of a universal covering index, ER and Problem H remain open.
