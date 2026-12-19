# Four-coordinate transfer to the other branch through 9P

Follow-up to translated_anchor_four_vectors_through9.md. For the
nP branch write t=u/v in primitive coordinates. Define
q0=sqrt(v), r0=sqrt(v-u), h0=sqrt(u²+v²), b0=u+v.
On the samples below these are exact integers (and follow from the
established first-branch squareclasses). Then
2q0²=r0²+b0, 2h0²=r0⁴+b0².

Order the four coordinates as (r0,b0,q0,h0), dual to the
translated normalization. Translation by T=(0,0) sends
t to (t+1)/(t-1), so u'=-b0, v'=r0². Since primitive
u,v with square hypotenuse have opposite parities, u',v'
are coprime. Consequently q'=r0, r'=q0, h'=h0
in the translated coordinates v'=q'², v'-u'=2r'²,
u'²+v'²=2h'². The reduced tuple on the translated side is
    (a',l',q',h')=(q0/3,(r0²-q0²)/8,r0,h0).
This is an exact torsion-translation identity, not a claim
that the two families have the same root number.

| n | r0 | b0 | q0 | h0 | sign F |
|---:|---:|---:|---:|---:|---:|
|3|7|-31|3|41|-|
|4|31|-161|20|689|-|
|5|23|69409|187|49081|-|
|6|2239|917447|1722|3603685|-|
|7|39889|-1351283519|10951|1476087601|+|
|8|603521|1095624421759|854360|816413467841|-|
|9|27466831|1475839438907201|33393609|1172020019840081|-|

Computed by exact rational elliptic addition. The normalized
tame sextic absolute values and prime valuations were replayed
against complete data/factorizations.json; all listed primes occur
to exponent one (using the archived primalities). Hence E=T_corr=
E_ref=+1, with the same meaning as in the preceding note.
Original first-branch W and direct nodal companion V for n=3..9
in direct_nodal_companion_both_branches_through9.md are
W=(-,-,-,+,+,-,+), V=(-,+,+,-,+,+,+).
They are not the untwisted reflected signs. The nodal twist uses
the same input orbit coordinates, not the T-translated parameters.
No fresh primality proof, absolute root replay, independent review,
or infinite neutrality claim.
