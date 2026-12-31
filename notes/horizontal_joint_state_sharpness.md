# Joint states of horizontal gaps one and two: exact concentration and two-state obstruction

Continues horizontal_strip_sharp_optimum.md. Investigates the question whether
both gaps being individually mixed forces genuine joint independence.
All results are independent of any eventual sign assumption.

## Joint domain and triangle constraint

Use Z_n=(S_1(n),S_2(n)), with S_h(n)=W_n W_(n+h) J_h(n). Define the joint
domain U by usability of both edges at n. It is identical for original and
reciprocal-normalized characters: the recovered gap-two edges at the small
prime residues r-2 have unusable gap-one edges, and the nonzero character
values agree. The joint domain requires n not in {1,8} mod10 or {1,1027}
mod1029 (exclude both sets), and n not in {1,r-3} for r=163,3872025.
All these are the previously established finite masks.

For n,n+1 in U the exact triangle constraint is

    S_1(n) S_2(n) S_1(n+1) = R_n = J_1(n) J_2(n) J_1(n+1).

These are ALL constraints on joint states from node sign cancellation. Retain
only the two horizontal edges at each joint start. The cycle basis from
horizontal_strip_sharp_optimum.md now contains only triangles at adjacent
joint starts: any interval between nonconsecutive retained rungs has a
deleted rail. Thus any assignment of the two signs at every joint start
satisfying the triangle equations is realizable by node signs, by spanning
forest propagation. Nonjoint edges have no prescribed state and acquire
their actual signs under the same assignment.

## Sharp concentration of one named joint state

Fix c=(a,b) in {+1,-1}^2. If Z_n=Z_(n+1)=c, then necessarily R_n=b.
Construct the conflict graph on U with an edge n--(n+1) iff both starts
are joint and R_n != b. Every such edge has at least one endpoint not in
state c. Therefore the number of starts differing from c is at least the
minimum vertex cover of this path subgraph. A run of k conflict edges
requires ceil(k/2) covered vertices.

Conversely, use a minimum vertex cover and prescribe state c at all other
joint starts. Prescribe both edges at these starts (and no other edges);
their prescribed products have consistent triangle signs, since no two
uncovered starts are adjacent along a conflict edge. These are all cycles
of this smaller graph. Thus there exists a simultaneous assignment of node
signs giving c at all uncovered starts. No more starts can have c, by the
lower bound. This proves exact sharpness on any finite strip. The same
construction works on the infinite graph using the finite components of
the conflict graph.

Let D_j(b) be the density per orbit index of windows of j consecutive
conflict edges (j+1 joint starts all present, each R opposite b). The
maximum number of consecutive joint starts is six, from the p=23 rung
mask (allowed consecutive residues 2,...,7 or 9,0). Hence the exact
minimum disagreement density against state (a,b) is

    M(b) = D_1(b)-D_2(b)+D_3(b)-D_4(b)+D_5(b).

This is the same vertex-cover/path identity as in the prior strip but
now counts JOINT STARTS, not mismatch edges.

## Arithmetic evaluation by CRT and exact angular sectors

Joint start density Q=48779231059/61851727350 = 0.7886478381270301...
The exact finite orbit calculations and angular factors are reused.
For a j-edge conflict window, scan small-prime rung masks at n,...,n+j
and finite triangle sign bits at n,...,n+j-1. At each large prime scan
j+1 contiguous rail starts, including the terminal rail n+j to ensure
the last joint start is present, and sum out the sign of that terminal
rail. The existing C++ scanner with d-tuple all ones of length j+1 can
be reused even when that tuple cannot itself occur as selected faces:
the scanner computes only the large-prime masks, independent of the
small-prime conditions. Combine via exact CRT with the shared mod15
bin. The real sign vector is the j successive H(q+k alpha), using
certified affine angular intervals as before. D_j(b) is the all-opposite
mask relative to b. The output contains exact rational-affine values.

| j | D_j(+) | D_j(-) |
|---|---:|---:|
|1|0.291500230348|0.291500215974|
|2|0.095757254907|0.095757250729|
|3|0.035416907581|0.035416791878|
|4|0.011717986024|0.011717979722|
|5|0.002907644073|0.002907600973|

M(+) = 0.222349541070887...;
M(-) = (96268895090 - 100774 alpha - 131464 beta)/432962091450
     = 0.222349378373619... .
