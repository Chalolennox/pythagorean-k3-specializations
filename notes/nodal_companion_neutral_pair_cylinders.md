# Pair survival: exact 31-adic compression and simultaneous finite-prime witnesses

2026-12-16. Continues ed5fabd, nodal_companion_neutral_survival_recovery_ternary.md. Owner asks to destroy the remaining two-visit routes. Result: both routes provably survive every inert prime through 1000 simultaneously on explicit index cylinders. New rigorous upper bound for actual neutral pairs; no claim of existence or finitude of actual pairs. Independent review pending. Main and PR83 unchanged.

For original nP, M=1 iff every p=3 mod4 has even valuation in both U and H, as in nodal_companion_fourth_norm_gaussian_split.md. The real two-visit geometry has gap2 start interval length L2=4h-1 and gap4 two intervals of total length L4=2(a-b+h); all starts odd. The prior ternary necessary masks mod27 are C2={6,8,17,19,26}, C4={6,17}. These are not sufficient ternary masks.

## 1. Exact 31-adic compression
Executed modular Kummer ladder gives ord_31(P)=8, U=0 mod31 exactly at n=3,5 mod8, and H nonzero at all eight residues. [8]P has formal depth1: its homogeneous x-coordinate mod31^3 from the ladder is (21311:961), a unit numerator and denominator of valuation2. All zeros of 2-x are simple at 31 (ordinate +/-2), so each affected index disc has valuation 1+v31(k-kappa) in its index coordinate n=h0+8k. The even-valuation conditional density in such a disc is 1/32.

For gap4 all odd residues hit one of the U zeros; exact surviving residues after excluding valuation1 are n=119,121,123,125 mod248, respectively for n mod8=7,1,3,5. For gap2 the class7 mod8 has neither hit; classes1,5 have one hit and class3 has two hits. In the double-hit class the two p-adic zeros coincide under translation by 2P: the two target points are -P+T and P+T, and their local parameters are related by an analytic isometry preserving valuation, because translation is an integral smooth group isomorphism. To verify orientation, n=3 and5 are opposite modulo31, both at x=2; if the former were P+T, then [2]P would equal -2P mod31, contradicting order8. Consequently both valuations coincide at every index in the class. The exact local even-pair fractions among odd indices are
    gap2: 1/4+3/(4*32)=35/128;
    gap4: 1/32.
The unique surviving residues modulo248 for gap2 classes1,3,5 are 121,123,125; all class7 survives. Exact modulo31^3 checks verify valuation2 examples.

Use CRT between the 3-adic masks, the 31-adic conditions, and parity, together with real rotation equidistribution on fixed cylinders and truncation of 31-adic root discs. The proportion of all I-visits that START a genuinely neutral adjacent pair is at most
    [L2*(5/27)*(35/128)+L4*(2/27)*(1/32)]/[2*mu(I)],
where mu(I)=2(b-a). Numerically .0089631658623 (approximately .8963%). Gap2 contributes .0088162042983, gap4 .0001469615640. This is an integral/affine-length upper bound, not actual density. Numerical evaluation not interval-certified in this turn; prior outward rational endpoint bounds certify the geometric inequalities.

## 2. Simultaneous finite-prime compatibility
Executed the modular Kummer ladder and CRT search for all p<=1000 with p=3 mod4 (87 primes including3). Both gaps have explicit odd index cylinders on which all four valuations v_p(U_n),v_p(H_n),v_p(U_{n+k}),v_p(H_{n+k}) are even for every tested prime. The cylinders were verified from scratch, not inferred from single-prime tests.

gap2:
    n = 520559077570242210066913514062968835757222696396859078728914470649442098183911351
    mod 3312448904150396405540713920020923093618459463825885202090102516875631912996784800.
    At3 valuations (0,4,0,4).
    At127,191 valuations (2,0,0,0).
    All other tested primes have four zero valuations.

gap4:
    n = 1912446595465787425205737458427493433589990489825604735379311646450165240035
    mod 22163606258346171477410661945404568466375063403428953797930662217900201162400.
    At3 valuations (0,2,0,4).
    At31 valuations (2,0,0,0).
    All other tested primes have four zero valuations.

Here exact p-adic values less than the computation precision are checked; a zero residue modulo p^e is never interpreted as an even valuation. The moduli are divisible by 3^6, by 2, and for every other tested p by r_p if all values are units, or r_p p^2 if an even positive valuation2 occurs. Good-reduction formal multiplication implies that these congruences persist on the entire cylinders. Because real rotation on any fixed arithmetic progression is dense, each cylinder meets EVERY open starting interval of its gap type infinitely often. These are infinitely many *truncated-neutral pairs of consecutive I-visits*, not genuinely neutral pairs. No fixed finite sieve using only these primes can exclude them.

## 3. Reproducibility and remaining problem
For x=X/Z, use the homogeneous doubling map ((X^2-2Z^2)^2,4XZ(X^2-2XZ+2Z^2)), and differential addition ((X1 X2-2 Z1 Z2)^2,(X1 Z2-X2 Z1)^2) when the difference is +/-P, whose x-coordinate is1. A Montgomery ladder starts with O=(1:0), P=(1:1); it gives nP modulo p^e. For p odd good reduction, doubling has no common zero on the Kummer line; differential addition on this fixed-difference locus cannot vanish in both entries: equality of projective x-coordinates implies the points are opposite or equal, and the simultaneous numerator zero at x^2=2 would make their difference a point with x=0, not x(P)=1. The O and T charts also have no common zero on this locus. The homogeneous coordinates thus differ from primitive coordinates by a local unit, preserving valuations of U=2Z-X and H=N(Z-X,Z) (homogeneous degree8). This permits arbitrarily large index cylinders without expanding huge rational points.

Executed Python with SymPy primerange and modular integer arithmetic, all witness rechecks PASS. See code/verify/pr93_neutral_pair_cylinders.py for deterministic certificate replay. The finite search used CRT and a seeded greedy residue selection; the verifier needs no search. Further finite-prime obstructions may still exist beyond1000, and we have not proved simultaneous solvability for all finite prime sets. Even such solvability would not automatically imply any genuine rational orbit pair because the infinite-prime condition is not open in the profinite topology. No new full CI or human review.
