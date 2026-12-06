# Recurrence compatibility checks (2026-12-04)

The eight archived rational witnesses in RATIONAL_WITNESS_SIDE_EXPERIMENT_2026-12-04.md were checked independently with Python exact fractions and integer square roots. This tests recurrence admissibility only; it does not re-certify the eligible prime signatures of the archived witnesses.

Reproduce: `python code/verify/pr92_recurrence_compatibility.py`. Actual local execution output:

```
3P t=3/7 d=232/343 square=False
3P+T t=0 d=1 square=True
5P t=-158/67 d=6626925/300763 square=False
8P+T t=-9417101/27690688 d=31744080492875623618005/21232505191631411740672 square=False
9P t=0 d=1 square=True
9P+T t=185617946390673/25519736877200 d=-5620292311181758834275228467369240096752417/16619906521026891442339790954435648000000 square=False
11P+T t=1204428626154394/1055121342626271 d=-382813328372249925735258380615112702063795271/1174646593733166779989924122072750134596100511 square=False
12P t=-1070722119633/909200136899 d=3906566282971614007863732073915793480/751585646188524832951187517784580699 square=False
PASS: 8/8 square tests; 2 compatible, both t=0; 0/6 nonempty archived witnesses compatible.
PASS: regular recurrence and Vieta reversal on 0, 3/4, -40/9.
```

## Algebraic scope

F.57 gives the invariant I(s,t)=s²t²-2st+4(s+t)=3 on the original two-coordinate states. The regular map (s,t)->(t,(2t-4)/t²-s) preserves I, by Vieta's formula. The discriminant of I(t,u)=c in u is 16[(1-t)(1+t²)+(c-3)t²/4]. Thus at c=3 a nonzero rational t admits a finite rational neighbor iff (1-t)(1+t²) is a rational square. At t=0 the equation is linear, u=3/4; use the elliptic-curve/projective extension at poles, not the affine formula with denominator zero. The square condition tests membership in the rational elliptic cover, not membership in a particular Mordell–Weil coset.

Different invariant levels cannot intersect as complete states. For a fixed c !=3 the common finite rational parameters lie on the fiber product of the covers y²=(1-t)(1+t²) and z²=(1-t)(1+t²)+(c-3)t²/4. Their cubic polynomials share no finite root (difference nonzero multiple of t², both constant term 1). If second cubic is squarefree the normalized fiber product is a connected degree-four cover with seven branch points including infinity, hence genus 4; if it has a repeated root its squarefree part has degree one, the union has five branch points and genus 2. Faltings implies finitely many distinct common rational parameters for that fixed c, not a uniform bound across varying restarts. At c=3 the oriented states correspond to translation by P (or reversal) on J. For projected cosets Q+ZP and ZP a common parameter forces Q in ZP; for forward translations Q+kP, k>=0, and original nP, n>=1, this also gives an infinite common tail. The T branch is a distinct coset; projection identifies points only up to sign. This is a dynamical statement, not a signature equality theorem.

## One-coordinate restart obstruction

Fix a regular original state (t_{n-1},t_n), retaining s=t_{n-1} !=0, finite. The only roots r of I(s,r)=3 are t_n and t_{n-2}, with the latter reversing direction. At s=0 there is just one finite root; poles handled separately, not needed for sufficiently large positive indices. By F.57(f) on the nP branch the eligible supports at distance two are disjoint. Thus no nontrivial replacement can both preserve I=3 and preserve a nonempty eligible support, assuming the existing gap-two certificate. On nP+T the only possible nonempty equal signature is {18637}, subject to the exceptional residue classes in F.57(f); equality itself is not proved there.

Consequently eventual W=-1 on nP (where local prefactor is +1) forbids all sufficiently late nontrivial one-coordinate exact-support restarts on the same level. Conversely, infinitely many such restarts would force infinitely many empty signatures and hence W=+1 on this branch. Arbitrary rational compression or two-coordinate restart does not give this implication. Two-coordinate same-coset signature collisions remain open. The finite checks are not an infinitude theorem.

Independent mathematical review pending. No canonical paper or PR83 changes.