Certified 0.2223493783 < M(-) < 0.2223493785 and M(-)<M(+).
Thus for any fixed named state c, a lower density strictly greater than
0.2819374727 of jointly usable starts lies outside c. Equivalently
the upper density of any state within U is less than 0.7180625273.
This bound is sharp up to the displayed numeric enclosure from graph
information alone. In particular at least two distinct joint states
have positive upper density along the same subsequence (the largest
one has at least 1/4 of jointly usable starts, another at least
M(-)/(3Q)). This does not imply either of those states has positive
lower density individually or identify which they are.

## Distinguish all possible two-state supports

There are six possible pairs of joint states. Each is realizable
exclusively on U by some abstract node signs:

- Row: S1=a fixed on U. Impose W_n W_(n+1)=a J1(n) on a forest.
- Column: S2=b fixed on U. Impose W_n W_(n+2)=b J2(n) on a forest.
- Diagonal: S1 S2=e fixed on U. Impose W_(n+1) W_(n+2)=e J1(n) J2(n)
  on a forest (one unique consecutive edge per joint start).
  e=+1 is perfect synchronization, e=-1 perfect opposition.

The sharp concentration bound requires both permitted states actually
to recur (with positive lower density) in each such exclusive support.
In particular, even BOTH gaps mixed infinitely often on U are compatible
with exactly the two diagonal states (++ and --) or exactly the two
antidiagonal states (+- and -+). Thus neither a third state nor true
statistical independence follows from the present horizontal and vertical
switching identities. This is a constructive logical limitation, not
a counterexample to any claim about the true root-number sequence.

The three types can be quantitatively distinguished more strongly:

Row S1=a: for each adjacent joint pair, S2(n)=R_n. Every conflict R_n!=b
forces the n-th state different from target (a,b). All other joint
positions at block ends are free. Thus sharp minority density against
that target is D_1(b). Diagonal S1 S2=e: S1(n+1)=e R_n and hence
S2(n+1)=R_n. Exactly the same minority bound, now at the successor;
block starting position free. In both cases the sharp lower proportion
of EITHER state in the exclusive pair is >0.3696202561 of U (minimized
over the target sign). These constructions are feasible because the
triangle relation is the complete constraint on Z.

Column S2=b: within a maximal joint block of length k, S1(n+1)=b R_n S1(n).
Given the k-1 signs R, the S1 prefix products determine the block up to
an overall sign. The minimum number disagreeing with the target is the
smaller of the two prefix-sign counts, independent of a. Blocks are
independently realizable. For exact densities use P_j(m) for the
j-triangle sign mask m on j+1 consecutive joint starts. Extract the
maximal block density of a j-triangle mask by including/excluding both
neighboring starts:

    E_j(m) = P_j(m)
           - sum_a P_(j+1)(a+2m)
           - sum_b P_(j+1)(m+2^j b)
           + sum_(a,b) P_(j+2)(a+2m+2^(j+1)b).

Here a,b are bits; mask order is earliest to latest, least significant
bit first. P_6=P_7=0. Verify sum_(j,m)(j+1) E_j(m)=Q. Multiply each
E_j(m) by the smaller prefix-sign multiplicity. Exact results:
fixed S2=+, density 0.248868599962620... per index;
fixed S2=-, density 0.248868356081479... per index.
Both certified lower bounds imply >0.3155633528 of U for either of
the two permitted states in the column. The exact per-preference
minimum is realizable by the independent block phases.

These pair-specific bounds apply when the stated pair restriction holds
on all joint starts, and by finite boundary errors also when it holds
eventually. They do not assert those restrictions for the actual W.

## Reproduction

    g++ -O3 -std=c++17 scripts/verify_horizontal_face_odd_run_counts.cpp -o face_counts
    python scripts/verify_horizontal_joint_state_optimum.py --shapes > joint_shapes.txt
    ./face_counts joint_shapes.txt > joint_counts.txt
    python scripts/verify_horizontal_joint_state_optimum.py joint_counts.txt
    python scripts/verify_horizontal_joint_state_graph.py

Exact CRT/affine arithmetic, all maximal block densities and asserted
rational bounds passed. Independent finite tests compared the block
optima with exhaustive joint-state choices and verified exact triangle
realizability against exhaustive node labels on 1,326 cases. No large
integer factorization or actual-sign sample is used. Independent review
and full CI pending.

Next genuine arithmetic target: rule out perfect diagonal or
antidiagonal synchronization for the true W, rather than only forcing
both gaps to mix. The present identities alone cannot accomplish this.
