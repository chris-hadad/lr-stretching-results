# Rank-six coefficient positivity: paper and proof package

**[Read the 16-page preprint (PDF)](rank-six.pdf)** ·
**[Download the source with the October ancillary-verifier update](rank-six-preprint-source.tar.gz)**

For every LR triple of partition length at most six, every ordinary stretching
coefficient is nonnegative. For a nonempty hive, every coefficient through its
actual degree is strictly positive. The paper includes all boundaries and
degree drops, the original saturated lattice, the complete normal-cycle proof,
the realizability criterion, every coefficient's finite premise, and the scalar
algorithms and contribution record.

It also proves a constructive legal-realization converse at every rank and
gives a 103-identity presentation of rank-six closure, with a small exact
certificate covering all physical-row subsets. [The geometric guide](../../results/rank-six-positivity/GEOMETRY.md)
explains these additional results and their executable witness interface.

## Source, build and verification

The editable sources are [rank-six.tex](rank-six.tex) and
[geometry-strengthening.tex](geometry-strengthening.tex). Both are required.
The bibliography is inline and all packages are standard LaTeX. Compile the
first file from their common directory using an installed LaTeX engine; the
publication build used isolated Tectonic 0.17.0 in cached, untrusted mode.

The source archive has the two TeX files at its root and small independent
checks under `anc/`. It contains no compiled PDF, logs, private outreach or
build intermediates. The ancillary README gives exact commands for the full
closure certificate, minimum-six exhaustion, constructive controls and complete
c6–c9 finite premises. The larger c1–c5 inputs remain in the separately
versioned numerical release.

The September scientific tag contains the original source archive (SHA-256 `447b621aa0024d1f2276cbbc4b7fe786f99b63e41c6711d72e2968486988aa54`). On 28 October the archive was repacked with one changed member, `anc/small_rank_six/verify.py`, which now enforces the paper's stated degree-seven through degree-nine lower bounds. The repacked archive has SHA-256 `e5fedcaf2fe089c711d138f4ddd8378ef53e564dd1b433de0e748917d4c6cb1f`. Both TeX sources and the September PDF have identical bytes in the two editions. [September tagged original](https://github.com/chris-hadad/lr-stretching-results/blob/rank-six-2026-09-25-v1/papers/rank-six/rank-six-preprint-source.tar.gz) · [Current build and revision record](BUILD.json)

The September build record covers restored-source compilation, the ancillary checks and visual inspection of all 16 pages. The October revision repeated the complete small-component verifier from the repacked archive. [Tagged build record](https://github.com/chris-hadad/lr-stretching-results/blob/rank-six-2026-09-25-v1/papers/rank-six/BUILD.json) · [October build record](BUILD.json)

## Status and review

This is a preprint prepared for independent mathematical verification. Complete
exact finite premises and three independent Astra mathematical review rounds
have passed. It is an exact computer-assisted proof, with shared classical
premises stated explicitly. External human peer review and whole-theorem
Lean/Coq/HOL formalization remain open. The maintained Lean project has a kernel-checked assembly conditional on four finite premises. Its 20 November and 30 November records certify the degree-four and degree-three inputs in standalone packages. Four placeholders remain in the unconditional maintained theorem. [December formalization status](../../results/rank-six-positivity/FORMALIZATION.md)

The scientific version is [`rank-six-2026-09-25-v1`](https://github.com/chris-hadad/lr-stretching-results/tree/rank-six-2026-09-25-v1/papers/rank-six). The paper's repository links identify that release. [Verification routes](../../results/rank-six-positivity/VERIFYING.md)
range from a few seconds for the geometry to complete scalar regeneration.
[Related work](../../results/rank-six-positivity/NOVELTY.md) credits Ferudun,
the classical hive and polynomiality theorems, and Berline–Vergne theory.

[Main result](../../results/rank-six-positivity/README.md) ·
[All results](../../RESULTS.md) · [Tools](../../tooling/README.md)
