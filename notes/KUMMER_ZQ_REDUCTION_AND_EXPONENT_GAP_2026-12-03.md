# Attacking Z_q directly: reductions, the exact exponent gap, and why no bound follows from known tools

AI-authored (Claude, a language model), 3 December 2026. No human review. This note proves two small reductions and records a negative result: **no bound for Z_q below the trivial one is obtained.** It proves nothing about (M_log), (M), support tightness, S2 or Problem H. No change to PR83. Continues `KUMMER_PRIME_SIDE_DECOMPOSITION_PROOFS_2026-12-03.md` (Proposition 3: Z_q is the only part of (M_log) not controlled by S(q), F2) and my `KUMMER_ODD_WINDOW_ATTEMPT_2026-11-28.md` (same obstruction, P alone).

## 1. What Z_q is, in elementary terms

Z_q is the sum of log p over incidences (p,U), p in (X,2X] of degree one in F, with q | N_p, cyclic q-primary part, and P, U both in qJ(F_p). In a group G with cyclic q-part, an element R lies in qG iff its order divides N_p/q. So

(Z) Z_q-incidence <=> q | N_p, ord(P) | N_p/q, ord(U) | N_p/q.

Let H_p = <P,U> in J(F_p) and R_p = N_p/|H_p| its index. (Z) implies q | R_p, so |H_p| <= N_p/q <= 3X/q.

**Reduction 1 (P alone suffices).** Z_q <= S_{P,q} := sum of log p over p with q | N_p/ord(P) (same for U). So any bound for the P-only quantity bounds Z_q. In particular the following, which does not involve U at all, would close the whole window X^(1/4) < q < sqrt X at the level of unweighted support counts:

(P3/4) #{p in (X,2X] : ord(P mod p) <= 3 X^(3/4)} = o(X/log X).

Proof: if q | N_p/ord(P) with q > X^(1/4)... then ord(P) <= N_p/q < 3X^(3/4). QED. (A weighted statement would need more; I make no claim about weights.)

## 2. The exact exponent gap (both points, and one point)

Unconditional counting of primes with small subgroup, by the height argument:

**Proposition A (rank two).** #{p in (X,2X] : |H_p| <= T} << T^2/log X.
Proof. The relation lattice Lambda = {(a,b) : aP + bU = O mod p} has index |H_p| in Z^2, so Minkowski gives a nonzero (a,b) in Lambda with a^2 + b^2 << T. There are O(T) such pairs. Since P, U are independent in J(F), each aP + bU is a nonzero point of naive height O(T), and the number of primes above X at which a nonzero point of height h reduces to O is O(h/log X). Multiply. QED

**Proposition B (rank one).** #{p in (X,2X] : ord(P mod p) <= T} << T^3/log X. (For each d <= T the point [d]P has height O(d^2); sum over d.)

Needed versus available for the window q in (Q,2Q], Q = X^theta, 1/4 < theta < 1/2, T = 3X/Q = 3X^(1-theta):

| statement | available | needed |
|---|---|---|
| both points: |H_p| <= X^(1-theta) | o(pi(X)) iff 2(1-theta) < 1, i.e. theta > 1/2 | theta > 1/4 |
| P alone: ord(P) <= X^(1-theta) | o(pi(X)) iff 3(1-theta) < 1, i.e. theta > 2/3 | theta > 1/4 |

So Proposition A is exactly the owner's "q > sqrt X (log X)^delta closed unconditionally", and P alone only reaches q > X^(2/3). The unproved range is theta in (1/4, 1/2) for the pair and (1/4, 2/3) for P alone, a gap of exponent 1/4 in the T-exponent: one would need #{p : |H_p| <= X^(3/4)} = o(pi(X)) where the elementary bound is X^(3/2)/log X.

## 3. Known results do not close it (as far as I could find)

- Elliptic analogues of Erdos-Murty/Pappalardi give almost-all lower bounds |Gamma_p| >= p^(r/(r+2)+eps(p)) for a rank-r subgroup (Akbary-Murty; I read the abstract, stated there for CM). For r = 2 this is p^(1/2), i.e. Proposition A again; for r = 1 it is p^(1/3) = Proposition B again.
- The p/f(p) results (Gupta-Murty for CM; Akbary-Ghioca for non-CM under GRH) need rank r above a threshold (about 18, lower with extra hypotheses, as recorded in the 28 Nov note); J has rank 1 over Q and our pair has rank 2. Duke's almost-all large exponent (under GRH) concerns the exponent of J(F_p), not the order of the given point P.
- Chebotarev routes: GRH in the Kummer field of degree about q^8 (class function of dimension at most q^2) reaches q <= X^(1/4)/polylog (owner's range, consistent with Addendum 54 item 3); beyond that the error exceeds the density q^-3 of the Z event by a factor growing like q^2/X^(1/2).

I did not find a published bound of the needed strength. I do not claim that none exists.

## 4. What I tried, with the reason each fails (so nobody repeats it)

1. Use both relations of the lattice (two independent short vectors): gives det Delta with Delta P = Delta U = O, |Delta| << X/q; primes counted by sum_Delta Delta^2 h/log X >> (X/q)^3/log X, worse than Proposition A.
2. Use q | N_p together with Hasse: for each (q,m) with N_p = qm, the primes lie in an interval of length 4 sqrt X; this controls the number of pairs (q,p) with q | N_p (about X/log X in all) but says nothing about P, U being in qJ.
3. Use the congruence p = a_p - 1 mod q coming from the Frobenius eigenvalues {1,p}: this is exactly the congruence the 3 Dec trace/embedding-degree sieves exploit, and it only restricts small traces or small embedding degree, not the Kummer condition. The Kummer condition on P is one F_q-linear condition on the class of Frob(D) - D in J[q]/(Frob-1)J[q] (proved algebra, not a congruence on p): no Hooley-type congruence forces q | p-1.
4. Positivity/Selberg-type majorants using F_q >= 1[q | R_p] (Lemma 2): reduces to the same class-function sum, whose pointwise-GRH error is the X^(1/4) barrier.

## 5. Status

Proved: Reduction 1, Propositions A and B (standard height arguments, written out; the claim about the number of primes dividing a nonzero point's denominator is the usual Silverman-style bound, not re-derived here), the exponent table. Not proved: any bound on Z_q better than Z_q <= S_q << X/q (and that first-moment bound itself is not proved); (P3/4); anything about weights. The directly useful target is (P3/4) or its two-point analogue #{p : |H_p| <= X^(3/4)} = o(pi(X)); I have no route to either.
