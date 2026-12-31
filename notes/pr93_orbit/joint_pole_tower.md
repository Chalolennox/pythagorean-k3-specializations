# Growing inverse matrices on the actual orbit using companion poles

PR #93. AI-assisted with ChatGPT. Proof and [finite verifier](../../code/verify/pr93_orbit/verify_joint_pole_tower.py) supplied, independent human review pending.

Let $J:y^2=x^3-2x^2+2x$, $P=(1,1)$, $T=(0,0)$ and $t_n=1-x(nP)$. Write $d(t)$ for the [octic twist multiplier](../full_circle_nodal_transfer.md). Call $q>3$ a common pole at n if $q=3\bmod4$ and $v_q(t_n+1)$ is positive and odd. Then
$$
 v_q(d(t_n))=v_q(d(-t_n))=-3v_q(t_n+1).
$$
Indeed $A=(1-t^2)/(1+t^2)$ has that positive depth, $B=2t/(1+t^2)$ is a unit, and the cubic term of the defining multiplier has strictly lowest valuation. Thus q gives a genuine extra ternary coordinate in both companions. It is outside the sextic support since $F(-1)=-54$.

## Results and scope

1. There exist two disjoint ordered lists of common pole primes such that at every finite stage of size $d=2,8,14,20,\ldots$ the first d primes of each list occur together on an infinite progression of **actual indices** n. These progressions are nested. The matrix $C=((p_i/q_j))$ can be prescribed as the [nested modular Hadamard array](modular_tower.md), or indeed any given infinite sign array. Its reverse for the modular array is $-C^t=C^{-1}$ over $\mathbb F_3$. This is a new use of the prime-symbol rule between two disjoint groups of transfer axes.
2. One can instead use d **sextic** inert rows from the union of original and reflected orientations and d common pole columns, for every such d. Even a single orientation works for all sizes if one allows an unspecified choice between the two orientations. This assertion does not require the pole columns to persist across sizes.
3. With the orientation fixed to the original, the [explicit certificate](../../code/verify/pr93_orbit/verify_joint_pole_tower.py) below realizes size 14 using 14 original inert axes and 14 transfer axes. This is the [ordinary reflected companion map](reflected_companion.md) restricted to those columns and projected onto those rows.

In each result we may require $R(t_n)=R(-t_n)=+1$ on infinitely many visits to any sufficiently small real neighbourhood of $t=-2$. These signs need not determine the cross sign $W(t_n)V(-t_n)$. No claim is made that all target axes have been covered.

## A simultaneous pole lemma

There exist a finite set of primes S containing 2 and 3 and an odd integer B supported on S with the following property. Begin with **any** progression $n=a\bmod M$ contained in
$$
 n=3\bmod4,\qquad n=1\bmod B.
$$
Given finitely many primes p outside S and arbitrary prescribed signs $(p/q)$, infinitely many new primes q outside S permit a subprogression on which q is a common pole with exactly those symbols. We may exclude any additional finite list of q.

### A fixed Frobenius condition

