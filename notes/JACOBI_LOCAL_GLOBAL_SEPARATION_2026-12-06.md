# Separation of local behaviour and global Jacobi law (2026-12-06)

AI-authored proof and executed finite archive audit, independent human review pending. Owner's priority is understanding the mechanism, not synchronization. Canonical F.53/F.54, LOCAL_REFLECTION_BALANCE_2026-12-05.md, ELIGIBILITY_ALL_LEVEL_FIBRE_BALANCE_2026-12-05.md and PARITY_RECOVERY_COVERAGE_DIFFERENCE_2026-12-05.md are inputs. Original nP branch only. No conclusion about full root-number independence or Problem H.

## 1. Exact joint information separation

Let eps(n)=+ on 0,1,5 mod6 and - otherwise, as in F.53. Then eps(n+3)=-eps(n). Its gap-two law K(n)=eps(n-1)eps(n+1) is + iff 3|n. Fix a finite set A of good primes p>=5, and consider any finite collection of shifted local hit, eligibility and valuation observations at those primes. At finite p-adic precision k their joint period divides M=lcm_{p in A}(r_p p^k), by good reduction and the formal group. Periods for different p or observations may be enlarged harmlessly.

If all r_p are odd, M is odd; replace M by lcm(M,3), still odd. Translation by M preserves the entire local observation vector and reverses eps. Hence for every event determined by this vector, the natural densities of its intersection with eps=+ and eps=- are equal and each is half its density. This is exact statistical independence in natural density, of the full joint observation vector and eps, not merely zero covariance or independent-prime heuristics. A finite family of untruncated valuation observations has the same property: for each p the high-valuation sets shrink to a measure-zero set in each relevant p-adic orbit disk. Indeed r_p P has nonzero formal logarithm by nontorsion, the nonconstant affine x-coordinate and D give an analytic function not identically zero on the disk, and the zero set has measure zero (alternatively each actual target admits at most one p-adic lift in an analytic orbit coordinate). Finite unions of tails therefore vanish in density. No uniform bound as the prime set grows is asserted.

If all r_p are prime to 3, M is prime to 3. CRT gives exact independence of the joint vector and n mod3, hence K, whose probabilities are 1/3 and 2/3, with the same finite valuation limit. If all r_p are prime to 6, CRT gives independence of the entire global period-six phase n mod6, including any finite number of shifts of eps, and all joint local observations. The real rotation coordinate may be added to each of these statements (for intervals or Jordan-measurable subsets), because each residue class equidistributes on J(R); this is the known irrational rotation input, not a new real equidistribution theorem.

These are sufficient classifications of information-blind prime subsets; some other subsets could also be independent by their particular hit patterns. Odd-order and prime-to-three populations overlap but their union need not be blind to either sign. No claim about the infinite joint observation vector on the natural integers (natural density need not commute with countably infinite intersections). Nor do we claim independence of these observations from the unknown full W.

## 2. Quantitative archive audit

Executed stdlib script code/verify/jacobi_separation.py with the recovered 30m ZIP. All 24 manifest hashes, ZIP integrity and 202601 unique active rows passed. Completeness inherited from the original scan, not independently rerun. It partitions by gcd(r_p,6)=1,2,3,6. For each p and c mod6 the conditional distinct hit density is gcd(r_p,6)/r_p times the number of hits compatible with c modulo gcd(r_p,6). For gap-two it applies the same CRT formula mod3 to the symmetric difference of the +/-1 shifted hit classes (so overlaps are treated exactly). Conditional means of the sums of hit indicators are computed by summing these rational expressions using math.fsum; equalities for blind classes follow exactly by CRT, not from the numerical tolerance. No sampled index or valuation re-evaluation in this audit. Coverage is distinct-hit mass, not odd-valuation mass or actual parity correlation.

B or band | odd r E share | odd r J share | 3 not dividing r E share | 3 not dividing r J share
---|---:|---:|---:|---:
<=200k|.5551764871|.2705663405|.4685003878|.7912060509
<=1m|.5385898799|.2853899418|.4924440265|.7771329022
<=5m|.5291041788|.2956376556|.5081945417|.7686553933
<=30m|.5207751087|.3047780596|.5213097064|.7615683222
200k..30m (lower excluded)|.4201825919|.4241628745|.6757285846|.6581448502

For the last band, the gap-blind E/J masses are .11517117632900987 and .11457727959966210. The state-blind E/J masses are .07161591870638730 and .07384305788385715. The gcd=1 population alone has masses .04893743102640324 and .04870768596388587. Thus even within prime strata completely blind to the known period-six phase, there is closely matched additional distinct coverage. The percentages do not measure entropy, fraction of recovered global information, or actual decay correlation; they measure the archived coverage attributable to subsets for which a precise joint independence theorem holds with respect to eps or K. On the E side this is independence from the Jacobi global law, not from W. Same local mechanism and similar coverage can exist without the finite joint local data revealing the global law. No unrestricted asymptotic extrapolation.

## 3. Exact recovery identity inside one function

For any finite set A of odd-order primes, let J_A(n) be their ineligible multiplicity parity product, and T_A(n) the product from the complement. Then eps=J_A T_A. Conditional on the entire local vector of A, eps is fair, and J_A is known. Thus T_A is also fair conditional on that vector, although it is exactly the missing sign needed to reconstruct eps. In particular the partial product J_A, the omitted product T_A, and the global eps satisfy a deterministic three-way relation even though eps is independent of J_A and T_A is independent of J_A. It is NOT in general true that eps and T_A are independent: their correlation is the mean of J_A. This illustrates the difference between joint arithmetic identity and marginal independence without presuming individual prime independence.

For the gap-blind set, let V_A=J_A(n-1)J_A(n+1), Tgap the omitted gap product. K=V_A Tgap; conditional on the local vector, E[Tgap|data]=(-1/3)V_A, since E[K|data]=-1/3. The full gap law is invisible to the observed data even though omitted gap parity need not be independent of those data. These statements require no approximation. F.53's actual global law emerges by Lemma R of F.52 (quadratic reciprocity moves the prime-product character to data at 2,3 and real places), Lemma L and verification of all local classes; not by estimating the local hit density or by independence between primes.

## 4. Research consequence

The known global Jacobi mechanism and its finite local coverage can be separated precisely. The comparison suggests focusing on which algebraic identities convert the full product to an arithmetic invariant, as in F.52/F.53, and what distinct-valuation or squarefree-ideal information obstructs an analogue on W. The previous ideal Euler-factor decomposition is relevant to that question, not itself a global evaluation. A natural next step is to investigate how the Jacobi reciprocity identity transports parity under factorization of the defining orbit forms, then identify exactly which step fails or has a counterpart for the twisted Möbius/powerful-ideal component. No new synchronization hypothesis and no need to repeat the original uniform eligibility-fibre explanation.

## 5. Provenance

Run: python code/verify/jacobi_separation.py parity_cutoff_30m_archive.zip (outputs separation.csv). Source original SHA256 b5405ff130de854e513b9b225da1dc1110431c9504ee27cdf8b0c8d57fd69981; original CSV SHA256 e84a43419f1e9d1a9c41b7003a5829566667d875bd5b8594f3ebb6a86df8305c (repository text may normalize CRLF). Actual output PASS; CSV archived. No human/CI review; main, canonical paper and PR83 unchanged.
