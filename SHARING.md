# Versions and citation

The rank-six paper has two editions (the 28 October repack of the September source archive changed one ancillary verifier only). The amended edition of December 2026 has the release tag `rank-six-2026-12-v2`; cite that tag for the preprint. The 25 September 2026 whole-rank-six note keeps its scientific tag `rank-six-2026-09-25-v1` (commit `2135b6b710226ea770ed27160ca85423ce592e29`) and stays citable as that edition. Cite the exact version used for any verifier. [Amended paper, sources and build record](papers/rank-six/README.md) · [September paper, sources and build record](https://github.com/chris-hadad/lr-stretching-results/tree/rank-six-2026-09-25-v1/papers/rank-six) · [Theorem and verification scope](results/rank-six-positivity/README.md)

| Download | SHA-256 |
|---|---|
| [25 September tagged source archive](https://github.com/chris-hadad/lr-stretching-results/blob/rank-six-2026-09-25-v1/papers/rank-six/rank-six-preprint-source.tar.gz) | `447b621aa0024d1f2276cbbc4b7fe786f99b63e41c6711d72e2968486988aa54` |
| [28 October repacked source archive](https://github.com/chris-hadad/lr-stretching-results/blob/final-edition-2026-12-08/papers/rank-six/rank-six-preprint-source.tar.gz) | `e5fedcaf2fe089c711d138f4ddd8378ef53e564dd1b433de0e748917d4c6cb1f` |
| [December 2026 amended source archive](papers/rank-six/rank-six-preprint-source.tar.gz) | `61928e4dd695b5f5087f46f63c67f7fb23c5a992198e7405f68ddb022bc0ec9f` |

The October archive changes one ancillary verifier so that it enforces the stated degree-seven through degree-nine lower bounds. The TeX sources, data in the archive and September PDF retain their original bytes. The December 2026 archive replaces the two TeX files with the amended text and changes nothing else. The build record documents the checks performed on each edition. [Current rank-six paper guide](papers/rank-six/README.md) · [Build and revision record](papers/rank-six/BUILD.json)

This collection contains research notes, mathematical proofs, exact data and
verification programs. Individual results have different verification and
reproduction scopes, described in their module documentation.

For a reproducible citation, include the repository name, exact Git commit,
module or research-note title and access date. The finite-box computation
also uses data release `finite-box-2026-09-12-v1` and its
[asset hashes](results/finite-box/DATA-ASSETS.json). The ten numerical archives
are unchanged. Source and offline bundles identify the source commit they
contain; later prose editions need the corresponding source snapshot.

The rank-six preprint is authored by Chris Hadad. Its September edition was
prepared for independent mathematical verification, and its amended edition of
December 2026 adds the status of the general conjecture after an external
counterexample claim, states steps the first edition used without stating them,
and records the corrected verifier, the new roster-count check and the end of the
Lean formalization; no theorem's statement, hypothesis or constant and no step of
a proof was changed. A later edition,
if any, may incorporate further contributions, with authorship based on those
contributions and mutual agreement.
Research contributions and AI assistance are documented in
[PROVENANCE.md](PROVENANCE.md) and [METHODS.md](METHODS.md).

The [September 13 source and offline bundles](https://github.com/chris-hadad/lr-stretching-results/releases/tag/research-edition-2026-09-13-v2)
contain the reader-facing proof collection and identify their exact source
commit. The numerical archives retain their original version and hashes.


Software is licensed under MIT; research content and data are licensed under
CC BY 4.0. [LICENSING.md](LICENSING.md) describes reuse and attribution,
including the license companion supplied with the versioned downloads.

The September 13 archives remain dated editions. The later rank-six coefficient and three-letter family
modules are included in the current Git source and are not added retroactively to
those archives. Until the final edition, results were shared incrementally at their verified
scopes, and corrections and extensions retained identifiable prior versions.

For the complete three-letter result, cite the exact source commit together
with the [theorem](tooling/three_letter_certificates/PROOF.md), mathematical
data manifest and verification record. The source maps preserve the original
research evidence and the curated portable files separately. Earlier release
archives are not relabeled as containing this later theorem.

## Citing developments after the rank-six release

For the current [two-row-inner](results/two-row-inner/README.md),
[transportation](results/transportation-developments/README.md),
[overlap](results/overlap-families/README.md), [root-square](results/root-square/README.md),
[four-letter](results/four-letter/README.md) and [dated progress](results/research-progress/README.md)
modules, cite the exact Git commit of the version used together with its module
proof, verification record and source map. These additions are not retroactively
part of the 25 September scientific tag or paper. The earlier citation,
licensing and authorship policies remain unchanged.


## Witness and corrected-scope update

Cite the exact Git commit, module proof, source map and verification record for the numerator, classical stretching, compensation and identification modules and for the family and ambient corrections. The September rank-six tag identifies its own scientific edition.

The December theorem treats boundaries in the relative interior of their tie faces, including Horn-strict boundaries, when one weight is regular or (GT) holds on some side. Its proof and examples have a separate citation. [Regular-weight theorem](results/hive-identification/REGULAR-WEIGHT-THEOREM.md)

## Citing the final edition

This collection is the final record of a research program that ended in December 2026. Its last planned update, in December 2026, brought the amended rank-six paper and the status of the rank-six theorem's Lean formalization at its end. It is no longer updated, except for a dated correction to the [current status](README.md#current-status) paragraph, the [check record](results/external-counterexample-check/README.md) and the paper's identifiers. The edition of 8 December 2026 is tagged `final-edition-2026-12-08` and stays citable as that edition. The December 2026 update, with the amended rank-six paper, is tagged `rank-six-2026-12-v2`. To cite the collection, give the repository name, the tag of the edition you used and its commit, the module or research-note title and the access date. Results in the [research record](results/research-record/README.md) are cited at the label each entry carries. Arguments, programs and data that these pages describe as held in the research archive are available from the author on request: open an issue on this repository (https://github.com/chris-hadad/lr-stretching-results/issues).
