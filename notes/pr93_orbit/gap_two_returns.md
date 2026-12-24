# Gap-two returns with prescribed exclusions

**Proof given, independent human review pending.** Computations are finite observations. Statements assuming eventual negativity are conditional. AI-assisted with ChatGPT (GPT-6).

Use the odd branch on \(J:y^2=x^3-2x^2+2x\), with \(P=(1,1)\), \(t_i=1-x(iP)=u_i/v_i\) in lowest terms and \(v_i>0\). Write
\[
 F(t)=t^6-30t^4-24t^2-1,\qquad F_i=v_i^6 F(t_i).
\]
Use the odd-branch formula \(W_i=(-1)^{|A_i|}\), where \(A_i\) consists of the distinct primes \(p\ge5\) dividing \(F_i\) for which \((2u_iv_i(v_i^2-u_i^2)/p)=1\). A negative subscript gives the same x-coordinate as the corresponding positive subscript.

## Simultaneous returns

Fix any finite set of primes \(S\). It can contain the original 24 primes. Use the ordered offsets \(D=(-3,-1,1,3,5)\). Enlarge \(S\) to a fixed finite set \(E\) as follows.

* Include 2, 3, 23 and the prime divisors of \(F_3 F_5\).
* For each \(h=2,4,6,8\), let \(a/b=x(hP)\) in lowest terms. Include prime divisors of the nonzero integer
\[
 R_h=\operatorname{Res}_X(F(1-X),\operatorname{Res}_Y(F(1-Y),B_h(X,Y))),
\]
where
\[
 B_h=(bX-a)^2Y^2-2[(bX+a)(aX+2b)-4abX]Y+(aX-2b)^2 .
\]
The four residues modulo 101 are 23, 95, 15, 70, respectively. No factorization of these resultants is needed for the argument.

Choose a positive even integer \(L\) so that for every positive multiple \(m\) of \(L\), at each \(p\in E\), the points \((m+i)P\) are sufficiently close to \(iP\) to preserve the valuations of the homogeneous sextic and eligibility at all five offsets. This follows from good reduction and the open subgroups of the local elliptic group, or compactness of \(J(\mathbb Q_p)\) and its open subgroups of finite index. At a projective x-coordinate use primitive local coordinates. Scaling by a unit changes the degree-four eligibility argument by a fourth power. At 2 it suffices to preserve the odd denominator and \(t_i\equiv0\pmod 8\). We may additionally require \(F(t_{m+i})/F(t_i)\) to be a local square at every prime in \(E\), since the limiting value is 1.

Define \(C_i(m)=|F_{m+i}|/|F_i|\). These are positive integers coprime to all primes in \(E\). They are pairwise coprime. Indeed, if a prime outside \(E\) divides two sextics then the two x-coordinates are finite modulo that prime by monicity. The addition law gives \(B_h=0\), forcing that prime to divide \(R_h\). Iteratively adding prime divisors of earlier blocks to the exclusion set produces arbitrarily late blocks whose new supports are also mutually disjoint across blocks.

The five anchor eligible sets are \(\{307\},\varnothing,\varnothing,\{307\},\{12281\}\). Hence, writing \(b_i(m)\) for the parity of the eligible divisors of \(C_i(m)\),
\[
 W_{m+i}=W_i(-1)^{b_i(m)}.
\]
Consequently eventual negativity forces the single word **01100** for every sufficiently large multiple of \(L\). Its adjacent pairs are 01, 11, 10, 00. Five positions are minimal for a linear binary word containing all four adjacent pairs. This is a necessary condition. It does not prove any departure from that word.

## What the new cofactors must carry

If real signs are also to be preserved, intersect the multiples with a small real neighborhood of the identity. Infinitely many such returns exist by compactness of the real elliptic group. All five anchor sextics are negative. Thus each \(C_i(m)\) is a square in every \(\mathbb Q_p\) with \(p\in E\), as the ratio of denominator sixth powers is a square. Any predetermined finite list of quadratic Dirichlet characters can be made trivial on all five cofactors by including their conductor primes in \(E\). This does not constrain all moving characters.

