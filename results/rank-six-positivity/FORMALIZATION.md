# Formal verification of rank-six coefficient positivity

**Status of record at the stop, as of 12 December 2026.** Dates on this page are given in US Eastern time; where a record's own clock is UTC and the UTC date differs, the UTC time is given beside it. The rank-six theorem is proved by the computer-assisted proof in the [rank-six paper](../../papers/rank-six/README.md), and that proof is the result's main verification. A Lean 4 formalization of the theorem ran from September 2026 and was ended on 11 December 2026, before it reached an unconditional kernel-checked proof. This page records what Lean's kernel checked at that point, under which label and with which limits, and what it never checked.

**The four limits of the stop.**

1. **c₁'s certificate was never built as a Lean proof.** Lean's kernel evaluated pieces of it only in measurement runs, at most about 6 per cent of its check pieces in the batches the project's close-out read, and the modules that would assemble them into a proof of `HBeta 1` were never built.
2. **c₂'s certificate was built twice and never audited.** 1,228 of its 60,724 compiled modules have no passing replay receipt, and it carries no label.
3. **No record shows the audited c₄ and c₃ certificates applied to the conditional theorem.** The records show no Lean environment holding the conditional theorem together with any two of the four certificate theorems for `HBeta 1` to `HBeta 4`. Since c₁'s certificate was never built, the theorem with its four hypotheses discharged by proofs has never met Lean's kernel.
4. **The Lean statement is positivity alone.** It does not contain the paper's quantitative lower bounds, among them the edge-length bound on c₁ in the paper's abstract. Even a finished formalization would have left those bounds to the computer-assisted proof.

The sections below give each of these with its record.

## What was formalized

The target is Theorem 1.1 of the rank-six paper ([PDF](../../papers/rank-six/rank-six.pdf)), the paper published in this repository on 25 September 2026, whose edition is the tag `rank-six-2026-09-25-v1`; the paper was amended in December 2026 without changing the theorem's statement. The Lean library is [KttRankSix](https://github.com/chris-hadad/KttRankSix), on Lean 4.34.1 with mathlib at the revisions its manifest fixes. The commit ids on this page are those of that public repository. The project's records, and this repository's editions before its December 2026 update, cite the ids of the project's own copy of the library, whose first commit was corrected before publication; the Lean repository's `COMMIT-IDS.md` maps one to the other. The first audit of the conditional theorem (11 November 2026), the c₄ and c₃ packages and both builds of c₂ were all made against the library at commit `ac2ad588c86ecca8c5aa52b5a172e3d6645a7700` (development id `19a6ead`, the same files), tagged `before-public-form`; the first audit ran at commit `aee2418` (development id `843c7ef`), whose files are identical to `ac2ad58`'s. The library's public form, tagged `public-form`, was audited on 11–12 December 2026 (its build ran from 21:16 on 11 December, 02:16 UTC on 12 December, to 05:26 on 12 December) at commit `8731dc52185e2b7ccec57e1eb10d4a18077f23ef` (development id `389893b`, the same files); it differs from `ac2ad58` by the changes described below (removals, the root's imports, comments and docstrings, and the files added), and the tagged commit differs from the audited one in `README.md` and `COMMIT-IDS.md` alone. A statement on this page about the library names the revision it was checked at.

### The statement

```lean
def Statement : Prop :=
  ∀ la mu nu : Partition6, la.size = mu.size + nu.size →
    ∃ p : Polynomial ℚ,
      (∀ t : ℕ, 1 ≤ t → p.eval (t : ℚ) = (lrCount (t • la) (t • mu) (t • nu) : ℚ)) ∧
      (∀ q : Polynomial ℚ,
        (∀ t : ℕ, 1 ≤ t → q.eval (t : ℚ) = (lrCount (t • la) (t • mu) (t • nu) : ℚ)) → q = p) ∧
      ((hive la mu nu).Nonempty →
        p.natDegree = hiveDim la mu nu ∧ hiveDim la mu nu ≤ 10 ∧ p.coeff 0 = 1 ∧
          ∀ k : ℕ, 1 ≤ k → k ≤ hiveDim la mu nu → 0 < p.coeff k) ∧
      (hive la mu nu = ∅ → p = 0)
```

For partitions $\lambda,\mu,\nu$ with at most six parts and $|\lambda|=|\mu|+|\nu|$, the Lean proposition `KttRankSix.Statement` asserts that there is a unique rational polynomial $P$ whose value at each integer $t\ge1$ is the number of Littlewood–Richardson tableaux of shape $t\lambda/t\mu$ and content $t\nu$, with $\lambda$ the outer partition. If the original hive polytope $H$ of the triple is nonempty, then $P$ has degree exactly $\dim H$, $\dim H\le10$, $P(0)=1$, and every coefficient of $P$ in degrees $1$ through $\dim H$ is strictly positive. If $H$ is empty, then $P=0$. A point hive is the nonempty case with $\dim H=0$.

**Four scope facts.** The statement says exactly this, and these four facts bound what it says:

