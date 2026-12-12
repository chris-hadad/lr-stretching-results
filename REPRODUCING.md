# Reproducing and checking the results

Choose a check by the mathematical question it answers. A file inventory,
an exact scalar count and a proof of every coefficient sign provide different
kinds of evidence.

## December 2026 checks

From the repository root, use Python 3.11 or later for these standard-library commands.

| Command | What a successful run checks |
| --- | --- |
| `python3 -B results/hive-identification/check_theorem_examples.py` | Two exact rank-six fibres, the full equality kernels and the fixed pairings, plus a rank-two boundary on a proper Horn facet where tie closure misses a forced row. The proof gives the all-rank statement. |
| `python3 -B results/near-highest/reproduce.py` | Literal tableau counts, the signed highest-weight projection, and three-cut formula controls at small integer loads and grades. |
| `python3 -B results/research-progress/code/check_search.py` | Reconstructs the selected polynomials from stored counts, tests withheld grades and counts grade one directly. The [search note](results/research-progress/SEARCH-EVIDENCE.md) explains the coverage and the physical-count input generator. |

The [formalization record](results/rank-six-positivity/FORMALIZATION.md) gives the status of the rank-six theorem's Lean formalization, ended on 11 December 2026: the conditional theorem Lean's kernel accepts, and the two standalone packages for the degree-four and degree-three certificates, which are held by the project and not published. The [Lean library](https://github.com/chris-hadad/KttRankSix) is published at its exact status under the Apache-2.0 licence, at the tag `public-form`; its README gives the standard build commands, which the project did not itself run in that form. These Python commands rebuild none of it.

## Main rank-six theorem

Begin with the [proof and verification guide](results/rank-six-positivity/VERIFYING.md).
It separates source integrity, complete supplied-scalar field checks, and full
regeneration of every analytic scalar premise. A small useful first command is:

```sh
python3 -B tooling/whole_rank_six/verify.py small --out /path/to/new-small-run
```

This checks the complete small c6–c9 components, with c10 given by volume; it
does not certify c1–c5. The [tool guide](tooling/whole_rank_six/README.md) states
its C++17/GMP requirements and precise scope. The complete c1/c2/c3 distribution
and full scientific scalar replays are now supplied in the
[versioned verification package](tooling/whole_rank_six/README.md). Its guide
separates the seconds-long geometry checks, complete coefficient-field checks
and expensive scalar regeneration, with exact commands and measured costs.

The established standalone commands below retain their own scopes and can be
used independently. An older module's statement that it did not close rank six
records its original contribution, not the current overall mathematical frontier.

Dated documents in this collection — proof files, source notes, verification records, novelty assessments and papers — record what was known on their date. Where one says that unrestricted KTT positivity is open, that no negative coefficient is known, or which research directions come next, [Current status](README.md#current-status) supersedes it. The research program ended in December 2026.

## A first local run

Obtain a source snapshot at a specific Git commit. From its root, use Python
3.11 or later with assertions enabled:

```sh
python3 -B examples/sign_completion.py
python3 -B reproduce.py
```

The educational example verifies two universal quintic identities by expanding
each monomial and gives a worked example. Its simplex is an illustration, not
an additional LR result. The root command runs the five small established
modules described in their READMEs. Their exact checks and independence limits
are listed in [PROVENANCE.md](PROVENANCE.md). These programs install nothing.

For selected modern counters and geometric constructors:

```sh
python3 -B tooling/examples/current_apis.py
python3 -B tooling/check_current.py --research-controls
python3 -B tooling/check_rank8_data.py
```

See [the tool contracts](tooling/README.md) before using a specialized family
interface on a new triple. Agreement at selected scalar values does not supply
a degree bound or prove a whole polynomial. The rank-eight data check tests
the supplied complete certificate against recorded observations; it does not
freshly enumerate their independent LR counts.

The [structural module guide](results/structural-positivity/README.md) gives
the commands for its individual families. Each distinguishes newly performed
algebra from retained historical count observations.

## Structural counts and normal certificates

The original `replay/reproduce.py` gap-three and transport commands still use
historical accepted count values. To regenerate all 40 gap-three and 98
rank-ten transportation positive nodes, follow the separate
[fresh-count guide](results/structural-positivity/replay/FRESH-COUNTS.md).
From the repository root, use fresh directories under an existing writable
scratch root:

```sh
SCRATCH=/path/to/external/scratch
python3 -B results/structural-positivity/replay/fresh_counts.py gap --output "$SCRATCH/lr-gap-fresh" --deadline 300
python3 -B results/structural-positivity/replay/fresh_counts.py transport --output "$SCRATCH/lr-transport-fresh" --deadline 300
python3 -B results/structural-positivity/replay/controls.py --gap-run "$SCRATCH/lr-gap-fresh" --transport-run "$SCRATCH/lr-transport-fresh" --output "$SCRATCH/lr-fresh-controls"
```

The recorded run completed both full counts and its controls; the
[verification receipt](results/structural-positivity/replay/FRESH-COUNTS-VERIFICATION.json)
states the actual nodes and refusals. The family identities, dimensions and
stabilization use their separately linked analytic proofs.

The [structural certificate module](tooling/structural_certificates/README.md)
has a separately versioned 273,273,064-byte data ZIP and complete
normal/P06/P07/P08 checker sources. Its guide gives the archive inspection,
fresh restore, finite unit tests and calibrated reader commands. The accepted
source-identical campaign run completed 664 children in a 572.497-second
report span. The final portable reader separately completed all 664 children and four
finite joins in 467.749 seconds; every owned process group exited. F025 forcing tables are a separate finite
prerequisite. An independent campaign check has passed all 294,912 rank-six
and rank-seven records with 10 positive controls and 21 refusals; the
[public F025 sibling guide](tooling/structural_certificates/f025/README.md)
documents its completed full original-row check. Normal/mask replay does not
regenerate that table proof. The forcing tables supply sound dimension upper
bounds, not actual dimension or a universal closure theorem.

## Complete three-letter rank-six certificate

The [three-letter module](tooling/three_letter_certificates/README.md) includes
all mathematical inputs and a full original-lattice reconstruction. It needs
Python 3.11+, C++17, GMP and the POSIX facilities named in its guide:

```sh
python3 -B tooling/three_letter_certificates/verify.py full --output /path/to/new-three-letter-run
python3 -B tooling/three_letter_certificates/controls.py --verified-output /path/to/new-three-letter-run --output /path/to/new-three-letter-controls
```

Use the module's `--gmp-prefix` option if headers and libraries are outside
the compiler's standard search path. A fresh relocated export has executed
the complete 1,149,016-subset / 395,657-value / 664,539-field-row check. The
[verification record](results/three-letter-rank-six/VERIFICATION.json) separates
that reproduction from the underlying theorem and independent count controls.
The controls exercise missing/corrupted input, the full image lattice,
Bernoulli and field omissions, and interruption of the actual outer CLI.
Neither command runs the finite box or an old rank-six coefficient census.

## Complete transportation and capped-family certificates

The strongest current family results have their own complete modules:
[all 4×5 transportation margins](results/transport-four-by-five/README.md)
(including transpose and active subrectangles) and
[at most five coupled capacities](results/five-capacity/README.md).
The former uses a separate manifested companion dataset; the latter is small
and uses the Python standard library. Their guides give full proof and replay
routes. The older fixed certificate below retains its original input schema.

The [small whole-family module](tooling/transport_certificates/README.md) requires only Python 3.11+ for its complete proof replay:

```sh
python3 -B tooling/transport_certificates/verify.py --out /path/to/new-transport-check
PYTHONPATH=tooling python3 -B -m unittest three_row_coefficients.test_coefficients
python3 -B results/transport-capped/reproduce_examples.py
```

The first command rebuilds every original normal subset and local constant, and checks every complete rational inequality. The other commands independently test the full coefficient interfaces and reproduce the exact example vectors. The result page's [verification record](results/transport-capped/VERIFICATION.json) distinguishes source and fresh-export executions. Optional C++ comparison and corruption/interruption checks have their exact commands in the module guide. These checks do not rerun the finite box or imply a whole-rank theorem.

## Complete rank-six c4/c5 certificates

The [rank-six module](tooling/rank6_certificates/README.md) includes the full
44.8 MB compressed mathematical dataset and a complete fresh-reconstruction
command. It needs Python 3.11+, a C++17 compiler and GMP development libraries:

```sh
python3 -B tooling/rank6_certificates/verify.py --full --out /path/to/new-rank6-run
```

The full command was executed from an exact clean source export and returned
`PASS_COMPLETE_C4_C5_FINITE_CERTIFICATES`, including all original subsets,
lattice/type/kernel/matrix predicates, all local values and all rational
inequalities. [The record](results/rank-six-coefficients/VERIFICATION.json)
gives its exact counts and measured cost. `--quick` is a diagnostic prefix,
with an explicitly incomplete theorem verdict. This command does not rerun
the finite-box computation or by itself establish the separate c1/c2/c3
premises of the whole-rank-six theorem linked above.

## The finite-box proof

The [module instructions](results/finite-box/README.md) are the complete command
contract. Work from `results/finite-box/` with separate source, archive, data
and writable work directories.

| Stage | What a successful result establishes | What it does not establish |
|---|---|---|
| `verify.py extract` | All ten archives have the declared hashes; exactly 11,607 required files are extracted and checked | No count or coefficient sign |
| `verify.py inventory` | Required data presence and sizes, plus the configured source and metadata hashes | No full data-content recount or theorem check |
| `verify.py sample` | Fresh complete counts for representative records from each numerical regime | No exhaustive coverage |
| `verify.py full` | Regenerated predecessor census, geometry, algebra, bounds, counts and literal terminal composition when the final complete report is reached | No proof of the cited universal theorems, unrestricted KTT, or human peer review |

The ten unchanged finite-box data archives are distributed at
[finite-box-2026-09-12-v1](https://github.com/chris-hadad/lr-stretching-results/releases/tag/finite-box-2026-09-12-v1).
They contain 1,761,805,311 compressed bytes and 12,349,067,632 expanded bytes.
Full verification additionally produces large identity indexes and count
journals: allow at least 150 GB free. It uses Python and a C++17 compiler with
checked 128-bit arithmetic; the exported route needs neither Sage nor Normaliz.
Scientific children are serial and bounded at 120 seconds. Final metadata
assembly has its separately documented 600/660-second internal/process limits.

Use the exact source/data versions named in a run's configuration. A work
directory is bound to its original source, interpreter, compiler and parameters.
For an explicit call-limit stop, continue with the same command and directory.
A refusal, interrupted preparation, missing file or unresolved count is not a
completed proof. Preserve its output before diagnosing it. Changing inputs
requires a fresh work directory, not editing the old successful receipts.

## What has actually been executed?

[The exhaustive verification record](results/finite-box/REPLAY.json) binds a
completed clean-export replay through the individual controllers and explicit
final metadata assembly. It records 624,314 terminal requirements,
3,561,385 physical count sites across the required numerical regimes, and
3,936,015 original residual keys representing 4,360,228 obligations.
These populations overlap in purpose and are not added together as coverage.
The original rank-six/seven census has 651,229,702 identities.

That replay used 9,078.727385 numerical child seconds, including recorded earlier
attempts, plus predecessor, geometry, algebra, composition and metadata work.
It ran on an Apple Silicon host with 24 GiB RAM, Python 3.14.3 and Apple Clang 21.
This numerical timing is not a total runtime prediction for another machine.

The inventory and representative modes of the final convenience interface
were executed, and its composition/acceptance transitions received targeted
checks. **A fresh end-to-end execution of the full convenience command is not
claimed.** Its component replay and interface testing remain distinct evidence.
The [publication preparation record](PUBLICATION-CHECKS.md) records this
edition's additional tests without replacing those earlier executions.

## Versions, missing evidence and review

[SOURCE-MAP.json](SOURCE-MAP.json) and the module manifests bind included
mathematical sources. Historical absolute paths are provenance labels, not
files a recipient must possess. Every input the portable program requires
comes from the source snapshot and listed assets; the universal mathematical
premises are listed separately. Earlier operational journals are retained in
the research archive and are not silently imported into a fresh replay.

To report an objection, give the commit, module, exact triple or certificate
identity, command, result and mathematical premise in question. A short
counterexample to a reduction or a missing terminal identity can be more useful
than another large sample. [The reviewer guide](results/finite-box/REVIEWER-GUIDE.md)
suggests specific audit points.

The [September 13 source and offline bundles](https://github.com/chris-hadad/lr-stretching-results/releases/tag/research-edition-2026-09-13-v2)
contain the reader-facing proof collection and identify their exact source
commit. The numerical archives retain their original version and hashes.

The September 13 archives remain dated editions. The later rank-six coefficient and three-letter family
modules are included in the current Git source and are not added retroactively to
those archives. Results are shared incrementally at their verified scopes;
subsequent corrections and extensions retain identifiable prior versions.

## Verification software failure controls

The [small publication failure-path tests](tests/README.md) exercise optimization
refusals, continuation corruption and owned process cleanup, including signals
during launch and handler restoration. They are separate from the mathematical
certificate replays and install no dependencies or proof data.

## Later complete family packages

The old default `python3 -B reproduce.py` still runs its five original small
modules; it does not reproduce the new family packages. Use the named module
commands, with Python 3.11+ and fresh explicit output locations:

| Module | Portable route | What it checks |
| --- | --- | --- |
| [Two-row inner](results/two-row-inner/README.md) | `python3 -B results/two-row-inner/code/check_two_row.py --output /path/to/new-check.json` | Complete historical control roster: cycle/transfer products, parity states, majorization, original tableaux, point/empty and omission cases |
| [One triangle](results/transportation-developments/README.md) | `python3 -B results/transportation-developments/code/verify_triangle.py --output /path/to/new-triangle-check` | Entire fixed sign certificates, full initial-slope arrays, symbolic finite polynomial identities and omission controls; analytic proof supplies arbitrary n |
| [Interacting rank seven](results/overlap-families/README.md) | `python3 -B results/overlap-families/code/verify_interacting.py --full` | Complete finite wall/cone/support/derivative certificate; explicit separate replay |
| [Root square](results/root-square/README.md) | `python3 -B results/root-square/code/reproduce.py --output /path/to/new-check.json` | Every stored selected endpoint/gain join, complete reserve/exception accounting and fresh low-index arithmetic; no full high-index regeneration timing claim |
| [Four letters](results/four-letter/README.md) | Exact and symbolic commands in its guide | The older A82 route retains its SymPy dependency. The current all-height/collar route is standard library; only the central low-three extension uses installed SageMath. |

`python3 -B verification/check_recent_sources.py --module MODULE` checks complete
local file/hash/size membership for one new module. It authenticates bytes,
not mathematical validity. The new leaf source maps exclude themselves, and
parent source maps bind their actual bytes without cycles. Wrong-hash, wrong-size
and omitted-file controls are separate publication checks.

The [dependency record](results/research-progress/DEPENDENCIES.md) includes the complete older absorber, crossing and A71 finite closures with portable trusted checkers. Fresh export checks are recorded per module in
VERIFICATION.json; a missing or pending record is not a successful reproduction.
No generic/full-repository suite is required for this update.

The complete [A55-A57 closure guide](results/research-progress/A55-A57-REPRODUCIBILITY.md),
[A60-A61 certificate guide](results/transportation-developments/certificates/a60-a61/README.md)
and [A70 U12 cone/G guide](results/transportation-developments/code/a70-u12/README.md)
provide the explicit portable routes and their actual source/arithmetic limits.


## Current witness and corrected-scope packages

| Package | Command from repository root | Exact scope |
| --- | --- | --- |
| Numerator witness | `python3 -B results/numerator-counterexample/reproduce.py` | Two raw-input models, degree-six/saturated-lattice certificate, all t=0…12 and historical certificate checker |
| Classical stretching | `python3 -B results/classical-stretching/reproduce.py` | Independent character counts and exact all-n check of retained symbolic certificates; add `--full` with installed `ISCC` to regenerate them |
| Complete auxiliary examples | `python3 -B results/compensation-examples/reproduce_auxiliary.py` | Original and congruence-lattice counts, all coefficients and wrong-coset/index controls |
| Complete content transfer | `sage -python results/compensation-examples/code/reproduce_content_gain.py /path/to/new-output` | All three raw LR parents against complete interval counts, exact degree-six vectors and full gain |
| Hive identification | `python3 -B results/hive-identification/reproduce.py` | All seven 84-row controls, full supplied Horn data, saturated charts and twelve corruption refusals; no universal IC proof |
| Current family extensions | `python3 -B results/overlap-families/code/reproduce_current.py --output /path/to/new-output --sage /path/to/sage` | All 26 selected all-height/connected/unequal-generator/three-factor steps, including independent complete arrays and symbolic/negative controls |
| Ambient-band finite extension | `python3 -B tooling/ambient_band/reproduce.py /path/to/new-output` | All 63 selected stages; accepted B12/C scalars are inputs, not a fresh Laurent run |

Use fresh output directories. These are separate targeted routes, not additions to the five-module root `reproduce.py`. Current checks used Python 3.14.8, SageMath 10.9 and barvinok/iscc 0.41.8 where required; the standard-library commands need Python 3.11 or later. All-size conclusions rest on the stated complete proofs and their exact finite premises, not on successful samples alone.
