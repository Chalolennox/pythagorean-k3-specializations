# A factorization-free conditional inverse transfer at 10P

**Pointwise update:** The owner supplied the remaining factorization and [the full 10P transfer is now certified](ten_full_transfer.md). The formerly unresolved signs and matrix at this index are settled; this note is retained as the historical conditional argument.

PR #93. AI-assisted with ChatGPT. Proof and exact [integer verifier](../../code/verify/pr93_orbit/verify_ten_jacobi_transfer.py) supplied; independent human review pending. The new matrix certificate is conditional on the two-prime case for the unresolved cofactor. It does **not** prove that case, or Problem H.

Use the [10P projection](ten_projection.md) with original target X, known eligible primes p0=547, p1=12323894684537 (inert and split respectively), ineligible prime 2557, and unresolved 94-digit composite Q. Then
$$
(D/Q)=1,\qquad Q=3\bmod4.
$$
The [reflected companion](reflected_companion.md) at s=-t has ordinary fixed space Z(s), and its anti-invariant space is isomorphic to X by the exact scaling with ih. The twist is a unit square at the sextic support.

## Genuine source directions

Direct rational arithmetic gives the following valuations of the reflected twist d(s):
$$
v_3(d)=3,\qquad v_7(d)=-3,\qquad v_{1367}(d)=1.
$$
All three primes are disjoint from N and are 3 modulo 4. Thus they give actual distinct transfer directions in Z(s). The shared sextic direction at p1 is also present in Z(s). On the four-dimensional source space S spanned by (shared p1, 7, 3, 1367), define a *fixed* rotation by the quarter-turn J0 on each successive pair. This construction makes no parity assumption about X, or about the rest of Z(s), and does not assert a rotation on the whole of Z(s).

Map the first pair to the known original plane X_S, using the shared coordinate and the negative-valuation pole column at 7, and project the latter to the known two targets. With rows (p1,p0) and columns (shared p1,7) the matrix is
$$
 K=\begin{pmatrix}1&1\\0&1\end{pmatrix},
$$
since (p0/7)=(p1/7)=1. This is invertible. Map the second pair, at 3 and 1367, by the positive-valuation Legendre columns, projected to the original Q-supported space X_Q. Because Q is coprime to the three known primes, the projection onto X_Q is exact by CRT. The two planes of S have disjoint target summands. All maps are defined on signed ternary labels as in the reflected companion note.

## Hidden matrix certificate

Exact Jacobi computations give
$$
 (3/Q)=-1,\qquad(1367/Q)=+1,\qquad(4101/Q)=-1.
$$
Assume Q=ell*m with distinct primes ell,m. By (D/Q)=1 either both are eligible or neither is. If neither is, X_Q=0. The source plane at (3,1367) maps to zero and is the kernel. If both are eligible, the unknown target plane has matrix
$$
 C=\begin{pmatrix}(3/\ell)&(1367/\ell)\\
                 (3/m)&(1367/m)\end{pmatrix}.
$$
The first column has opposite signs and the second column equal signs, by Jacobi multiplicativity. Hence
$$
 CC^t=2I=-I\pmod3,\qquad C^{-1}=-C^t.
$$
This is an explicit inverse-reciprocity matrix certificate **without knowing either hidden prime**. The reverse matrix here is the signed transpose; ordinary quadratic reciprocity supplies the appropriate signs (one target is inert and the other split because Q=3 mod 4). No claim is made that the unadjusted reverse Legendre matrix is its inverse.

In the eligible case the unknown-plane action is CJ0 C^{-1}; in the empty case it is the trivial action. On X_S use KJ0 K^{-1}. In either case the same predetermined action on S descends through the surjective map L:S -> X. In the eligible case L is an isomorphism (81 solutions), and in the empty case L is a quotient with a nine-element field-linear kernel (nine target solutions). By the exact reflected companion isomorphism, this constructs a conditional rotation on **all** its anti-invariant roots, not merely on a selected image. If desired, since G_10=+1, one may extend the resulting original rotation to the whole uncorrected original preserving its eigenspaces.

The verifier checks the arithmetic and exhausts the four allowed hidden matrices. The certificate proves the transfer rank and compatibility without factoring Q; writing the individual hidden root residues or evaluating the matrix entries would still require their local coordinates.

## Boundary of the proof

If every prime divisor of Q has more than 30 digits, there can be two or three factors counted with multiplicity. If every prime exceeds floor(cuberoot(Q))=12905804979730972630468360561689, then there are exactly two; they are distinct because Q=3 mod 4. For three distinct divisors, (D/Q)=1 gives an odd hidden eligible dimension, so the whole target action is impossible. A repeated prime in the three-factor case also needs separate treatment. This certificate does not establish a bound on the least prime divisor, squarefreeness, or the semiprime hypothesis itself.

The whole anti-invariant rotation is equivalent to original parity, not implied by an isomorphism alone. The point of the conditional certificate is that it independently constructs a field-linear transfer from four **known companion directions** and its exact inverse on a potentially unidentified target pair, instead of choosing an arbitrary rotation on the already presumed even target.