1. **Positivity only.** The paper's lower bounds $c_k\ge\varepsilon_k\sum_F \mathrm{vol}(F)$ over the actual $k$-faces $F$, the edge-length bound on $c_1$ in its abstract, and the identity $c_{10}=\mathrm{vol}(H)$ when $\dim H=10$ are not in `Statement`. In the paper they are stated after the theorem, as what the proof gives, and in the abstract.
2. **The tableau count.** `lrCount` counts Littlewood–Richardson tableaux. Identifying that count with the Schur structure constant is the Littlewood–Richardson rule, which the library does not prove.
3. **Balanced triples.** `Statement` assumes $|\lambda|=|\mu|+|\nu|$ and asserts nothing about an unbalanced triple.
4. **Positive stretches.** Agreement is asserted only for $t\ge1$. At $t=0$ the statement would be false: every triple counts the one empty tableau, while an incompatible triple such as $\lambda=(1,1)$, $\mu=(2)$, $\nu=\varnothing$ has the zero polynomial.

`Statement` also asserts two things the paper's theorem does not state, the uniqueness of $P$ among rational polynomials and $\dim H\le10$; the reading of 11 November judged both harmless. On 11 November 2026 the statement was compared with the paper's theorem clause by clause by three independent readings, one of them from a second AI model family, and all three found that it matches.

### The theorem Lean's kernel accepts

```text
rank_six_positivity_of_leaves :
  KttRankSix.Assembly.HBeta 1 → KttRankSix.Assembly.HBeta 2 →
  KttRankSix.Assembly.HBeta 3 → KttRankSix.Assembly.HBeta 4 → KttRankSix.Statement
```

The module `KttRankSix.Main.OfLeaves` proves this implication. It was audited twice: on 11 November 2026 in the tree of `ac2ad58`, and on 11–12 December 2026 in the public form at `8731dc5`. Both audits print the same statement. The project's labels describe what has been checked: **KERNEL** means accepted by Lean's kernel with only the standard axioms `propext`, `Classical.choice` and `Quot.sound`; **MODULO** names the hypotheses a kernel-checked theorem still takes toward its target. The theorem is **KERNEL** as a declaration, and **MODULO** its four hypotheses as a step toward `Statement`: given proofs of `HBeta 1` through `HBeta 4`, it supplies a proof of `Statement`, and it has no further hypotheses.

The record is a fresh audit of 11 November 2026. It rebuilt the module's whole import closure, 2,881 modules, from an empty build directory, and confirmed that the build is the commit's text. It compared the elaborated statement with the intended one binder by binder, read `#print axioms` for the theorem, replayed the module through Lean's kernel checker (`leanchecker`) and ran the project's source sweep over the new file in its heuristic form. It did not run the sweep's certifying form, did not replay the closure's other 2,880 modules separately (each was kernel-checked as the audit's own build compiled it), and used no independent kernel. That the re-typed tableau definitions under `Statement` mean what they meant earlier rests on an earlier audit of that layer, not on this one. An independent walk over the 67,234 constants the theorem depends on found none that rests on a placeholder (`sorry`); the same walk from a theorem built on the placeholders found them. Because the audit's own build wrote every compiled library module of the closure from the audited text, and the independent walk agrees with it, the axioms line can be relied on for the library's modules; for compiled files built by someone else, an axioms line alone would not establish the axioms. Mathlib's compiled files were not built by the audit (see the trust base below). The audit is one reading by one AI model family, and it located no defect.

In the proof, the library supplies `HBeta 5` through `HBeta 10`, the tableau-to-hive counting relation, the polynomial and dimension statements, and the argument that turns the local bounds into strict coefficient positivity. A separate rank-at-most-four theorem has a kernel-checked proof of its full tableau and hive target, including the empty case, with no placeholder beneath it; at the public form it depends only on the three standard axioms.

**What `HBeta d` asserts.** As printed by Lean:

```text
def KttRankSix.Assembly.HBeta : ℕ → Prop :=
fun d =>
  ∃ ε h,
    0 < ε ∧
      KttRankSix.Assembly.IsKernelField h ∧
        ∀ (S : Finset (Fin 45)),
          S.card + d = 10 →
            KttRankSix.Closure.hiveSupportTest (KttRankSix.Bridge.Weights.ordRows S) = true →
              ε ≤ KttRankSix.Assembly.betaH h (KttRankSix.Bridge.dirSet S)
```

`HBeta d` says that there are a positive rational $\varepsilon$ and a correction field $h$ satisfying the library's balance condition `IsKernelField` such that the corrected local value $\beta_h$ is at least $\varepsilon$ on every set $S$ of $10-d$ of the 45 hive rows that Lean's support test admits. `IsKernelField` is exactly the hypothesis of the library's correction identity. `HBeta d` is the hypothesis of the library's support theorem `pruned_fixed_relaxation` at $\beta=\beta_h$, with the same support test and size condition, together with $0<\varepsilon$ and `IsKernelField h`, each of which the proof uses. Each `HBeta d` is a closed proposition. A reviewer from a second AI model family computed, with witness rows, that all four support domains at degrees one to four are nonempty, so none of the four hypotheses is true for an empty reason. Whether each is true is what the certificates establish.

Lean's support test `Closure.hiveSupportTest` is not the paper's retained-support condition. The formal records state that the supports it admits form a set narrower than or equal to the paper's retained set. At degree six that containment was computed over every support, with no exception; at degrees one to five the corresponding figures are estimates from samples.

### The library's public form and its audit

On 11 December 2026 (12 December UTC) the library was put in its public form. Compared with `ac2ad58`, thirteen declarations were removed, each with its docstring and its `#print axioms` line. Eight were in `Main/Assembly.lean`: the four certificate statements `hbeta_c1` to `hbeta_c4`, whose proofs were `sorry`, and `hbeta`, `theoremA_positive`, `theoremA_hive` and the unconditional `rank_six_positivity`, which used them, so that `rank_six_positivity : Statement` depended on `sorry` although its own proof text contained none. Five were in `Scalars/Table/Checkers.lean`: four unused soundness statements with `sorry` proofs and one theorem proved from one of them. None of the thirteen was used by the conditional theorem's proof. The four closing `example`s of `Main/OfLeaves.lean` went with them: three compared the conditional theorems with the removed originals, and the fourth applied the conditional theorem to the four `sorry` leaves. One namespace block left empty was removed as well. Apart from those removals and the root file's import lines, comments and docstrings changed and no code changed; a README and an Apache-2.0 licence were added, and the blueprint was given a dated note and a top node naming `rank_six_positivity_of_leaves`. `Statement` and `HBeta` did not change in code.

The default build, the root module `KttRankSix`, now imports the conditional theorem and the certificate theory for c₁ to c₄. Its import closure is 2,983 of the repository's 3,007 modules (the library's 3,006 and the root file). The 24 outside it are `Closure/Unsat.lean`, an inventory of the Mathlib and Lean declarations the project uses (15 modules), an installation check and seven test controls. `Closure/Unsat.lean` holds nine refutations proved with `native_decide`, which trusts compiled code rather than Lean's kernel; built on request, its nine theorems are **NATIVE**, and each has a theorem with the same statement, kernel-checked on the three standard axioms, inside the default build.

