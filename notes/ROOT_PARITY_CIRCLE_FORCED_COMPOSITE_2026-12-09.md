# Forced composite neutral points on the full circle

Continues 543535f, using its reciprocity identity for F(k)=(12k)^6+24(12k)^4+30(12k)^2-1, gamma=2(12k)((12k)^2-1). AI-authored, independent review pending.

Read existing 931-row norm_neutral_k10000.csv in working container. Counts: 544 certified prime, 182 probable prime, 193 certified composite, 12 probable composite. Among all 205 composite candidates, 192 have Omega(F)=3 and 13 have Omega(F)=5. Smallest prime counts: 7:92, 19:27, 23:18, 83:14, 47:12. This is not an unbiased sample of composites because previous partial factorization favored small factors.

Exact construction: if a fixed divisor D of F(k) contains only ineligible primes and Omega(D) is even, gcd(D,F(k)/D)=1 and F(k)/D is prime, then reciprocity (gamma/F)=-1 forces the residual prime to be ineligible. In fact the coprimality assumption can be dropped if all prime factors of D already known ineligible. For simple ineligible roots choose exact valuations with CRT/Hensel. At p=7 the ineligible root is k=6 mod7, lift k=48 mod49, further lift k=342 mod343; hence k=48+343j has exact valuation 2. The quotient F(48+343j)/49 is an integer polynomial, irreducible over Q by affine substitution. No fixed prime divisor: at p=7 quotient is a unit, at any other p choose k=0 mod p, then F=-1 mod p. Thus Bunyakovsky would imply infinitely many neutral composites, but does not prove unconditional infinitude.

Executed SymPy scan of all k<=100000 in each prescribed class with exact valuation:
p=7, roots mod p^2 [48], tested 1749, prime/PRP quotients 164;
p=19, [262], tested 262, hits 26;
p=23, [18], tested 182, hits 10;
p=47, [2125], tested 44, hits 3;
p=83, [4573,5845,3896], tested 41, hits 2.
For D=7*47 use k=104 mod329 and exclude 49|F or 2209|F; tested 256, hits 24.
Total 229 distinct prime/PRP quotient hits (each exactly prescribed two factors plus one prime/PRP, hence disjoint patterns), not necessarily new relative to previous composite scan. A separate recursive Pocklington run with factorint(n-1,limit=2000), bases 2..24, deterministic isprime below 2^64 certified counts 4,1,0,1,0,0 respectively. Prior CSV already certifies other examples, including k=489,538,636,262,623,3511,5368; not all 229 certified. The search is not evidence of a proven asymptotic. Exact modular roots and quotient checks were executed locally.

If a complete prime-side eligible root table through B=30,000,000 is available, translate each root t!=0 to k=(12t)^(-1) mod p and mark those classes. Ineligible roots instead give usable factors, and Hensel lifts give valuations. If a survivor's residual after removing known ineligible factors is 1, or is prime with negative character, it is neutral; if residual <=B and all its factors were accounted for, it must be 1. Finite cutoff alone is not proof of neutrality. The referenced 30-million dataset could not be located by current repository code search for 30000000 or library semantic search; no claim to have analyzed it. Main and PR83 untouched.
