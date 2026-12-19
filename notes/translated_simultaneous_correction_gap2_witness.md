# Simultaneous negative correction gap 2: a stable finite-cutoff witness

2026-12-19; continues translated_companion_correction_gap_rank_and_deleted_prime.md.
Same progression \(Q_k=[864k+3]P+T\), same normalized companion and same
sextic-relative correction definitions \(C_O=Wg_F,\ C_V=Vg_F\).
This is a finite-prime model witness, not a full root-number calculation.

The seven eligible prime clocks through 1000 in
translated_middle_companion_bias_cutoff.md give a simultaneous
(-,+,-) correction word at k=326,327,328. Direct modular computation
at EVERY prime 5<=p<=1,000,000, independently of those clock lists,
produces exactly these eligible supports:

| k | m=864k+3 | eligible primes p<=1m | W_X | C_{O,X} | C_{V,X} |
| ---: | ---: | --- | ---: | ---: | ---: |
| 326 | 281667 | 83 | +1 | -1 | -1 |
| 327 | 282531 | none | -1 | +1 | +1 |
| 328 | 283395 | 397 | +1 | -1 | -1 |

The certified theta bounds in translated_middle_norm_slip_density.md
give real phase intervals [.2599622414889,.2658152535822],
[.7273638447177,.7332348106446], [.1947654479465,.200654367707],
respectively. They lie strictly inside the octic negative arcs with
g_F=-1, g_H=-1, so \(C_{O,X}=-W_X=C_{V,X}\) exactly. The eligible
prime sets do not change between the cutoffs 1000,10000,100000,1m.
The integer modular computation uses the x-only ladder at each prime,
translates by T via \(t=(x-2z)/x\), then evaluates D(t) and the
eligibility character. An x=0 point maps to infinity after T and
cannot hit the homogeneous sextic. All arithmetic products are
within the exact safe integer range in JS.

Under eventual original negativity the two actual correction
negative sets are disjoint. A full simultaneous negative gap-2
example therefore forces original positive signs at both endpoints.
The demonstrated *truncated* example persists even after testing
every prime through 1m, but omitted eligible primes at any of the
three points could still change it. We have not factored those
huge sextics and do not assert an actual full-sign example.

The complete-sign direct nodal archive through ordinary n=9
contains only the anchor m=3 of this progression; the million-index
companion cutoff dataset in nodal_companion_million_index_cutoff_model.md
is the original branch nP, not the translated branch.
Neither establishes a complete-sign counterpart of this example.

Reproduce: node code/verify/pr93_simultaneous_correction_gap2_witness.js
Executed successfully (all prime checks and phase inequalities PASS).
Independent review pending.


## Local visibility of the sextic in the full correction

A further exact modular ladder check shows v_83(F_326)=1:
the homogeneous value is 1079=83*13 mod 83^2, with a unit
denominator. At k=327,328 the homogeneous residues mod 83
are 43 and 64 (both units). Since 83 is eligible and inert
at k=326, its individual factor in C_O=(-1)^|A triangle I_F|
is +1 at all three samples, even though its inert odd-depth
factor in g_F changes from -1 to +1. At k=328, prime 397
is eligible, split mod 4, with v_397(F)=1 (normalized unit
7 mod 397 for the projective ladder value); its correction
factor is -1. These are exact statements about local factors,
independent of the unscanned primes and not about the full
global correction signs. The lost 83 bit demonstrates failure
of prime-by-prime recovery of the sextic carrier from the
correction. It does not exclude recovery via the other primes.