**The public form's audit, 11–12 December 2026, at `8731dc5`.**
- It built all 2,983 modules of the default target from an empty build directory with its own launches, and confirmed that the build is the commit's text.
- Its label of record is the same as the first audit's: `rank_six_positivity_of_leaves` is **KERNEL** as a declaration and **MODULO** its four hypotheses toward `Statement`, all four open. No theorem of type `HBeta 1` to `HBeta 4` exists in the default build.
- The printed statements of the conditional theorem and of `Statement` are identical to those the first audit recorded.
- Its own program walked the 42,591 distinct constants of the library that are visible after importing it, and inspected which axioms each depends on, without reading Lean's stored axiom lists: none depends on `sorryAx`, and none on an axiom beyond `propext`, `Classical.choice` and `Quot.sound`. Where two modules hold the same generated equation lemma, Lean keeps one copy without comparing the bodies, and the walk read that one; each copy was checked by the kernel when its module compiled. The walk inspects axioms; it does not re-check proofs. Run on a control file, the same walk found a planted `sorry` and a planted `native_decide`.
- It replayed 47 modules through `leanchecker`, one per process, all passing: the conditional theorem's module, `Main/Assembly`, `Scalars/Table/Checkers` and the 44 modules new to the default build. The other 2,935 modules of the default target that hold declarations were kernel-checked as its build compiled them, and were not replayed. A replay re-checks a module's eligible declarations with the same kernel, against the compiled modules it imports; it skips unsafe and partial constants (here, compiler-generated helpers of recursive definitions) and a theorem whose name and statement match one already imported, and it accepts any axiom a module declares, which is why the axioms are inspected separately.
- Its source sweep, in its certifying form, listed 32,056 hits, each in a comment or a docstring apart from code-level hits the audit classed with its own comment-stripping scan: no `sorry` in code anywhere in the tree, and `native_decide` in code only in `Closure/Unsat.lean`.
- It is one reading by one AI model family, and it located no defect in the Lean.
- It did not replay the whole closure (ESTIMATE: 8 to 12 hours of launch time on the same machine) and did not run `leanchecker --fresh`. It did not rebuild or replay Mathlib's compiled files. It used no independent kernel. It did not run the README's plain build and replay commands as a reader on a fresh clone would. Whether `Statement` and `HBeta` mean what the paper means rests on the readings of November and on an earlier audit of the re-typed tableau layer, not on this audit.

**A second reading.** An AI model of another family (Codex, `gpt-6.2-sol`) then read the public form's sources, the audited commit with one later change to the README alone, together with the first audit's raw launch records, without the first audit's conclusions. It ran no Lean and made no build of its own. It found that the Lean claims hold on the recorded evidence: no defect in the statement, no reachable `sorryAx`, and no axiom beyond the three standard ones in `rank_six_positivity_of_leaves`, with the build and replay records agreeing with the pinned source. Its seven findings asked for corrections to the README (one of them a limit of the census, now stated above), and they were taken up there.

