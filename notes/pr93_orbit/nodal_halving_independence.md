# Nodal halving independence

Proof given (AI-assisted); independent review pending. Let f(r)=r^6+9r^4−16. It is irreducible: the cubic g(s)=s^3+9s^2−16 has no rational root (rational root test); its root s has norm 16. To check that s is not a square in the cubic field, note g has two negative real roots (g(−9)=−16, g(−6)=92, g(0)=−16), so s is negative under real embeddings. Hence adjoining sqrt(s) has degree two. Thus f is the minimal polynomial.

Set a=3r, b=2(1+r), c=2−r. Their norms are −16·3^6, 2^6 f(−1)=−384, f(2)=192. Rational norm square classes are −1, −6, 3 respectively. These are independent: their valuation vectors at sign, 2, 3 have rank three over F2. Hence a,b,c are independent in K*/K*², and K(sqrt(a),sqrt(b),sqrt(c))/K has degree eight.

At a nonexceptional nodal prime the smooth group is parametrized by z=Y/(X−r), with z²=X+2r and doubling z(2R)=(z(R)^2+3r)/(2z(R)). For the marked point Q with X=2, z(Q)^2=b. Solving the doubling equation gives discriminant 4c, so Q is divisible by two in the smooth group iff c is a square. Also X(2Q)=(r−2)^2/(8(1+r)). The root number is −χ(a).

Chebotarev over K supplies infinitely many degree-one prime ideals for each of the eight sign triples: prime ideals of residue degree ≥2 have density zero, and the multiquadratic extension is abelian. In particular with χ(b)=+1, both splitting signs occur for either halving sign. These primes admit the marked point on the nodal fiber but are not asserted to occur on the marked driver orbit. Thus universal local dependence of splitting on halving and marked-point existence is ruled out. Higher divisibility or cyclic orbit membership is not ruled out.

Correction to preceding conversational derivation: the displayed expression (r²+2r+2)(r²−2r+2)(r²+5)−36 is not equal to f(r) and is not used. All norm calculations here use f directly. No full CI run or global root-number conclusion claimed.
