# Complete injective globally safe moving-correction union

AI-authored, independent review pending. Continues f438f25, 6602faf, f962a94. Exact construction for the entire already weak-successful set; NOT a proof it is infinite on the original orbit. Actual container SymPy and Fraction computation this turn.

## 1. Exact safe and injective two-parameter sextic union

D(T)=T^6-30T^4-24T²-1, d(T)=6T(T²-1).
Let eta²+3s²=4, L_eta=12eta*T^4+6(eta²+31)*T³+6(23-eta²)*T-12eta. Use archived identity L_eta=d(T)(T+eta+1/T)^2-6D(T)/T.
Set S_eta,k=L_eta+k D. Let R be the ring of rationals integral at all good first-inert primes (p outside 2,3,23 and p=2 mod3). Require k in R, allow poles at first-split primes. For any rational t with S_eta,k(t) a square, every good first-inert sextic hit has t,d(t) units, eta,s integral and (t²+eta*t+1)/t a unit, as proved in 6602faf. Hence d(t) square mod p. Every such law globally safe over full rational circle; no resultant-factor tests.

For original branch t=1-x(nP)<=1, choose q=2-t>0, eta=2(q²-3)/(q²+3), s=4q/(q²+3). Eta is injective in t. Write t=u/v primitive, H=max(|u|,v), F=v^6D(t), M=product of full p^e||F over good first-inert primes. At weak seed every such p has L_eta(t) a unit square modulo p; Hensel and CRT select integer b0 in [0,M) satisfying b0²=L_eta(t) mod M. Choose b=b0+jM and k=(b²-L_eta(t))/D(t). At hit p, k integral by construction; at non-hit integral t with D(t) unit k integral automatically; at v_p(t)=-m<0, D(t) has valuation -6m, L_eta(t) valuation >=-4m and b integral, so k integral there also. Thus k in R and S_eta,k(t)=b². Conversely global safety forces weak success. This covers every nonaxial weak success, and the axial cases too by the same argument since M=1 there; no new success index.

Choose b>0,k!=0 and S separable. Since D irreducible and L_eta nonzero degree4, gcd(D,L_eta)=1. Multiple root of S requires a zero of L'_eta D-L_eta D', polynomial of degree at most9, nonzero. Thus at most9 bad k for repeated roots plus k=0, plus at most one excluded b=0. Nonnegative b progression gives distinct b² and k, so among j=0..11 at least one good b, b<12M. Deterministic choose smallest CRT root and first good j. Then each law is genuine genus2. Fixed member has finite rational t by Faltings. No infinitude of original intersections follows.

Injection even modulo rational square scaling: sum of T³ and T coefficients of S is exactly324, so two proportional normalized laws must be equal. T^6 coefficient recovers k and T^4 coefficient equals12eta-30k, recovers eta. Since q>0 and eta strictly increasing in q, t=2-q recovered uniquely. For every successful t exactly one law selected by deterministic rule; infinitely many selected laws iff infinitely many successful t. This is stronger than prior injective quintic f962a94 in that each law is globally safe, and stronger than prior exact safe sextic union 6602faf in that multiplier and coefficient are independently movable and chosen section is injective.

Uniform height: write A=2((2v-u)^2-3v²), B=(2v-u)^2+3v², eta=A/B. A,B=O(H²), B not divisible by any good first-inert p by anisotropy and gcd(u,v)=1. Integral Lnum=B²v^4 L_eta(u/v)=O(H^8). k=v²(b² B² v^4-Lnum)/(B² F). Multiplying S by B²F clears denominators; its coefficient height O(H^10(1+M²)) <= O(H^22) since M<=|F|=O(H^6), b<12M. This gives uniform polynomial projective height. No lower bound on number of selected laws.

## 2. Exact replay