**Building the public form (MEASURED).** The audit's build of the 2,983 modules took 26,759 seconds of summed launch time (about 7.4 hours; about 8.2 hours elapsed) on a 2026 MacBook Air with 10 cores and 24 GB of memory, with Mathlib's downloaded compiled files, most modules one launch each at four threads. The highest peak among the build's successful launches was about 5.4 GB, for `Closure/Kernel/Row6.lean` built at one thread under a declared 6.5 GB limit; an earlier attempt at four threads was stopped at the 6 GB limit. Every other module peaked within 4.8 GB. For about half an hour (22 launches) another job made heavy use of the same disk.

**The packages and the public form.** The c₄ and c₃ packages were built against the compiled files of `ac2ad58`. A build of the public form produces different compiled files: all 33 modules whose text changed, and 58 modules whose text did not change, compiled to files different from those of a build at `ac2ad58`, the latter for a cause not established. Applying a package to the public form was never tried; it would use the tag `before-public-form`, or rebuild the package against the public form.

## Status by coefficient

A **wire** is the Lean theorem that assembles a certificate's checked modules into a proof of the statement `HBeta k`. A **replay** is a second pass of Lean's kernel over a compiled module's eligible declarations, read from the compiled file, against the compiled modules it imports; it skips unsafe and partial constants and a theorem whose name and statement match one already imported, and it accepts any axiom a module declares.

| Coefficient | Where it was checked | Label | Record |
|---|---|---|---|
| c₁₀ | In the library: `hbeta_c10` | **KERNEL** | the library's audits, among them the conditional theorem's audit of 11 November 2026. At $\dim H=10$ the only support is the empty set, where the local value is 1; with $\varepsilon=1$ and the zero field this gives $c_{10}>0$, not the paper's $c_{10}=\mathrm{vol}(H)$ |
| c₉, c₈, c₇ | In the library: `hbeta_c9`, `hbeta_c8`, `hbeta_c7` | **KERNEL** | a fresh audit of 16–17 October 2026 (its launches ran on 17 October UTC), confirmed by a whole-library audit of 17 October. The bounds hold at exactly the paper's $\varepsilon_9=1/2$, $\varepsilon_8=1/9$, $\varepsilon_7=1/144$, with the zero field |
| c₆ | In the library: `hbeta_c6`, taken from `hbeta_c6_lib` | **KERNEL** | a fresh audit of 24 October 2026, made from the server's audit of a build from empty. $\varepsilon_6=1/3000$, with the published c₆ field |
| c₅ | In the library: `hbeta_c5`, taken from `hbeta_c5_lib` | **KERNEL** | a whole-library audit of 17 October 2026. $\varepsilon_5=1/2{,}000{,}000$ |
| c₄ | In its own package built on a rented server, outside the library: `N70.C4.Wire.wire : HBeta 4` | **KERNEL** in that package, under eight stated limits | the [label record of 20 November 2026](FORMAL-LABEL-DEGREE-4.md), in public form beside this page |
| c₃ | In its own package built on the rented server, outside the library: `N70.C3.Wire.wire : HBeta 3` | **KERNEL** in that package, under its stated limits | the [label record of 30 November 2026](FORMAL-LABEL-DEGREE-3.md), in public form beside this page |
| c₂ | Built twice on the rented server; its final theorem checked in the first build; never audited | **none** | the status record of 11 December 2026, and one run of the comparison of its two builds the same day (below) |
| c₁ | Never built in production form | **none** | the close-out inventory of 11 December 2026 (below) |

No proof of `HBeta 1`, `HBeta 2`, `HBeta 3` or `HBeta 4` is in the library. At the public form, the census of 12 December 2026 found each of `hbeta_c5` to `hbeta_c10` on the three standard axioms.

**The certificate packages are not published.** The degree-four, degree-three and degree-two packages (about 6.4, 14.6 and 45.6 gigabytes by their manifests) are held by the project; they are not part of this repository and have not been deposited publicly. A reader cannot re-check a package label without asking the project for the package. What is published beside this page is the public form of the two label records, which give each labelled declaration, its package's manifest digest, the library revision and the audit's limits.

### c₄

