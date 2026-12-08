# Fixed-level structural equality of eligible and ineligible coverage (2026-12-05)

AI-authored proof and arithmetic certificates; independent mathematical review pending. Original nP branch. Follow-up to PARITY_RECOVERY_COVERAGE_DIFFERENCE_2026-12-05.md. No unrestricted coverage asymptotic or Problem H claim.

## Exact finite-group identity

J:y²=x³−2x²+2x, P=(1,1), t=1−x, D(t)=t^6−30t^4−24t²−1. The twelve geometric candidate points U satisfying D(t(U))=0 form a single Galois orbit (F.57(g), input). Set gamma=2t(1−t²). At a good prime let G_p=J(F_p), Q_p=G_p/<P>. For each rational candidate U and m>=1 put B_m(U)=|Q_p/mQ_p| 1_{[U] in mQ_p}. Then
B_m(U)=(1/m) sum_{a=0}^{m−1} # {V in G_p: [m]V=U−aP}.
If [U] is outside mQ_p both sides vanish. Otherwise the order d of P in G_p/mG_p divides m; m/d values of a qualify, each with |G_p[m]| preimages. The mean is |G_p[m]|/d=|Q_p/mQ_p|.

## Orbit criterion and fixed-level asymptotic

Over k=Q(U), if the division torsor [m]V=U−aP is transitive and remains transitive over the genuine quadratic extension k(sqrt(gamma)), the pairs (U,V) and triples (U,V,s), s²=gamma(U), over all twelve U each form one Galois orbit. At good unramified primes away from collisions, the number of fixed triples equals twice the eligible fixed pair count. Burnside gives mean 1 for each permutation character, hence mean 1/2 for eligible pairs and 1/2 for ineligible pairs. Average over a using the identity above. Count both ordinate signs, not just x-coordinates. For fixed m Chebotarev with its fixed-field error and partial summation, plus Hasse (bounded weights), yield M_E,m(B)=.5 loglog B+k_E,m+o(1) and M_J,m(B)=.5 loglog B+k_J,m+o(1), with M_i,m=sum_{p<=B} (sum of B_m over population i)/#G_p. In particular the difference converges at fixed m.

## Certificate for m=2^h

Let K_m=k(J[m],[2]^{-1}P), containing i. Independence of [x(U)], [x(U)−1−i], [gamma(U)] in K_m*/K_m*² suffices. Standard halving formula (third square class determined by y²) gives the full mod-2 candidate translation group, also over K_m(sqrt(gamma)). Translating by a half of aP shows that the halving field of U−aP is the same. Since J[m] is rational over K_m, the Galois group of the m-division torsor over K_m(sqrt(gamma)) is a subgroup H of J[m]. Its image under multiplication by m/2 is all J[2], since the resulting half-point generates the full halving field. Nakayama (or elementary finite abelian group theory) gives H=J[m]. Thus the required torsors are transitive even after adjoining the quadratic character. This proof works for every a, without certifying separate torsors.

At each witness p, full m-torsion rationality is checked by lifting a basis of J[2] through successive halving steps, then verifying exact order and independent top 2-torsion. A rational half of P and full J[2] give all halves rational. A simple candidate root with nonzero ordinate and nonzero tested residues gives a degree-one place of k and K_m by unramified good reduction and Hensel (p not dividing 2m or the sextic discriminant). Both embeddings of i are allowed; transitivity of U identifies the candidate embeddings. The three Legendre bits evaluate the fixed square classes at these places. Rank 3 excludes every nontrivial square product. It does not require p to split the full normal closure of the candidate field.

## Executed certificate

Source code/verify/coverage_2power_certificate.py (Python 3, SymPy). Original output notes/data/coverage_2power_certificate_output.txt.
    python code/verify/coverage_2power_certificate.py --bound 1000000 --levels 2 4 8 16 32
    python code/verify/coverage_2power_certificate.py --bound 10000000 --levels 64
The level 2,4,8,16,32 rows replay exactly. Original and replay level 64 search rank 0 after 11 splitting primes tested, inconclusive, not a square-class relation. Witness primes:
2:113,233; 4:113,257; 8:1201,2129; 16:2113,266369; 32:295873,556289.
At 32 the three bit rows (1,1,1),(1,0,1),(0,0,1) are independent. All tested values, ordinates, embeddings and signs in original log. The finite computation checks square-class witnesses, not a general adelic theorem. Source and output Git blob hashes match local originals (source 6cf92d1342f649a18f6f249b10ebf0f38cb79ee4, output da23e60dc2ad5868b91defe52d6337632f81c0da).

## Remaining step

For each p, B_m equals the true weight |Q_p|1_{[U]=0} when exp(Q_p)|m. No uniform limit exchange follows. Sufficient for convergence of true signed coverage difference is lim_{m along a cofinal divisibility chain} limsup_{B->infty}|Delta(B)−Delta_m(B)|=0. Such a chain must include odd levels; powers of 2 alone are not cofinal. Even proving this difference convergence would not alone prove the separate common .5 loglog coefficients or the parity-correlation asymptotic. No CI or human review claimed. PR83 and canonical paper untouched.
