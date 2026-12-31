# Full rational-circle nodal-square transfer (2026-12-16)

Status: Proof given for the universal three-prime transfer, explicit dyadic classification on both even-coordinate charts, exact exceptional and real regions, unconditional height-density lower bound. Remaining: expand the wild local signs into closed residue tables at 2 (odd-valuation unit chart) and 3 (bad-reduction chart). No claim about Problem H on the orbit. AI-derived; independent review pending. Builds on PR93 sections 41, 73, 75, 91; canonical paper sections 3–4. Main and PR83 unchanged.

## 1. Universal transfer theorem

For t=u/v in lowest terms, v>0, t != +/-1, put A=(1-t²)/(1+t²), B=2t/(1+t²), f(x)=x³+4Ax-8B, x*=144-6B/A, d=f(x*), E:y²=f(x), V=E^(d) (equivalently E_-t^(-d)). The degree-eight numerator below is irreducible, hence d !=0. There is also a direct local nonvanishing proof: on either even-coordinate 2-adic chart, x* is divisible by 8 in Z_2, so x*^3/64 is divisible by 8 (not merely integral). The expression d/64=x*^3/64+9A-B/2 is odd. On the unit chart, writing k=v2(A)>=2 gives v2(x*)=1-k<0; its cube has strictly lower valuation than 4Ax* and -8B, so v2(d)=3(1-k). Thus every defined rational parameter has nonzero d without a polynomial factorization. Let P=767397887. For any place p put C_p=w_p(E)w_p(V)(-1,d)_p. Then

    W(E)W(V)=sign(d) C_2 C_3 C_P.

This holds on the rational projective circle excluding exactly t=+/-1. Both t=0 and t=infinity are included; at infinity use (A,B)=(-1,0) directly. The numerator has no rational zero. Proof for finite t: the real ratio is +1; Hilbert reciprocity gives the displayed real factor. At odd p>=5 dividing D(t)=t^6-30t^4-24t²-1 (use homogeneous D for primitive pairs), A,B are units, and f has nodal factorization (x-r)^2(x+2r), r=3B/A. Hence d=144(144-9B/A)^2 mod p. A nonzero square makes C_p=1. The common zero requires 8t²+t-8=0 mod p and the resultant with D is P (no root at infinity). At good primes a quadratic twist has ratio 1 for even valuation, (-1/p) for odd valuation, exactly the Hilbert symbol. In particular, for p>=5 dividing a=u^2-v^2 up to sign (equivalently v^2-u^2), b=u^2+v^2 and B are units, A is divisible by p, and 4A^3+27B^2 is a unit. Thus E has good reduction even though x* and d may have poles. More explicitly, write j=v_p(A)>0, so v_p(x*)=-j because p>=5 and B is a unit. The three summands of d have valuations -3j, 0, 0; hence v_p(d)=-3j exactly. The local squareclass has odd valuation iff j is odd, and both the good-reduction twist ratio and the Hilbert symbol are (-1/p)^j. Their product is 1. This explicitly handles the poles of the seed at finite local places, without assuming d is integral.

At hypotenuse primes p|u²+v², p=1 mod4. Put k=v_p(u²+v²)>0. The discriminant of E has valuation -3k; scaling by p^(2j),p^(3j) with j=ceil(k/4) gives minimal discriminant valuation 12j-3k in {0,3,6,9}, and tame Kodaira types I0,III,I0*,III*. Unramified twists preserve w_p by even conductor exponent; ramified twists interchange I0/I0* and III/III*, preserving w_p since (-1/p)=1 and the two III signs are both (-2/p). This is the local proof in section91.1, now applied without its congruence cylinder. Thus C_p=1 for every hypotenuse prime regardless of k or v_p(d). In particular 5 and 13 are NOT exceptional; the square-hypotenuse assumption is unnecessary.

## 2. Exact exceptional correction, valid without orbit restriction

P is prime (trial division through sqrt(P)). gcd(D,8t²+t-8) modulo P is t+47990124; let t0=719407763. C_P=1 off the single projective residue t=t0 mod P. On it the original is split multiplicative (A=-1728, B=-27648, (-6912 B/P)=+1); P=3 mod4. Write e=v_P(d)>0, h=P^(-e)d. Then C_P=-1 for odd e and C_P=(h/P) for even e. This follows from the ramified potentially multiplicative local sign (-1/P), and the unramified unit twist formula. The derivative d'(t0)=17266164 mod P is nonzero. Hensel gives a unique zero of d in the residue disc and the map d/P is an analytic measure-preserving bijection from that disc (with normalized measure) onto Z_P. Conditional probability of C_P=-1 equals P/(P+1)+1/(2(P+1)). For primitive pairs ordered by max(|u|,v), the projective residue disc has density 1/(P+1), by elementary primitive lattice-point equidistribution. Thus the unconditional negative correction density is (1-1/(2(P+1)))/(P+1). This is a height density, not the orbit density in section75.

## 3. Real sign classification

