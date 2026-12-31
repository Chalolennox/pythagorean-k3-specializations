# Actual empty sextic symmetric-difference samples

For primitive t=u/v, define the distinct eligible prime support
\(A=\{p\ge5:p\mid F,\ \chi_p(2uv(v^2-u^2))=1\}\) and inert
odd-depth support \(I=\{p\ge5:p\equiv3\bmod4,\ v_p(F)\text{ odd}\}\).
The square denominator relating this eligibility character to
\(2t(1-t^2)\) has fourth power, hence no effect.
The symmetric difference is empty iff A=I as sets, stronger than
the parity correction \((-1)^{|A\triangle I|}=+1\).

Replayed all 19 complete entries of data/factorizations.json using
exact projective duplication/addition, reconstruction of primitive
u/v, exact F and valuation extraction, and Euler criterion at each
archived prime. The part prime to 6 of |F| matched the archived N
in every row. Archived primalities assumed.

Exactly two complete archived examples have empty symmetric difference,
both on the translated branch:
- \(2P+T\), t=-7: A=I={823}.
- \(5P+T\), t=-69409/529:
  A=I={32079199,21478240030528002427}.

The other 17 complete entries have nonempty symmetric difference.
At the anchor \(3P+T\), A is empty and I={23,83}, so the parity
correction is +1 but the symmetric difference is NOT empty.

Neither of the two exact empty examples lies in the selected middle
progression m=864k+3. The identity \(W=C_Og_F\) with
\(C_O=(-1)^{|A\triangle I|}\) was established on that progression,
not asserted on all translated residues without their wild factors.
On that progression, an empty symmetric difference implies W=g_F;
infinitely many empty differences on the positive-sextic arc would
prove the desired positive sign infinitude. Neither existence on that
specific progression nor infinite occurrence of empty differences
has been established. No extrapolation from the finite archive.
