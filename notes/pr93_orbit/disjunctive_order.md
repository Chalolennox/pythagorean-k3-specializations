# Disjunctive order certificates: exact 10P kernel without tail estimation

PR #93. AI-assisted with ChatGPT. Proof given, independent human review pending. [Standalone verifier](../../code/verify/pr93_orbit/verify_disjunctive_order.py), standard library only. The certificate is constructed using the previously owner-supplied factorization, but verifies semiprimality and the kernel dimension without either large prime divisor as an input. Generation from an unknown cofactor and positive-root-number infinitude remain open.

## 1. Why a common very large order is too restrictive

Let Q be the actual 94-digit cofactor at 10P, as in [the completed factorization](ten_full_transfer.md). An order argument can rule out small prime factors, hence bound their total number with no distribution assumption. For a norm-one torus of any nonzero quadratic discriminant at the two factors p,q of Q, a uniform local order must divide one of gcd(p+/-1,q+/-1). In the order (--),(-+),(+-),(++), these gcds are 2,2,20,6 at 10P. Consequently no common torus order can exceed the cube root of Q. This obstructs a naive uniform-order proof, not a certificate using different local orders.

## 2. Disjunctive order lemma

Let N>1 be odd, gcd(N,6)=1, and let alpha=7+4 sqrt(3) in the quadratic algebra mod N, of norm one. Denote by V_k the Lucas sequence with V_0=2, V_1=14, V_(k+1)=14V_k-V_(k-1). Thus V_k=alpha^k+alpha^(-k).

Take an integer M>0 with V_M=2 mod N, and two disjoint nonempty sets R,S of distinct certified primes, whose full product divides M. Assume

$$
\boxed{\gcd(V_{M/(rs)}-2,N)=1 \quad (r\in R,s\in S).}
$$

For every prime l dividing N, the reduction of the quadratic algebra is etale, and the order o_l of alpha divides l-(3/l), by the split or nonsplit norm-one group description. In the product of fields or the quadratic field, V_k=2 means (alpha^k-1)^2=0, hence alpha^k=1. Thus o_l divides M. If neither L1=prod(R) nor L2=prod(S) divides o_l, choose a prime r in R absent from o_l and a prime s in S absent from o_l. As r,s are distinct, o_l divides M/(rs). This contradicts the gcd check. We have proved the pointwise exact disjunction

$$L_1\mid o_l\quad\text{or}\quad L_2\mid o_l.$$

In particular every prime divisor of N satisfies l>=min(L1,L2)-1. It is not necessary to factor M or to assume any given number of factors of N. The full matrix of gcd checks is a certificate of the disjunction. A single shared prime-order certificate would miss this case because neither block need divide the order at all prime divisors.

For any integer k>=1, if min(L1,L2)>floor(N^(1/(k+1)))+1, then every l>N^(1/(k+1)), and Omega(N)<=k, counting multiplicity. In particular a composite N=3 mod 4 satisfies **exactly two distinct prime factors** under the k=2 bound. The compositeness check may be an ordinary Fermat witness. Neither a tail-density estimate nor a probabilistic smoothness argument is needed. This is a sufficient certificate, not a general polynomial-time method of finding M.

More generally one can use any number of disjoint prime blocks and test exponents dropping one prime from each block. The identical argument ensures that the order at each l contains at least one full block. There is a second, potentially larger certificate: if M is fully factored, test gcd(V_d-2,N)=1 for every maximal divisor d of M not exceeding floor(N^(1/(k+1)))+1. Every possible too-small order divides one of these d. The disjunctive form avoids full factorization of M and can use far fewer tests.

## 3. Actual 10P certificate

The cofactor is

    Q = 2149588324331168952381234383582830746151739813353825687411724950397481307158392891625584263399

Use the following single annihilator exponent and blocks:

    M = 1074794162165584476190617191791415373073566457793007714978560147862425818585525448097540011598
    R = (23718004519200181, 2013703441, 2004414497)
    S = (34763101430977921189, 149734841, 101549317)

The products are

$$
L_1=95732895539728335276202066350736037,\qquad
L_2=528589324930839503543272977981366833.
$$

The verifier checks the six prime certificates (trial division or recursive Pocklington), M divisibility, V_M=2 mod Q, and all nine gcds in the lemma, each equal to 1. A base-2 Fermat witness proves Q composite. The exact cube-root floor is 12905804979730972630468360561689, strictly below both L_i-1. Thus every prime divisor is at least 95732895539728335276202066350736036 and Q has at most two prime factors counting multiplicity. Since Q=3 mod 4, its two prime factors are distinct.

Construction disclosure: M=lcm(p-1,q+1) was chosen using the two supplied factors, with (3/p)=+1 and (3/q)=-1. Indeed 3 is a genuine companion-transfer prime at this index (see [conditional Jacobi transfer](ten_jacobi_transfer.md)). R divides p-1 and S divides q+1. Alpha is also an explicit quadratic unit of the corresponding torus. The numerical M is potentially factor-revealing; it is not a secret-preserving certificate and no efficient factorization-free construction of it is claimed. The verifier has only the literal N- and exponent-certificate inputs, no p,q or primality assumptions about them. In particular it constructs neither individual cofactor prime nor the group-order decomposition M=lcm(p-1,q+1).

The factorization was used to find the certificate, not to validate it. The nine gcds returned 1 and the standalone script ran in approximately 0.4 s in the local standard-library Python environment. No full CI claim.

## 4. Exact kernel and parity

The verifier derives t_10 from the rational driver and computes D and N. The three known primes of N/Q have reflected symbols (-1,-1,+1). The Jacobi symbol (-D/Q)=-1 gives exactly one reflected eligible prime from Q now that its two-distinct-prime structure is proved. No repeated depth occurs. Hence the complete transfer kernel has dimension two, and G_10=+1 because N=1 mod 4. By [the uncorrected product identity](uncorrected_cubics.md),

$$ \dim\ker\pi_{10}=2,\qquad C_{10}=W_{10}=G_{10}=+1.$$

This is an exact, pointwise verification of whole F9 descent. Combined with the earlier conditional Jacobi matrix theorem, it supplies a compatible rotation (existence), not the individual hidden CRT root values. The original hidden dimension may be 0 or 2 from (D/Q)=+1 without separately evaluating the hidden transfer image; the full factorization remains the proof that it is 2 and X_10 has exactly 81 elements.

## 5. Remaining arithmetic problem

To avoid tail estimation on the infinite orbit, an independent construction of suitable annihilator exponents M_n for unresolved Q_n would give an exact finite certificate whenever the block-size inequality holds. The exponent at 10P does not produce a recurrence for these exponents. A fixed small order or the previously constructed F9 rotation alone does not meet this height-dependent bound. The known order identities on the orbit are not claimed to annihilate alpha modulo Q_n. In particular neither a semiprime hypothesis on infinitely many Q_n nor a claim of positive signs infinitely often is warranted.

Run:

    python code/verify/pr93_orbit/verify_disjunctive_order.py

The certificate offers an exact alternative to distributional tail estimates and to the requirement of one identical large local point order. It does not replace the open task of finding such certificates without already having the factors.