d=64 N(t)/((t²-1)^3(1+t²)), with
N=46647t^8+11663t^7-92304t^6-11634t^5-54t^4-11640t^3+92376t²+11665t-46665.
Exact SymPy irreducibility and Sturm counts give precisely two real simple roots alpha in (-1.043,-1.041), beta in (0.958,0.960). Consequently d<0 exactly on (alpha,-1) and (beta,1), and d>0 on the remaining defined real arcs. At t=0, d=64*46665; at infinity d=64*46647. Both are nonzero and positive. At t=+/-1, A=0 and B=+/-1, so x* has a simple pole and d a third-order pole; these are the ONLY excluded rational projective parameters. No rational zero.

## 4. Explicit dyadic charts

For t in 2Z_2 let j=t mod8; for s=1/t in 2Z_2 let j=s mod8. The exact identity d/64=x*³/64+9A-B/2 gives v2(d)=6 in both charts and odd unit 1-j or -1-j modulo8 respectively: x* in 8Z_2, A=+1 or -1 mod8, B/2=j mod8. In each chart use d unit 1,5,7,3 representing respectively 1,5,-1,-5 squareclasses. Twist by -1 is reflection B->-B; twist by 5 is unramified and contributes (-1)^f2. Canonical f2 is 5 on the t-even chart and 6 on the reciprocal-even chart. Hilbert symbol (-1,d)_2 is negative for units 3,7. Inserting the canonical section4 table gives:

    j               0   2   4   6
    C2(t even)      +   +   -   -
    C2(1/t even)    -   +   -   +

For t odd (unit chart, t != +/-1), let k=v2(1-t²)>=3. x* has valuation 2-k, and d/x*³ is 1 mod8 since the correction terms 4A/x*² and -8B/x*³ have valuations at least 6. Moreover x*/(-6B/A)=1-24A/B is 1 mod8. Thus d has squareclass -12t/(1-t²), and v2(d)=3(2-k). If k is even, C2=+1: f2=6, reflection flips the local root number at even A and odd B, and the Hilbert factor cancels that flip. If k is odd, the remaining ramified squareclasses can be evaluated using local root numbers of the small twists by 2,6,10,14; no integer factorization. A closed residue table for these cases is not asserted.

At 3, C3=1 when t=0 or infinity mod3, since E has good reduction. More generally if v3(d) is even, C3=1 for square unit and (-1)^f3 for nonsquare unit, with f3 from canonical section3. For odd valuation evaluate the small local twists by 3 or 6. This gives an exact membership algorithm for the whole circle: compute the real sign, the two wild local root ratios via standard local algorithms, and the explicit exceptional correction above. Opposite signs iff their product is -1. Closed wild residue tables remain open here. At t=infinity use the reciprocal chart s=0; A=-1,B=0, d positive, C2=-1, C3=C_P=1, so the two signs are opposite.

## 5. New unconditional density certificate

Even without the remaining wild tables, restrict to the two even-coordinate dyadic charts, good reduction at 3 and the complement of the exceptional P-disc. At 2 each of the eight chart-residue cells has primitive-pair density 1/12 (count primitive pairs modulo8: 48 possibilities, four pairs per cell). Exactly four have C2=+1 and four have C2=-1. At 3 the two good projective residues have combined density 1/2. At P the nonexceptional residue complement has density P/(P+1). Local conditions and any fixed real angular sector are independent in height counting by the Chinese remainder theorem and elementary lattice counting with Mobius inversion for primitivity. The error from arbitrarily large common divisors is O(H²/K) after truncation at K, and fixed boundary rays have zero limiting density.

On this subset C3=C_P=1, and C2 is balanced independently of sign(d). Therefore each transfer sign occurs on a subset of exact height density

    P/(6(P+1)) = 767397887/4604387328.

In particular liminf of the full opposite-sign density and of the full equal-sign density is at least this number. No squarefree sieve, root-number independence, Chowla, or orbit-tail conjecture is used. Each opposite-sign parameter supplies one positive root number in the pair (E,V); this does not identify which family supplies it. Unlike section91.3 this is not a simultaneous-positive density claim. No rank inference for unrestricted original E; the original orbit remains a separate thin-set problem.

## 6. Verification and limitations

Executed Python/SymPy exact checks: trial division primality, resultant, modular gcd, nodal identity, split character, derivative, irreducibility and Sturm root counts; exact rational arithmetic on all 5037 reduced pairs |u|<=64, 1<=v<=64 except t=+/-1 (1695 t-even, 1694 reciprocal-even, 1648 odd-unit). The dyadic squareclasses and table computations from canonical local data passed. These are not independent local-root-number engine evaluations; Magma/Sage/PARI unavailable in this execution environment. The proof does not assume those tests imply the theorem; they verify the algebraic inputs. Review follow-up 2026-12-17: the actual archived script `code/verify/pr93_full_circle_transfer.py` (blob 0eab8a22d590bb94bea67de40f58d0278967758e) was independently rerun in 1.67 s, reproducing all 5037 rational checks and the algebraic assertions. Raw output: `notes/data/pr93_review_followup_order_circle_output.txt`. Full CI and independent human review pending.