Used archived complete factor products for n3,6,9 from main:data/factorizations.json (no new primality certificates); verified products against t coordinates. Actual Python Fraction/SymPy modular square roots, CRT, exact gcd(S,S') and evaluations. For display picked first modular root at each p (not necessarily lexicographically least global CRT root); j=0 works in all three. Eta, b:
3: 6242/3607, 553873.
6: 74552437484114/90033673945993, 13704677.
9: -470622636300024326023474098238/7225819961139368616782132775847, 9297990820532488510256732561575928520777697440789912757.
k at n3=-273921997242517803/3994207843.
k at n6=-14841754825193355001857103718191080982896837286513776748629910442479832832/1514210768906637573174667440354170641919633696912193277871281.
k at n9=-559692195108434223300445133501897542475739268703326352169890027625420484322427251832009154697549962404973937443918600176349378563208700515131476450493039286076482901460513844720310038470420875137671702372309/24849589055181615653805106853839279727725582099384576559325444393067587167108081994812665321675669.
Cleared integral coefficient digit heights 19,75,209. Exact square and separability PASS. Denominators of k divide B²F; no first-inert factor remains since B is inert-unit and k integral at selected M by CRT. Verified v_p(k)=-1 at p631 for n6 and p505725298418800171,p941088050120417071 for n9. For effective norm coefficient k-6/t these valuations are also -1. This absorbs the previous odd valuation obstruction exactly.

## 3. Genuine quartic moving-correction attempt (incomplete)

To retain genus1, choose R=aT³+bT²+cT+e with e²=b²+2ac+29a². Then
 L=[d R²-6T(a²T²+2abT+e²)D]/T²
is polynomial degree<=4 by exact expansion. Correction effective -6(a²t²+2abt+e²)/t varies and may have odd valuation. Enforce R=(T-1)(A T²+B T+C), B²-4AC=-3s². Degree condition becomes (C-A)²=(B-2A)²+27A². Projective parameter space has genus1; for A=1 parametrize B=2+(v-27/v)/2,C=1+(v+27/v)/2, W=6vs, W²=-3(v^4-54v²-432v+729). Exact quartic shift v=3+x yields W²=-3x^4-36x³+1944x+2916. Birational cubic Y²=X³-34992X-7558272 and point (324,-3888), verified exactly; reduction order14 at good prime13 implies nontorsion by Mazur. Thus parameter curve has infinitely many rational points. Primitive coefficients A,B,C,s integral; at first-inert p, if A=0 then B=s=0 mod p, C unit by primitiveness (if A,B,C vanish then s vanishes too), so no root; otherwise common root with D only if s=0 and t=-B/(2A), which forces G(t)=t^4-6t²-8t-30=0. Exact resultant Res(D,G) absolute=3^12*7²*12281, only good first-inert exception 12281. Seed (A,B,C,s)=(1,-1,7,3) has no inert resultant prime (Res(D,R)=2³*3^11*103), so preserving its parameter p-adic neighborhood at 12281 gives infinitely many globally safe parameter choices by elliptic group compactness. This does NOT prove corresponding auxiliary quartics have rational points or positive rank. Actual additional seed parameters (1,5,7,1),(91,-505,925,165) found; all three auxiliary quartics separable, finite search |u_t|<=500,1<=v_t<=400 found no square value. No global nonexistence claim.

At p631, t6=489 mod631, ordinary square requires both R(t)=0 and correction coefficient zero modulo p (primitive integral A,B,C,s; d nonsquare, F valuation1, norm valuation even). If A=0 then C=±B with B nonzero, q polynomial B(T±1) cannot vanish. If A nonzero, use v param above (v unit since 27 unit). Polynomial for coefficient zero after multiplying by4v²:
 v^4+(4t+4)v³+(4t²+8t+58)v²+(108-108t)v+729.
At631 factors (v+63)(v+236)(v²-232v+306); quadratic irreducible. For v=568,395, corresponding B,C=(151,420),(241,157); t²+Bt+C mod631=404,612 respectively, nonzero. Thus this entire quartic enlargement still excludes 6P. At first large mixed prime of n9 coefficient polynomial factors into two irreducible quadratics (no root); at second large mixed prime unique linear root fails parameter W square. These are secondary exact tests, no new success. Need additional freedom for genus1; complete safe injective genus2 construction above is presently the successful improvement. Main and PR83 unchanged.
