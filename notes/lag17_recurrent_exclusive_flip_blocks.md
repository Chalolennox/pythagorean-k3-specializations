# Lag 17: recurrent nine-edge blocks excluding simultaneous sign flips

2026-12-20. AI-derived proof given, independent review pending. Original nP branch, ordinary companion (not zero twist or cross-index twist). No assumption of eventual original negativity or positive-sign infinitude.

Let R_n=W_n V_n be the exact vertical transfer. On nP the formula R_n=(-1)^(n+1) sign(d_n) C_{p*,n} holds for p*=767397887, by the dyadic and ternary charts and exceptional correction in full_circle_nodal_transfer.md. Define T_n(s)=R_n R_{n+s}=W_n W_{n+s} V_n V_{n+s}. If T=-1, exactly one of W,V changes on that edge; simultaneous change and simultaneous persistence are both impossible. If T=+1, both or neither may change. This condition is unconditional and concerns the selected edge, not all other lags.

## Exact sample

Python Fraction addition on J:y²=x³-2x²+2x, starting P=(1,1), independently evaluated the twist via x*=144-6B/A, d=x*³+4Ax*-8B for n=1,...,26 (and a sequential search of candidate lags). No exceptional residue hit among these indices. For n=1,...,9 the signs of d_n are +,+,+,+,-,+,+,+,+; at n+17 the same signs recur. Because 17 is odd:
    R_1..R_9       = +,-,+,-,-,-,+,-,+
    R_18..R_26     = -,+,-,+,+,+,-,+,-
    T_1..T_9(17)   = -,-,-,-,-,-,-,-,-.
Lag 17 was the first positive lag with all nine opposite transfer signs in this exact sequential search. No factoring necessary. At the previously problematic lag-one edges n=4,5, lag 17 also has T=-1; this does not retroactively rule out the known simultaneous flip at the lag-one edge n=5.

## Infinite recurrence of the whole block

Take L an even multiple of the finite order of P in J(F_{p*}); existence from good reduction at p*. At n=i+k with k multiple of L and 1<=i<=9, the residue mod p* of nP and (n+17)P agrees with that of iP and (i+17)P respectively; none was in the exceptional disc. Parity is also preserved. The two real twist signs at each of these finitely many anchor points are nonzero and their rational expressions are defined. There is therefore a common open real neighborhood U of the identity in J(R) such that translating all 18 points by Q in U preserves all 18 twist signs (intersection of finitely many open inverse images). Real J is a connected circle and L P is nontorsion, so kP with k in LZ visits U with positive relative density by irrational rotation. For all corresponding arbitrarily late k, the entire nine-edge block T_{k+i}(17)=-1, i=1,...,9, is repeated. Its density is positive but not numerically evaluated here. This establishes infinitely many exclusive-flip blocks; it is independent of the root-number magnitudes or full arithmetic tails.

## Limitation

No claim that only the original flips: if the original were eventually negative, every one of these edges would instead force the companion to flip. In particular ordinary vertical data have the simultaneous-sign gauge ambiguity (W_n,V_n)->(-W_n,-V_n) at any index; no combination of only shifted R values determines which curve changes. The theorem chooses a different edge with exclusive flip and does not eliminate simultaneous flips on all other edges. Main and PR83 untouched.
