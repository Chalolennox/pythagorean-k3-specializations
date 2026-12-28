# Prior work on field actions and the limit of direct Galois transfer

PR #93. AI-assisted with ChatGPT. Literature comparison and elementary obstruction, independent review pending. No priority claim.

## Two precedents

* De, Majumdar and Mondal, [Relative p-class groups and p-Selmer groups](https://arxiv.org/abs/2412.13022), [Theorem 2.3, p. 5](https://arxiv.org/pdf/2412.13022#page=5). For the quartic twists of the curve with equation $y^2=x^3-x$, take $p=3$ and twist parameter prime to 3. The character component in their relative class-group formula is measured over $\mathbb F_{p^2}=\mathbb F_9$. If that dimension is r, the ternary Selmer dimension is r or $r+1$, with the root number deciding between them. This is a precedent for a field action in an elliptic parity problem. Our [order kernel](quadratic_order_roots.md) is a different group. In particular the theorem takes the sign as input.
* Lemmermeyer, [Galois action on class groups](https://arxiv.org/abs/math/0205336), especially the [norm computation in the proof of Proposition 17, p. 8](https://arxiv.org/pdf/math/0205336#page=8) and the discussion of odd primes preceding Section 4.3. Proposition 17 itself concerns 2-classes. The following short deduction spells out the application of the norm identity to 3-torsion.

Let $L/F$ be cyclic quartic, with generator $\sigma$ and quadratic intermediate field K. On $V=\ker(\mathrm{Cl}(L)\to\mathrm{Cl}(K))[3]$, using the ideal norm as the map, extending the norm back to L gives
$$
(1+\sigma^2)c=0.
$$
Thus $\sigma^2=-I$ on V. The action of $\mathbb F_3[z]$ sending z to $\sigma$ factors through $\mathbb F_3[z]/(z^2+1)=\mathbb F_9$. Here an arithmetic automorphism proves even dimension before any basis is paired.

## Why direct equivariant transfer fails

In our setting $X_n=K_n[3]$ is a kernel for two orders **inside the same imaginary quadratic field**. Its natural field automorphisms have order dividing two. For any $\mathbb F_3$-linear map intertwining $\sigma$ on V with an operator $\tau$ induced by such a field automorphism on $X_n$, we have
$$
-f=f\sigma^2=\tau^2 f=f.
$$
Consequently $f=0$ in characteristic three. The same argument applies in the opposite direction. Moreover an imaginary quadratic field cannot be the quadratic intermediate field of a cyclic quartic extension of $\mathbb Q$. Complex conjugation would be the unique involution in that quartic group, fixing the intermediate field pointwise.

There is also a purely group-theoretic check at $7P$. In a cyclic quartic relative norm kernel the rotation acts on the entire 3-primary part by the same norm identity. The [two-order computation](order_pair_rotation.md) gives $C_3\oplus C_9$ at $7P$. Its characteristic subgroup of triples has order 3 and admits no square root of negation. Thus at this index the full 3-primary group cannot be such a relative norm kernel, although its subgroup killed by 3 has a rotation.

These restrictions concern direct equivariance or a full 3-primary identification. They leave open actions on the 3-torsion alone that mix prime coordinates. The [horizontal maps](horizontal_vectors.md) use chosen order readings to perform such mixing and have no established interpretation as quartic Galois actions.
