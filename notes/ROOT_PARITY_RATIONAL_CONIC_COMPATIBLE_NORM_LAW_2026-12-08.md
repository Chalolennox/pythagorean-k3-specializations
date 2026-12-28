# Rational Pythagorean conic as compatible norm-law comparison domain (2026-12-08)

AI-authored, independent review pending. Original nP branch. Continues ROOT_PARITY_FULL_CIRCLE_INTERSECTION_CLASSIFICATION, REVERSE_DISCRIMINANT_VARIABLE_QUADRATIC_NORM, ROOT_PARITY_QUADRIC_PRIMITIVE_MULTINORM. Owner asks for any norm law on the unit circle with infinite intersection with the original orbit. This is a compatible control law, not an unconditional infinitude theorem for the target norm translation.

## 1. Intermediate rational base containing the entire original orbit

For t=u/v primitive, original nP satisfies z=1-t a rational square, and y²=z(1+t²), hence 1+t² a rational square. Therefore the rational conic h²=1+t² contains all original finite t. Parametrize by t=2r/(1-r²), h=(1+r²)/(1-r²); r=t/(h+1) away from exceptional points. This is not a new independent genus-one constraint. The additional original restriction z square recovers the elliptic orbit constraint. The corresponding unit-circle point is ((1-t²)/(1+t²),2t/(1+t²)).

For all rational t, without even the conic constraint, put U=u²-v², V=u²+v², F=U³-27u²v²V. Direct expansion gives
 -3 V F=(9uv V)² - 3UV U².
At good primes p|F all of u,v,U,V are units (D(0), D(±1), D(±i) nonzero away from 2,3). This is a primitive norm law from the varying field with radicand 3UV; it proves that field splits at every good sextic hit. On the conic V=h0² for integer h0, divide the identity by V to obtain
 -3F=(9uvh0)² - 3U*U².
This is the prior reverse norm identity extended explicitly to the rational conic, not an independent new local splitting mechanism. On the original J it agrees with the archived identity after using z square. At a hit, 3U splits and hence (gamma/p)=(-6t/p), just as on the original orbit. The target forbidden condition (-3/p)=(2t/p)=-1 is therefore identical on this larger rational base. For general rational conic members the denominator need not be square, so the target integer radicand is 2uv (squareclass 2t), not 2u.

## 2. Exact control equation with two genuine distinct imaginary quadratic fields

On 0<|t|<1, U<0, F<0. Define d_ctrl=3U. Then
 (A²+3B²)(C²-d_ctrl E²)=|F|k²
has the explicit solution A=0,B=1,C=9uvh0,E=U,k=3. This is support-primitive at every good p|F: A,B primitive, E a unit and k a unit. Both Q(sqrt(-3)) and Q(sqrt(d_ctrl)) are imaginary quadratic fields. They are distinct: equality would imply v²-u²=l² with l rational; then h0²=v²+u² and l²=v²-u² give a nondegenerate rational right triangle with legs h0+l, h0-l, hypotenuse 2v, and area u², impossible by Fermat's classical square-area theorem. (Alternatively omit distinctness if not needed.) If F* removes exceptional factors, absorb square powers and use finite scalar corrections; the displayed equation uses |F| itself and support primitivity at good primes only.

The real J(R) is connected since its defining cubic has one real root; infinite-order P is dense and visits 0<|t|<1 infinitely often, including in any fixed nonzero-step progression. Hence the control law intersects the original orbit infinitely often. This does NOT use the target second field Q(sqrt(2t)), and does not guarantee the target norm translation. For instance t=3/4, u=3,v=4,h0=5, F=-97543=-23*4241: d_ctrl=-21, (A,B,C,E,k)=(0,1,540,-7,3), identity 3*(540²+21*7²)=9*97543. Target fails at p4241, which is inert in both -3 and 2t. Indeed on n=12+78m the p83 target obstruction persists, yet the control law holds at infinitely many such indices on the indicated real arc. A norm law with infinite intersection is not automatically a solution of the target equation.

## 3. Rational parameter for the ACTUAL target criterion

Put r=a/b with gcd(a,b)=1, b>0, 0<|a|<b, and g=gcd(2ab,b²-a²) in {1,2}. Then u=2ab/g, v=(b²-a²)/g, and
 -g^6 F = P(a,b)=a^12+90a^10 b²+111a^8 b^4-468a^6 b^6+111a^4 b^8+90a² b^10+b^12.
SymPy exact polynomial factorization/irreducibility returned P(r,1) irreducible over Q. This is a single reciprocal binary form. Good-prime target avoidance is now a condition on values of this binary form on unrestricted coprime integers a,b, with no elliptic order accessibility restriction. For p|F, p good, the two characters are (-3/p),(2uv/p). Both nonsquare is forbidden. Thus rational conic is a natural comparison environment preserving the original local target equation, not merely a split-field family. The universal control radicand is distinct from target radicand at every forbidden prime (control splits, target inert). The existence of infinitely many target-soluble rational conic points is not proved.

## 4. Actual exact calculations

Executed container Python Fraction recurrence and integer square-root checks for n=2,3,5,6,9,12; all V=h0² and -3F=C²-d_ctrl E² checks pass. Example n6 h0=3603685,d_ctrl=-13797818466261,C=-196947744371550530820,E=-4599272822087. All six F negative (n3 is outside the stated imaginary-ctrl interval). Exact small comparison enumeration: b=2..20, 1<=a<b, gcd(a,b)=1, both signs; factorint |F| and exclude p=2,3,23, reject if p mod3=2 and Legendre(2uv,p)=-1. 254 distinct signed conic t values; 139 pass, 115 fail. Examples pass t=12/5,-12/5,8/15,24/7,-24/7,5/12,-5/12,20/21. This small selected height box is not a density estimate for the elliptic orbit or a proof of infinite target solutions. No new large-prime factorization or primality certificate of orbit rows. Main and PR83 unchanged.
