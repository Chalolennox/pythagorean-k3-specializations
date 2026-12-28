# Parity synchronization: private prime-power digits (2026-12-06)

AI-authored elementary proof and finite exact arithmetic, independent review pending. Original nP branch, following PRIME_CLOCK_JOINT_RETURN_PRIVATE_COMPONENT_2026-12-06.md. Uses B1000000 archived eligible hit list (one row per accessible coordinate, expanded by n -> -n and deduplicated by rational prime); no new exhaustive prime scan. Exact BigInt floor/ceiling arithmetic executed in connector environment. The accompanying Python reconstruction is not separately executed. All density statements concern finite periodic truncated signs, conditional on the archive representing the desired cutoff. No full W or Problem H result.

## 1. Private digits

For active primes p let r_p be the period and H_p the nonempty eligible residue set. Put L=lcm r_p and W_B(n)=product_p (-1)^[n mod r_p in H_p]. A prime ell has a private highest digit if its maximal exponent e=v_ell(L)>0 occurs in only one period r_p. Modulo L/ell, all other clock phases are fixed; variation of the highest ell-adic digit gives ell equally likely states of p. On a fixed fibre the activation probability is k/ell with k<=|H_p|. If ell>|H_p|, any fibre containing an activation has a nonactivation as well. Thus W_B is not invariant under translation by L/ell, and its least period is divisible by ell^e. Indeed the least period divides L; failure of ell^e divisibility would make it divide L/ell. Multiplying these distinct forced prime powers gives an exact divisor of the least period.

For a simultaneous construction select at most one such ell per owner, requiring ell>2|H_p|; choose the largest when multiple qualify. Let D be the selected owners, E the set of their distinct private primes, and M=L/product_(ell in E)ell. Conditional on n mod M, the highest digits are independent uniform CRT coordinates; each selected clock depends only on its own free digit, every unselected clock is fixed. Write u_p(n mod M) for the conditional activation probability. Then 0<=u_p<1/2. Both conditional parity probabilities are at least
   (1-product_(p in D)(1-2u_p))/2.
This is also the exact optimal error probability for predicting W_B using only n mod M. No random-phase hypothesis: uniform counting on the finite cyclic group.

The elementary Bonferroni inequality P(odd count)>= sum u_p -2 sum_(p<q)u_p u_q follows pointwise from 1_[k odd]>= k-2 binom(k,2). Averaging over fibres yields
   min(density W_B=+1,density W_B=-1) >= mu - 2 I,
   mu=sum_(p in D)|H_p|/r_p,
   I=sum_(p<q in D) #{(h,k) in H_p x H_q: h=k mod gcd(r_p,r_q)} / lcm(r_p,r_q).
Conditional independence on each fibre proves E(u_p u_q)=P(both activate), and CRT gives the displayed exact intersection. The same bound applies to the mismatch rate of *any* sign predictor measurable modulo M, not just constant predictors.

## 2. Certificate

For integer scale S=10^15 sum floor(S*|H_p|/r_p) for the lower bound on mu, and sum ceil(S*compatible_pair_count/lcm) for the upper bound on I. Their difference lo-2hi, divided by S, is a certified lower bound. Outputs (B, unique clocks, selected private clocks, mu floor, I ceiling, bound numerator, forced prime powers, digits of their product, digits L):
3000 24 17 103733164848835 4645290883818 94442583081199 18 38 42
10000 74 39 99152067429522 4541364947044 90069337535434 40 103 125
30000 218 94 64191898079632 2002330221208 60187237637216 94 283 365
100000 642 225 44052038728028 943422835757 42165193056514 226 803 1090
300000 1699 570 36699588584260 667141334767 35365305914726 572 2294 2978
1000000 5123 1562 30950584568794 477579406123 29995425756548 1562 7086 9150

In particular at B=1e6 either sign has density at least .029995425756548 over the entire finite joint phase space. Moreover the least period has at least 7086 decimal digits. The lower bound decreases with B across this sample; neither uniform positivity as B tends to infinity nor pointwise full sign variation follows.

## 3. Necessary tail coordination

Write W(n)=W_B(n) T_B(n) on nP (f=+1), with the omitted tail T_B. If W=-1 eventually, T_B=-W_B eventually. Thus any M-periodic predictor of T_B would have mismatch lower density at least the certificate bound (finite initial differences immaterial). In particular T_B cannot itself eventually be an M-periodic function. The omitted tail would have to reproduce the private-digit dependence, not simply the shared phase. For example a tail built exclusively of clocks with periods dividing M could not achieve locking. More generally, if all tail periods avoid the maximal selected digits but introduce other prime powers, the omitted phases may still correlate with low digits; any finite such tail product has the same mismatch lower bound by CRT on an enlarged joint modulus with those digits still private. This finite-extension observation does not pass to a pointwise finite but unbounded tail without a uniform density or approximation theorem. The actual prime tail need not avoid any private digit, and no bound on its ability to compensate has been proved.

The original time evolution is reversible on every finite phase space; parity can in principle be locked without individual phase locking. These results identify a quantitative finite obstruction to ignoring private digits, not a proof against eventual global parity synchronization. No assumptions of independent prime activations, no extrapolation of Poisson models, no changes to main or PR83.
