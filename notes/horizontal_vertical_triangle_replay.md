# Horizontal and vertical triangle replay (corrected)

The previous version incorrectly labeled the first-branch **zero-twist**
root numbers in notes/data/pr93_zero_twist_both_branches_9_output.txt
as original W. That archive is correct for its twist; it is not an
original-curve root-number table. All finite W-derived triangle and
companion claims below are recomputed, superseding the earlier table.

Original W from the canonical F.28 local formula and archived factors
(data/factorizations.json), agreeing with the paper's F.31 table:
n=2,...,9: -,-,-,-,+,+,-,+.

Use the same finite vertical relative signs R as in the original replay:
R=(-1)^(n+1) sign(d), d=(144-6B/A)^3+4A(144-6B/A)-8B,
with the previously recorded exceptional corrections absent at these indices.
The resulting R values are -,+,-,-,-,+,-,+. V=W R is transfer-derived,
not independently factored. Thus V=+,-,+,+,-,+,+,+.

For triangles starting n=2,...,7, ordered edges are
(n,n+1),(n+1,n+2),(n,n+2). Each tuple is
(J, original pair W_iW_j, relative pair R_iR_j, companion pair V_iV_j).
Zero J is a nonunit character, not a compatibility sign.

| n | 1st edge | 2nd edge | 3rd edge |
|---|---|---|---|
|2|(1,1,-1,-1)|(1,1,-1,-1)|(1,1,1,1)|
|3|(1,1,-1,-1)|(-1,1,1,1)|(1,1,-1,-1)|
|4|(-1,1,1,1)|(-1,-1,1,-1)|(-1,-1,1,-1)|
|5|(-1,-1,1,-1)|(1,1,-1,-1)|(-1,-1,-1,1)|
|6|(1,1,-1,-1)|(1,-1,-1,1)|(1,-1,1,-1)|
|7|(1,-1,-1,1)|(0,-1,-1,1)|(-1,1,1,1)|

In particular the earlier claim of an all-equal companion triangle
at n=5 is withdrawn; exactly one mixed vertical edge there has
positive companion product. At n=7 all three companion signs are
positive, but the second edge has J=0 and cannot be counted as a
unit horizontal compatibility edge.

The exact combinatorial criterion is unaffected: on a mixed
vertical triangle, if both mixed edges have negative companion
products then the same-vertical edge has positive companion product.
Thus merely forcing some positive companion edge is insufficient.
Need a positive edge on the mixed cut, equivalently the companion
singleton sign equals at least one of the other two. No recurrence
or new independent computation of companion root signs follows.

Reproduction: python scripts/verify_horizontal_original_sign_replay.py.
Executed locally; as in the original paper, the factor products and
probable primalities are checked, not all independently proven prime.
Independent review and CI pending.
