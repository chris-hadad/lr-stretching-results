# Verification of the September 13 researcher edition

This edition was checked from fresh source exports on the same documented
24-GiB Apple Silicon host. [The exact check record](PUBLICATION-CHECKS.json)
lists commands, elapsed parent times, output hashes and the two unsuccessful
preparation attempts. These checks do not replace the earlier complete
[finite-box replay](results/finite-box/REPLAY.json).

| Check | Actual completed scope |
|---|---|
| Data extraction | All ten unchanged archives, their hashes and the exact 11,607-file union; about 29 seconds |
| Inventory | Complete required presence/sizes and source/metadata closure; about 1.6 seconds |
| Representative finite-box counts | All declared representative regimes, using the existing 120-second scientific child limits; about 133 seconds; no exhaustive sign acceptance |
| Five established modules | Full advertised standalone commands; about 13 seconds |
| New two-row module | All 17 required finite proof cases, 221 ambient coefficient entries, 283 bounded profiles and 1,132 complete character-count comparisons |
| Gap-three algebra | Four bases from 32 determining historical positive values plus eight unused values; complete vectors, positive factors, 40 joint coefficients and the negative auxiliary correction |
| Transportation algebra | Seven full vectors, 133 positive coefficients, 108 positive nonconstant shell coefficients, 14 unused historical positive checks and seven strict-interior witnesses |
| Structural refusals | Fifteen exact-domain, missing/duplicate-input, altered-hold, inexact-count and witness-margin checks |
| Quintic illustration | Both identities verified on all six monomial basis elements and the worked simplex fractions |
| Tools | Current examples, all 60 named current-interface/research controls, complete recorded rank-eight consistency, and six rectangular nonvanishing scalar values |
| Recipient failures | Missing archive/data, interrupted preparation, changed frozen parameters and an unrecorded call directory refused; incomplete observations preserved |

Gap-three and transportation checks recompute algebra from historical accepted
count values. They do not freshly enumerate those underlying counts. The
two-row bounded profile controls share the proved character identity; the
all-rank result also needs its full analytic proof. The rank-eight check uses
recorded data. These distinctions are part of the verification claim.

The first recipient-failure fixture recognized only one refusal label and
failed on the production controller's correct `REFUSED` response. Its corrected
successor passed in a new directory. An initial documentation check also
caught an incorrect example filename; the guide now uses the actual path,
whose execution passed. Both unsuccessful attempts remain in the record;
neither indicated a changed mathematical result.

The linked structural and quintic scripts are the reproducible positive and
negative checks. The [portable recipient fixture](verification/recipient_failures.py)
accepts explicit module, data and new workspace roots and exercises the same
five refusal cases plus a positive inventory control. It retains the original
refusal semantics, while removing the original fixed host paths.

Primary mathematical citations were checked against the stated source
versions. These computational and source checks are distinct from external
human mathematical review. The [review record](EDITION-REVIEW.md) describes the scope of the independent
AI review and a corrected provenance attribution.

## Final edition, 8 December 2026

The checks below were run on 7–8 December 2026 (local time) on the final content
of this edition, before publication, from the repository root on a 24-GiB Apple
Silicon host. Each command ran under a 600-second wall limit and a 4,096 MB
memory cap with one thread. The `final_edition` entry of
[the exact check record](PUBLICATION-CHECKS.json) lists each command, its exit
code, elapsed time and output hashes. Every check below exited successfully.
The full set of checks was run again after this record was written, with the
same results.

| Check | Actual completed scope |
|---|---|
| Root source map | All 2,450 tracked files other than the map match their rows, the rows are exactly the tracked files, and all 44 module-map entries match; about 1 second |
| Module source maps | `verification/check_recent_sources.py` passes for all 13 listed modules, including the new research-record and check-record modules, each in under two seconds; its 9 unit tests pass. An independent read-only checker compared the 1,337 rows of the 36 module maps (overlapping the 13) that list files by path, size and SHA-256, with no mismatch; it skips 794 rows in other forms and 7 maps without such a list. A walk that reads every form compared all 5,959 pins that stand beside a file path in the repository's 1,215 JSON files, map histories and source records aside, with no mismatch; about 5 seconds |
| Rank-eight data | `tooling/check_rank8_data.py` complete: 253 coefficient identities against the recorded data; about 1 second |
| Five established modules | `reproduce.py` reproduced all five; about 12 seconds |
| Quintic illustration | `examples/sign_completion.py`; under a second |
| Changed modules' checkers | Numerator witness `reproduce.py` passed (about 6 seconds); the identification theorem's example checker (three cases) and the module's `reproduce.py` (seven fixed cases and its corruption controls) passed (under a second and about 2 seconds); the methods supplement's source authentication covered its 55 files |
| Publication failure controls | The three test files match their pins in `tests/VERIFICATION.json`; 6, 8 and 5 tests pass (about 3, 2 and 12 seconds) |
| Whitespace | `git diff --check` against the 3 December edition is clean |
| Links | 828 relative links and heading anchors in the 38 Markdown files this edition changes resolve |
| Markers | No editorial marker remains in any Markdown or JSON file; the search's own exit code is judged, so a search error fails |