The driver has $j=128$, outside the [list of rational CM invariants](https://arxiv.org/pdf/1508.07660#page=11). For the 2-part use the finite Galois field K obtained by adjoining $J[32]$ and all preimages of P by multiplication by 8. At 127 the curve has good reduction and the indicated finite schemes are étale over the local integers. The verifier checks
$$
 \#J(\mathbb F_{127})=112,\qquad \operatorname{ord}(P\bmod127)=28.
$$
For every good odd prime q with the same Frobenius class on K, we have $q=3\bmod4$ by the determinant. The 2-valuation of the group order is four by $\det(1-\mathrm{Frob}_q)\bmod32$. There is only one nonzero rational 2-torsion point over this residue field, as the other two abscissas require a square root of $-1$. Hence the 2-primary group is cyclic of order 16. At 127 the point is divisible by 4 but not 8 in the finite group. These conditions are equivalent to existence of fixed points in the respective division fibres, both visible in K. They hold at q as well. Consequently
$$
 \operatorname{ord}(P\bmod q)=4b_q,\qquad b_q\ \text{odd}.
$$

### Free choice at all but finitely many primes

By [Serre's open image theorem, as stated in Zywina, Theorem 1.1](https://arxiv.org/pdf/2206.14959#page=1), the adelic torsion image is open in $\mathrm{GL}_2(\widehat{\mathbb Z})$. The image of the absolute Galois group of K is compact of finite index in this image, hence also open. It contains the kernel of reduction at some finite level L. Let S contain all prime divisors of L and 2,3. This use of a finite extension avoids any assumption of independence between the 2-division fibres and small torsion fields.

Choose an auxiliary good prime $q_0$ outside S with the required Frobenius class on K by [Chebotarev](https://live.ocw.mit.edu/courses/18-785-number-theory-i-fall-2021/mit18_785f21_lec28.pdf#page=7). Fix a Frobenius lift there. Take B to be the odd S-part of $\#J(\mathbb F_{q_0})$. At each odd $\ell\in S$ keep the torsion matrix of this lift modulo $\ell^{1+v_\ell(B)}$. This fixes the exact $\ell$-valuation of the group order. At every prime $\ell$ outside S dividing M or listed for a symbol, prescribe a matrix modulo $\ell$ with no eigenvalue 1 and determinant of any required quadratic character. Indeed choose a nonzero determinant $\delta$ of the desired character and diagonal entries $u,\delta/u$ with $u\ne 0,1,\delta$, possible for $\ell\ge5$. The determinant gives $(q/\ell)$ and reciprocity gives the requested $(\ell/q)$. The absence of eigenvalue 1 excludes $\ell$ from the group order.

All these conditions can be imposed simultaneously. Multiply the chosen lift by an element fixing K whose adelic matrix is identity on S and makes the desired changes outside S. Such a matrix lies in the level-L kernel. Apply Chebotarev to the resulting element in the finite compositum of K with the indicated torsion fields, with all conclusions invariant under conjugacy. This gives infinitely many q, chosen away from M, S and all specified primes. In particular the S-part of $b_q$ divides B and every prime factor of $b_q$ outside S is coprime to M.

### Odd valuation without a depth-one hypothesis

Since $2b_qP=T\bmod q$, impose
$$
 n-1=2b_q j,\qquad j\ \text{odd}.
$$
This congruence modulo $4b_q$ is compatible with the previous progression by the just-proved restrictions on $b_q$. Write $U=2b_qP-T$ in the formal group at q. It is nonzero since P has infinite order. Let e be its positive formal depth. Then $nP=P+T+jU$, and
$$
 v_q(t_n+1)=v_q(x(nP)-2)=e+v_q(j).
$$
Here $P+T=(2,-2)$ has unit ordinate, so $x-2$ is a local parameter there. Translation identifies it with a formal parameter up to unit linear term. In the formal group over $\mathbb Q_q$ at odd good q the formal logarithm preserves positive depth, giving the displayed valuation. Finally $q\nmid M$ and $q\nmid 4b_q$ by Hasse's bound ($\#J(\mathbb F_q)<4q$ and $4b_q$ divides it). By CRT we can take $j=1\bmod q$ when e is odd or $j=q\bmod q^2$ when e is even. In both cases a full subprogression works. This proves the lemma.

## Deducing the towers

For two pole lists add one prime at a time. Prescribe its symbols with the previously selected opposite list by the lemma, using reciprocity to reverse the specified direction for a new row. Retain the current subprogression after every choice. Hence all entries are actual symbols of simultaneous poles. Every finite stage recurs infinitely often. Taking increasing n from the successive progressions gives a growing sequence. No single index needs infinitely many prime factors.

For $CC^t=-I$, on the two selected summands the map $(x,y)\mapsto(-Cy,C^{-1}x)$ squares to negation. The [copying embeddings](modular_tower.md) can be used between stages. They are not extension by zero. For odd indices in the stated real neighbourhood both twists are positive and both same-parameter transfers are positive by the [orbit formulas](reflected_sign_rank.md). Irrational rotation gives infinitely many such indices in every progression. The joint original-plus-companion space then has even dimension, so the selected rotation extends by pairing a complementary basis. The rotation need not preserve the original summand.

For sextic rows, first apply [unbounded inert growth](inverse_block_growth.md) on the base progression. Grow a nested list of actual inert sextic primes outside S with frozen orientations. Each fresh prime is on the original or the reflected side. Select d rows from the combined list, or from a single side occurring infinitely often by pigeonhole. Apply the pole lemma d times to the progression retaining these rows, prescribing the d columns at will. This constructs a matrix for each d with genuine sextic rows. Here the choices of pole columns can be made afresh for each d. The proof does not select which single side grows without bound.

## An explicit original-to-companion pair of size 14

The verifier contains 14 triples $(p,r,h)$ for the original rows and a list Q of 14 common pole primes. Write $R_0=\prod r$ and take L' to be the lcm of odd integers at most 8192 coprime to $R_0$. Use the simultaneous congruences
$$
 n=h\bmod r\ \text{ for each row},\qquad
 n=1+2L'\bmod 4L'\prod_{q\in Q}q.
$$
The verifier checks compatibility, the actual sextic and eligibility tests at the resulting residue a, and $rP=O\bmod p$. At each q it checks $4L'P=O\bmod q$ and $v_q(x(aP)-2)=1$ by reduction modulo $q^2$. Multiplication by q takes the kernel of reduction into formal depth at least two, so all these valuations persist on the progression. These are 14 original rows even before allowing reflection. In the displayed order of the code the array $((p/q))$ equals
$$
 ((J_7-2I_7)\otimes H)\operatorname{diag}(\epsilon),\qquad
 H=\begin{pmatrix}1&1\\1&-1\end{pmatrix},
$$
where $J_7$ is all ones and $\epsilon=(-,-,-,+,+,-,+,+,+,+,+,-,-,-)$. The column signs cancel from the Gram product. The reverse is the inverse modulo 3. Thus the selected transfers carry seven field lines, with $3^{14}=4,782,969$ solutions on either selected side. This example has a different choice of primes from the earlier pure sextic size-eight block.

Run `python code/verify/pr93_orbit/verify_joint_pole_tower.py` with assertions enabled. The code verifies the small Frobenius witness and the finite size-14 certificate. The infinite assertions use the argument above. The pure sextic-to-sextic problem and full original parity remain open.
