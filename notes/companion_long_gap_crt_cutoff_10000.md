# Long companion gaps: exact cutoff-10000 CRT certificate

2026-12-18. PR93. Exact finite-prime result and full-sign obstruction. Not an all-prime divergence theorem. Builds on companion_five_gap_application.md and original_transfer_sturmian_gap_law.md.

With odd n=2m+1, the full transfer opposition bit g has maximum positive-return gap 22 (original n-gap 44), and every length-22 word contains a one. Under eventual original negativity, full companion positive bit v=g eventually. Thus arbitrarily late 22-negative blocks in v suffice; unbounded positive-return gaps are stronger than needed. If v has finitely many positive bits, eventual original negativity is already excluded.

The inherited cutoff-1000 companion model v_X has exact maximum positive-return gap 13 by the earlier certificate. The following new certificate proves v_10000 has **infinitely many 46-negative blocks** and hence arbitrarily late positive-return gaps >=47. This is a lower bound on its maximum, not its exact maximum.

## Construction

Scan all primes 5<=p<=10000, p!=23, the same discriminant and character test as the previous cutoff model. The scan finds 74 active primes, 57 with an odd-index hit. For each odd clock of period r, collect all hit residues. Split r into its shared-prime-power part f and private-prime-power part d=r/f, where a private prime is one appearing in exactly one of the 57 periods. Fix every clock's start to 23 modulo f. The private parts are pairwise coprime and coprime to all shared parts, so all choices within these residues are CRT compatible. This is a sufficient construction, not exhaustive optimization.

For 46 positions and start phase x in (0,10^-7), rational intervals for a,c,h certify the same g block:
 g = 0000000000010000000000000000000001000010000000
 (three ones, at offsets 11,33,38, zero-based).
For each clock with a possible zero block, retain a zero option and options having a singleton hit at each achievable offset. When no zero option is possible, freeze its residue at 23 mod f and XOR its block into the target. Use bipartite augmenting-path matching to assign every remaining required one to a distinct clock having the corresponding singleton option. Unused clocks take zero options. The calculation succeeds at L=46. The local XOR is exactly 1 XOR g, hence v_10000=1 XOR local XOR g is the all-zero word.

Exact CRT residue and period (m coordinates):
 m0=756022435558768030367435105948591301965209308885433014247501899839389443463029155521791912312135009210023
 R=1738811882722797844378630924853117010623435293182357527395737965434980273185398318026823180688137529790000
All pairwise gcd congruences, the reconstructed residue modulo every clock, all 46 local bits, and all angular interval memberships are checked. Therefore for every m=m0 mod R with phase {(2m+1)h} in (0,10^-7), the cutoff companion has 46 negatives at positions m,...,m+45. Irrationality of h proves these starts have natural density 10^-7/R >0. The same progression has infinitely many positive positions in the cutoff model: its local bit at the first position is constant and real g assumes both values on intervals of positive length. Thus arbitrarily late blocks are bracketed by successive positives, with gaps at least 47. For each fixed finite cutoff the gaps are bounded, since on a fixed CRT residue class the angular rotation is minimal and returns to a nonempty open positive arc with bounded waiting time. This does not establish divergence as cutoff increases (gap maxima need not be monotone).

## Full-sign limit and aggregate alternative

Write E_X(m)=v(m) XOR v_X(m), the omitted parity flip, and restrict to the displayed CRT progression and phase cylinder. Under eventual original negativity, each sufficiently late witness block has E_X=g: precisely three flip positions. In particular XOR over all 46 omitted parity bits must equal one. To disprove eventual negativity, it therefore suffices to prove the **aggregate** omitted parity is even on arbitrarily late starts in this cylinder. This would not require controlling each tail separately and is weaker than proving that the full 46-negative block survives. To establish the long-gap conclusion itself, it suffices to prove an arbitrarily late 22-subblock remains all negative. Neither tail assertion is proved.

Pointwise convergence of finite-cutoff words is not enough to transfer long-gap recurrence: e.g. words equal to g on their first X positions and zero thereafter converge pointwise to g despite every approximant having arbitrarily long late zero blocks. No interchange of cutoff and orbit limits is justified by the fixed-cutoff certificate.

## Reproduction

Run node code/verify/pr93_companion_long_gap_crt.js (no third-party packages). Executed scan, matching, exact BigInt rational angular interval and generalized CRT checks. The code prints all 57 clock residues. Full CI and independent review pending. Main and PR83 unchanged.