Not run: the methods supplement's scientific replay, which needs Sage.

These are byte, membership, software and recorded-data checks. They do not
replace the mathematical verification routes of each module, and they are
distinct from external human mathematical review.

## Amended edition, December 2026

The checks below were run on 12 December 2026 (US Eastern) on the content of
the amended edition (tag `rank-six-2026-12-v2`), before publication, from the
repository root on the same 24-GiB Apple Silicon host. Each command ran under a
600-second wall limit and a 4,096 MB memory cap. The `amended_edition` entry of
[the exact check record](PUBLICATION-CHECKS.json) lists each command, its exit
code, elapsed time and output hashes, and the commit checked. Every check below
exited successfully.

| Check | Actual completed scope |
|---|---|
| Source maps | By a check script that is not part of this repository: all 2,457 tracked files other than the root map match their rows, the rows are exactly the tracked files, and all 44 module-map entries match; the 1,716 rows of the module maps that list files by path, size and SHA-256 match, with 794 rows in other forms skipped and 7 maps without such a list; every one of the 3,261 pins beside a file path in the 1,216 tracked JSON files matches its file, histories and source records aside; about 6 seconds |
| Module source maps | `verification/check_recent_sources.py` passes for all 13 listed modules, each in under a second; its 9 unit tests pass |
| Rank-eight data | `tooling/check_rank8_data.py`: 253 coefficient identities against the recorded data; about 2 seconds |
| Five established modules | `reproduce.py` reproduced all five; about 12 seconds |
| Quintic illustration | `examples/sign_completion.py`; under a second |
| Roster-count check | `tooling/whole_rank_six/roster_count/verify.py` printed `PASS_COMPLETE_ROSTER_COUNT`, both parts agreeing with the recorded numbers (about 43 seconds); its 19 tests pass (about 106 seconds) |
| Repacked source archive | From the extracted archive: the closure certificate, the minimum-six exhaustion, the constructive controls and the complete c6–c9 finite premises passed (about 3, 2, 1 and 36 seconds); its two TeX files built with pdfLaTeX in three passes, 26 pages, with no warning on the third pass |
| Publication failure controls | The three test files match their pins in `tests/VERIFICATION.json`; 6, 8 and 5 tests pass (about 4, 3 and 13 seconds) |
| Whitespace | `git diff --check` against the final edition's tag `final-edition-2026-12-08` is clean |
| Links | By a check script that is not part of this repository: 424 relative links and heading anchors in the 15 Markdown files changed since the final edition resolve |
| Markers | No editorial marker remains in any tracked Markdown or JSON file; the search's own exit code is judged, so a search error fails |

The full set of checks was run again after this record was written, through
the same wrapper: every check exited successfully, with byte-identical output
except the links check, which then also covered this page (16 Markdown files,
430 relative links and anchors, all resolving).

On 13 December 2026, before publication, the Lean library's commit ids on the
formalization pages and in the paper were replaced by those of its public
repository, and the paper's PDF and source archive were rebuilt (the
[build record](papers/rank-six/BUILD.json) gives the new hashes). The full set
of checks was run again on that content through the same wrapper, with the
four ancillary checks and the pdfLaTeX build from the repacked archive: every
check exited successfully, with output byte-identical to the rerun's except the
test runners' reported times, and the archive's TeX files built to 26 pages with
no warning on the third pass. The `identifier_update` part of the
`amended_edition` entry gives the commit checked and each elapsed time.
After each label page's opening was given a sentence saying that the library's
commit ids are those of its public repository, the full set was run again
through the same wrapper: every check exited successfully, with output
byte-identical except the test runners' reported times and the links check,
which then counted 433 relative links and anchors in the same 16 Markdown files,
all resolving.

Not run: the methods supplement's scientific replay, which needs Sage, and the
checks of the numerator-witness and identification modules, which this update
does not change; the rank-six complete field checks and scalar regeneration,
which need the unchanged numerical data release.

These are byte, membership, software and recorded-data checks. They do not
replace the mathematical verification routes of each module, and they are
distinct from external human mathematical review.
