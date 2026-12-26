# Original odd branch: six constant quadratic characters and a finite CRT witness bound

PR93. AI-assisted (ChatGPT): **Proof given, independent human review pending** for the identities, witness lemma and conditional criterion; **Observed / exact finite computation** for the scanner and CRT bounds. Continues pr93_orbit/original_regular_even_bias.md. No positive-sign infinitude or Problem H conclusion.

## 1. Six global parity constraints, not just the mod-4 split

Use the sign conventions of original_regular_even_bias.md: M=|F_n| on odd n, W=U L S H, U=-sgn(F_n), L=(-1)^[3|n], S=(-1)^sum_{p=1 mod4} v_p(M), H the eligible-even correction. M is prime to 2,3 and F=-1 mod8. We have (2/M)=1. In addition
    (d/M)=1 for d in {5,29,41,337,7757}, for EVERY odd n.
Proof: all five d are primes 1 mod4, so (d/M)=(F_n/d) by reciprocity and the even sign character. In reduction at finite x, F_n/v^6 is D(1-x(nP)), where D(t)=t^6-30t^4-24t^2-1; at O its homogeneous leading term has squareclass 1. Direct cyclic group additions on J mod d give the following orders and D-values on all odd residue classes:
    5: order4, 4,4
    29: order12, 28,9,7,7,9,28
    41: order6, 40,33,40
    337: order22, 336,2,216,49,295,283,295,49,216,2,336
    7757: order20, 7756,5497,2435,2328,6324,6324,2328,2435,5497,7756.
All nonzero squares modulo their respective primes, exactly checked. In particular none of these primes divides M on odd n. A direct short-circuit search through 1m returned these five (not needed for the proof; no claim of exhaustiveness beyond 1m).

The linear factor can also be absorbed into a raw parity mask: P has order 3 mod3, with nonzero multiples x=1 mod3. Thus if 3 does not divide n then u=0 mod3, v unit, F=-1 mod3; otherwise v=0 mod3, u unit, F=1 mod3. Since F=-1 mod4 and the character (3/M) is even, (3/M)=L. Since (-1/M)=U, we have
    L S = lambda(M) (-3/M) = (-1)^sum_{p=1 mod3} v_p(M).
Both raw forms therefore have exact character coding. Put v(p) in F_2^6 with bits 0/1 according to the signs +1/-1 of (d/p) for d=2,5,29,41,337,7757. The weighted XOR of all v(p) with v_p(M) odd is zero. Use s(p)=1_{p=1 mod3} for L S, or s(p)=1_{p=1 mod4} for S. Write w(p)=(v(p),s(p)), and e=(0,1) in F_2^7. The full XOR of w(p) is either 0 or e, with e equivalent to the corresponding raw sign -1.

## 2. A finite witness bound with no independent-prime assumption

Fix Z. For each n form V_Z(n), the F_2-span of w(p) for all p<=Z dividing M, regardless of depth. The event e in V_Z has the following exact finite certificate. Take a minimal subset summing to e. It is either:
  * a singleton v=0,s=1;
  * a pair with identical nonzero v and opposite s;
  * at least three primes with pairwise distinct nonzero v, and an odd number of s=1.
Why the last condition: a zero-v column with s=0 contributes nothing, a zero-v column with s=1 is already a singleton. Two equal-v columns with equal s cancel, and with opposite s already sum to e. Minimality rules out both. The total s in a witness is odd.

Let A be the count of singleton candidate primes, B be the number of candidate matching pairs, and C_j be the number of pairs of primes with distinct nonzero v and s(p)+s(q)=j, j=0,1,2. Pointwise,
    1_{e in V_Z} <= A+B+(C_0+C_1+C_2)/3.
A sharper alternative:
    1_{e in V_Z} <= A+B+C_2/3+C_0,
    1_{e in V_Z} <= A+B+C_2/3+C_1/2.
For a witness with >=3 selected columns (s=1), C_2>=3. For a witness with exactly one selected column, there are >=2 unselected, so C_0>=1 and C_1>=2. These inequalities are deterministic; pair counts do not require independent local orders.

## 3. Exact finite CRT scan through Z=1,000,000