The label covers the declaration `N70.C4.Wire.wire`, of type exactly the library's `KttRankSix.Assembly.HBeta 4`, with the axioms `propext`, `Classical.choice` and `Quot.sound`, in the package of the production batch `lean-20261116-c4prodc`, against the library at `ac2ad58`. Its post-production audit replayed all 9,490 compiled modules through the kernel with each file's bytes unchanged, re-hashed every kept compiled file, walked the closure independently, and certified the source sweep for 7,254 of the 7,256 files in one source root and all 2,115 in the other; the remaining two, the wire check files, were read by hand. The label chain's link 9 found the second build's recorded digests equal to the first's in every file compared (the record's [dated addition](FORMAL-LABEL-DEGREE-4.md#2-the-label-chain-links-1-to-10-the-production-read-plans-7)). A second wire to the same statement, `N70.C4.WireA.wire`, reads the same and is recorded beside it. The wire applies the library's composition theorem `Certificates.C4.hbeta4_of_checks`, whose bound is $\varepsilon_4=1/2{,}000{,}000$; the wire source in the package is byte-identical to the delivered source that names it.

The record states eight limits; §6 of its [public form](FORMAL-LABEL-DEGREE-4.md#6-what-this-label-does-not-cover) gives them in full:

1. It labels one declaration, in one package, against one library commit.
2. No record binds the order of each launch's search path, or the packages' bytes, between the audit batch's start and end observations; only the packages' metadata is read.
3. The pinned upstream build (mathlib, Std, Lean and Init) is outside the roster: its 76 imports are resolved on the search path, but their bytes are not re-hashed.
4. A check by a second, independent kernel is a lead, never part of the label; its first run failed on its own driver.
5. For the build jobs' links to the server's Lean toolchain, a resolution beyond each link's target string rests on the job's own first reading.
6. The two check files are swept as text and read by hand, not certified.
7. Two residuals are stated: the audit does not enforce a read-only view of the production tree (a write made and undone between the two listings, with both file times restored, would need control of the machine's clock or its administrator account; every byte the label rests on is re-hashed against the build records); and programs on the server would accept malformed records that no producer of the batch writes (the label does not rest on those programs).
8. Neither a replay of the whole closure into an empty environment (`leanchecker --fresh`) nor a re-run of the source sweep at the laboratory was asked.

**A further limit, found at the close-out and not one of the record's own eight** (a [dated addition](FORMAL-LABEL-DEGREE-4.md#2-the-label-chain-links-1-to-10-the-production-read-plans-7) to the public form). The comparison of the two builds' generated sources compared each file only by its path and SHA-256, and skipped whole any top-level table of a generator record that holds a file entry. No record shows c₄'s generator records compared under the stricter tool later used for c₃, so whether any would read differently was not checked. The record's sentence that the second build is byte-for-byte the first rests on a different comparison, of the two builds' recorded digests for each compiled file of six kinds (56,928 files); the 18,976 `.trace` and `.setup.json` files, which record each build's own paths, were not judged.

Beside the label and never part of it, an independent kernel implementation (nanoda), run over an export of the production's kept tree, accepted 261,936 of c₄'s 269,938 check theorems and both composition theorems the wires apply, from an empty environment. Ten families of checks (1,470) rest on their kind's controls; the summary modules' 8,002 `rfl` links, the 31,493 other theorems of the twenty summary and wire modules, the summaries and both wires' own declarations were not checked by it, and no defect of the export program is excluded; nor does it show that the statements it checked are the audited ones.

### c₃

The label covers the declaration `N70.C3.Wire.wire`, of type exactly the library's `KttRankSix.Assembly.HBeta 3`, with the three standard axioms, in the package of the production batch `lean-20261123-c3prodc`, against the library at `ac2ad58`. Its post-production audit replayed all 22,972 compiled modules a second time with every file's bytes unchanged, and certified the source sweep for 15,355 of 15,357 files in one source root and all 7,496 in the other; the two check files were read by hand. The label chain's link 9 found the second build's recorded digests equal to the first's in every file compared (137,820 files; the 45,940 `.trace` and `.setup.json` files not judged), as the record's dated addition in §2 says; that addition also states that the comparison of the generated sources compared each file entry only by its path and SHA-256. A second wire, `N70.C3.WireA.wire`, reads the same. The wire applies the library's composition theorem `Certificates.C3.hbeta3_of_checks`, whose bound is $\varepsilon_3=1/200{,}000{,}000$; the wire source in the package is byte-identical to the delivered source that names it.

Its limits, given in full in §6 of its [public form](FORMAL-LABEL-DEGREE-3.md#6-what-this-label-does-not-cover), are the same in kind as c₄'s eight, except the fourth, which reads: no second kernel is part of the label, and the audit's replay is a second replay by the same sealed replay program that the production used, read by independent tools. Four further limits are new at c₃: the generated tokens of the source sweep were read on its package for the first time; each launch's own walk of a sibling's folders was read for the first time; the binding of `HBeta` to the library's was checked by the labelling reader's own program, not by an instrument fixed elsewhere; and the label record was written on the runner's sixth form, with a control on its ninth.

### c₂

c₂'s certificate, the Lean theorem `N70.C2.Wire.wire : HBeta 2`, was built twice on the rented server, each build in two batches, and carries no Lean label: it was never audited and never labelled. In each build all 60,724 compiled modules (121 of them the KttRankSix library at commit `ac2ad58`) were compiled by Lean 4.34.1 with its kernel check on, and every one of the 26,595 Lean launches ended without error. In the first build the wire, and a second wire to the same statement, were checked to state exactly the library's `HBeta 2` and to depend only on `propext`, `Classical.choice` and `Quot.sound`, reaching none of the five declarations of the library at that commit that rest on `sorry`. In the second build both wires were rebuilt, printed the same three axioms, and their own compiled outputs matched the first build's. A second kernel replay of the compiled modules, run inside the same production, covered 59,496 of the 60,724; the other 1,228, point-check modules of the certificate inside both wires' import closures, have no passing replay receipt: they were the whole content of three replay jobs that stopped at their time limit, and no record of their replay came home. The roster check that every module of the closure was built and replayed was never completed, and the first build's acceptance job refused.

One unaudited run of the project's pinned comparison tool, made at the laboratory on 11 December 2026 (01:02 UTC on 12 December) over the returned records of the four server batches, reads BYTE-EQUAL: for every one of the 128 build jobs, the SHA-256 digests the server recorded for the job's compiled outputs (364,344 files of six kinds, among them all 60,724 `.olean` files) are the same in both builds. It does not judge the 121,448 `.trace` and `.setup.json` files, which record each build's own paths. It compares the recorded digests, not the files, since the second build's compiled files did not come home and the server's copies were deleted on 11 December. The status record, written earlier the same day, says that no comparison of record had been made of the two builds' other compiled modules; this comparison was run after it.

"Accepted at build time" means only that Lean's kernel type-checked each declaration as the sealed production compiled it. It does not include the independent audit that c₃ and c₄ received (a second replay of every module, a re-hash, a source sweep for escapes, an independent statement and axiom check), and it is not a label. c₂ is therefore built and kernel-compiled but unaudited, and the conditional theorem's `HBeta 2` hypothesis is not discharged by a labelled certificate.

### c₁

c₁'s certificate was never built in production form. Its checks consist of 141,161 check pieces of four kinds, each a theorem Lean's kernel must evaluate (a count computed from the records of its parts). In the five label-free measurement batches on the rented server that the project's close-out read, Lean's kernel evaluated at most about 8,479 of those pieces, at most 6.0 per cent. That figure is an upper bound, because each batch's count was added to the others without checking whether a piece was evaluated in more than one batch. Four earlier c₁ batches on the server, on earlier routes and layouts, were not read, and what they checked is not recorded here. Separately, the library holds three c₁ rows of the residue route, kernel-checked. The modules that sum the checks, the composition and the wire to `HBeta 1` were never built anywhere. All of c₁'s data and code modules except most of its cover were compiled once, in an earlier layout, and never replayed; compiling a data module checks its definitions but evaluates no check theorem.

## What the formalization confirms about the paper

Except for the two package labels, which rest on their label records, each **KERNEL** label in this table is a fresh audit's, made with four instruments: the elaborated statement, `#print axioms`, a `leanchecker` replay and a source sweep. Where Lean took a different route from the paper's argument, the table says so; the paper's own argument for that step is then not what Lean checked.

| The paper's step | What Lean's kernel checked (KERNEL) | Not confirmed |
|---|---|---|
| The LR coefficient as the lattice-point count of the hive | `lrHiveEquivN`, `o1_card`: LR tableaux correspond to the integer points of the hive for every triple, and the counts agree under balance | the Littlewood–Richardson rule (Schur structure constants) |
| Polynomiality, by Rassart's theorem | `hive_ray_polynomial`, `kostant_ray_eventually_polynomial`, `lrCount_eq_zelevinskyCount`: for each balanced triple, one rational polynomial equals the lattice-point count of $tH$ at every $t\ge1$, by a different route (Zelevinsky's companion bijection, Stembridge's coefficient form, Kostant's and Steinberg's formulas, a ray lemma and Brion's quasi-polynomiality) | Rassart's chamber polynomiality; the paper's polynomiality statement as such |
| Degree equal to dimension, constant term one | `ehrhart_natDegree_eq_dim` and its companions | leading coefficient equal to volume |
| The local formula (first equality of the paper's identity) | `chain_identity`, with the local value defined directly; no Berline–Vergne statement is used | the cited Berline–Vergne statements |
| The refined normal fan | not formalized: replaced by the finite set of lexicographically feasible bases | the normal-fan refinement as the paper states it |
| Primitive balance (second equality of the identity) | the library's Theorem B (`b1_regular` … `b6_face_dim`) and `correction_identity`, by finite algebra | that the weights are the normalized face volumes (computed only) |
| The support lemma and the pruned bound | `support_lemma`, `pruned_fixed_relaxation`, with one fixed relaxation | the paper's form of the bound with $\sum\mathrm{vol}(F)$ |
| Closure | the nine representative refutations and the soundness of the rule closure | completeness of the closure calculus, the 45 transports, ray completeness and the minimality-six half |
| Exact local values | `alpha_eq_eqDirect` | the paper's further formulas for the local values (computed and re-derived on paper only) |
| The certificates | c₁₀, c₇–c₉, c₆ and c₅ in the library; c₄ and c₃ in their packages | c₂ and c₁ |
| Summation and a positive face | `pruned_fixed_relaxation`, `totalWeight_pos`: the algebraic weight $W_k$ is positive for $1\le k\le\dim H$ | face volumes |
| Boundedness of the hive | an explicit box containing every point of the presentation | the recession-cone form |
| Rank at most four | `rank_four_positivity`, the full target with no placeholder beneath | — |

So Lean does not confirm the quantitative lower bounds, including the abstract's bound on c₁; $c_{10}=\mathrm{vol}(H)$; the Littlewood–Richardson rule; the paper's realization converse; or the completeness of its closure calculus.

**The trust base.** Every label above rests on:
- Lean's kernel at version 4.34.1, one implementation.
- Two builds and a `leanchecker` replay, which are same-kernel redundancy: they guard against transient, machine and invocation faults, not against a fault in the kernel itself. A replay skips unsafe and partial constants and a theorem whose name and statement match one already imported, and accepts any axiom a module declares, so the axioms are inspected separately, by `#print axioms` and by the walks over the constants.
- The integrity of the machines that built and replayed: the rented server, which has no ECC memory, for c₆'s from-zero audit and the c₄ and c₃ packages; and the laboratory's laptop for the library audits.
- No independent kernel. A second kernel implementation (nanoda) is a lead at c₅ and over c₄'s check theorems, never part of a label.
- The Lean toolchain, trusted as installed.
- Mathlib's compiled files, trusted as downloaded. On the laboratory's machine they were downloaded from Mathlib's cache when the project was set up; the project never rebuilt or re-checked them, and importing a compiled file does not re-check it. So a wrong proof inside them would not be caught by any check described on this page; a walk over the constants would show an extra axiom there, but not a wrong proof term. Both library audits ran on these downloaded files.
- For the packages built on the rented server (c₄, c₃ and c₂'s builds), the project's record of the server's set-up says that Mathlib's compiled files were fetched there by Mathlib's cache download into a shared installation that the server's builds read. The label records name that shared installation; they resolve its 76 imports but do not re-hash their bytes (limit 3 of each record), and no record says that they were rebuilt or replayed.

## What the formalization found in the published proof and package

**No error in the published mathematics is on record, and the project's alarm for a defect in the published proof never fired.** No reading in the formalization located a step of the paper that is wrong as written.

**The published verification package had four defects in its verifier. They are fixed, and every margin holds.**
1. The c₂ replay checked that the corrected values were nonnegative, not that they reached the paper's margin $\varepsilon_2=1/200{,}000{,}000$. The margin holds: the minimum is about 1.7558 times $\varepsilon_2$, established from the campaign's c₂ certificate, whose range minima were recomputed; the exact sweep was not re-run under the corrected check.
2. The c₇–c₉ checks required each value to be positive, not to reach $\varepsilon_7$–$\varepsilon_9$. Each minimum equals its $\varepsilon$ exactly.
3. The c₂ replay added signed violation counts, so a $+1$ and a $-1$ could cancel and pass. Every shipped receipt reports zero.
4. The c₃ analytic check had the same pattern, checking its counts only as totals.

Beside them were gaps in the record: c₂'s margin certificate was neither shipped nor cited, c₃'s field result was not shipped, and the c₃–c₅ exact minima were not recorded in the whole-rank verification record, `tooling/whole_rank_six/VERIFICATION.json` (the c₄ and c₅ minima were then taken from the record of the c4/c5 module, `results/rank-six-coefficients/VERIFICATION.json`). All of this is fixed in this repository's code and records. The September edition, the tag `rank-six-2026-09-25-v1`, and its release still carry the earlier verifier; the amended edition's verification section names the release `rank-six-2026-12-v2`, whose code carries the corrected one.

An earlier version of this page said that the closure check could be discharged through Lean's core LRAT checker by kernel reduction. That is false at Lean 4.34.1: the kernel's reduction stops at an opaque platform operation (`System.Platform.getNumBits`), the LRAT parsers are declared `partial`, and Lean's core gives only a compiled (NATIVE) check. The formalization used instead a structurally recursive 45-bit mask and trie checker, proved sound, with the nine representative refutations kernel-checked.

The formalization also records about twenty steps the paper's first edition uses without stating or citing them, such as three classical Ehrhart facts and Minkowski's relation. The project's alarm rule classes each as not a defect: a terse step, an uncited classical fact, or a citation that is not self-sufficient. The amended edition of December 2026 states such steps, each with a citation, a pointer to its proof in the paper or a short argument (its Appendix A lists them, the Ehrhart facts and Minkowski's relation among them). Every statement the formalization found false as written was an internal draft or an exploratory claim, never the paper, apart from the page sentence on LRAT above.

**External human review of the rank-six mathematics remains open.**

## What would finish the formalization

Three pieces of work, and one tool, stand between the conditional theorem and an unconditional kernel proof. Each cost below is labelled **ESTIMATE**, with its basis, or **MEASURED**, with its record.

**c₂: the audit that was never run.** The server's build trees are deleted, so an audit would start from the package that came home with the first build's records: its manifest `PACKAGE.json` has SHA-256 `106ff22413ebbbd994176d486b547cee11fc34fba1404cde0dbfd6bd0eef39e1`, and it lists 242,796 items totalling 45,645,269,915 bytes, built against the library at `ac2ad58`. The library's own sources are not in the package; it names their commit, by its development id `19a6ead`. A re-checker should take the library commit from `PACKAGE.json`: a header comment in the package's `project/lakefile.toml` names an earlier library commit by its development id, `986917d` (31 October 2026), which is `7e774ca` in the public repository. The records differ on what such a re-check would amount to. The status record's opening says that once the server's trees were released c₂ could be labelled only by rebuilding it; the project's report written after it reads the same record's section on a third party's re-check as showing that an audit could also start from the package, re-staged to a server, a route nobody has designed or priced beyond the replay's hours. The package's own byte check against its receipts was never run at the laboratory. A re-check would need:
- as inputs, the package as returned, the KttRankSix sources at `ac2ad58`, Lean 4.34.1, and the upstream packages at the revisions of the package's `project/lake-manifest.json`;
- then the checks c₃'s audit ran: the statement of `N70.C2.Wire.wire` (and of the second wire) as `HBeta 2`, with `#print axioms`; a kernel replay of every module of the closure, which must include at least the 1,228 without a passing replay receipt and should cover all 60,724, because the production's replay ran inside the sealed production it would judge; the closure walk and roster; a re-hash against the 130 build and wire records; and the certifying source sweep, with a hand reading of the two check files;
- or a rebuild from sources in place of the package.

The replay alone would take about 137 hours of single-thread time, run in parallel across cores (ESTIMATE: 116.2 hours MEASURED in the production's replay receipts for 59,496 modules, plus about 20.7 hours for the 1,228 without a receipt at the measured mean of 60.6 seconds per point-check module). A rebuild from sources (two builds and the replay) was estimated before the production at about 61 hours on the server at the model's base rate, or about 110 hours at 1.8 times it (ESTIMATE, the package's cost field); the production itself ran longer, over four batches.

**c₁: the production that was never run.** Before c₁'s first build could be sealed, a staging table of 23 owed items would have to be completed, in six groups:
- a one-job batch bringing c₁'s 4,470 original check texts and nine further texts home, after which the earlier measurement build's tree could be released;
- an exact, row-by-row comparison of every intermediate row file between the two builds, with a rule that ties each file to the job that produced it, and controls cut from real records;
- a short trial batch meeting the riskiest first contacts of a build from empty, and a named list of the contacts it cannot meet;
- the job graph from empty, memory classes set from measured records, a simulated walk of both builds through the server's controller, and a disk budget by phase;
- the reading program for c₁'s one comparison between builds, with its positive case and controls, a rule for the jobs that write no manifest, the comparison of the new cut form against itself, and one larger capped launch at the laboratory to run it;
- the exported inputs fixed at one commit, a fix to the generator's self-check, the comparison's check of the `git` configuration stated for c₁'s plans and the submission logs kept, and the project's records brought up to date.

Then two builds from empty, a replay and the wire. That chain would take about 165 hours of server wall time in sequence, with a range of 135 to 258 hours (ESTIMATE, from the project's schedule model; the two builds are about 128 of those hours at its base). The post-production audit would add about 29 hours (ESTIMATE, extrapolated from c₄'s MEASURED audit of 0.781 hours). The reference-capture and trial batches have no estimate. Before the stop, the whole remaining path to an audited unconditional theorem was estimated at about 210 server hours and five to eight working sessions (ESTIMATE, three derivations made apart).

**A tool that is owed.** A comparison of record of two independent builds of a new certificate, such as c₁'s two builds, needs the next version of the project's comparison tool for generated sources. The current version accepts only the three record sets of c₂ it was fixed for; its next version is designed but was never built.

**The join, which has never met a kernel.** The four certificate theorems, the two audited ones and the two unfinished ones, would have to be applied to `rank_six_positivity_of_leaves` in one Lean environment, and the resulting closed theorem and its dependencies checked. The records show no tree that has held even two of the wires together. The records read for this page give no estimate of this step's cost.

## Record identity

This page was written from the formal project's dated records; no Lean build or replay was run for it. The only computations made for it, beyond reading and hashing records, were the comparison of c₂'s builds above and a count of the kinds of file that comparison read; both read returned records only. The Lean revisions are `ac2ad588c86ecca8c5aa52b5a172e3d6645a7700` (development id `19a6ead`, the same files; tagged `before-public-form`), against which the first audit, the packages and c₂'s builds were made, and `8731dc52185e2b7ccec57e1eb10d4a18077f23ef` (development id `389893b`, the same files), at which the public form was audited; the public form is tagged `public-form`. The package manifests (`PACKAGE.json`) have SHA-256 `258eb16863fd3c4f5e4fe513a6c22e77bdd7d1db006fa9840f6667384d794ac6` (degree four), `dd95b139ae8b619b3debd388395ec2e2fe85afa5c3b02e0337fc8360ee44afed` (degree three) and `106ff22413ebbbd994176d486b547cee11fc34fba1404cde0dbfd6bd0eef39e1` (degree two, unaudited). The two label records are reproduced in public form beside this page, each with the SHA-256 of its original. The packages themselves are held by the project outside this repository and are not published.
