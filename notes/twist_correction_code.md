# A binary quadratic code for the correction under twisting

Continues three_joint_corrections.md and uncorrected_controls_four_twists.md. Independent review pending. All code coordinates below index quadratic twists at a fixed orbit point. They do not index consecutive multiples of P.

## Two bits per prime

Fix either branch and an index n>=2. Write S for the set of primes dividing the stripped sextic and k=|S|. Write L(r)=W(E_i^(r))W(B^(br)) with b fixed. The previous local formula L(r)=A(r)Z(r) gives the following exact Boolean polynomial on normalized signs Z. For p in S set

    x_p = v_p(r) mod 2,
    (-1)^y_p = (r p^(-v_p(r)) / p),
    (-1)^e_p = (c/p).

Symbols on the right denote Legendre symbols on units. Then

    Z(r) = (-1)^Q(x,y),
    Q = sum_p (1+x_p)(1+e_p+y_p) over F_2.

For ordinary unnormalized L, restrict r to the subgroup H of positive rational square classes locally square at 2 and 3 and with even valuation at 11. Then A(r)=A(1), since the stripped positive numerator times denominator is 1 mod 4 and the CM control sign is constant on H. Thus L itself has bit Q plus a fixed constant. The uncorrected controls alone give a constant word on H.

Every vector in V_S=F_2^(2k) is attained on H. The sextic has no root mod 11 (direct enumeration). Prescribe r mod p^2 to be p^x_p times a unit of the specified character, and r=1 mod 264. Chinese remaindering gives a positive integer representative. The map from H to V_S is a surjective homomorphism. This works simultaneously for any finite union of such supports, with shared labels using the same bits.

The polar form is nondegenerate and alternating:

    B(u,v)=sum_p (u_xp v_yp + u_yp v_xp).

For all twists the four normalized signs at z,z+u,z+v,z+u+v multiply to (-1)^B(u,v). In particular u=c,v=d gives the earlier J_i because c is a unit at every p in S and v_p(d)=v_p(F_i) there. The A factors cancel on that rectangle by the local-square properties of d and multiplicativity of the stripped character and CM sign. This explains the period law as one specific evaluation of the polar form.

## Code and symmetry

For k>=1 let f=Q+constant. Take the binary linear span of the truth tables f(z+a) as a varies over V_S. It equals

    C_S = RM(1,2k) + <Q>.

Indeed the second differences include the constant 1 and first differences then give every linear form by nondegeneracy. Translation changes Q only by affine terms. Translating the inputs by fixed bits reduces Q to sum x_p y_p. Each pair gives character sum 2, hence the total character sum is 2^k. Adding any linear term is equivalent to a translation and a constant. Thus the weights outside RM(1,2k) are 2^(2k-1) +/- 2^(k-1). The nonconstant affine words have weight 2^(2k-1). The code parameters are

    [2^(2k), 2k+2, 2^(2k-1)-2^(k-1)].

Its coordinate permutation group is precisely the affine symplectic group V_S semidirect Sp(2k,2). Indeed the weight-half words span the affine subcode, so a coordinate permutation preserving C_S must be affine (apply it to the coordinate functions). Its linear part preserves B because it must carry Q to Q plus an affine form. Conversely these transformations preserve C_S. This is a symmetry group of the code. Translations alone generally change a given word. For k=2 the group has order 16*720=11520, not divisible by 11, excluding the Mathieu groups M11 and M12 as subgroups here.

## In what sense the group is infinite

Let S_infty be the union of all sextic prime supports along the orbit. The rational twist group H acts by translations on the family of truth tables, through its image in product_{p in S_infty} F_2^2. This image is countable, has full projection on every finite coordinate set by CRT, and is faithful after quotienting by the kernel of the coordinate map. Indeed a nonzero coordinate occurs on some support and gives a nonconstant first difference there. The closure is the full product in the product topology. As an abstract group the image is a countable direct sum of copies of Z/2 if S_infty is infinite.

In fact k is unbounded even on any fixed infinite arithmetic progression of either branch. If the union on such a progression were finite, the signed square classes of the sextic would belong to a finite set (include 2,3). Each fixed class gives a smooth genus-two model y^2=d D(t), D=t^6-30t^4-24t^2-1 squarefree. By Faltings there are only finitely many rational t per class, contrary to the infinitely many distinct x-coordinates. For the iteration choose a new p at some index and pass to a subprogression through that index modulo the order of P at p. Good reduction on the driver at p>=5 and the finite affine root ensure that divisibility persists. Repeat with a fresh prime on the smaller progression, retaining all earlier hits. This proves unbounded simultaneous support. See also geometric_squareclass_rank_intersections.md and https://arxiv.org/abs/2001.10276 for the finiteness theorem.

Abstractly the finite symplectic groups can be nested by adjoining new hyperbolic pairs and acting identically on those pairs. The resulting direct limit is an infinite symmetry model for this sequence of codes. No canonical action of that entire limit on the actual untwisted orbit word is claimed. In particular none of these conclusions proves aperiodicity of the single sequence n -> L_n(1).

## Exact test at 2P on the original branch

Here t=3/4, c=42, F=97543 in absolute value, with factors 23 and 4241. Use the anchor b=97543. Four twists 2185,97,173881,73 independently generate the local bits (x_23,y_23,x_4241,y_4241). Taking products according to binary strings in lexicographic order gives the observed correction bits

    0111100001110111.

scripts/verify_twist_correction_code.py computes 32 global root numbers using PARI via cypari2 and checks the truth table. The 16 translates span a [16,6,6] code with weight enumerator 1+16z^6+30z^8+16z^10+z^16. Enumerating all 64 codewords and all error masks of weight at most two gives 8768 distinct received words. This is coding-theoretic error correction on a full twist table. Its redundancy does not provide the input twist labels or recover an arbitrary individual orbit sign without data.
