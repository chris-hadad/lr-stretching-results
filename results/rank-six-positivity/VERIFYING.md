# How to verify the rank-six result

The proof has a short geometric core and a larger exact computation. Start with
the [paper](../../papers/rank-six/README.md) or [complete proof account](PROOF.md).
The support lemma shows why excluded normal supports have zero actual face
weight; the complete balanced identity keeps every incidence. The
[legal-realization converse and closure calculus](GEOMETRY.md) explain exactly
what the retained physical branches mean.

## Choose a route

| Your question | What to read or run | Scope |
| --- | --- | --- |
| Is the new geometric mechanism sound? | Paper Sections 3–4; [closure checker and witness API](../../tooling/whole_rank_six/closure/README.md) | Complete closure for all `2^45` row sets in about five seconds; inspect the separate analytic support/converse arguments |
| Can I independently reconstruct the cone? | `python3 -B tooling/whole_rank_six/geometry.py --out /path/to/new-run` | Exact 45-row/166-ray reconstruction and original-boundary examples, about 3.5 seconds |
| Can I try a complete coefficient certificate quickly? | `python3 -B tooling/whole_rank_six/verify.py small --out /path/to/new-run` | Every finite premise for c6–c9, about 96 seconds; c10 is volume |
| Are the published support counts right? | [`python3 -B tooling/whole_rank_six/roster_count/verify.py --out /path/to/new-run`](../../tooling/whole_rank_six/README.md#count-the-support-roster-from-the-definitions) | The independent sets of one to nine of the 42 normal directions and their orbits, counted from the paper's definitions with no stored data, and the retained nine-normal orbit total from the closure certificate, compared with the published numbers (55 comparisons in all); about 42 seconds with Python and a C compiler. It reads no roster file of the data release and computes no scalar or field |
| Do the supplied fields satisfy every required inequality? | [Complete field commands](../../tooling/whole_rank_six/README.md#check-all-coefficient-fields) | All c1–c5 domains, original lattices, primitive actions and exact inequalities; includes c4/c5 scalar regeneration |
| Can I derive every supplied scalar too? | [Complete lower chain](../../tooling/whole_rank_six/lower/README.md), then [q9 scalar check](../../tooling/whole_rank_six/scalars/README.md) | Every analytic scalar and proper lower dependency; the expensive route |
| What was actually executed and reviewed? | [Verification record](../../tooling/whole_rank_six/VERIFICATION.json), [contribution map](CONTRIBUTIONS.md) | Complete scientific replay, exact wrapper-test scope and independent AI review; human peer review and formalization remain distinct |

All example output paths must be fresh and have existing parents. Run shell
commands from the repository root unless a module explicitly says otherwise.
The [tool guide](../../tooling/whole_rank_six/README.md) lists prerequisites,
data restoration, exact phase order, storage and measured costs. The closure
checker needs only Python; the larger coefficient checks need C++17 and GMP.

## What has been checked

The linear component covers all 27,230,728 nine-normal orbit rows and all
46,327,714 physical-row branches. Its retained domain is 13,325,662 rows,
representing 79,940,357 original supports. The field has 20,960,436 integer
coordinates and denominator 60,000,000,000. Its exact minimum is

```math
\frac{40142888690844119591010700379369}
{40149066134252712057708583296000000000}
>\frac1{2\,000\,000}.
```

The full original action was reconstructed independently of the stored sparse
operator. Complete q7→q8→q9 extension joins establish coverage rather than
relying on row counts alone. All 455 q9 scalar ranges were independently
recomputed, including every original image lattice and exceptional character.

The coverage check's status, `PASS_COMPLETE_EXTENSIONS_GIVEN_COMPLETE_Q7`,
means complete given that the stored roster of 2,999,563 seven-normal orbit
rows is. The roster-count check added in the amended edition computes, from the
paper's definitions and with no stored data, the counts of independent sets of
one to nine directions and of their orbits, among them 2,999,563 seven-normal
orbits and the 62,868,270 and 163,364,983 eight- and nine-normal supports the
c1 command requires, and compares each with the published number. It does not
read or validate the roster files of the numerical data release: it establishes
the numbers that the roster's row count and the coverage totals are compared
with. A second part reads the closure certificate and recomputes the retained
total of 13,325,662 nine-normal orbit rows, with the closure bounded above and
below. The [tool guide](../../tooling/whole_rank_six/README.md#count-the-support-roster-from-the-definitions)
states its scope, its pins and its controls.

The lower chain separately checks all 1,988,979 q1–q7 types, their 4,706,329
analytic jet slots and 19,271,753 additional H8 slots; it regenerates all
6,958,562 q8 scalar types at two covectors. Every one of the 8,947,541 entries
in the q9 lower cache is matched to those exact sources. Complete c2/c3 fields,
the standalone c4/c5 reconstruction and the compact c6–c9 certificates finish
the finite assembly. The constant term and the actual degree rest on classical
Ehrhart facts, which the manuscript states and cites and transfers to the
rational hive by period-one polynomiality; padding, the empty and point cases
and the finite-to-universal implication are treated in the manuscript.

## Data and measured cost

The main data package has nine archives totaling 4,985,772,426 downloaded bytes
and 14,054,651,154 restored bytes. It contains every one of the 1,842 required
input files, identified by [the asset manifest](../../tooling/whole_rank_six/DATA-ASSETS.json).
No private research checkout is required. The small geometry, c6–c9 and
roster-count checks use only the Git source snapshot.

The fresh public c1 geometry/classifier/action/coverage run took 21.49 minutes;
the complete fresh c4/c5 run took 23.06 minutes under concurrent load. The final
portable c3 core and c2 field phases took about 58 and 111 seconds. Full q9
scalar checking took 3.49 wall hours with up to six children and 20.66 aggregate
child-hours. Complete c3/H8/q8 analytic stages add about 5.76 aggregate
child-hours. These sums use elapsed child timers, not measured CPU time, and
do not predict performance on another host.

The public adapters make these routes portable. Complete long mathematical
engines were run on isolated source/data copies. The final lower convenience
wrapper also ran complete c3 core, complete c2 field, small H8, six scientific
controls and a diagnostic q8 shard. Its entire long H8/q8 orchestration was not
repeated after the portability changes. The final scalar parallel wrapper
completed actual ranges and passed cancellation/partial-result controls;
the complete 455-range scientific run used the separately recorded full driver.
The verification record preserves those distinctions and source equivalence.

The nine data archives are unchanged since September. They are assets of the release [`rank-six-2026-09-25-v1`](https://github.com/chris-hadad/lr-stretching-results/releases/tag/rank-six-2026-09-25-v1); the release `rank-six-2026-12-v2` of the amended edition attaches no data, and its code uses the same [asset manifest](../../tooling/whole_rank_six/DATA-ASSETS.json), which is labelled with the September version.

## The corrected verifier

The paper's first edition was released on 25 September 2026 with the tag `rank-six-2026-09-25-v1`; its amended edition of December 2026 has the tag `rank-six-2026-12-v2`. A reading of the published package during the Lean formalization found four defects in its verifier:

1. The c2 replay checked that the corrected values were nonnegative, not that they reached ε₂ = 1/200,000,000.
2. The c7–c9 checks required each value to be positive, not to reach ε₇–ε₉.
3. The c2 replay added signed violation counts, so a +1 and a −1 could cancel and pass.
4. The c3 analytic check had the same pattern, checking its counts only as totals.

Beside them were gaps in the record: the c2 margin certificate was neither shipped nor cited, the c3 field result was not shipped, and the c3–c5 exact minima were not recorded in the whole-rank verification record. All four defects are fixed in the code at the tag `rank-six-2026-12-v2`, and the gaps in the record are filled; the September release still carries the earlier verifier. Every margin holds. The c2 minimum is about 1.7558 times ε₂, established from the c2 certificate, whose range minima were recomputed, and each of the c7, c8 and c9 minima equals its bound exactly. Every shipped c2 receipt reports zero violations. Under the corrected checks, the small c6–c9 command was run again from the repacked source archive on 28 October 2026 and passed, and the recorded c2 range results were refolded to the exact minimum; the exact c2 sweep was not run again. The [formalization status page](FORMALIZATION.md#what-the-formalization-found-in-the-published-proof-and-package) gives the account of record.

**How to read the verification record.** [VERIFICATION.json](../../tooling/whole_rank_six/VERIFICATION.json) is labelled `"version": "rank-six-2026-09-25-v1"` and `"as_of": "2026-09-25"`, but it also records the margin gates added on 28 October 2026 (each with its `margin_gate_added` date), the c3–c5 minima recorded then, and the roster-count check added on 12 December 2026 (its `roster_count` entry). It is a record and is kept as written: read each entry by its own dated fields, not by the file's label.

**The linear certificate's run receipt.** The record's entry for the linear certificate (`evidence.c1_full`) cites a run receipt by its path in the project's research archive. Since the amended edition a byte copy of it is in this repository, [c1-complete/RESULT.json](../../tooling/whole_rank_six/c1-complete/RESULT.json), with the SHA-256 that entry records. It gives the exit status, duration and peak memory of each step of the complete run of 25 September 2026, not the counts or the exact minimum. Its status, `PASS_COMPLETE_C1_GEOMETRY_FIELD_AND_EXTENSIONS`, is the name used by the driver of that run; the shipped wrapper `c1.py` runs the same classification, field and coverage programs and names its success `PASS_COMPLETE_C1_SUPPLIED_SCALAR_CERTIFICATE`, and the repository's records do not say why the two names differ. The exact minimum the record gives is the one shown above; a reader confirms it by running the c1 command of the [complete field checks](../../tooling/whole_rank_six/README.md#check-all-coefficient-fields).

## What the trust boundaries mean

File hashes establish identity. Supplied-scalar field checks establish exact
inequalities and complete geometry conditional on those scalars. Full scalar
regeneration establishes the scalar predicates from the stated analytic
recurrences. The manuscript connects those finite predicates to the LR theorem.

Missing rows or tails, changed values, malformed lattice data, zero fields,
invalid propositional additions, and altered identities have explicit refusal
controls. Failed or interrupted runs cannot yield complete coverage. These
tests seek plausible failure modes; their success is not a guarantee against
every possible implementation error.

The mathematical proof received independent internal AI review, including the geometric strengthening. External human peer review remains open. The result's main verification is this computer-assisted proof. A Lean formalization of the theorem was ended on 11 December 2026, before it reached an unconditional kernel-checked proof. Lean's kernel accepts the theorem's tableau-count polynomial statement, which is positivity alone without the quantitative bounds, as a consequence of four finite certificate statements, for c₁ to c₄; the library proves those for c₅ to c₁₀, and its public form holds no placeholder. The statements for c₄ and c₃ are kernel-checked in separate packages under the limits their records state, and no record shows those packages applied to the conditional theorem. c₂'s certificate was built twice and never audited, and carries no label; c₁'s was never built as a Lean proof. The formalization page gives the statement, each coefficient's label and record, and what Lean never checked. [Formalization status](FORMALIZATION.md)

The [Lean library](https://github.com/chris-hadad/KttRankSix) is published at that exact status, at the tag `public-form`, under the Apache-2.0 licence.

To report an issue, give the source version, exact claim or row, command and observed output.

[Main result](README.md) · [Algorithms](ALGORITHMS.md) · [All results](../../RESULTS.md)
