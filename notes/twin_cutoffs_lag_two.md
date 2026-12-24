# Twin cutoffs and lag two at q=1

Continues untwisted_256.md. Independent review pending. S_i(n) denotes the stripped sextic prime support at nP+iT. K_i(n) is the symmetric difference of eligible primes and primes 3 mod 4 with odd sextic valuation. C_i is its parity sign. Use D(a,b)=a^6-30a^4 b^2-24a^2 b^4-b^6. The accompanying check is scripts/verify_twin_lag_two.py (SymPy and cypari2).

## Exact lag-two disjointness

S_0(n) and S_0(n+2) are disjoint for every positive n. For the translated branch the correction intersection K_1(n) intersect K_1(n+2) equals {18637} when n=4683 mod 9368 and is empty otherwise.

Proof. Translate Q=(x,y) by 2P=(1/4,-5/8). The new t-coordinate is (48x^2-100x-80y-28)/(64x^2-32x+4). Eliminate y using y^2=x^3-2x^2+2x in the homogeneous sextic of this pair and take the resultant with D(1-x,1). The result is

    2^186 3^27 23^12 47^2 947^2 4241^12 18637 36997^2 2325076196570957^2.

At an indeterminate pair the homogeneous expression still vanishes, so it cannot miss a common hit. Check all candidate primes >=5 by enumeration of the sextic roots and their two lifts, using actual group addition also at vanishing denominators. The only pairs of t residues are

    47     (9,38), (38,9)
    18637  (14873,14873)
    36997  (20874,31040), (31040,20874).

Every starting x is a nonsquare. On the first branch x has square class 1 by descent, so no pair occurs. On the T branch x has class 2, excluding 47. At 36997 the two eligibility symbols are opposite, and this prime is 1 mod 4, so it cannot be in both correction sets. At 18637 both symbols are +1 and there is exactly one starting lift, [4683]P+T modulo 18637, with P of order 9368. This proves the stated intersection.

## Two simultaneous cutoff changes

Take p=1913939, q=1913941 and cutoffs p-1,p,q. All are above the earlier 256-slot threshold. Write W_B for the two-branch block of 128 consecutive truncated signs starting at n, and T_B for the corresponding tail block. Let e_j flip just position j on the original branch, with offsets numbered from zero.

For any modulus M and any a,b in {0,1}, there is ONE residue class modulo M (depending on the masks) where, for every 256-bit sign word W, the following three blocks occur simultaneously on a further infinite progression:

    W_(p-1)=W,   W_p=W e_0^a,   W_q=W e_0^a e_2^b.

The same statement holds for any two assigned offsets of the original branch. Consequently, if the full pair is eventually periodic with period M, the same three-block statement holds for T_(p-1), T_p and T_q. Indeed on this common class the full block is fixed beyond the cutoff index, so multiplication by it permutes the target words. There is no contradiction among the three full-pattern requirements, even at common indices.

Proof. The script certifies these rows (prime, order of P, a simple root t in the P subgroup, eligibility):

    1913939 956847 764642 -1
    1913941 956732 306184 +1.

For both primes the group has order twice the order m of P. Both primes have (2/p) or (2/q) equal to -1, respectively. The P subgroup has square x on affine nonzero coordinates and cannot contain T by descent. Its other coset is T plus this subgroup and has nonsquare x by the formula x(Q+T)=2/x(Q). Thus the indicated lifts lie in the P subgroup. The two orders are coprime. Their product has no prime factor >=528877 and the two new primes exceed every prime in the earlier certificate. Thus imposing starting residues for both new primes and lifting to any fixed finite depths is compatible by CRT with all 256 selected local centers.

At each new prime, to turn the bit off, choose the assigned orbit point to be O modulo that prime. To turn it on choose the indicated lift with depth one. The test (m-1)P != -P mod prime squared for m the order ensures simple lifting as in untwisted_256.md. The inert prime is ineligible, hence active at depth one. The split prime is eligible. The check explicitly verifies that among both branches within offsets -127 through 127 of each assigned slot there is no other hit, and there are no hits at all with the off choice. Holding these open congruences fixed, apply the finite-cylinder proof of untwisted_256.md to all remaining primes up to p-1. In choosing the center, the new coordinates may vary within their prescribed finite cylinders. Other primes have their own free local digits. Freeze the remaining bits and the desired common residue modulo M, then independently choose the depths at the 256 original switches. The resulting simultaneous block formulas follow.

## A genuine obstruction for tails only

On the original branch T_(p-1)(n) T_p(n) = (-1)^[p in K_0(n)]. The right hand side is not eventually periodic. For any proposed period M, along the simple hit class one can choose two arbitrarily late indices in the same class mod M with consecutive, arbitrarily high exact valuation depths. This uses the unique lifting path and deviations of opposite parity beyond v_p(M). Thus the two tails cannot both be eventually periodic. By contrast T_p T_q is periodic because q is split. Eventual periodicity of the full sign does not imply eventual periodicity of either tail. In particular the obstruction for tails does not settle that of the full scalar sequence.
