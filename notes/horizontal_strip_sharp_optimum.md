# Sharp gap-one/two strip optimum and exact disagreement density

Continues horizontal_planar_face_odd_run_bound.md. The goal is to strengthen horizontal
compatibility without a hypothesis on eventual global root numbers. The present result
is the exact limit of what can be forced from these edge characters and sign
cancellation alone, including all overlapping cycles, not merely the previously
counted bracketed odd runs.

## 1. Exact finite graph theorem (arbitrary signed edges)

Let the vertices be consecutive orbit indices 1,...,N. Retain usable edges of lengths
1 (rungs) and 2 (rails) from either original or reciprocal-normalized character graph.
Write S_h(n)=W_n W_(n+h) J_h(n) on retained edges. Fix preferred signs c1,c2.
An edge is a mismatch if S_h(n) differs from c_h. For adjacent retained rungs with
starts a,b, a selected face exists iff all rails with starts a,...,b-1 are retained;
its product of mismatch signs must equal c2^(b-a) R_(b-a)(a). Call it frustrated if
this equals -1. Order faces by successive retained rungs, with an omitted face
breaking adjacency. If the maximal consecutive frustrated runs have lengths k_i,
then the finite minimum over all node sign assignments is

    min_W X_c(N) = sum_i ceil(k_i/2).

Proof of the lower bound: every frustrated face must have an odd number of mismatch
edges. A rail serves at most one face; a rung serves at most two consecutive faces.
No mismatch can serve two distinct frustrated runs. Thus each run needs at least
ceil(k_i/2) distinct mismatches.

For sharpness, pair adjacent faces within each run. Mark the common rung of each pair
as a mismatch. For an odd run, mark any rail belonging to the remaining face. Mark
no other edges. Each frustrated face now has precisely one mismatch and each
unfrustrated selected face has none. These conditions suffice to realize the marks
by node signs (all cycles have correct products), as proved algebraically below.

Cycle basis: in the complete length-one/two graph the triangles T_i for i,i+1,i+2
are a basis over F_2. Indeed subtract the triangle for each rail of a cycle, leaving
a cycle supported only on length-one edges, hence zero. For coefficients x_i of the
T_i, the coefficient of rung j is x_(j-1)+x_j with x_0=x_(N-1)=0. A deleted rung
forces equality of those adjacent coefficients. A deleted rail forces its x_i=0.
Therefore coefficients are constant on each interval of triangle indices between
consecutive retained rungs, vanish outside the outermost retained rungs, and can be
1 on an interval iff all its rails are retained. Those allowed interval sums are
exactly the selected faces. They are a basis of the cycle space of the retained
graph. This argument does not need planarity hypotheses or assumptions about
connectedness.

For the constructed marks m_e in {+1,-1}, define required node products
W_i W_j = m_e c_h J_h(i). Their product around every face is +1 by construction,
hence around every cycle is +1. Propagate from one freely chosen sign per connected
component along a spanning forest; this realizes all the marks. This proves the
finite equality. The same construction works on the infinite graph (cycles
are finite; propagate along finite paths), and the bounded run sizes below ensure
that prefix boundary corrections are O(1).

## 2. Count windows, not only bracketed runs

Let A_j(N;c2) count windows of j consecutive selected frustrated faces wholly
within the prefix. Omitted and unfrustrated faces both break such a window. Within a
maximal run of length k the count of j-windows is max(k-j+1,0). Thus

    min_W X_c(N) = A_1 - A_2 + A_3 - A_4 + ... .

The alternating sum is exact because a run contributes ceil(k/2).
Even partial sums give lower bounds, odd partial sums upper bounds (A_j are
nonincreasing and eventually zero). In particular this incorporates odd runs
bounded by omitted faces, which the previous bracketed-run bound deliberately
discarded.

Every fixed-length window has an exact natural density D_j(c2): same finite CRT
and real rotation as in horizontal_planar_face_odd_run_bound.md, but target the
all-ones frustration mask. For the original graph, p=23 forbids rail start 8 mod10,
and rung starts 1,8 mod10. Between missing rails the possible rung starts have
residues 9,0,2,3,4,5,6,7 (at most eight), so at most seven selected faces can be
consecutive. Other prime restrictions can only shorten this. D_8=D_9=...=0.
For the normalized graph, p=307 forbids rail starts 1,160 mod163, so any contiguous
usable rail interval has length at most 158. Each selected face uses at least one
rail, with disjoint consecutive rail intervals. Hence D_j=0 for j>=159. In both
models the optimal mismatch density exists and equals the finite sum of
alternating D_j's (though computing all through 158 is not needed for the bound).
The preference c1 plays no role.

