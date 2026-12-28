# Joint binary returns and private odd-component obstruction (2026-12-06)

Exact finite calculation and elementary proof, AI-authored, independent review pending. Original nP branch. Continues PRIME_CLOCK_BINARY_RETURN_RIGIDITY_2026-12-06.md. Uses B30000 archived eligible hit list, expanded by n -> -n, plus p=609613. Verified all 219 listed exact periods and 512 eligible residues by exact BigInt elliptic scalar multiplication and order factor stripping in connector environment. Not a fresh completeness scan. Python reconstruction below is not separately executed. No claim about full W or Problem H.

## Nested compatible returns

Start a=85900 mod 304516. Visit the 218 archived eligible prime clocks in file order, choose least compatible eligible residue, extend CRT, or skip. Accept 57, reject 161. This is a greedy compatible set, not maximum. For current L, d=ceil(log2 L), b=(1-2^d)a mod L: n -> 2^d n+b preserves selected phases. The basin fraction of that particular fixed phase is 1/L_odd. Exact computation (clocks, d, decimal digits L, -log10 basin):
1 19 6 4.88155
2 24 8 6.4726147321
4 38 12 10.6341923432
8 70 21 20.2124682812
16 151 46 44.6094300939
32 323 98 96.1121374776
58 629 190 187.8950746566

Final a=160961546510076495856227459844047830533806833801038712396330023780993010233685364331016982912241117310568646247376631895689124301348797906390992192750724945371591890602631028997567651261604
L=1256593009096766383167778608572816873593605395532526048888545821607255445037127912083850903397410059723255008085484035189792117231266963879689019935392102726406700552201239939251363651934000
b=104633036637184556210151453411495437953759360438486887353873499946739588640063175894575996950929190550734845766888073432659567458993791262657706548926209431031346482533249159820519860866756

These are sufficient universal return lengths, not shortest lengths for each selected target.

## Independently switchable component

L0=lcm of all 218 archive periods, M=lcm(L0,304516), M has 1226 bits. gcd(L0,76129)=1; L0 mod304516=194728. At final a exactly 58 of 219 clocks activate. At a'=a+4L0 exactly 57 activate: all other 218 phases identical, distinguished residue changes from 85900 to 255780. Thus opposite truncated signs, both lockable with their own length-1226 return word. No claim about omitted primes (including p between 30000 and 609613). At any fixed compatible other-clock tuple and even n mod4, the private component modulo 76129 is free; exactly 2/76129 of phases activate 609613. This is uniform finite phase counting, not a probabilistic assumption for the global sign.

## No intrinsic attraction

Any common sequence of words n->2^d n+b, even varying in time, transforms pair differences by multiplication by 2^(sum d). Modulo odd part of joint modulus this is a unit, so distinct odd components never merge. On the 2-primary part differences eventually vanish if total length grows unboundedly. Hence common-word phase synchronization cannot attract arbitrary odd phases. Original unit-step dynamics is a permutation and cannot attract at all. Distinguish chosen return, state-dependent feedback, and eventual parity confinement; this result excludes only common-word phase attraction, not parity locking of a many-to-one observable or infinite-product confinement. Larger archive to 1e6 appeared during calculation; not used in these certificates. Main and PR83 untouched.
