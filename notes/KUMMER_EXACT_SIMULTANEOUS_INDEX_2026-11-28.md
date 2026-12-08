# Exact simultaneous Kummer index
Proof given, human review pending. Conditional on the previously archived input certificates, including the owner second-coupling run. No claim on Problem H.

Let T=T_2 J, Lambda'=Z_2 e1+2 Z_2 e2, m the augmentation maximal ideal including 2. Use Addenda 19–22, the exact P marginal and disjointness certificates. H** is H* with sum z_i in Lambda', z_i=(y_i-x_i)/2. Coordinates r=x3-x1-x2 and s=z3-z1-z2 give H** = 4Lambda' ⊕ Lambda'^2 ⊕ 2T ⊕ T^2 ⊕ Lambda'. Since mT=Lambda', mLambda'=2T, its minimal generator quotient has dimension seven, not six.

The seven characters over L_inf are c1,c2,z1,z2, r=delta_0(D), s=delta_i(V), p=delta_i(S), where delta_a is the usual x-a descent character, 2D=U3-U1-U2, 2W_j=partner difference, V=W3-W1-W2, 4S=P. Here delta_i means x-1-i. All torsion corrections vanish over L_inf. The four lower characters are jointly independent by Proposition 9 and the second coupling certificate. p is nonzero by the exact P marginal. The lower characters form two copies of the two-dimensional S3 module with triple sum zero.

A single sign flip of a partner changes W_j by plus or minus that point up to 2-torsion, so (sigma-1)s=c_j. It fixes all four lower characters (delta_0(U)=0), r (D changes by a representative up to torsion), and p (choose lift fixing the P tower, using disjointness). Thus any relation has zero s coefficient.

The signed group has order 1536 and sign kernel 64, hence x-action order 24. Its action on reflection pairs is S3, so the kernel has order 4 and is an S3-invariant plane in F2^3 of partner exchanges. The unique such plane is the even-weight plane. Thus there is a double exchange of pairs 1,2, with signs adjusted by the independent sign flips. It changes D by -W1-W2 up to torsion, so (tau-1)r=z1+z2=z3 nonzero. It fixes lower characters and p. Hence the r coefficient is zero.

Finally the lower four-dimensional space has no S3 invariants (each summand is the quotient of the permutation module by the constant line). p is invariant and nonzero, hence independent. All seven characters are independent. Nakayama gives H=H** and index 2^5 * 2^9 * 2 * 2 = 65536.

Review dependencies: verify field inclusion for the second coupling certificate, Proposition 9 finite rank certificate, the exact P marginal, and identification of each character with its minimal generator quotient. The argument is symbolic; the accompanying finite algebra replay checks the invariant plane and relation elimination, not the arithmetic input certificates. No independent Magma replay claimed.
