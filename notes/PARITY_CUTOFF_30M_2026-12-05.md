# Joint parity-correlation experiment through 30 million (2026-12-05)

AI-authored; finite-cutoff numerics only, independent human review pending. Extension of PARITY_TENSION_JACOBI_CONTROL_2026-12-05.md on the original nP branch. Prime cutoff increased 150-fold, from 200000 to 30000000. All 1857857 primes 5<=p<=30000000 examined. States 1..1000000; reporting centres 1000..999999 (999000 centres). No large orbit integers factored.

## Reproduction

Build from repository root:
    g++ -O3 -std=c++17 -fopenmp code/verify/parity_cutoff_scan.cpp -o /tmp/parity_cutoff_scan

Run the scanner on ascending disjoint completed prime ranges. Original upper endpoints: 200000, 1000000, 5000000, 10000000, 15000000, 17500000, 20000000, 22500000, 25000000, 27500000, 30000000. Initial lower endpoint 5; each later lower endpoint previous upper endpoint plus one. For each chunk:
    OMP_NUM_THREADS=4 /tmp/parity_cutoff_scan LOWER UPPER > parity_hits_UPPER.tsv.tmp
Rename to .tsv only after successful completion. Each row is p, order r, ne, ne eligible residues, nj, nj ineligible residues.

    python code/verify/parity_cutoff_compare.py --bound 30000000 $(ls parity_hits_*.tsv | sort -V)
    python code/verify/parity_cutoff_sample_check.py --bound 30000000 $(ls parity_hits_*.tsv | sort -V)

Python dependencies NumPy and SymPy, plus previously committed modular_parity_dynamics.py and jacobi_parity_control.py. Replay assumes input files cover the full prime range; active hit records alone do not certify that completeness. To resume, scan only new ranges, then replay all completed sorted hit files.

Sources and original logs committed in b50c108, 4a56daf, 9cffb5e, 58ddd02, 41e5c8d; fetched back and verified exact Git blob hashes against local originals. Main log notes/data/parity_cutoff_30m.txt contains all 15 checkpoint lines including distinct-ineligible control, independent model products, covariance and valuation counts. Sample log reports PASS for 64 active and 64 inactive primes checked with the earlier independent Python/SymPy implementation, not an exhaustive second scan. Original summed scan time for extension 200001..30000000: 132.28 s; final replay 16.902 s. Local ZIP archive integrity verified; the large raw hit-class files are preserved in the conversation attachment parity_cutoff_30m_archive.zip, not uploaded to GitHub in these commits. The checksum manifest below permits checking regenerated or locally retained data. Archive SHA256: 5ac83efc1665262be2463ad3d1f8f03f02fd158355023d5f85590d61fb04f532.

## Main results

B | active E | active J | mass E | mass J | C_E | C_J
---:|---:|---:|---:|---:|---:|---:
200000 |1191|1144|.498380844|.607506897|.121893894|.052148148
500000 |2759|2731|.534539248|.643014565|.104658659|.045029029
1000000 |5123|5179|.559159626|.670575210|.095299299|.040704705
2000000 |9674|9790|.582751728|.694519934|.086926927|.036604605
3000000 |14129|14287|.596389416|.708827391|.082510511|.034710711
5000000 |22841|22824|.613529724|.725492176|.077389389|.032084084
10000000 |43693|43742|.635668156|.747850919|.069613614|.029713714
20000000 |83480|83578|.656969049|.769683835|.063971972|.027883884
30000000 |121892|121833|.668820838|.781598178|.061053053|.026330330

Mass = sum of exact periodic hit-class densities, not a logarithmic prime mass or a finite-window count. At final checkpoint: Jdistinct=.023603604; independent E model=.059243058; independent distinct-J model=.019131043; sample covariance E,J=-.000098038 (not Pearson correlation). Ineligible valuation incidences v>=2:8960, v>=3:378. These are finite-window values. Earlier 200000 correlation checkpoint reproduced and eligible counts/masses at 10^6 and 10^7 agree with earlier archived scans.

The ratio C_E/C_J remains close to 2.3–2.4 over these checkpoints, final 2.31873482. Coverage difference massJ−massE changes from .109126053 at 200000 to .112777340 at 30000000. The convergence of this difference is a conjectural explanation for similar model decay, not proved.

## Interpretation: transfer of the full Jacobi correlation

C_E(B,N) and C_J(B,N) are the two truncated gap-two means; full C_E(N) and C_J(N) use all primes. The canonical F.53 law gives C_J(N) -> -1/3, whereas eventual W=-1 would imply C_E(N) -> +1. Similar finite-cutoff decay, even a proved proportionality between the two iterated limits with N taken first, does not justify interchanging the limits. For fixed N the full correlation is reached when B exceeds every relevant prime factor; a uniform estimate on an appropriate growing diagonal B(N) is required.

Define R_i(B,N)=C_i(N)-C_i(B,N) (i=E,J). Under H^- at fixed B, R_E-R_J=4/3-[C_E(B,N)-C_J(B,N)]+o(1) as N tends to infinity. On the measured 30m window, IF H^- holds throughout it, required recovery difference is 4/3-.034722723=1.298610610333... . This is a conditional finite-window demand, not a limiting estimate of R. A uniform asymptotic bound on R_E-R_J that forces liminf C_E(N)<1 suffices for H. A positive proportionality of full correlations would also contradict H^-; mere similarity of normalized truncated decay cannot supply it. The genuine Jacobi reciprocity control illustrates the failure of a naive cutoff-limit exchange.

## SHA256 of the raw hit classes

9749ca01db8b1c4b78843a5545d0d6efb639678e5ee6341e6b1b4c0861aa6f8d  parity_hits_1000000.tsv
ad286bc913ef2f91105c2391b64616356d5a624ba289947afb18e3eb041ea6e3  parity_hits_10000000.tsv
6f579a2347484a9cae9db0b54ddacaf2263a19dd6f1eec06f646e40e6bfe106f  parity_hits_15000000.tsv
71e1b544edd2daaa2907a61f885ff23c7bfd268459a2bb739105c66ee98526af  parity_hits_17500000.tsv
3ceab66e9d0b1a0c227dcf09f57090530a43b9739c78960a0cbaa457bcefb3ca  parity_hits_200000.tsv
2ad08459ab65b152c3b60e68cbf0ffe08f678c24511ba0cee81e59848289e18d  parity_hits_20000000.tsv
5412164489003ab2e04a37e15b00331ce8f1b50a3f72dc223a2a629735fe3c90  parity_hits_22500000.tsv
9d37f9a27d6991bfa2bd0f9b7b43c67c5978494b3d0e411fa7fb29cec02235ca  parity_hits_25000000.tsv
b8b938273fb9d4b54b7f233d8bacb3aa3db3f02192cf7bd6ee7cf14c87920a69  parity_hits_27500000.tsv
d200d182b6b7501d9156417fa2eb47cfe56075d2359a922218bb868d2bcf8df8  parity_hits_30000000.tsv
d6e585ed911927a9241154f5ab62121e89cbd164897920a5cca96f185d79de57  parity_hits_5000000.tsv

No proof of Problem H or H^-, no independent human review or CI claim. PR83 and canonical paper unchanged.
