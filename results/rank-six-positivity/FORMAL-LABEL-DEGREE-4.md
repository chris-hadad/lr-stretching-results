# Label record for the degree-four certificate: `N70.C4.Wire.wire`

**What this file is.** This is the public form of a record written in the formal project's laboratory on 20 November 2026, at 13:06:23 UTC. The original file has SHA-256 `d5d2776817167116949cfae3cba5a45b1060cbb3f6d92a23bc850fd0b6ff3a3c` (22,567 bytes; laboratory commit `fd55801c107`). Its content is given here faithfully. Laboratory shorthand is defined below or removed, and laboratory file paths are replaced by a description of the record they name. The Lean library's commit ids are given as those of its public repository where the record gives those of the project's own copy, except inside the quotation in §3, which is verbatim; the [formalization status page](FORMALIZATION.md) says why the two differ. Nothing is added to the record's findings and nothing is softened, apart from one dated addition of 11 December 2026 in §2, marked as such, which states what the comparisons between the two builds measured and a limit found at the close-out. Dates are given in US Eastern time; clock times are the record's own, in UTC. Its §6, the limits of the label, is kept in full. The laboratory repository is not public, so the record files, commits and server batches named below cannot be inspected from this repository; they are named so that the record can be checked against them on request. The [formalization status page](FORMALIZATION.md) explains where this label sits in the formal proof.

## Terms used in this record

