# Constant-control rigidity reduction

Status: exact reduction and conditional criterion; not a proof of Problem H.

Let W_n=W(E_{t_n}) on the original elliptic orbit and let C^- be the constant negative control of constant_sextic_control_transfer.md. Set D_n=W_n W(C^-_{t_n})=-W_n. Eventual negativity is equivalent to eventual D_n=1. For any verified positive specialization m, it suffices to prove D_{m+L}=D_m for arbitrarily large positive L. This is weaker than global recurrence of every sign or a positive density estimate.

## Finite-prime return criterion

Fix a positive specialization m and a finite set S containing infinity and every bad prime of E_{t_m}. Local root numbers are locally constant on the nonsingular parameter locus. For each finite p in S choose an open subgroup of J(Q_p) small enough that translating mP by it preserves the local root number. Compactness of J(Q_p) implies the subgroup has finite index; hence some positive multiple M_p P belongs to it. Taking M a common multiple, every index m+kM preserves the S-local product, which equals W_m=+1. The real root number is always -1. This works equally on a fixed torsion-translated branch. Thus on this progression W_{m+kM}=T_S(m+kM), where T_S is the product outside S. Eventual negativity would force T_S=-1 for all sufficiently large k, despite T_S(m)=+1. Finding infinitely many k with T_S=+1 suffices. Enlarging S changes M, so finite-prime recurrence alone does not justify passing to the full product.

## Structural versus eventual cancellation

The constant controls have an all-parameter arithmetic cancellation mechanism, not merely an eventual sign. It is tempting to infer that eventual agreement of the original signs with the control forces agreement everywhere. This is precisely an unproved rigidity assertion, not a consequence of reversible dynamics, finite-prime recurrence, or fresh-prime existence. A product of varying local signs can remain constant without individual signs being constant. The remaining task is to rule out persistent negative outside-S products on the return progression above, using the original transfer/norm and variable-gap support restrictions. No density bound, full-tail estimate, or new computational verification is claimed here.
