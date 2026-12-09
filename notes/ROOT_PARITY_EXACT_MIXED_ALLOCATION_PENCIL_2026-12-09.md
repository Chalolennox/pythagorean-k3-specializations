# Exact mixed-allocation pencil: union of finite intersections

AI-authored, independent review pending. Continues 0005e20 and PR92 primitive multinorm notes. The earlier auxiliary quartic failed at all n=2..39 and forced all good sextic primes to split in the second field. This construction encodes exactly weak support avoidance rather than the stronger condition, but does not prove infinitely many original successes.

## 1. One shared square coordinate and one parameter

Let t=u/v in lowest terms (v>0), D=t^6-30t^4-24t^2-1, F=v^6 D, S={2,3,23}, F*=part of |F| prime to S. On the original nP branch the established local equivalence says forbidden means (-3/p)=(2t/p)=-1 for good p|F. The radicands are p-units. Consider

 (w^2+3)(w^2-2t)=lambda D(t),    w in Z, lambda in Z[1/138].

This is EXACTLY equivalent to absence of good forbidden support. Necessity: at each p|F* both t,w and lambda are p-integral and one of the two factors vanishes mod p. Sufficiency: for each p^e||F*, at least one of -3,2t is a nonzero square mod p; lift a root of the corresponding polynomial to p^e by Hensel, then CRT produces one integer w satisfying all the chosen conditions. The quotient lambda is p-integral for every p|F*, and also at all p outside S not dividing F because lambda=v^5(w^2+3)(v w^2-2u)/F. Thus lambda is in Z[1/138]. Choose w sufficiently large in its CRT progression to have lambda nonzero. No squarefree hypothesis, no Hasse norm or auxiliary-prime condition in this encoding. This is not the previous primitive multinorm identity (lambda need not be a square); rather equivalence through the same exact support criterion. On the unrestricted full circle replace 2t by d(t)=6t(t^2-1), using the correct local equivalence there. For original even or 3-divisible indices the archived primitive multinorm equivalence supplies actual norm witnesses when this pencil succeeds. No claim this is an independent avoidance theorem.

## 2. Every fixed nonzero rational parameter gives finite rational t

Set z=2w^2+3-2t. Then the pencil maps to the hyperelliptic curve

 z^2=(2t+3)^2+4lambda D(t).

Exact SymPy discriminant calculation in t gives 65536*lambda^4*P(lambda), with
P=209864129209344*l^6-265709616088320*l^5-385758413649792*l^4-247335428512800*l^3+2539849054932*l^2-5281779177*l+3202816.
P mod 5=4*l^6+3*l^4+2*l^2+3*l+1, leading coefficient nonzero, values for l=0..4 are 1,3,4,2,2. Its homogenization has no projective root mod 5, including infinity. Thus P has NO rational roots. For every lambda in Q*, degree six is exact and the polynomial separable, so its smooth normalization is genus two. By Faltings only finitely many rational t (even without requiring original J). Lambda=0 is excluded since CRT allows nonzero lambda; its locus is w^2=2t for rational w. This is a family of genuinely finite intersections with no exceptional nonzero rational parameter. A finite set of parameters cannot cover infinitely many successful t; unrestricted union can, but existence of infinitely many lambda at fixed t is not evidence of infinitely many t.

## 3. Replay original successes

Retrieved main:data/factorizations.json, complete entries n=3,6,9, and used archived t coordinates. Actual Python Fraction/SymPy modular square root and CRT computation: choose w with minimal absolute representative among all root combinations (all signs and both forms when available), then verify lambda exactly integral. Integer w values:
n3: 181477719, lambda=-242476186423831990165392158484 (30 digits).
n6: 49473185213389488919414349350825295065, lambda negative 150 digits.
n9: 327519270734817597270945960248831783050337380940213007399056107162473012764269591343195022, lambda negative 358 digits.
Factor products verified exactly; no new primality proofs. Number of roots per prime from first/second form:
n3: 307 (2,2), 7743563 (0,2).
n6: 631 (2,0), 6907 (2,2), 69736487 (0,2), 42860533277935211047396357 (2,2).
n9: 599 (0,2),27269502419 (0,2),505725298418800171 (2,0),941088050120417071 (2,0),949422469729513196700385704989772978754361 (0,2).
No claim these are new successful indices. p4241 at n2 and p83 at n12 are common-inert, so cannot lie on an admissible member by necessity. Allowing w=a/sqrt(v) on original branch (v square) keeps w integral at support and lambda S-integral, and yields smaller sampled lambda digit lengths 26,138,322 respectively. Verified exact identities using these a: 67308320; 70395397316895162901322334640890894780; 8468719368604889682793273723568901116988930376280799511135991690404647497409947821144620. w need not be globally integral in this optional relaxation.

## 4. Fixed w barrier and resultant bound

For integer w, F* divides (w^2+3)(v w^2-2u) by necessity, using p-integrality of lambda and gcd(v,F)=1. Moreover gcd(F*,v w^2-2u) divides R(w)=2^6 D(w^2/2)=w^12-120w^8-384w^4-64: for any good p dividing both, reduce homogeneous F modulo p to the minimum of the valuations, using 2,v units. Thus F* divides (w^2+3)|R(w)|, nonzero since D has no rational root. For each fixed w the good support lies in a finite prime set, and D(t) belongs to finitely many squareclasses after including S, so genus-two Faltings again gives finitely many rational t. Hence both lambda and integer w must genuinely vary along any infinite success sequence. With earlier fixed-support Subspace Theorem bound F*>=H^(4-epsilon) for sufficiently large H, the resultant estimate gives |w|+1 >>_epsilon H^((4-epsilon)/14). This is conditional only on the already cited standard p-adic Subspace Theorem application, not an effective bound or lower bound on successes. Exact reduction, not a new solution of H.

## 5. Complementary genus-zero full-circle mechanism

New unrelated control, not proposed as an original-orbit solution. Seek linear representative of -3 r(s)^2 mod g(s)=s^3-30s^2-24s-1. Let k parameter, r=2s^2+2(k-30)s-k^2-24. Exact SymPy remainder gives -3r^2 = 12g(k)s-3(k^4+48k^2+8k+456) mod g(s). At k=55 this yields smooth rational conic W^2=891648 t^2-27890163 with rational point t=71/8,W=52056/8, checked exactly. Res(g,r)=3623210919=3^6*557*8923. At a good sextic hit outside 557,8923, r(t^2) is a unit; if conic law holds, -3 splits. At the seed F=78814043793=3^3*1873*1558483, gcd(F,Res)=27. The two good primes both 1 mod3; second-field d has characters -1,+1 respectively, verified modularly. Restrict rational conic points to p-adic neighborhoods of seed at 557,8923 (avoid F hits) and 1873 (retain hit and nonsquare d). Rational conic has weak approximation by its rational parametrization, hence infinitely many such t. All good sextic primes split in first field and second field genuine and different from -3 (nonsquare at 1873, -3 split there). This is complementary to the all-second-split control. It does not include the original successes, which have first-inert prime support, and its fiber product with J has genus three (branch set of conic t-map two finite real points, disjoint from J's four), hence finite intersection. It is recorded as a control only, not as a proposed substitute for the exact mixed-allocation pencil.

Main and PR83 unchanged. All exact modular and symbolic calculations described above were executed locally; no claim that varying parameters supplies new original success or infinite intersection.
