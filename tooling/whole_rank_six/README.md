# Verify the rank-six theorem

Start with the [mathematical proof](../../results/rank-six-positivity/PROOF.md)
and [verification map](../../results/rank-six-positivity/VERIFYING.md). Choose
the depth of computation you want. All commands run locally and install nothing.

| Route | What it checks | Prerequisites and observed cost |
| --- | --- | --- |
| [Closure calculus and witnesses](closure/README.md) | Exact closure for every physical row set; constructive legal boundaries and edges | Python 3.11+, standard library; about 5 seconds |
| Original cone and boundary examples | All 45 rhombi, 166 rays and six isometries; edge, padded interval, empty and point examples | Python 3.11+, standard library; about 3.5 seconds |
| Small coefficient components | Complete c6–c9 finite premises, with independent scalar algorithms | Python, C++17, GMP; about 96 seconds |
| [Support roster counts](#count-the-support-roster-from-the-definitions) | Counts of the independent sets of one to nine normal directions and of their orbits, from the definitions; the retained nine-normal orbit total of the linear certificate | Python and a C compiler; about 42 seconds |
| Complete supplied-scalar fields | Geometry, original primitive action and exact inequalities for c1–c5 | Versioned numerical data plus Python/C++17/GMP; tens of minutes |
| [Complete scalar regeneration](scalars/README.md) and [lower chain](lower/README.md) | Every analytic scalar premise and its complete lower dependencies | Same data and tools; substantial computation, with measured costs below |

Times are measurements on an Apple Silicon host with 24 GiB RAM, sometimes
under concurrent load. They are not promises for another machine. The small
commands each certify their stated component; the whole theorem joins all
components to the analytic argument.

## Begin without downloading numerical archives

Run from the repository root, choosing fresh output directories with existing
parents, outside the source tree:

```sh
python3 -B tooling/whole_rank_six/geometry.py --out /path/to/new-geometry-run
python3 -B tooling/whole_rank_six/verify.py small --out /path/to/new-small-run
```

The first needs only Python. The second also requires an installed C++17
compiler (`c++`) and GMP development headers/libraries. Use
`--gmp-prefix /path/to/prefix` and `--cxx /path/to/compiler` if needed.
An existing standard Homebrew GMP installation is detected on Apple Silicon.
The process wrappers target macOS or Linux and use POSIX process groups; the
observed publication executions used macOS on Apple Silicon. Use unoptimized
Python: do not set `PYTHONOPTIMIZE` or pass `-O`.

The small coefficient command enumerates every one-, two- and three-normal
support using two exact scalar algorithms, then all 102,297 independent
four-normal supports. It checks 381 saturated kernels and 14,067 primitive
incidences in the sixth-coefficient field. Exact minima are `1/2`, `1/9`,
`1/144`, and `164999999111/491400000000000`. Every c6 row must be at least
`1/3000`, and the command refuses unless the c9, c8 and c7 minima are at least
their bounds `1/2`, `1/9` and `1/144`; it records those three exact minima and
bounds under `margins` in `RESULT.json`. Dependent complements are included.
`python3 -B tooling/whole_rank_six/test_small_margins.py` checks that gate on
synthetic receipts, without compiling or running the components.
`PASS_COMPLETE_SMALL_COMPONENTS` covers c6–c9; c10 is the volume term.

## Count the support roster from the definitions

The paper bounds the linear coefficient below by a constant times the sum of
the normalized volumes of the hive's actual edges (its equation `eq:bounds`
with k = 1). The certificate behind that bound is indexed by supports:
independent sets of the hive's 42 interior normal directions, and for the
linear coefficient every retained set of nine. The programs below that check
the certificate count those supports from stored data. The lower chain's
topology step reports, from the stored atlas and support tables, both the
independent sets of up to seven directions and the independent orbit
representatives among them, but its wrapper checks only that step's status and
range, so its seven-normal orbit total is not compared with the published
2,999,563. The c1 command's
coverage step counts the eight- and nine-normal supports from the supplied
rosters, and `c1.py` compares those totals with the published 62,868,270 and
163,364,983. It checks that every such support is reached from the stored
roster of 2,999,563 seven-normal orbit rows; its status,
`PASS_COMPLETE_EXTENSIONS_GIVEN_COMPLETE_Q7`, means complete, given that the
roster is. This check computes these numbers from the paper's definitions, with
no stored data, and compares them with the published ones:

```sh
python3 -B tooling/whole_rank_six/roster_count/verify.py --out /path/to/new-roster-count
```

It needs Python and a C compiler (`cc`, or `--cc /path/to/compiler`), with no
GMP and no download. The program is plain C99; it has been compiled and run
only with Apple Clang 21 on macOS (Apple Silicon). It took 42 seconds on the
publication host, with a peak of about 2 MB for the counting program. Before
compiling, the wrapper checks the program's source and the closure certificate
against the SHA-256 pins in [INPUTS.json](roster_count/INPUTS.json), whose own
digest and pins must equal what [VERIFICATION.json](VERIFICATION.json) records
for this check and for the certificate; it refuses any difference, writes the
verified source to a new read-only file in a private directory, and compiles
that file. The pins catch a change to the program or the certificate, alone or
together with its pin. They cannot catch the files, the pins and
VERIFICATION.json all edited together; against that only the release's own tag
fixes the bytes. The geometry control (`--control perturb-row`) needs only the
source. The program,
[roster_count.c](roster_count/roster_count.c), builds the hive of the
paper's Section 2: the 28 heights of the triangle, its 45 rhombus inequalities
(two unit triangles sharing an edge, obtuse corners minus acute corners, checked
against the paper's explicit A, B and C rhombi), the ten interior coordinates,
the 42 interior normal directions (three of them carried by two rows each) and
the six permutations of the barycentric coordinates. For each q from 1 to 9 it
counts exactly the independent q-sets of directions and their orbits under the
six permutations. Rank is decided in 64-bit integers: the kernel updates, the
inner products, the height slacks and the rank of the rhombus forms check
every product, sum and difference for overflow, and the remaining integer
arithmetic is bounded by construction (rhombus coefficients of magnitude at
most 2, identity sums over at most 64 rows of them, input values of at most
1,000,000, counters below 2^32). The orbit
counts are confirmed by the orbit–stabilizer theorem and Burnside's lemma.

The wrapper compares the counts with the numbers the package rests on: 2,999,563
seven-normal orbits (the roster's row count); 62,868,270 and 163,364,983
eight- and nine-normal supports (the totals `c1.py` requires); 10,480,218 and
27,230,728 eight- and nine-normal orbits; and the smaller counts the paper and
[VERIFICATION.json](VERIFICATION.json) record, such as 42, 849 and 10,994
supports of one, two and three normals. A table in
[verify.py](roster_count/verify.py) gives each compared number beside the line
that records it, and `RESULT.json` lists every comparison with the computed
value. Any difference refuses; `PASS_COMPLETE_ROSTER_COUNT` means every number
agrees.

A second part, reported separately, reads one small file: the
[closure certificate](closure/CLOSURE-CERTIFICATE.json). The counting program
first checks that each of its 166 heights satisfies all 45 rhombus inequalities
and that each of its 103 identities is an exact equality. Then, for each of the
27,230,728 nine-normal orbits and each of the 46,327,714 physical branches over
them, it decides retention (the closure's normals have rank nine) twice: with
the closure bounded above by the heights and below by the identities. The two
bounds must give the same retention decision on every branch. An orbit is
retained when at least one of its branches is, and the retained orbit total
must be 13,325,662. A disagreement is reported with its first instance.

The check does not read or validate the roster files of the numerical data
release. It establishes the numbers that the roster's row count and the
coverage check's totals are compared with. It computes no scalar and no field.
[test_roster_count.py](roster_count/test_roster_count.py) runs the full check,
a control with one recorded number changed, a control with one rhombus row
altered, a control without the six-row identity (the lower bound then retains
106 orbits the upper bound excludes, and the check reports the first), an
independent slow Python enumeration of the sets of at most three directions,
and the refusals: optimized Python, an unusable output directory, a changed
source or certificate, a missing or failing compiler, a counter that fails
after writing, a truncated report, and malformed input to the counting
program. It takes under two minutes. The check was added in the amended edition
of December 2026, after a reading of the paper found that no shipped program
computed these counts from the paper's definitions with no stored data and
compared them with the published numbers.

The c1 run's receipt, which [VERIFICATION.json](VERIFICATION.json) cites under
`evidence.c1_full` by its path in the project's research archive, is now
included as a byte copy, [c1-complete/RESULT.json](c1-complete/RESULT.json)
(2,418 bytes, SHA-256
`944a6cb1488cb56aa7a0959be7668ffd1ca5779a54d71ff8644836c9c07d44c4`, the digest
that entry records). It gives the exit status, duration and peak memory of each
step of the complete run of 25 September 2026, not the counts or the exact
minimum. Its status, `PASS_COMPLETE_C1_GEOMETRY_FIELD_AND_EXTENSIONS`, is the
name used by the driver of that run, whose step names and fields the receipt
carries; the shipped `c1.py` runs the same classification, field and coverage
programs and names its success `PASS_COMPLETE_C1_SUPPLIED_SCALAR_CERTIFICATE`.
This repository's records do not say why the two names differ.

## Restore the complete numerical data

The data's version is **rank-six-2026-09-25-v1**, unchanged since September: the
amended edition of December 2026 (tag `rank-six-2026-12-v2`) uses the same data,
and its code carries the corrected margin checks described in the
[verification guide](../../results/rank-six-positivity/VERIFYING.md#the-corrected-verifier).
Its nine files
`rank-six-data-01.tar.gz` through `rank-six-data-09.tar.gz` contain 1,842
mathematical inputs. [DATA-ASSETS.json](DATA-ASSETS.json) supplies every archive
and member size and SHA-256. Total download is **4,985,772,426 bytes**; the
restored tree is **14,054,651,154 bytes**. Allow at least 30 GB free for archives,
restored inputs and ordinary checking outputs; optional producer regeneration
needs additional space. These assets are attached to the release
[rank-six-2026-09-25-v1](https://github.com/chris-hadad/lr-stretching-results/releases/tag/rank-six-2026-09-25-v1).
The old finite-box archives and the separate 4×5 companion are different datasets.

Download all nine archives into one directory, then:

```sh
python3 -B tooling/whole_rank_six/restore.py \
  --archives /path/to/downloaded-archives --out /path/to/rank-six-data
```

The destination must be fresh and outside the source/archive trees. The
restorer checks every archive before writing output, then checks every member.
Missing, duplicate, unsafe, changed or incomplete data cannot yield a complete
restoration. The publication round trip restored every member and independently
rehashed it. Restoration alone establishes byte identity, not the theorem.

## Check all coefficient fields

Set these two paths in your shell. The work directory must have an existing
parent and must not already exist:

```sh
SLR_DATA=/path/to/rank-six-data
SLR_WORK=/path/to/new-rank-six-check
mkdir "$SLR_WORK"
python3 -B tooling/whole_rank_six/c1.py --data "$SLR_DATA/c1" --out "$SLR_WORK/c1"
python3 -B tooling/whole_rank_six/lower/replay.py --asset-root "$SLR_DATA/lower" --output "$SLR_WORK/lower" --phase c3-core
python3 -B tooling/whole_rank_six/lower/replay.py --asset-root "$SLR_DATA/lower" --output "$SLR_WORK/lower" --phase c2-field
python3 -B tooling/rank6_certificates/verify.py --full --out "$SLR_WORK/c4-c5"
python3 -B tooling/whole_rank_six/verify.py small --out "$SLR_WORK/c6-c9"
```

The c1 command reconstructs the complete cone, every physical branch, the
original correction action and the full q7→q8→q9 domain/extension coverage.
Its finite sign domain has 13,325,662 retained orbit rows, within the complete
27,230,728-row roster. The new public c3 and c2 commands cover all 2,999,563
and 10,480,218 field rows respectively, and each requires every exact β to be
at least 1/200,000,000; the c2 command folds its range minima and records the
exact minimum in its complete receipt. The c4/c5 command includes complete
regeneration of its 333,769 local types. Each phase has a precise complete
receipt and retains its original-lattice interpretation.

## Regenerate the remaining scalar premises

Continue in the same `SLR_WORK/lower` directory, with phases in this order:

```sh
python3 -B tooling/whole_rank_six/lower/replay.py --asset-root "$SLR_DATA/lower" --output "$SLR_WORK/lower" --phase c3-analytic
python3 -B tooling/whole_rank_six/lower/replay.py --asset-root "$SLR_DATA/lower" --output "$SLR_WORK/lower" --phase h8-small
python3 -B tooling/whole_rank_six/lower/controls.py --asset-root "$SLR_DATA/lower" --output "$SLR_WORK/lower"
python3 -B tooling/whole_rank_six/lower/replay.py --asset-root "$SLR_DATA/lower" --output "$SLR_WORK/lower" --phase h8-full
python3 -B tooling/whole_rank_six/lower/q8_rhs_replay.py --asset-root "$SLR_DATA/lower" --output "$SLR_WORK/lower"
python3 -B tooling/whole_rank_six/scalars/replay.py --distribution "$SLR_DATA/c1" --lower-assets "$SLR_DATA/lower" --out "$SLR_WORK/scalars" --mode check-all --workers 1
```

The lower chain verifies all 1,988,979 q1–q7 types and their 4,706,329 jet slots,
then 19,271,753 additional level-ordered H8 slots, and all 6,958,562 q8
scalar types at two covectors. The last command authenticates all 8,947,541
lower cache entries and independently recomputes every q9 scalar in all 455
consecutive ranges. It includes each full image lattice and exceptional
finite-character correction. The [scalar guide](scalars/README.md) explains
parallelism, the optional more expensive producer mode and diagnostic-only runs.

Successful analytic child durations totaled about 24.5 minutes for c3 jets,
3.15 hours for H8, 2.20 hours for q8 and 20.66 hours for q9. These are sums of
elapsed child timers, not measured CPU time. The complete q9 stage took 3.49
wall hours with up to six children. Defaults are serial; account for other
applications before increasing concurrency. Full regeneration is deliberately
separate from the faster supplied-scalar field checks.

## Evidence and scope

[VERIFICATION.json](VERIFICATION.json) records complete scientific domains,
source bindings, fresh exports, data restoration and refusal controls. The
complete mathematical engines were replayed on isolated inputs. The final
portable lower wrapper additionally ran complete c3 core, complete c2 field,
small H8 levels, all six scientific controls and a diagnostic q8 shard from a
clean export. The c2 margin gate was added after those runs; their recorded c2
range results refold to the exact minimum about 8.778990400778063e-9, 1.7558
times 1/200,000,000, without a rerun of the sweep ([lower guide](lower/README.md)).
The final q9 parallel wrapper received actual interruption and
partial-result checks; its full 455-range computation is recorded under the
separate complete driver. Those implementation scopes are kept explicit.

The programs use bounded owned child groups and fresh output, and refuse
incomplete coverage. Preserve failed or interrupted work before diagnosing it.
The [formalization status page](../../results/rank-six-positivity/FORMALIZATION.md)
states what Lean's kernel checked before the formalization ended, and what it
never checked. No human peer review or
kernel-checked whole theorem is asserted by these execution records.