For odd \(k\), put \(D=|F_k|\), \(u=u_k,v=v_k\), \(U=u+v\). The odd branch has \(v,v-u\) odd squares, so \(u\equiv0\pmod8\) and \(U\equiv1\pmod8\). Indeed \(x(kP)\) is a rational square by the square-class homomorphism for the rational 2-torsion point, or by the product of x-coordinates on a line. Odd multiples reduce to \(P\) modulo 2 since \(2P\) is in the kernel of reduction. Reduction modulo 3 gives \(U\equiv1\) if \(3\nmid k\) and \(-1\) otherwise. Here \(P\) has order three modulo 3, and \(F_k\) is a 3-adic unit.

The Jacobi symbol satisfies
\[
 (2uv(v^2-u^2)/D)=(3/D).
\]
To see this, remove the square factors and use \(D\equiv-\mathrm{sgn}(F_k)\pmod8\), so \((2/D)=1\). Modulo the odd part of \(u\), the sextic is \(-v^6\). Modulo \(U\) it is \(-54v^6\). Reciprocity gives \((|u|/D)=1\) and \((|U|/D)=(6/|U|)\). The signs of \(u,U\) have no combined effect, since \(F_k>0\) implies \(u<-v\). Now \((6/|U|)=(U/3)=(3/D)\) by reduction modulo 8 and 3. The unit case \(u=0\) holds separately.

At an odd-valuation prime dividing the sextic, the cubic \(z^3-30z^2-24z-1\) has a root. Away from 3 and 23 its discriminant \(3^9\cdot23\) distinguishes one root from complete splitting via \((69/p)\). The orbit avoids 23 at odd indices by the order-ten calculation. On each new cofactor the product of the eligibility symbols with multiplicities is 1 by the Jacobi identity and fixed anchor data. Similarly \((69/C_i)=1\). Therefore both the number of odd-valuation ineligible primes and the number of odd-valuation one-root primes are even. This gives the exact reduction
\[
 b_i(m)\equiv \#\{p\mid C_i:v_p(C_i)\text{ odd and the cubic splits completely}\}
 +\#\{p\mid C_i:v_p(C_i)\text{ positive even and }p\text{ eligible}\}\pmod2 .
\]
In particular both middle positions must have odd combined counts under eventual negativity, on disjoint prime sets outside any prescribed finite set. The even-valuation term cannot be dropped.

These returns are a different family of congruence classes from the 4,096 twin-prime blocks. They preserve the old anchor contributions and exclude the 24 primes from the new supports. They do not force those twin primes to appear at prescribed offsets.

## Original twin-prime progressions

For any odd index \(k\), let \(d_k\) be the combined count modulo two from the preceding display taken over the entire sextic. Multiplying the eligibility Jacobi symbol by the discriminant symbol yields
\[
 W_k=(23/|F_k|)(-1)^{d_k}.
\]
By reciprocity \((23/|F_k|)=(-F_k/23)\), since \(F_k\equiv-1\pmod4\). The five values at \(k=1,3,5,7,9\pmod{10}\) are \(+,-,+,-,+\). In the original twin construction, \(n+2\equiv9483\) or \(6949\pmod{79850}\) from the prime 159671, so \(n\equiv1\) or \(7\pmod{10}\). Thus both classes have
\[
 W_{n+24}=(-1)^{d_{n+24}},\qquad W_{n+26}=-(-1)^{d_{n+26}}.
\]
No designated prime divides either sextic, as can be checked by the attached verifier. The only way both are negative is the ordered pair \((d_{n+24},d_{n+26})=(1,0)\). In particular the reverse pair yields two positive root numbers, which the sign-change test alone misses.
