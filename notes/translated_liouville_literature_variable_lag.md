# Literature route to corrected Liouville sign changes: fixed versus varying lag

2026-12-19. AI-derived; independent review pending. Companion to
translated_corrected_liouville_fixed_lag_squareclass_escape.md. The exact
carrier on m=864k+3 is M_k=N_k B_k, N_k=|F_m|/54 and B_k the product of
eligible primes p>=5 of positive even N_k valuation. W_k=lambda(M_k).

## Literature and applicability

* G. Hajdu and L. Hajdu, On the Liouville function on rational polynomial
  values, Theorem 2.4:
  https://math.unideb.hu/sites/default/files/inline-files/racliou_revised.pdf
  For a separable cubic f, positive-rank twists f(x)=a_i y^2 with
  lambda(a_1 a_2)=-1 provide the two Liouville signs on dense rational
  sets. This constructive method motivates looking for a squareclass
  identity which reverses a sign while preserving the elliptic orbit.
* J. Teravainen, On the Liouville function at polynomial arguments,
  https://arxiv.org/abs/2010.07924 : sign changes for products of linear
  factors, reducible cubics, products of certain quadratics and a
  density-one set of polynomials. No theorem here for our fixed
  sextic evaluated on a thin elliptic orbit.
* H. A. Helfgott, The parity problem for irreducible cubic forms,
  https://arxiv.org/abs/math/0501177 : parity cancellation on binary
  cubic forms. F_m=g(u_m^2,v_m^2), with
  g(A,B)=A^3-30A^2B-24AB^2-B^3, so this is a particularly close
  polynomial, but the theorem does not allow restriction to the
  pair-of-squares locus, let alone our elliptic suborbit.
* T. Tao, The logarithmically averaged Chowla and Elliott conjectures
  for two-point correlations, https://arxiv.org/abs/1509.05422 :
  affine linear arguments, not the exponentially growing orbit inputs.
* S. Bhakta et al., The elliptic sieve and Brauer groups,
  DOI 10.1112/plms.12520: detects norm and Brauer obstructions at
  primes. Existence of obstructing primes is not their parity.
* S. Bhakta, Perfect powers in the product of denominators of elliptic
  curves (2026 preprint), https://arxiv.org/abs/2606.00466 : closely
  related to controlling products and power obstructions, including
  multiple indices. Perfect-power scarcity does not distinguish
  even and odd counts of odd-valuation primes.

## Additional unconditional fixed-block obstruction

Let A={a_1,...,a_r} be any nonempty finite set of DISTINCT integer
offsets (k sufficiently large). Then for any finite set C of rational
squareclasses, only finitely many k satisfy
    [prod_{a in A} M_(k+a)] in C.

Proof. Write Q=(864k+3)P+T. The 12 simple zeros of D(t(Q)) on J form a
single Galois orbit, as established in the preceding fixed-lag note.
For distinct a,b their translated zero sets are disjoint: an
intersection would make the Galois-transitive sets equal, contrary
to translation by the infinite-order point 864(a-b)P. Taking the
finite union of pairwise bad primes and {2,3}, at every other prime
at most one N_(k+a) has positive valuation. Odd valuation of that
factor persists in M_(k+a), since B uses only positive even valuations
and the other endpoints cannot contribute the prime. Thus bounded
squareclass support for the corrected product implies bounded
squareclass support for the raw product.

For each fixed nonzero rational d the smooth projective normalization
of
    y^2 = d prod_{a in A} D(t(Q+864aP))
is a double cover of J with 12r simple branch points and no ramified
poles. Riemann-Hurwitz gives genus 1+6r. It has finitely many rational
points by Faltings. The denominators v^6 are squares, the normalization
54^r contributes only a fixed squareclass, and absolute values require
at most a further factor -1. Hence a finite set of raw squareclasses
gives only finitely many k. Q is injective in k. QED.

In particular an infinite fixed-block squareclass identity with a
constant odd-Liouville right hand side is impossible; the Hajdu twist
construction cannot simply be imported with fixed shifts. This does
NOT show that the corrected product's Liouville sign changes, since
infinitely many different squareclasses may all have even prime parity.

## Variable-lag sufficient target

For a hypothetical eventual period q>=1, all products of an even
number of M_k with indices beyond the cutoff in a single congruence
class mod q must have Liouville +1. More generally this is true for
any finite collection of indices having even multiplicity in each
residue class mod q. A multiplicative identity
    prod_i M_(k_i) = d z^2,  lambda(d)=-1,
with such balanced residue multiplicities and arbitrarily large minimum
k_i, would contradict that period. The offsets may vary and d may vary
among odd-Liouville classes. Equivalently the span over F_2 of the
squareclass vectors [M_k M_l], k,l beyond the cutoff and k=l mod q,
must lie in ker(lambda) under periodicity. Exhibiting a prime class
in that span would suffice, without requiring any single product to
be prime. This is a sufficient certificate, not an established
existence theorem. The same criterion for q=1 would force both signs
infinitely often, which is enough for the rank-sign objective.

No literature theorem found here solves corrected Liouville parity on
the actual elliptic orbit. The proof above extends squareclass escape
to arbitrary fixed blocks; the variable-lag criterion identifies a
different approach rather than claiming a solution. No new numerical
factorization or CI.