- **The library**: the KttRankSix Lean library at commit `ac2ad588c86ecca8c5aa52b5a172e3d6645a7700` (development id `19a6ead`, the same files), which defines the statement `KttRankSix.Assembly.HBeta 4` that this certificate proves.
- **Wire**: the Lean theorem that assembles a certificate's checked modules into a proof of the statement `HBeta 4`. The **wire of record** is the one that carries the label. The **second wire**, `N70.C4.WireA.wire`, is a second, independent wire to the same statement (the laboratory calls it the σ wire).
- **Server, batch, seal**: the certificate was built on one rented server (the "host"). A **batch** is a set of jobs run there from inputs fixed in advance: its `batch.json` and its `SHA256SUMS` list of inputs are **sealed**, and the batch runs only after its `batch.json` digest is approved in the laboratory's committed ledger of server batches (an `APPROVED` line).
- **The three batches of this record**: **C**, the production build `lean-20261116-c4prodc`; **D**, the second build `lean-20261116-c4prodd`; and the **audit batch** `lean-20261120-c4audit`, which re-checked C's compiled tree on the server where it lay ("in place").
- **Return and receipt**: a batch's outputs are pulled to the laboratory's machine as its **return**. Its **receipt**, `RETURNED.json`, lists every returned file with its size and SHA-256; the **manifest** digest is computed from that list. A file is **held** when its bytes are checked against the digest a receipt or record gives it.
- **Replay**: a second pass of Lean's kernel over each compiled module's declarations, read from the compiled file, through the project's sealed replay program (the **dispatcher**). Each replayed module gets a **replay receipt** recording its outcome and the SHA-256 of its compiled file before and after.
- **Closure, walk, roster**: a wire's **closure** is the set of modules it imports, directly or not. The **walk** computes that closure with an independent program. The **roster** check confirms that every module of the closure was built and replayed (**WHOLE** when none is missing).
- **Re-hash**: recomputing the SHA-256 of every kept compiled file (`.olean`, `.olean.hash`, `.trace`) and comparing it with the build's own records.
- **Trace**: the file Lean's build tool (Lake) keeps beside each compiled module, which names the `lean` program that built it. **Toolchain link**: each build job's link to the server's shared Lean installation.
- **Source sweep**: a tool that reads every source file as Lean's lexer reads it, using the table of the 968 tokens the imported modules declare (the **token table**), and lists every occurrence of a dangerous token (`sorry`, `admit`, `axiom`, `native_decide`, `implemented_by`, `extern`, `unsafe` and the others the tool names). A root is **CERTIFIED** when every listed occurrence outside named files lies in a comment. The package has two source roots, `N70` and `SigmaN`, each swept on its own; a root is certified for the files the sweep certifies, and in `N70` the two wire check files were not certified but read by hand (§4).
- **Attack and arm**: the Lean runner's names for a family of launches and for one launch in it; they label run-log lines and launch records.
- **Binding**: the check, read at the laboratory, that the `HBeta` in the package is the library's `HBeta` at `ac2ad58`.
- **Label tool and labels**: the project's label tool (`seam_check.py label-record`, at its fixed version `1fd32c4a…`) writes one of three labels. **KERNEL**: accepted by Lean's kernel with only the standard axioms. **NATIVE**: accepted only by compiled evaluation. **STATED**: stated without a proof. Under the project's rules the server executes and the laboratory's machine decides and labels, and a label requires a passed replay of each module the label record names.
- **Read plan**: the document, fixed before a batch's return was read, that says what each record must show and how the audit's word is decided (its §8 gives the rule; "the audit's word" is that rule's verdict).
- **Twins**: altered copies of real records, on which the labelling reader's own programs were shown to refuse.
- **The post-production audit**: the audit batch the project's rules require after a certificate's production and before anything of it is released.
- **Named points**: the laboratory's record numbers its residuals and findings; here each is named by what it says.

## The record

The label was written by the formal project's labelling reader for c₄ on 20 November 2026 (clock `2026-11-20T13:06:23Z`, from `date -u`), after the laboratory's dated note "THE AUDIT BATCH IS HOME" (laboratory commit `227e422983`). The reader worked in two phases, A and B; this record is phase B's. The record files named below are that reader's.

**In plain words.** c₄'s main result is the Lean theorem `N70.C4.Wire.wire`. It states `KttRankSix.Assembly.HBeta 4`, built on the KttRankSix library at commit `ac2ad58`. It was built on the rented server as batch `lean-20261116-c4prodc` (C), built a second time as `lean-20261116-c4prodd` (D), and then audited in place as `lean-20261120-c4audit`. The labelling reader read every record those runs returned with readers of its own, written without seeing the batch's own readers.
- **What was checked.** The Lean kernel accepts the theorem. Its statement is exactly the library's `HBeta 4`. It uses only Lean's three standard axioms. Every one of the 9,490 compiled modules it rests on replayed through the kernel, with each file's bytes unchanged. The second build is byte-for-byte the same as the first. The source sweep finds no hidden escape in the 7,254 files it certifies; the remaining two, the check files, are each read by hand.
- **Agreement.** Every section the audit's read plan names reads the same at the laboratory as it read on the server, and there was no alarm.
- **The label.** `N70.C4.Wire.wire` carries the label **KERNEL**. The second wire, `N70.C4.WireA.wire`, read the same way and has its record written beside it.
- **The limits.** The label covers this one declaration, in this one package, against this one library commit. What it does not cover is listed at the end (§6).

## 1. The label

| | |
|---|---|
| **Label** | **KERNEL** (the label tool's closed vocabulary: `KERNEL`, `NATIVE`, `STATED`; `seam_check.py` at its fixed version `1fd32c4a…`, under the project's labelling rules) |
| **The wire that carries it** | `N70.C4.Wire.wire`, the wire of record: a `theorem` in module `N70.C4.Wire` |
| **Its statement** | `KttRankSix.Assembly.HBeta 4`, the library's `HBeta`, by the kernel (§2 below) and by the binding read at the laboratory (record `binding-home-1.json`) |
| **Its axioms** | `propext`, `Classical.choice`, `Quot.sound` (the census row's axiom list and the walk agree; no forbidden dependency) |
| **The package** | C's returned package, `lean-20261116-c4prodc`. Its `batch.json` is `df2efe943a3ce1c0e3193bd067ed68d217fe00bae79048059bdbcdbd7bca4ee4`, APPROVED in the laboratory's ledger of server batches (line committed at laboratory commit `d2c8a63b5e`). Its `RETURNED.json` manifest is `0cc1bd2b80afa2fabec929bb92828c1c5f2ae90ebd472578a240ed085720611e`, and the package's own manifest, `PACKAGE.json`, is `258eb16863fd3c4f5e4fe513a6c22e77bdd7d1db006fa9840f6667384d794ac6` (held to that receipt) |
| **Against the library commit** | `ac2ad588c86ecca8c5aa52b5a172e3d6645a7700` (KttRankSix) |
| **The audit's word** | **PASSED**, by the read plan's §8 rule, read at the laboratory and on the server alike (§3 below) |
| **The record** | the label record `label-record-wire.json` (`141ab8003292ed0d78849139d14bfb593687d76ca5d1387328d8b86f8dd656ab`): one row, `N70.C4.Wire.wire`, `theorem`, `KERNEL` |

**The second wire, written beside it.** `N70.C4.WireA.wire` (module `N70.C4.WireA`) reads the same throughout:
- label record `KERNEL`, with the same three axioms (`label-record-wirea.json`, `5702bd13ccda0cb081105c416eb83da07a3cd61fe9b84ad649c41dd89127617b`);
- audit word **PASSED**;
- closure of 9,482 modules.

The label is carried by the wire of record. The second wire's record stands beside it as a second, independent wire to the same statement.

## 2. The label chain, links 1 to 10 (the production read plan's §7)

C is read in the role the production read plan calls A, and D in the role of B. Links 1 to 7 are each a refusal condition of `seam_check.py label-record` in its server form, run for real at `2026-11-20T12:49:17Z` (wire) and `12:49:20Z` (second wire), exit 0 for both.
- `seam_check.py` was `1fd32c4a0a2f…`, its fixed version, and the live Lean runner (`lean_run.py`, the program through which every Lean process of the project runs) was `4c9f2f82337d…`. Both were hashed in the same call immediately before and after each launch (record `label-record-runner-B.json`, `c4079b73113e80b461886c705b8763a58853a4f22bb0b8508a049016cc15bd0e`).
- Each record's content (keys sorted) is equal to its phase-A dry run (records `dry-label-record-wire.json` and `dry-label-record-wirea.json`).

| Link | What | Reading | Record (SHA-256) |
|---|---|---|---|
| 1 | APPROVED | `- APPROVED lean-20261116-c4prodc — batch sha256 df2efe94…` is in the committed ledger of server batches (`git show HEAD:` of that ledger, line 328; added at laboratory commit `d2c8a63b5e`) | `label-record-wire.json`, its `host_return` part (`141ab800…`) |
| 2 | The return | `batch.json` is `df2efe94…`, the APPROVED digest; the manifest recomputes to `0cc1bd2b…`; server `ax102-1` | the same |
| 3 | The sealed inputs | `in/` at the seal's `SHA256SUMS` (read by the tool under `--host-return`; C's `rows.json` held to its sealed staging by §1's frame below) | the same; the frame record `frame-Q-2.json` |
| 4 | The run log | the wire job's run log (`out/y30-c4-wire/session/verification/lean-runs.jsonl`) line 2: attack `n70-y30-c4-wire`, arm `chk`, exit 0, `dry_tree` false, `skip_kernel` null; record SHA-256 `cf8cb8d6…`, vouched by `RETURNED.json` | `label-record-wire.json`, its `launch` part |
| 5 | The census listing | the check arm's whole output, `chk.stdout`, SHA-256 `8fca31c50af94397489bf2ace63f81f9c2016bab1b4aa55f1ee9cf26912cd0f4`: one row of one name | the same |
| 6 | The replay | the wire job's own `rp` arm, the exact replay of `N70.C4.Wire`: covered `[0]`, its `.olean` digest equal to the wire job's `outputs.json` | the same, its `covered` and `replays` parts |
| 7 | The traces | the wire job's own trace copy `out/y30-c4-wire/traces/lib/lean/N70/C4/Wire.trace` names `/srv/slr/shared/lean/toolchain/lean/elan/toolchains/leanprover--lean4---v4.34.1/bin/lean`, read by `read_trace_lean` and passed as `--toolchain-lean` (the dated note of laboratory commit `c414ae1275`) | `trace-lean-wire-B.json` (`153123796e291ede607c3aad2626eab5a3ccb7a23708c6da5545ad3cf7016364`); `label-record-wire.json`, its `traces` part |
| 8 | Bytes at the laboratory | Every replayed `.olean`'s SHA-256 equals its build job's `outputs.json` (checked by the tool). The package's re-hash with its receipts, `package_manifest.py check` at the plan's fixed version `59133525…`, taken from git history (laboratory commit `0634b48977`) into scratch, exit 0: "37852 items, every one its sha256, and no other file … receipts: 32 read, every file they name in the package at its digest". The labelling reader's own re-hash of every kept file reads EQUAL 28,470. | the package check's standard output (`b-pkgcheck2.stdout`, `4aebc271efd1f1174a23571cf6cddc084ba91aea7b179324b6f0966af03c7142`); `rehash-Q-2.json` (`66a8456a…`) |
| 9 | Build 2 | D's own comparison job (`y80-second`), read from D's raw `second.json` beside a comparison of the labelling reader's own: **BYTE-EQUAL**, 56,928 judged, 0 differ (D's `batch.json` `5d8ef514…`) | `link9-1.json` (`e08b917c5b42e2551362a6e806e3e9822d41e972b80fc9c0876d21fa24282c57`) |
| 10 | The source sweep | **CERTIFIED** for both roots, re-derived at the laboratory from the audit batch's returned sweep (§4 below) | `sweep-Q-N70-1.json` (`44a195da…`), `sweep-Q-SigmaN-1.json` (`6f42b0c8…`), `hits-Q-N70-1.json` (`b7912f15…`) |

The second wire's links 1 to 9 read the same, on its build job `y31-c4-wirea`:
- link 5's listing is `5cf8c8c69af71825bdb3db2d1447d67b9f3bc68d1e5856160353ddfda6710805`;
- link 7's trace record is `trace-lean-wirea-B.json` (`0945182599a830c5021d062c7fb5d69b1a32def2fb197de08fcd624d41b7b8ef`).

> **Dated addition, 11 December 2026: what the comparisons between the builds measured, and a limit found at the close-out.** *Added at the formal project's close-out; it is not part of the record as written on 20 November 2026, and it changes nothing of the label.*
>
> **Link 9.** The record's "The second build is byte-for-byte the same as the first" rests on link 9. Link 9 compared, for each of C's 30 build records, every compiled file's SHA-256 as each build's `outputs.json` records it: 56,928 judged files, none differing. The 18,976 `.trace` and `.setup.json` files were left unjudged, because they record each build's own paths. The labelling reader's own comparison of the same records agreed.
>
> **The generator comparison.** A second comparison is not one of the ten links. It read the generators' records, which list every generated source file: C against the earlier route build (`c4route`), and D against C beside it. It ran on `gen_compare.py` at SHA-256 `d221f88e4e83b6099c1dea0ddb359b3cf03aaf8dcb05ec8a373e1d1b47b7a88a`. That tool compared:
> - every file a generator record lists, by its path and SHA-256;
> - every top-level scalar field;
> - every other top-level table, by value.
>
> It skipped whole any top-level table that holds a file entry. Nothing inside such a table was compared beyond each file's path and digest. No generated `.lean` file differed. A stricter successor, `gen_compare_v8.py` (SHA-256 `9ded6d04…`), was later run on the degree-three certificate's pairings, but no record shows c₄'s pairings run under it. Whether any of them would read differently under it was therefore not checked. **This is a limit found at the close-out; it is not one of the eight limits in §6 below.**

## 3. The post-production audit: each section's two readings, and the read plan's §8 word

The audit batch `lean-20261120-c4audit` ended `DONE`, 56 of 56 jobs, at `2026-11-20T12:30:48Z` (server event #1342). The events since #1339 are #1340 (admitted), #1341 (started) and #1342 (finished).

**The return is held whole** (record `hold-Q-1.json`, `0c236ce37ca1b27b07ffe698ff9a9017716f902e5f9364b01b7d5a22c268137c`, HELD; its program `hold_return.py` `198c128a…`, whose twins read 8 of 8):
- all 1,978 files are held to `RETURNED.json`, 292,508,555 bytes;
- the manifest is `2103cec04cae9394ef073950d89cb7ed422ac521a6fa19e48694c1672cac18ec`, recomputed;
- no stray file sits under `out/`;
- the sealed `batch.json` is `620e623dec3159ed4c358522594f1afa774803fdcbe248850b8b3b978dd7bacb`, with `approval.json` naming it;
- `SHA256SUMS` is `a5ba00dc…`, its 375 inputs held, and `batch.json`'s `inputs` equal to it.

No `attempt-*` or `recovered` folder came home, so each job's final attempt is its only one.

**The alarm first: there is none.** (The project's alarm is raised by a defect in the published proof or a rejected check.)
- Both check jobs' alarms are `[]` in the laboratory's reading and in the job's `check-read.json`.
- No replay receipt has `outcome` `rejected`.
- No `ALARM.md` is written.

Each section is re-derived from the raw records by the labelling reader's own program, `label_c4.py` `ded4d850…`; its twins record (`twins-F.json`, `0ae7d807…`) reads 243 of 243 twins AS REQUIRED on these bytes. Beside each reading is the job's own first word (record `beside-Q-2.json`, `dd8aaf7d3f4a68134a92ab678737b10f78bdef0799f5a7bf92fdf80bbbf1be12`, AGREE in every section; its program `beside.py` `79984ebe…`, whose twins read 9 of 9 in `twins-beside-1.json`).

| Section | The laboratory's reading (record, SHA-256) | The job's first word | Reading |
|---|---|---|---|
| §1 the pin and the frame | **HELD** (`frame-Q-2.json`, `b63b748c95d7a13b37f42ce1ad3a9f6a5378915524c9a2c3f07b284ef6d657cc`): every pin PINNED at C's `df2efe94…`, with the kept `state.json` and `approval.json` copies held; C's pin list (`c-pins.json`) held against C's return and C's sealed `rows.json`; inputs HELD at both ends; the two listings of C's tree, taken at the batch's start and end, re-diffed at the laboratory UNCHANGED over 139,177 entries, each whole against C's returned `out/`; the census with no stray and none unlisted; the toolchain EQUAL and the packages UNCHANGED at both ends, each observation re-diffed against C's reference; `batch-state.json` naming this batch's sealed digest, every job DONE; first-ok RELEASED; the status records DONE 56 | `a00-first` and `z10-roster` ok with every step 0; 56 pins PINNED; listing-diff UNCHANGED; toolchain EQUAL ×2; packages UNCHANGED ×2; inputs HELD ×2; census problems none; first-ok RELEASED | AGREE |
| §2 `N70.C4.Wire.wire` (job `s10-check`) | **PASS** (`check-Q-wire-2.json`, `5b88521abfd7d7565521a95b6f1d7adc121066d984ac0bdbd8c5b18848754b0c`): the transcript is WHOLE in five parts, exit 0; provenance HELD (the server licence naming this batch at `620e623d…` and this job; the provenance rule, §5); binding HELD; alarm `[]`; output `41ade085…` | `check-read.json`: PASS, provenance HELD, alarm `[]` | AGREE |
| §2 `N70.C4.WireA.wire` (job `s11-checka`) | **PASS** (`check-Q-wirea-2.json`, `a9e08a125681e0877a8b39e5d6db8f36e768c02749cc6926b00b48a7abb9cc61`): the same; output `64af445e…` | PASS, HELD, `[]` | AGREE |
| §3 the replay (pieces `r00` … `r48`) | **COMPLETE** (`replay-Q-2.json`, `07b019c2a57a11e635362651247db45c27c230f08401955845f50a9258a302b9`): 49 pieces, 9,490 of 9,490 covered once, 0 short; every receipt `replayed`, its `.olean` at C's build record before and after; caps and threads the plan's; `rejected` `[]` (the rejected-receipt rule, §5) | roster `tree` COMPLETE, 9,490 built, 9,490 replayed, `rejected` `[]` | AGREE |
| §4 `N70.C4.Wire.wire` | **WHOLE**: the walk (`walk-Q-2.json`, `1232d832068db44eebbbd6070e9138a3e145720ee83fdb8c555b98b19706f4e4`) gives a closure of 9,485 with 76 upstream imports resolved and none unresolved, and its members equal the job's `walk.json` closure; the roster (`roster-Q-3.json`, `79bed9d4f2276a9660459d1a9c0697f5948d5f7e1b223e1d10971dae32d92868`) is WHOLE, short `[]`, global `[]` | walk WHOLE 9,485 / 76; roster WHOLE, `[]`, `[]` | AGREE |
| §4 `N70.C4.WireA.wire` | **WHOLE**: closure 9,482, 76 upstream; roster WHOLE | the same | AGREE |
| §4 the joins | **JOINED** N70 7,254 / 7,254 and SigmaN 2,115 / 2,115; no compiled module imports either check file, and neither is compiled | `probe-join-N70` JOINED 7,254, `probe-join-SigmaN` JOINED 2,115 | AGREE |
| §5 the re-hash | **EQUAL** (`rehash-Q-2.json`, `66a8456a53734e67454a680a24e40e2cdad0450dd5b02ba1d18129078be8984c`): 28,470 equal (9,490 each of `.olean`, `.olean.hash`, `.trace`) against C's 32 build records, by GNU `sha256sum` | `rehash.json` 28,470 equal, 9,490 ×3, problems none | AGREE |
| §5 the traces | **HELD**: 9,490 traces held; one `lean`, the shared toolchain's, 9,490 times; a trace whose imports are Lake's nil hash is read as healthy (16 of C's library traces, counted in phase A) | `traces.json` 9,490 / 9,490, the same one `lean`, problems none | AGREE |
| §5 the links | each of C's 32 jobs' toolchain link (`work/<job>/vol/toolchain`) has the target `/srv/slr/shared/lean/toolchain` in both listings, and its run log's `toolchain_bin` and launch count equal to the job's | `traces.json` `links.<job>.resolves_to` the same path for all 32 | AGREE (the target string is read at the laboratory; a resolution beyond it is the job's first reading alone) |
| §6 N70 | **CERTIFIED** (`sweep-Q-N70-1.json`, `44a195dab5a6c1ddecb236d89600ed124643a94fe3822da03472598f79128fb3`): 7,256 files; head `7bd1912d…` recomputed from `commit.txt`; `tree.txt` `ae979e11…` equal to the tree of the labelling reader's own laid copy of C's package (`homelay-C-1.json`); both token tables re-made at the laboratory from the returned probe output by `c4_home.py table` (`009c62e0…`) and equal token for token; stops 259:16 for both check files; every one of the 395,723 hits read at the laboratory (`hits-Q-N70-1.json`): 395,529 outside the named files, each in a comment; 194 hand-written in the named files | `word-N70.json` CERTIFIED, the same figures | AGREE |
| §6 SigmaN | **CERTIFIED** (`sweep-Q-SigmaN-1.json`, `6f42b0c8b3ba5ab475a7651849813022c89ae74d0bcb9aa14dc7d6b16298aab5`): 2,115 of 2,115 files, 0 hits | `word-SigmaN.json` CERTIFIED | AGREE |

**The read plan's §8 word** (record `audit-Q-2.json`, `f9815b4918f877deb2cb3eaa4bfb2a5ea444bf6da7c56ee9d47561a4a77f4f13`):
- **`N70.C4.Wire.wire` PASSED**;
- **`N70.C4.WireA.wire` PASSED**;
- alarm `[]` in both readings.

Each wire's row is §1 HELD, §2 PASS with the binding HELD, §3 COMPLETE, §4 WHOLE with both joins JOINED, §5 EQUAL and HELD, §6 CERTIFIED for both roots.

**The sentence, for `N70.C4.Wire.wire`** (the audit read plan's §8, with `<n>` = 9,485):

> The post-production audit of c₄ (`lean-20261120-c4audit`, on `lean-20261116-c4prodc` at `df2efe94…`, read in place) for `N70.C4.Wire.wire`: its statement is `HBeta 4` by the kernel, `HBeta` the library's at `19a6ead` by the binding read at the laboratory, with its axioms within `propext`, `Classical.choice`, `Quot.sound` and no forbidden dependency; all 9,490 compiled modules replayed by the kernel in place through the sealed dispatcher, each receipt's `.olean` digest equal to C's build record before and after its replay; its closure (9,485 modules) whole by an independent walker on the launch's search path, against C's 32 build records and both receipt sets; C's folder unchanged between the batch's start and its end, its two listings equal over their declared roots (both project folders whole, C's `out/` and C's jobs' toolchain links); its launch inputs, the shared toolchain and the packages' metadata equal to C's records at both. No record binds the order of each launch's search path, or the packages' bytes, between those two observations.

[The record's sentence names the library's commit by its id in the project's own copy, `19a6ead`; in the public Lean repository that commit is `ac2ad58`.]

For `N70.C4.WireA.wire`, the same sentence with its own name and `<n>` = 9,482.

## 4. Link 10: the two sentences, and the check files read by hand

**The sentences, verbatim from the returned sweep records (`word-<Root>.json` in the audit batch's sweep output):**
- `word-N70.json` is `8ef4378cbd8c59ab7b7d582ccc199f0a6c413caeccb023880de6be8c4f4f2a07`.
- `word-SigmaN.json` is `4184213dadb916655ef59eb736874f6809e5e6690b1ba1e41568016346e1caa4`.
- Each is held to `RETURNED.json`, and every figure and name in it was re-derived by the labelling reader's program (§3, §6 rows).

> N70: CERTIFIED for 7254 of the 7256 files the sweep read, against the token table of 968 tokens (sha256 184a6ea253ab5ab3dd91c41ab9dfc31924487919315993a31811ee2b969748c4) that importing N70 declares; its 395529 listed hits outside those files each lie in a comment as Lean reads it; NOT CERTIFIED: N70/C4/WireACheck.lean from 259:16, N70/C4/WireCheck.lean from 259:16 (the sweep stops reading each there); scoped tokens are not read (scoped_atoms None)

> SigmaN: CERTIFIED for 2115 of the 2115 files the sweep read, against the token table of 968 tokens (sha256 963e89d3d9c3654913b738087d3170dafd40043c4e5b6778207a4e587d10b955) that importing SigmaN declares; its 0 listed hits outside those files each lie in a comment as Lean reads it; scoped tokens are not read (scoped_atoms None)

The two probes' outputs `tt-N70.stdout` and `tt-SigmaN.stdout` are byte-equal (`fc3c357d…`). The two token tables therefore hold the same 968 tokens, and their SHA-256 digests differ only by their `import` and `arm` fields.

**The two check files: certified for 7,254 of 7,256 files, the two swept as text.** `N70/C4/WireCheck.lean` and `N70/C4/WireACheck.lean` were never compiled: no compiled module imports either (§4's join), so nothing certified rests on them. Each was first held to its delivered bytes (the wire delivery's `SHA256SUMS`: `2b78d1a9…` and `33871ea9…`, equal in the labelling reader's laid copy of C's package). Each stop is 259:16, lies inside its 373-line file, and equals the sweep record's `not_certified` position.

From line 259, column 16, to the end (line 373), each tail was read by hand. The two files differ only at line 1 (`import N70.C4.Wire` / `import N70.C4.WireA`) and line 60 (the `wire` name).
- Line 259, column 16, is the string literal of a `throwError` whose interpolation itself holds a string (`{"; ".intercalate problems.toList}`). That is where the sweep's lexer stops.
- What follows is the end of the `#wire_walk_clean` and `#wire_walk_tainted` commands, then the `#wire_check` command (lines 270–369: the names, the statement by `#check`, `pp.all` and an `example … := rfl`, `#print axioms`, the walk, the control walk, the module census, the verdict), `end WireCheck`, and the one invocation `#wire_check` at line 373.
- It declares no axiom, theorem or definition. It holds no `sorry`, `admit`, `native_decide`, `implemented_by`, `extern` or `unsafe`, and changes no kernel option.
- Every `sorryAx` in it is a name the walk looks for, or text inside a message.
- Its one `set_option` is `pp.all true`, scoped to a single `#check` for display.

## 5. Two points fixed before the return: the rejected-receipt rule and the provenance rule (the dated note of laboratory commit `e04bc52d66`)

- **A rejected receipt.** A receipt is rejected when its own `outcome` is `rejected`. A receipt's `verdict` is its launch's. This return holds no receipt with `outcome` `rejected`, and no launch with `verdict` `rejected`.
- **A check launch's provenance.** The laboratory's reading of provenance requires the server licence naming this batch, this job and the sealed digest `620e623d…`. Both check launches carry it, so both read HELD. A launch without it would read NOT HELD at the laboratory whatever the job's reader said, and no label line would be written on it. This is a stated residual, in the class of the second stated residual of §6 below.

## 6. What this label does NOT cover

This section is the original's §6, in full.

- **One declaration.** Only `N70.C4.Wire.wire` (and, beside it, `N70.C4.WireA.wire`) in C's package at `df2efe94…`, against the library at `ac2ad58`. No other declaration, package or commit is labelled.
- **What no record binds** (the audit read plan's §8 sentence): the order of each launch's search path, and the packages' bytes, between the batch's start and end observations. Only the packages' metadata is read (§1).
- **The pinned upstream build.** Mathlib, Std, Lean and Init are the pinned upstream build, outside the roster: the 76 upstream imports are resolved on the search path but their bytes are not re-hashed.
- **The second kernel.** A check of the certificate by a second, independent kernel implementation (the laboratory's `kernel2` batch) is a lead, never part of this label. Its first run failed on its own driver (the dated note of 12:38:33Z) and touched nothing here.
- **A resolution beyond the target string.** For C's toolchain links that is the job's first reading alone (the §5 links row of §3's table).
- **The two check files.** They are swept as text and read by hand from 259:16 (§4), not certified.
- **The stated residuals:**
  - **The first: no enforced read-only view** (the audit does not enforce a read-only view of C's tree): a write made and undone between the two listings, with both the file's time and its change time restored, needs control of the machine's clock or its administrator account. Every byte this label rests on is re-hashed against C's build records, and every receipt records its file's digest before and after.
  - **The second, with the provenance rule of §5** (programs on the server that would accept malformed records no producer of this batch writes): this label does not rest on those programs. Every word here is the labelling reader's own reading, tested against those forms (`twins-F.json`).
- **What was never asked.** Neither `leanchecker --fresh` (a replay of every declaration of the closure into an empty environment) nor a laboratory re-run of the sweep (the audit read plan's "What stays unread by design").

## 7. When the receipts are committed

The original record, its records and its programs are committed by pathspec in the commit that adds it (laboratory commit `fd55801c107`). Its hash was given to the orchestrating session in the reader's message and report. **Nothing of C, D or the audit batch is released before that commit, and the release is the orchestrating session's act.** Adoption into the formal project's ledger is the orchestrating session's too.

## 8. Notes on this phase

- **A finding on the labelling reader's own program (LOW).**
  - The reader's first walk at the laboratory (`walk-Q-1.json`, `9ae1b60a…`) read UNREAD: it looked for the job's `walk.json` wires under the wire's declaration name. The producer keys them by the wire's MODULE (`plan.json` `wire_modules`), as the returned record does.
  - The read plan's name for a wire covers both forms: `check-read.json` keys by declaration, while `walk.json` and `roster.json` key by module.
  - The reader's program now keys the walk by module and refuses the declaration form. It has a new twin, `job-walk-keyed-by-declaration`, which reads UNREAD.
  - The twins (`twins-F`) were run on the changed program, 243 of 243. Every phase-B record was then re-made on it (`*-Q-2`, `roster-Q-3`, `audit-Q-2`, `beside-Q-2`); each is byte-equal to its earlier-program twin apart from the input paths.
  - This was not a disagreement between readings: the job's record and the reader's agree once both are read in the producer's form.
- **A launch of the reader's that refused, by the reader's error.** `b-pkgcheck` (exit 1) passed the manifest's five `source-manifest` receipts as `--outputs`; `check` takes the build receipts alone. `b-pkgcheck2` is the reading.
