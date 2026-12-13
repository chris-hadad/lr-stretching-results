# Rank-six coefficient positivity: paper and proof package

**[Read the 26-page preprint (PDF)](rank-six.pdf)** ·
**[Download its source archive](rank-six-preprint-source.tar.gz)**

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

## The amended edition

This is the edition of December 2026: the text of 25 September 2026 with the
changes its Appendix A lists. No theorem's statement, hypothesis or constant
and no step of a proof was changed; where a proof used a step without stating
it, the step is now stated, with a citation, a pointer to its proof in the
paper, or a short argument. The amendment adds:

- the status of the general conjecture: Y. Xin's preprint, which claims counterexamples with outer partitions of 372 and 374 parts, and this project's two checks of it (Section 1.3), with the abstract and the introduction brought into line;
- an account of which parts of the argument hold at every rank and which rest on the finite rank-six data, with one conditional remark on the reported counterexamples (Section 8.1);
- the steps the first edition used without stating or citing them, among them the Ehrhart facts and hive boundedness, the precise statements of the cited theorems that are used, and the base of the coverage chain (Sections 2–6);
- an exact statement of what the coverage verifier checks (Section 6);
- a verification section that points to this edition's package, its corrected verifier and its new roster-count check, and names the four defects found in the first edition's verifier (Section 7);
- a formal-verification subsection rewritten from the status of record of the Lean formalization (Section 7.1);
- the statement on AI assistance, and acknowledgments.

The first edition, of 25 September 2026, is the tag
[`rank-six-2026-09-25-v1`](https://github.com/chris-hadad/lr-stretching-results/tree/rank-six-2026-09-25-v1/papers/rank-six),
with its 16-page PDF and its source archive. This edition's tag is
`rank-six-2026-12-v2`, and its repository links identify that release.
[Versions and citation](../../SHARING.md)

## Source, build and verification

The editable sources are [rank-six.tex](rank-six.tex) and
[geometry-strengthening.tex](geometry-strengthening.tex). Both are required.
The bibliography is inline and all packages are standard LaTeX. Compile the
first file from their common directory using an installed LaTeX engine. This
edition's PDF was built with pdfLaTeX (pdfTeX 3.141592653-2.6-1.40.29, TeX
Live 2026), three passes; the September PDF was built with Tectonic 0.17.0 in
cached, untrusted mode.

The source archive has the two TeX files at its root and small independent
checks under `anc/`. It contains no compiled PDF, logs, private outreach or
build intermediates. The ancillary README gives exact commands for the full
closure certificate, minimum-six exhaustion, constructive controls and complete
c6–c9 finite premises; that README still names the September version. The
larger c1–c5 inputs remain in the separately versioned numerical release,
attached to the release
[`rank-six-2026-09-25-v1`](https://github.com/chris-hadad/lr-stretching-results/releases/tag/rank-six-2026-09-25-v1).

The September tag contains the original source archive (SHA-256 `447b621aa0024d1f2276cbbc4b7fe786f99b63e41c6711d72e2968486988aa54`). On 28 October the archive was repacked with one changed member, `anc/small_rank_six/verify.py`, which now enforces the paper's stated degree-seven through degree-nine lower bounds (SHA-256 `e5fedcaf2fe089c711d138f4ddd8378ef53e564dd1b433de0e748917d4c6cb1f`); both TeX sources and the September PDF kept their bytes in that repack. In December 2026 the archive was repacked again, by the same procedure, with the two amended TeX files and nothing else changed (SHA-256 `fd25fbc4663ca0e6adda85a5c26ca88379e2dfdf35acb385fa9dda76b827b227`); its 21 ancillary members are byte-identical to October's. [September tagged original](https://github.com/chris-hadad/lr-stretching-results/blob/rank-six-2026-09-25-v1/papers/rank-six/rank-six-preprint-source.tar.gz) · [October repack](https://github.com/chris-hadad/lr-stretching-results/blob/final-edition-2026-12-08/papers/rank-six/rank-six-preprint-source.tar.gz)

The September build record covers restored-source compilation, the ancillary checks and visual inspection of all 16 pages. The October revision repeated the complete small-component verifier from the repacked archive. From the December archive, all four ancillary checks were run again and passed: the closure certificate, the minimum-six exhaustion, the constructive controls and the complete c6–c9 finite premises. [Build and revision record](BUILD.json) · [Tagged build record](https://github.com/chris-hadad/lr-stretching-results/blob/rank-six-2026-09-25-v1/papers/rank-six/BUILD.json)

## Status and review

This is an exact computer-assisted proof, with shared classical premises
stated explicitly, and that proof is the result's main verification. Complete
exact finite premises and three independent Astra mathematical review rounds
passed for the first edition. Before this edition's release, its changed
mathematical sentences and its citations were read by fresh AI readers of two
model families, Opus and Codex (the paper's Section 9). External human review
remains open.

A Lean formalization of the theorem was ended on 11 December 2026, before it
reached an unconditional kernel-checked proof. Lean's kernel accepts the
theorem, stated for the tableau count as positivity alone, as a consequence of
four certificate statements, for c₁ to c₄. Those for c₄ and c₃ are
kernel-checked in separate packages under the limits their records state, and
no record shows those packages applied to the theorem; c₂'s certificate was
built twice and never audited, and c₁'s was never built as a Lean proof.
[Formalization status at the stop](../../results/rank-six-positivity/FORMALIZATION.md) · [Lean library](https://github.com/chris-hadad/KttRankSix)

[Verification routes](../../results/rank-six-positivity/VERIFYING.md)
range from a few seconds for the geometry to complete scalar regeneration.
[Related work](../../results/rank-six-positivity/NOVELTY.md) credits Ferudun,
the classical hive and polynomiality theorems, and Berline–Vergne theory.

[Main result](../../results/rank-six-positivity/README.md) ·
[All results](../../RESULTS.md) · [Tools](../../tooling/README.md)