## 3. Exact arithmetic calculation

Reuse the certified alpha,beta bounds, finite character pairing identities and
small-prime CRT bins from horizontal_planar_face_odd_run_bound.md. Enumerate
possible d-tuples at all lengths 1,...,9; use the existing C++ scanner for the
orders 163,3872025 and exact integer Walsh-Hadamard convolution with the small
orbits (orders 10,1029), respecting shared residue mod15. For each shape, sort
real sector endpoints rigorously in the alpha,beta rectangle and take the
all-negative target mask after preference correction. The denominator of the
finite residue counts is L=432962091450. Results (midpoints of enclosures,
not estimates from sampled large n):

| j | Original c2=+ | Original c2=- | Normalized c2=+ | Normalized c2=- |
|---|---:|---:|---:|---:|
|1|0.3439861580|0.3439861564|0.3930873135|0.3930872993|
|2|0.1450423167|0.1450424000|0.1934771295|0.1934772881|
|3|0.0595542275|0.0595542777|0.0952840923|0.0952841354|
|4|0.0235348302|0.0235350067|0.0471441794|0.0471445002|
|5|0.0087475003|0.0087476006|0.0233803178|0.0233806425|
|6|0.0028871597|0.0028872397|0.0115942783|0.0115945525|
|7|0.0007159911|0.0007160112|0.0057492047|0.0057493456|
|8|0|0|0.0028506313|0.0028507381|
|9|0|0|0.0014133257|0.0014134002|

Let M be the minimum over the two c2 preferences of the sharp mismatch density.
Original: the exact optimum is c2=-, and

    M_original = (104577774577 - 1241417 alpha - 38796 beta) / 432962091450.

The exact enclosure is

    0.2415393992 < M_original < 0.2415393997.

Normalized: use the eighth (lower) and ninth (upper) partial sums, minimizing
over preferences. The exact certified bounds are

    0.2624343434 < M_normalized < 0.2638477444.

The upper bound uses an actual feasible sign assignment from the sharpness
theorem; it is not a claim about the true root-number sequence. The exact
normalized optimum is the finite alternating sum through 158, minimized over
c2. The displayed numerical interval is not an evaluation of that entire sum.

## 4. Consequences and limitations

For the true sequence W, for each mode, let C_h,I_h count actual compatible and
incompatible edges of length h. For every N, minimizing X_c(N) over preferences
is min(C_1,I_1)+min(C_2,I_2). Consequently

    liminf_N [min(C_1,I_1)+min(C_2,I_2)]/N >= M.

Previous strict lower bounds were 0.206501908 and 0.258750453, respectively.
The new stronger strict lower bounds are 0.2415393992 and 0.2624343434.
They count disagreements per starting index (not a proportion of all usable
edges). At least one fixed h in {1,2} has both statuses along a common subsequence
of cutoffs with lower proportion at least M/2 (in particular both recur
infinitely often). If one gap has vanishing minority upper density, the other
has both statuses with lower density at least M.

The sharpness construction proves no stronger universal combined density bound
can follow from just these signed horizontal edges and cancellation of node
signs; for original the numerical optimum is now evaluated, for normalized
its exact formula and a narrow interval are established. Neither individual
gap has a positive universal minority bound: the retained edges of a single
gap form a forest, so one can always assign abstract node signs to give that
gap any fixed compatibility status on every edge. In particular the result
does not establish a named recurrent gap independently of extra arithmetic.
The vertical switching identity leaves the actual edge statuses unchanged,
so cannot improve this pure graph optimum by itself. To strengthen beyond
this limit one needs a genuinely new horizontal gap, restriction on W
from arithmetic, or an independent relation coupling node signs.
No hypothesis of eventual negativity, no root-number factorization and
no claim that the true root signs realize the minimum.

## 5. Reproduction

    g++ -O3 -std=c++17 scripts/verify_horizontal_face_odd_run_counts.cpp -o face_counts
    python scripts/verify_horizontal_all_window_optimum.py --shapes > all_shapes.txt
    ./face_counts all_shapes.txt > all_counts.txt
    python scripts/verify_horizontal_all_window_optimum.py all_counts.txt
    python scripts/verify_horizontal_strip_sharpness.py

The exact arithmetic run uses the same previously verified finite-orbit scanner,
344 additional shapes (plus its built-in shapes), about 1.25 million output
rows, and checks the rational interval bounds and original exact formula.
The independent finite graph test checks 5,420 cases by comparing the formula
with exhaustive node-label assignments (all edge states on strips of up to five
vertices, plus deterministic randomized strips of up to ten vertices).
Both executed successfully locally; independent review and full CI pending.
