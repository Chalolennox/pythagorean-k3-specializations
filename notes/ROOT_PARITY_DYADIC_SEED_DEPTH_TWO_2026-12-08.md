# Dyadic seed 3P: depth-two local return theorem (2026-12-08)

AI-authored calculation; independent review pending. Continues f4106d1. No global infinitude claim. Good primes here mean p>=5, p!=23, with inert meaning p=2 mod 3. A forbidden hit has finite x=u, h(u)=0 and gamma=2(1-u)(1-(1-u)^2) a nonzero square; it must also be a point on J.

## Theorem
Let Q_k=[3*2^k]P, P=(1,1), J:y^2=x^3-2x^2+2x. Write ord_p(3P)=2^a m, m odd. If a<=2, k>=2 and 2^k=+-1 mod m, neither Q_k nor Q_(k+1) has a forbidden hit at p. Proof: both points have odd order, [4]Q_k=+-12P and [2]Q_(k+1)=+-12P. If 12P=O modulo p, both points are O. Otherwise define N=(x^2-2)^2, D=4x(x^2-2x+2), A=(N^2-2D^2)^2, B=4ND(N^2-2ND+2D^2). Write x(12P)=c/d=56935532446099191034530241/772197012066820054261251600. Candidate primes divide resultant of h with dA-cB (first endpoint) or dN-cD (second endpoint). The doubling map is base-point-free at good primes, so the polynomial equations apply without extraneous denominator assumptions.

## Exact resultant decompositions
h=x^6-6x^5-15x^4+100x^3-189x^2+162x-54. Over Z the first polynomial factors as:
16*(9x-49)*(49x-18)*(1681x^2-1598x+3362)*(707281x^4+8742716x^3+19521948x^2-75144392x+73444900)*(5013121x^4-23722272x^3+27392060x^2-47444544x+20052484)*(18361225x^4-37572196x^3+19521948x^2+17485432x+2829124).
Absolute resultant factors per nonconstant factor in that order:
- 307*7743563
- 2*3^3*23*83*2060749
- 2^5*7592142411209066382317
- 2^6*1330436636453*2430045473467938150703993263768613
- 2^6*7^2*113*3313*1804207*358487*11787391851929*1045833802233281
- 2^6*33324855433997950567148711597*21037027293583827517.

Second polynomial:
4*(2965284x-5013121)*(5013121x-5930568)*(12986545579225x^2+33488218807006x+25973091158450).
Absolute resultants:
- 631*6907*69736487*42860533277935211047396357
- 2*3^3*163*307191923*10786212765010455097276823633
- 2^6*173*1481*2549*C
where C=95306649042949322140383356533503963742099497215839894488040702121846377757.

All listed factors other than C were certified by trial division or recursive Pocklington checks (known prime factors of p-1 exceed sqrt(p), witnesses in 2..99). C was not certified prime and is deliberately treated as a possibly composite cofactor. Exact modular Bezout and square identities eliminate all its inert prime divisors, as below.

## All eligible inert roots
For certified inert primes, modular gcds with the relevant factors give one linear root each. Ineligible first endpoint primes: 83,113,7743563,7592142411209066382317,1045833802233281. Ineligible second endpoint primes: 173,1481,69736487,307191923. All six eligible roots and exclusions:

| Endpoint | p | u | exclusion |
| --- | --- | --- | --- |
| first | 358487 | 259153 | u nonsquare |
| first | 11787391851929 | 7627319083447 | u nonsquare |
| first | 33324855433997950567148711597 | 3127649100451649899213912249 | u nonsquare |
| first | 1330436636453 | 196759803778 | ord(3P)=221739336360, depth 3 |
| second | 2549 | 2039 | ord(3P)=416, depth 5 |
| second | 10786212765010455097276823633 | 1076217728236442844164818843 | no rational fourfold preimage |

Any odd-order point lies in 2J(F_p) and its nonzero x is a square by the duplication formula. The first three roots therefore cannot occur. The two orders were computed with Hasse-interval baby-step giant-step and exact group multiplication; their respective factorizations are 2^3*3^2*5*615942601 and 2^5*13. The last root has exactly four rational x-coordinate halves:
1652089537729809681643061375, 1987997443539206474980620553, 8578556218991496603858327177, 2872440477695713713454089900.
None has a rational half (quartic N-xD factored over F_p and ordinate square test). Thus the root cannot be an odd-order point, since multiplication by 4 is invertible on any odd-order subgroup. No point counting at this 29-digit prime is needed.

## Large cofactor: no primality assumption
Modulo C, with w=12986545579225x^2+33488218807006x+25973091158450, extended Euclidean algorithm yields a*h+b*w=x-u, where u=16330825141344715784479202546054150851039727507691054004988329310462790803, a=-11721786545614227599824918689027212787718532878995054842653184948515478430, and
b=17064405409396977397188942835931842226427219370105236152832601801287639041*x^4-38145820661168050592547180978318440814039073027882371908846410706373637069*x^3-3216902301965551025203538291648983869872585954093032730103535450760725996*x^2+10527986909897790641012289906975342125465306405778519506408613741313898688*x+31293339790305285193636007764894364549316039086287940516098621972053804951.
The polynomial identity was checked modulo C. At u, v=1971679045455464071845419376404609207337100147067164780306937619908720886 satisfies v^2=-3 gamma(u) mod C (checked by integer modular arithmetic). Therefore at every inert prime divisor of C any common root must equal u, and if gamma is nonzero it is a nonsquare. If gamma is zero it is ineligible anyway. This proves the needed exclusion without relying on a probable-prime test.

## Consequence and limits
The phase-compatible local return theorem extends from a<=1 to a<=2. The unfiltered exceptional set is not empty: the extra restrictions from the odd-order orbit and actual depth eliminate six eligible roots. This suggests using the image of [2^j] and exact depth before computing large point orders at higher levels. For a fixed finite collection of primes of depth <=2, one can choose sufficiently large k divisible by the lcm of ord_m(2) to avoid them simultaneously. No common return phase for infinitely many primes, all-depth theorem, new globally successful pair, or root-number/rank infinitude follows. Independent review pending.