Reused the exact BSGS scanner, removed eligibility filter (all roots!), checked exact order and each hit by independent Kummer ladder. p=23 has only even hits 2,8 mod10; no odd hit. p=2,3 excluded by the branch congruences. The scan finds 8555 active primes / 24070 residues across all n, of which 6311 primes / 17094 residues compatible with odd n. Use k=(n-1)/2. Each compatible hit is a single class k=a mod m where m=r_p/gcd(2,r_p). A pair of hit classes at distinct primes is compatible iff a=b mod gcd(m,l), and contributes exactly gcd(m,l)/(m*l) to limiting odd-index duty. Every duty is rounded upward to 10^-15 before summation. Finite unions are bounded by first moments. Equidistribution on progressions shows the SAME limits on every fixed real phase interval of positive Haar measure.

| upper duties | s=1_{p=1 mod3} | s=1_{p=1 mod4} |
|---|---:|---:|
| A | .009848465302482 | .045127669789612 |
| B | .003084470466876 | .003116178231312 |
| C_0 | .154793356142338 | .192646200992116 |
| C_1 | .224307458376598 | .212269978994918 |
| C_2 | .080428926983506 | .054613561515408 |
| A+B+(C_0+C_1+C_2)/3 (upward) | .166109516270172 | .201420428521738 |
| A+B+C_2/3+min(C_0,C_1/2) (upward) | **.151896307285493** | **.172583358023519** |

This bounds the proportion of indices where the actual raw-negative syndrome e can be produced *using only primes at most Z*. It is NOT the density of the full raw parity, nor even the exact finite parity density (a span test relaxes the actual odd exponents). It includes primes with positive even valuations as witnesses, so it errs only in the safe direction. The latter two rows are rounded integer upper bounds at scale 10^15.

## 4. Remaining tail criterion, without assuming eventual negativity

Retain the moving regular H_reg from original_regular_even_bias.md, with H_esc=H/H_reg. For the mod3 mask use R_N=L S H_esc and controlled factor D_N=H_reg, so W=U D_N R_N. For the mod4 mask use R_N=S H_esc and D_N=L H_reg. Both D_N have phase-independent limiting distributions, by the regular-product approximation jointly with the periodic L. This uses the entire odd branch, no extra progression restrictions, and the finite starting cutoff Y=5 (p=5 cannot divide M).

Let tau_Z(n) be XOR of w(p) over ALL p>Z of odd depth. Put
    E_{Z,N} = {tau_Z(n) not in V_Z(n)} union {H_esc(n)=-1}.
The first condition is a quotient-syndrome condition, weaker than requiring all tail primes absent or their XOR zero. If R_N=-1 and H_esc=+1, the full syndrome is e. The small-prime odd-depth syndrome belongs to V_Z; if tau_Z also belongs then e belongs to V_Z. Thus pointwise
    1_{R_N=-1} <= 1_{e in V_Z} + 1_{E_{Z,N}}.
For fixed intervals I_+, I_- with U=+1 and U=-1, respectively, let q_+,q_- be the upper conditional densities of R_N=-1 and e_+,e_- the upper conditional densities of E_{Z,N}. All conditional densities normalize by the count of odd indices in the specified interval. No eventual negativity hypothesis. The mod3 representation gives
    q_+ + q_- <= .303792614570986 + e_+ + e_-.
Hence a strict sufficient test for the desired q_++q_-<1 is
    e_+ + e_- < .696207385429014.
For the mod4 representation keeping L in the controlled factor, the corresponding sufficient threshold is .654833283952962.

Indeed if d=lim Pr(D_N=-1 | I) is common to both intervals, the lower limit of the sum of the two conditional positive-W frequencies is at least 1-q_+-q_-: on I_+ use D_N=R_N=+1, on I_- use D_N=-1,R_N=+1. With positive Haar measures this forces infinitely many positive original signs. Moreover the mod3 representation has the direct one-interval sufficient test using the previous unconditional regular bias bound: on I_+,
    lower Pr(W=+1 | I_+) >= 1-.0364136-.151896307285493-e_+
                              = .811690092714507-e_+.
Thus controlling the quotient-syndrome/escaping-square event below 81.169% on ONE positive-control real interval would already suffice, even without the two-interval condition. Both conclusions are valid without an eventual-negativity assumption. No bound on e_+ or e_- at the required level has been proved: large odd-depth primes are unbounded, and exceptional or very-large even-depth primes remain. Do not replace the real tail by their fixed finite truncations or treat the above CRT calculation as a numerical proof of q_++q_-<1.

Reproduce: python code/verify/pr93_original_character_witness.py, g++ C++17 and Python 3.10+ with assertions enabled. No full CI, no independent human review, no claim of solving the original root-number infinitude.
