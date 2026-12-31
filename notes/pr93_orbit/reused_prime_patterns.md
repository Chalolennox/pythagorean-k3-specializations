# Repeated primes in three gap-two blocks

**Proof given, independent human review pending.** Computations are finite observations. Statements assuming eventual negativity are conditional. AI-assisted with ChatGPT (GPT-6).

Consider the odd branch of \(J:y^2=x^3-2x^2+2x\) with \(P=(1,1)\). Set \(t_n=1-x(nP)=u_n/v_n\) in lowest terms and \(F_n=v_n^6F(t_n)\), where
\[
 F(t)=t^6-30t^4-24t^2-1.
\]
Use the odd-branch formula \(W_n=(-1)^{|A_n|}\). The set \(A_n\) consists of distinct primes \(p\ge5\) dividing \(F_n\) with \((2u_nv_n(v_n^2-u_n^2)/p)=1\).

## Exact construction

Use the fifteen indices
\[
 m+jD+i,\qquad j=0,1,2,\qquad i=-3,-1,1,3,5.
\]
The positive even spacing \(D>8\) is fixed throughout. The verifier prints it along with the common start modulus. Read the bits in increasing row and offset order. An incidence bit is one when the prime is eligible and present. Sums of bit vectors are taken modulo two.

The anchors 307 and 12281 contribute \(10011\) in each row, since the centers are multiples of the requisite periods. None of the 24 original designated twin primes divides any of the fifteen values. This construction studies three translates of the five-position return, outside the earlier 4,096 twin-prime progressions.

The [verifier](../../code/verify/pr93_orbit/verify_reused_primes.py) uses the [table](../../code/verify/pr93_orbit/orbit_local.py) of fifteen tuples \((p,r,d,u,v)\). It checks that \([r]P\) reduces to the identity modulo \(p\). Choose \(D\equiv d\) and \(m\equiv u\) or \(v\) modulo \(pr\). The point \([pr]P\) is in the kernel modulo \(p^2\) by the formal group. Thus the tests of valuations and eligibility are valid throughout each class. The moduli \(pr\) are pairwise coprime and coprime to the common anchor modulus. Every binary choice yields an infinite arithmetic progression.

Each of the first fourteen primes divides exactly two of the fifteen sextics in either choice, always to valuation one and always eligible. Their combined word has even weight. Exact enumeration gives \(2^{14}=16384\) distinct words. These exhaust the even subspace of \(\mathbb F_2^{15}\). Equivalently the fourteen differences have rank fourteen. This is maximal with fourteen binary choices.

The remaining prime 22993 has period 5749 modulo the prime. The spacing reduces to 2 modulo \(22993\cdot5749\). The two choices of start give the following incidence patterns.

| Start modulo \(22993\cdot5749\) | First row | Second row | Third row | Total |
|---:|:---:|:---:|:---:|---:|
| 3940 | 01000 | 10000 | 00000 | 2 |
| 3934 | 00001 | 00010 | 00100 | 3 |

The difference has odd weight. The full set of fifteen primes realizes every binary word of length fifteen with each designated prime occurring at least twice.

## Consequences for the remaining primes

Remove the two anchors and fifteen designated primes, a fixed set independent of the word. Let \(R(m)\) count the remaining eligible primes modulo two separately at each of the fifteen indices. Let \(B(m)\) be the contribution of the fifteen designated primes alone. Eventual negativity implies
\[
 R(m)=(01100,01100,01100)\oplus B(m)
\]
for every sufficiently large permitted start. This is a bijection on words, so every one of the 32,768 remaining words is required on its corresponding class. It does not establish the actual occurrence of those remaining words.

In particular let \(U(m)\) be the number of remaining primes eligible at an odd number of the fifteen positions. Then eventual negativity requires
\[
 U(m)\equiv\mathbf1_{m\equiv3934\pmod{22993\cdot5749}}\pmod 2
\]
on the selected classes. A failure produces an odd number of positive original signs in the block. Infinitely many failures would imply infinitely many positive signs since the offsets are fixed. The converse need not hold.

The verifier also gives start classes requiring the all-zero residual word and the word supported only in the very first position. A violation can occur even if the total parity is right.

## A limitation on using overlaps

Let \(Z\) be the twelve points \(Q\) of \(J\) with \(F(1-x(Q))=0\). They form one Galois orbit. Indeed \(g(z)=z^3-30z^2-24z-1\) is irreducible by the rational root test and has a negative real root. A root is thus not a square in its cubic field, so \(F(t)=g(t^2)\) is irreducible. The norm of \((1-t)(1+t^2)\) in the sextic field is \(-3456\), so adjoining the y-coordinate doubles the degree. The sum of the orbit in the elliptic group is zero by negation.

The point \(P\) has orders 39 and 163 modulo 83 and 307, proving infinite order by injectivity on prime-to-residue-characteristic torsion. The points of \(Z\) are also nontorsion. Two reductions over 83 are \([12]P\) and \([16]P\), of orders 13 and 39. They both lift to points of \(Z\) because the roots are simple and the y-coordinates nonzero. If the conjugate points had a common finite order, its prime-to-83 part would be the same for these two reductions.

For any two different forms \(ar+i,br+j\) with positive integer slopes, the simultaneous geometric conditions \([a]X+[i]P=U\) and \([b]X+[j]P=V\) with \(U,V\in Z\) would give
\[
 [b]U-[a]V=[bi-aj]P.
\]
Summing over a Galois group of definition gives \(bi=aj\). Now \([b]U=[a]V\). Iterate a Galois automorphism taking \(U\) to \(V\) through its finite order \(e\) to get \([b^e-a^e]U=O\). Thus \(a=b\) and \(i=j\), a contradiction. The two inverse images are disjoint in characteristic zero. By properness, their closures can meet only over finitely many primes. Hence only a fixed finite set of primes can divide both sextics as \(r\) varies. This applies in particular to all pairs among the fifteen fixed translates above.

Outside that finite set and any further fixed list, every position has an odd-valuation prime for all sufficiently large starts. Otherwise the signed square classes of infinitely many values at that position would be supported on a fixed finite set. One class \(c\) would recur infinitely, producing infinitely many different rational points on the smooth projective model of \(c y^2=F(t)\). This curve has genus two, contradicting Faltings' theorem. Distinct positive indices give distinct parameters since \(P\) is nontorsion.

It follows that the fifteen square classes projected outside the fixed set have rank fifteen for all sufficiently large starts. This conclusion is ineffective. It rules out a universal square-product relation among the positions. The prime of odd valuation obtained this way can be ineligible. The argument gives no corresponding rank theorem for the eligible primes.

Reference for Faltings' theorem: Bjorn Poonen, [Introduction to rational points](https://math.mit.edu/~poonen/slides/rational.pdf), slide 11.
