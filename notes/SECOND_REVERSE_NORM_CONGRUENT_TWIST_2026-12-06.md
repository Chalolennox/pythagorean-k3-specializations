# Second reverse norm test: congruent-number twist and eligibility norm obstruction (2026-12-06)

AI-authored deductions, independent mathematical review pending. Continues REVERSE_DISCRIMINANT_VARIABLE_QUADRATIC_NORM_2026-12-06.md; investigated without any hypothesis about root-number distribution. No claim of a second norm neutralizing eligibility.

Let J:y²=z((1-z)²+1), t=1-z, d=-6t, D=t^6-30t^4-24t^2-1. At each nonzero parameter of the original nP orbit z=r² and c=y/r satisfies c²=1+t². The first reverse norm gives eligibility character (d/p) at every p>=5 hitting D.

## 1. Exact connection to the congruent-number curve

Put q=c+t (nonzero, q^(-1)=c-t). Then q²-1=2tq. Define X=-3q and Y=3q. Direct calculation gives
    X³-9X = -27q(q²-1) = -54tq² = d Y².
Thus the simplified eligibility radicand is exactly the quadratic twist parameter for the fixed congruent-number curve C_3: V²=X³-9X. In Q(sqrt(d)) the explicit point is (X,Y sqrt(d)); on the twist d Y²=X³-9X it is rational and has Y nonzero. The identity is exact for every rational point of the orbit with t nonzero, not a numerical fit. This is a quadratic-twist identity, not a second norm identity for D.

In fact neither d nor -d can be a rational square: if |d|=36s² with rational nonzero s then |t|=6s², and the right triangle with legs 1,6s² and hypotenuse |c| has area 3s². Scaling by 1/|s| yields a rational right triangle of area 3, impossible by the classical theorem that primes congruent to 3 mod8 are noncongruent. Reference: Genocchi's theorem, as recalled in J. Top and N. Yui, Congruent number problems and their variants, https://library2.msri.org/books/Book44/files/19yui.pdf ; or Required condition for a congruent number: pq with primes p congruent 1 mod8 and q congruent 3 mod8, https://www.sciencedirect.com/science/article/pii/S0022314X24001112. No BSD assumption. In particular the second quadratic field is nontrivial at all these orbit members.

## 2. Infinite variety of eligibility fields

On J, div(t)=(P)+(-P)-2(O): the two zeros at z=1 have y=±1, are simple, and z has a double pole. For any fixed rational squareclass a, the smooth normalization of w²=d/a is a geometrically integral double cover of J ramified precisely at ±P. Riemann-Hurwitz gives genus 2. By Faltings, only finitely many n>=2 can satisfy [d_n]=[a]. Thus infinitely many distinct eligibility fields Q(sqrt(-6t_n)) occur; more strongly each fixed finite set of squareclasses is avoided for all sufficiently large indices. This is a statement about the radicand, not about the splitting of those fields at the primes dividing D. An explicit genus-two model of the cover w²=d/a is obtained by z=1+a w²/6, y²=(1+a w²/6)(1+a² w⁴/36). In particular a=1 has no nontrivial lift of the original orbit by the preceding noncongruent-number argument.

## 3. Why D cannot be a norm from the eligibility field

In F=Q(J) consider the quadratic extension F(sqrt(d)). At the degree-12 closed divisor B_D above D=0, the residue field is L=Q(theta,sqrt((1-theta)(1+theta²))). The radicand d is a unit there, and its residue is -6theta. It is not a square in L: use the degree-one good reduction witness p=2851, theta=2083. Exact modular replay in connector JS checked p prime by trial division, D(theta)=0, D'(theta)=1201 mod p, delta=(1-theta)(1+theta²)=1282 mod p with Euler character +1, and d=1757 mod p with Euler character -1. The simple root and square nonzero delta lift to a degree-one completion of L by Hensel. Hence B_D is inert and unramified in F(sqrt(d))/F, and every norm has even valuation there. But D has valuation one. Therefore there are no rational functions A,B on J satisfying D=A²-d B², even after multiplying D by any nonzero rational scalar, or any rational function with even order at B_D. This rules out the direct analogue of the first norm construction using the remaining eligibility radicand.

The obstruction survives any finite odd-degree extension of F: either use injectivity on 2-torsion Brauer classes by restriction-corestriction (the quaternion (d,D) has nontrivial residue at B_D), or choose a place above B_D with odd ramification index and odd residue degree, which exists by odd total degree and the degree formula in characteristic zero. The residue d remains nonsquare, D has odd order, so the same norm obstruction holds. An even-degree cover can remove it (e.g. adjoining sqrt(d)), but that particular cover is genus two with no regular rational lift of the original orbit. Other even-degree extensions and specialization-dependent mechanisms are not excluded.

The actual orbit witness at n=5 has t=34440/34969, F_n mod p²=1465414=514*p, so the same prime forbids the specialized norm. Since the squareclass of d and the valuation parity of D are locally constant there, this obstruction recurs in an arithmetic progression (as in the earlier backwards norm note). No factorization needed. The first norm identity uses the target-accessibility field, whereas the second would have to use a distinct eligibility field. Their distinction is essential and cannot be removed by rational-function algebra on the same J.

No new Magma run. Modular values independently executed in connector; twist and genus arguments algebraic. Main and PR83 unchanged.
