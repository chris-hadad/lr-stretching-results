# Label record for the degree-three certificate: `N70.C3.Wire.wire`

**What this file is.** This is the public form of a record written in the formal project's laboratory on 30 November 2026, at 15:46:21 UTC. The original file has SHA-256 `fb46158314d48cfa1e1de186777559f259b3aa3406231bc7de29fd98633acfa4` (29,630 bytes; laboratory commit `fed737c7454`). Its content is given here faithfully. Laboratory shorthand is defined below or removed, and laboratory file paths are replaced by a description of the record they name. The Lean library's commit ids are given as those of its public repository where the record gives those of the project's own copy, except inside the quotation in §3, which is verbatim; the [formalization status page](FORMALIZATION.md) says why the two differ. Nothing is added to the record's findings and nothing is softened, apart from one dated addition of 11 December 2026 in §2, marked as such, which states what the comparisons between the two builds measured and that the comparison of the generated sources compared each file entry only by its path and digest. Dates are given in US Eastern time; clock times are the record's own, in UTC. Its §6, the limits of the label, is kept in full. The laboratory repository is not public, so the record files, commits and server batches named below cannot be inspected from this repository; they are named so that the record can be checked against them on request. The [formalization status page](FORMALIZATION.md) explains where this label sits in the formal proof, and the [degree-four label record](FORMAL-LABEL-DEGREE-4.md) defines the same terms for the first label of this kind.

## Terms used in this record

- **The library**: the KttRankSix Lean library at commit `ac2ad588c86ecca8c5aa52b5a172e3d6645a7700` (development id `19a6ead`, the same files), which defines the statement `KttRankSix.Assembly.HBeta 3` that this certificate proves.
- **Wire**: the Lean theorem that assembles a certificate's checked modules into a proof of the statement `HBeta 3`. The **wire of record** is the one that carries the label. The **second wire**, `N70.C3.WireA.wire`, is a second, independent wire to the same statement (the laboratory calls it the σ wire).
- **Server, batch, seal**: the certificate was built on one rented server (the "host"). A **batch** is a set of jobs run there from inputs fixed in advance: its `batch.json` and its `SHA256SUMS` list of inputs are **sealed**, and the batch runs only after its `batch.json` digest is approved in the laboratory's committed ledger of server batches (an `APPROVED` line).
- **The three batches of this record**: **C**, the production build `lean-20261123-c3prodc`; **D**, the second build `lean-20261123-c3prodd`; and the **audit batch** `lean-20261129-c3audit`, which re-checked C's compiled tree on the server where it lay ("in place"). In the original, `<R>` names C's return and `<Q>` the audit batch's. **The front** is the batch that finished on the server just before the audit batch was admitted.
- **Return and receipt**: a batch's outputs are pulled to the laboratory's machine as its **return**. Its **receipt**, `RETURNED.json`, lists every returned file with its size and SHA-256; the **manifest** digest is computed from that list. A file is **held** when its bytes are checked against the digest a receipt or record gives it.
- **Replay**: a second pass of Lean's kernel over each compiled module's declarations, read from the compiled file, through the project's sealed replay program (the **dispatcher**, driver `9392349f…`). Each replayed module gets a **replay receipt** recording its outcome and the SHA-256 of its compiled file before and after.
- **Closure, walk, roster**: a wire's **closure** is the set of modules it imports, directly or not. The **walk** computes that closure with an independent program. The **roster** check confirms that every module of the closure was built and replayed (**WHOLE** when none is missing).
- **Re-hash**: recomputing the SHA-256 of every kept compiled file (`.olean`, `.olean.hash`, `.trace`) and comparing it with the build's own records.
- **Trace**: the file Lean's build tool (Lake) keeps beside each compiled module, which names the `lean` program that built it. **Toolchain link**: each build job's link to the server's shared Lean installation.
- **Source sweep**: a tool that reads every source file as Lean's lexer reads it, using the table of the 968 tokens the imported modules declare (the **token table**), and lists every occurrence of a dangerous token (`sorry`, `admit`, `axiom`, `native_decide`, `implemented_by`, `extern`, `unsafe` and the others the tool names). A root is **CERTIFIED** when every listed occurrence outside named files lies in a comment. The package has two source roots, `N70` and `SigmaN`, each swept on its own; a root is certified for the files the sweep certifies, and in `N70` the two wire check files were not certified but read by hand (§4).
- **Attack and arm**: the Lean runner's names for a family of launches and for one launch in it; they label run-log lines and launch records.
- **Grade**: the certificate's degree; "grade 3" is the degree-three certificate.
- **The walk record's forms**: a launch's record of its walk over a sibling batch's folders comes in two forms. Form (a) is a launch onto one of the production's projects: its walk covers exactly that project's folders, any folder it found absent being one of seven shared packages. Form (b) is a launch's walk of its own dispatcher build.
- **Binding**: the check, read at the laboratory, that the `HBeta` in the package is the library's `HBeta` at `ac2ad58`.
- **Label tool and labels**: the project's label tool (`seam_check.py label-record`, at its fixed version `1fd32c4a…`) writes one of three labels. **KERNEL**: accepted by Lean's kernel with only the standard axioms. **NATIVE**: accepted only by compiled evaluation. **STATED**: stated without a proof. Under the project's rules the server executes and the laboratory's machine decides and labels, and a label requires a passed replay of each module the label record names.
- **The Lean runner and its forms**: every Lean process of the project runs through one program, `lean_run.py`. Its successive versions are its numbered **forms**; C was built under the sixth form (`4c9f2f82…`), and the live file at labelling time was the ninth (`df926d9a…`).
- **Read plan**: the document, fixed before a batch's return was read, that says what each record must show and how the audit's word is decided. C's production read plan has a §7 (the label chain) and an Addendum 1; the audit's word follows the degree-four plan's §8 as changed by the degree-three plan.
- **Twins**: altered copies of real records, on which the labelling reader's own programs were shown to refuse.
- **The post-production audit**: the audit batch the project's rules require after a certificate's production and before anything of it is released.
- **Numbered conditions and findings**: the read plans, a cross-model review of them and the laboratory's record number their conditions, findings and residuals; here each is named by what it says.

## The record

The label was written by the formal project's labelling reader for c₃, in its phase B, on 30 November 2026 (clock `2026-11-30T15:46:21Z`, from `date -u`), after the laboratory's dated note "c₃'s audit batch is HOME" (laboratory commit `21e7565ef3d`). The record files named below are that reader's.

**In plain words.** c₃'s main result is the Lean theorem `N70.C3.Wire.wire`. It states `KttRankSix.Assembly.HBeta 3`, built on the KttRankSix library at commit `ac2ad58`. It is the third of the four finite-certificate leaves the rank-six positivity theorem rests on. How it was built and audited:
- It was built on the rented server as batch `lean-20261123-c3prodc` (C).
- It was built a second time as `lean-20261123-c3prodd` (D).
- It was then audited in place as `lean-20261129-c3audit`.

The labelling reader read every record those runs returned with readers of its own. It wrote them without seeing the batch's own readers, and showed them to say no on 145 altered copies of real records.

**What was checked:**
- The Lean kernel accepts the theorem.
- Its statement is exactly the library's `HBeta 3`.
- It uses only Lean's three standard axioms.
- Each of the 22,972 compiled modules it rests on was replayed through the kernel a second time, with every file's bytes unchanged before and after.
- The second build is byte for byte the first.
- The source sweep finds no hidden escape in the 15,355 files it certifies, nor in SigmaN's 7,496. The two check files it does not certify are read by hand.

**Agreement.** Every section the audit's read plan names reads the same at the laboratory as it read on the server, and there was no alarm.

**The label.** `N70.C3.Wire.wire` carries the label **KERNEL**. The second wire, `N70.C3.WireA.wire`, reads the same way and its record is written beside it.

**The limits.** The label covers this one declaration, in this one package, against this one library commit. What it does not cover is listed in §6.

## 1. The label

| | |
|---|---|
| **Label** | **KERNEL**, in the label tool's closed vocabulary (`KERNEL`, `NATIVE`, `STATED`). The tool is `seam_check.py` at its fixed version `1fd32c4a…`, run under the project's labelling rules, on the runner form the orchestrating session ruled (§5) |
| **The wire that carries it** | `N70.C3.Wire.wire`, the wire of record: a `theorem` in module `N70.C3.Wire` |
| **Its statement** | `KttRankSix.Assembly.HBeta 3`, the library's `HBeta`. Held by the kernel (§3, job `a01-check`) and by the binding read at the laboratory (record `binding-home-1.json`, `242dc2eb…`) |
| **Its axioms** | `propext`, `Classical.choice`, `Quot.sound`. The census row's axiom list and the walk agree, and there is no forbidden dependency |
| **The package** | C's returned package, `lean-20261123-c3prodc`:<br>- `batch.json` `b1a14be0c907291178d1f1aa03fa4abead68a2559be9844b4978094374d018da`, APPROVED in the laboratory's ledger of server batches (line 390);<br>- `RETURNED.json` manifest `e68076047bcfbb3a25ce24be4aaea4177855a32e779bfdae00a398eaa8947713`;<br>- the package's own manifest, `PACKAGE.json`, `dd95b139ae8b619b3debd388395ec2e2fe85afa5c3b02e0337fc8360ee44afed`, held to that receipt |
| **Against the library commit** | `ac2ad588c86ecca8c5aa52b5a172e3d6645a7700` (KttRankSix) |
| **The audit's word** | **PASSED**, by the degree-four plan's §8 as changed by the degree-three plan. The laboratory's reading and the server's reading agree (§3 below) |
| **The record** | the label record `label-record-wire.json` (`2b5595407b9a6c4e826c3073f684154d5916887e5f45ea4360d08d3388e8a29f`): one row, `N70.C3.Wire.wire`, `theorem`, `KERNEL`, its axioms the three |

**The second wire, written beside it.** `N70.C3.WireA.wire` (module `N70.C3.WireA`) reads the same throughout:
- its label record reads `KERNEL` with the same three axioms (`label-record-wirea.json`, `43b66b0cb5305890f4fc7ae35e6f90f1474b43e54ee6a71edf7a89907d636dc3`);
- its audit word is **PASSED**;
- its closure is 22,964 modules.

The label is carried by the wire of record. The second wire's record stands beside it as a second, independent wire to the same statement.

**A passed replay of every row's module, shown** (the project's rule for a label). Each record has one row, so one module each.
- **`N70.C3.Wire`:**
  - (i) C's own exact replay, `n70-y30-c3-wire/rp`: line 4 of that job's run log, `exact`, 1 module replayed. `label-record` reads this one: the record's `covered` is `{"N70.C3.Wire": [0]}`.
  - (ii) The audit batch's own replay, `c3a-r153-wires/rp` (attempt 1, `cause` exit, `exit_code` 0, window 15:34:31Z to 15:36:03Z; `mode` replay, exit 0, 4 threads, 16,000 MB, `replayed` 2). Its receipt for `N70.C3.Wire` reads:
    - `outcome` and `verdict` `replayed`, exit 0, `inputs_unchanged` true;
    - one part, `N70/C3/Wire.olean`, with `sha256` and `sha256_after` both `1a857fdf7e3081cccf0ddc3f4ffd15fcdd845a0c93dd7a37022a3ebc99a5ced3`, which is the wire job `y30-c3-wire`'s `outputs.json`;
    - driver `9392349f…`, which is C's.
- **`N70.C3.WireA`:** the same in both places, at `42423d9e31f832916a4d7ffb2dc9ef9f7609898cbe4b21f429b2a50593dc9ce9`.
- **Every other module** of each closure has one good receipt of the audit and one of C's production. See the §3 and §4 rows of §3's table.

## 2. The label chain, links 1 to 10 (the production read plan's §7, with its Addendum 1 items 14 and 15)

Links 1 to 7 are each a refusal condition of `seam_check.py label-record` in its server form. It ran for real at 15:45:44Z and after, exit 0 for both wires.
- **The record of record is written on the runner's SIXTH form**, `4c9f2f82337df1be307d5c4843c123f2219c55a4499b596375e707ea68c691a8`, taken by commit at laboratory commit `aa00a037ecb`. It runs through the labelling reader's wrapper `runnertrace.py` (`c1ec5dac160220c7ae60f41d358d48de33dfee952996a0ec401f31665d110705`), which loads `seam_check.py` `1fd32c4a…` and that runner form through `table_lib` at their fixed versions. Records: `runnertrace-sixth-wire.json` (`cb57f123…`) and `runnertrace-sixth-wirea.json` (`fa513724…`).
- **Its control** is the plain command on the live NINTH form, `df926d9a691c9359e84214415ecd6d58bd5ad03e35e2fe3d6f5d1387089f8933`, hashed in the same launch before and after (records `label-record-wire-ninth.json`, `label-record-wirea-ninth.json`).
- **The two records are byte-equal for each wire, and equal to the phase-A dry runs** (records `dry-label-record-*.json`).

| Link | What | Reading | Record |
|---|---|---|---|
| 1 | APPROVED | `- APPROVED lean-20261123-c3prodc — batch sha256 b1a14be0…`, committed (`HEAD:` of the ledger of server batches, line 390) | `label-record-wire.json`, its `host_return` part |
| 2 | The return | `batch.json` is `b1a14be0…`, the APPROVED digest; the manifest recomputes to `e6807604…`; server `ax102-1` | the same |
| 3 | The sealed inputs | `in/` at the seal's `SHA256SUMS` (`871a3f37…`): read by the tool under `--host-return`, and by §1's frame (C's pin list `c-pins.json`'s 305, `in/row/rows.json` at its sealed staging line) | the same; the frame record `frame.json` |
| 4 | The run log | the wire job's run log (`out/y30-c3-wire/session/verification/lean-runs.jsonl`) line 2: attack `n70-y30-c3-wire`, arm `chk`, exit 0, `dry_tree` false, `skip_kernel` null, project C's package; record SHA-256 `4b749339…`, vouched by `RETURNED.json` | `label-record-wire.json`, its `launch` part |
| 5 | The census listing | the check arm's whole output, `chk.stdout`, SHA-256 `efba1bd5e171849f63782afdb48b43dabb308b98db257df53b3c1e73a18a8e62`: one row of one name | the same |
| 6 | The replay | the wire job's own `rp` arm, the exact replay of `N70.C3.Wire`, covered `[0]`, its `.olean` at the wire job's `outputs.json` | the same, its `covered` and `replays` parts |
| 7 | The traces | the wire job's own trace copy, `out/y30-c3-wire/traces/lib/lean/N70/C3/Wire.trace`, held to its `outputs.json` entry, names `/srv/slr/shared/lean/toolchain/lean/elan/toolchains/leanprover--lean4---v4.34.1/bin/lean`, passed as `--toolchain-lean`. Each of the wire job's four run-log records names its own `work/y30-c3-wire/vol/toolchain/…/bin`, a link and its target, recorded and not refused (Addendum 1 item 14). The audit batch read the resolution: `traces.json` `links.<job>.resolves_to` is the shared toolchain for all 51 build jobs. At the laboratory, both listings give each of the 51 links that target (the §5 links row of §3's table) | `trace-lean-wire.json` (`84a946cb…`); `label-record-wire.json`, its `traces` part |
| 8 | Bytes at the laboratory | Every replayed `.olean`'s SHA-256 equals its build job's `outputs.json` (checked by the tool). The package's re-hash with its receipts, `package_manifest.py check` at the plan's fixed version `d905678f…`: exit 0, "91780 items, every one its sha256, and no other file … receipts: 51 read, every file they name in the package at its digest". The labelling reader's own re-hash of every kept file reads EQUAL, 68,916 files | the package check's launch records (`a-pkgcheck.*`); `rehash.json` (`dc6e46df…`) |
| 9 | Build 2 | D's own comparison job (`y80-second`), read from D's raw `second.json` beside a comparison of the labelling reader's own over the 49 build records: **BYTE-EQUAL**, 137,820 judged, 0 differ, 45,940 unjudged. Both readings agree. `sibling.json` is COPIED at C's `b1a14be0…`, its 49 copies C's bytes. D's `batch.json` is `de581b2f…`, APPROVED (line 394) | `link9-2.json` (`7a9e122ccc1e2f9da93b5d9673bbd8b990cf03e00fdbc98a38e03bfe46c2677c`) |
| 10 | The source sweep | **CERTIFIED** for both roots, re-derived at the laboratory from the audit batch's returned sweep (§4 below; the review's three prerequisites: both joins JOINED, both root words re-derived and agreeing, both hand readings bound) | `sweep-N70.json` (`73f9c7e1…`), `sweep-SigmaN.json` (`cd18d15e…`), `handread-WireCheck.json` (`8fd4011e…`), `handread-WireACheck.json` (`35a2ad37…`) |

The second wire's links 1 to 9 read the same, on its build job `y31-c3-wirea`:
- link 4: line 2, record `30caf361…`;
- link 5: listing `0342fc7b066f73b426883d692e492e02fb0520ab6f274949e56023031c5c9bb6`;
- link 7: `trace-lean-wirea.json` (`ecf1353d…`), the same shared `lean`.

> **Dated addition, 11 December 2026: what the comparisons between the builds measured.** *Added at the formal project's close-out; it is not part of the record as written on 30 November 2026, and it changes nothing of the label. The project's records of 2 December 2026 said this line was owed to the record.*
>
> **Link 9.** The record's "The second build is byte for byte the first" rests on link 9. Link 9 compared, for each of the 49 build records, every compiled file's SHA-256 as each build's `outputs.json` records it: 137,820 judged files, none differing. The `.trace` and `.setup.json` files, 45,940 of them, were left unjudged, because they record each build's own paths.
>
> **The generator comparison.** A second comparison is not one of the ten links. It read the generators' records, which list every generated source file: C against D (the second build), C against an earlier failed production batch (A), and C against the generator records regenerated on the laboratory's machine (the record's "Mac front"). It ran on `gen_compare.py` at SHA-256 `c7196c81a5f6d59b884e449d184a85a29d473fd32df6ff3c9df29634ce323468` (record form v3). That tool compared each file entry of a generator record by its path and its SHA-256 only. Three things were not compared:
> - a file entry's other fields: the window names a generated module holds, and its `module`, `interface`, `name` and `role`;
> - an entry's place in its record;
> - a path named twice in one record, of which only the last digest was compared.
>
> The read plan had asked for every other field to be compared by value. Every generated file's bytes were compared, by path and digest, and no generated `.lean` file differed between C and D. A stricter successor, `gen_compare_v8.py` (SHA-256 `9ded6d04…`), compares every field of a file entry at its place except `sha256`, `bytes` and `lines`, and refuses a path named twice with two digests. Under it, c₃'s three pairings read exactly as their records of record, with no difference. With the read plan's options, C against D reads NAMED for all 20 generator jobs, and C against A reads UNEXPLAINED at `d13-c3-cemit` alone, as before. (NAMED means that every difference has a cause the plan names; UNEXPLAINED means a difference no cause names.)

**The axiom line of the module the record calls S2.** It is in C's raw build output for job `d30-c3-cdata-0006` (`b0`, from its `.gz`, held to its record): `info: N70/C3/Cover/GroupJoin_44_37_29_21_11.lean:41:0: 'N70.C3.Cover.joinTK_c44_37_29_22_15' does not depend on any axioms`. It is read at the module, by name: WITHIN (record `s2line-2.json`, `7cff27f3…`). The audit batch's `axioms` parts reach that declaration as a dependency of both wires.

## 3. The post-production audit: each section's two readings, and the read plan's §8 word

**How the batch ended.** The audit batch `lean-20261129-c3audit` ended `DONE`, 162 of 162 jobs, at `2026-11-30T15:36:29Z` (server event #1534).
- Record `status.json` (`8a53603b…`) reads EVERY JOB DONE, with no `job_failed` event.
- No `attempt-*` folder came home, so each job's final attempt is its only one.

**The return is held whole:** record `hold.json` (`6d8f52d8…`) reads HELD, by the program `hold_return.py` (`e078109e…`):
- 5,794 files, held to `RETURNED.json` at their bytes and SHA-256;
- the manifest recomputes to `296d3fc218daa4845c250ad26f8f07f8f7b225ec6b5102dfe70e3bc26bd3b050`;
- no stray file;
- the sealed `batch.json` is `78e1a2695164fb873f49eaf2855c7fffc723db9c96f9c5134f49e69a5e9c2ed5`, and `approval.json` names it;
- `SHA256SUMS` is `37efee10…`, its 377 inputs held, and `batch.json`'s `inputs` equal to it.

**It ran alone:** record `admission.json` (`594f1ca5…`) reads HELD, by the read plan's dated block (laboratory commit `f87a33a58bb`):
- B = 1531, the largest event of the events file saved before admission (`events-before-admit.json`, #1528 to #1531).
- (1) The status names no event beyond B, and its largest, the front's `batch_finished` #1531, is in the events file as itself.
- (2) The events file is gap-free from #1528, and holds the front's admitted, started and terminal events.
- (3) No Lean batch is QUEUED or RUNNING, and the Lean tenant's `running_jobs` is 0.
- The window (`events-since.txt` 1527; #1528 to #1534) agrees event for event with the before-file up to B, is gap-free, holds this batch's `batch_admitted` at #1532, after B, and names no other Lean batch.
- The front's `RETURNED.json` recomputes to the manifest its ledger line names.
- The fact the orchestrating session named (the status saved before admission, `status-before-admit.json`, is the reading the front's `status-at-return.json` also holds, generated 12:49:06Z) is consistent with all of this.

**The alarm first: there is none.** (The project's alarm is raised by a defect in the published proof or a rejected check.)
- Both check jobs' `alarm` is `[]` in the laboratory's reading and in the job's `check-read.json`. No `argued` finding.
- No replay receipt in any of the 155 pieces has `outcome` `rejected` (the rejected-receipt rule, as at c₄), so `rejected` and the alarm are `[]`.
- No `ALARM.md` is written.

**Each section's two readings.** Each section is re-derived from the raw records by the labelling reader's own program, `label_c3.py` (`b7cd61b2cdb4cb6f02bb52773f303e1bb2222428ae4c2e5c75c7dc12e396c960`; its twins record `twins-4.json`, 145 of 145 twins AS REQUIRED on these bytes). Beside each reading is the job's own first word (record `beside.json`, `908ea350…`, AGREE in all 13 sections, by the program `beside_c3.py`, `5e2daafb…`). Each section's producers are DONE in their final attempt, by the server controller's records.

| Section | The laboratory's reading (record, SHA-256) | The job's first word | Reading |
|---|---|---|---|
| §1 the pin and the frame | **HELD** in all 18 lines (`frame.json`, `adf13140…`):<br>- 162 pins PINNED at C's `b1a14be0…`, the kept `state.json` naming 140 jobs DONE, and `approval.json` held;<br>- C's pin list `c-pins.json`'s 305 held, `rows.json` held to its sealed staging line;<br>- inputs HELD at both ends;<br>- the two listings of C's tree, taken at the batch's start and end, re-diffed at the laboratory: UNCHANGED over 350,514 entries each, each whole against C's returned `out/`;<br>- the census: `files` 114,860 at both ends, equal to the 114,860 the labelling reader derives from C's 51 build records, with no stray and none unlisted;<br>- the toolchain and the packages, each observation re-diffed at the laboratory: 0 lines differ;<br>- every run record's `toolchain_bin` the job's own link;<br>- `batch-state.json` naming this batch's sealed digest;<br>- first-ok RELEASED;<br>- `a00-first` and `z10-roster` DONE in their final attempts;<br>- the admission HELD | `a00-first` and `z10-roster` ok, every step 0; 162 PINNED; listing-diff UNCHANGED; toolchain EQUAL ×2; packages UNCHANGED ×2; inputs HELD ×2; census problems none; first-ok RELEASED | AGREE |
| §2 `N70.C3.Wire.wire` (job `a01-check`) | **PASS** (`check-a01-check.json`, `838195bd…`):<br>- the transcript is WHOLE in five parts at grade 3, exit 0;<br>- provenance HELD (the server licence names this batch at `78e1a269…` and this job);<br>- binding HELD (`binding-home-1.json` with no problems, and 121 library modules re-hashed equal);<br>- each launch's walk of a sibling's folders WALKED (17 folders, 7 of them the (a) form);<br>- its producers DONE by the controller's records;<br>- walk `visited` 2,391,365, control 4,444;<br>- alarm `[]`; output `8d481eee…` | `check-read.json`: PASS, provenance HELD, alarm `[]` | AGREE |
| §2 `N70.C3.WireA.wire` (job `a02-checka`) | **PASS** (`check-a02-checka.json`, `83287034…`): the same; `visited` 2,391,363; output `f2e513bf…` | PASS, HELD, `[]` | AGREE |
| §3 the replay (155 pieces) | **COMPLETE** (`replay.json`, `8c82e62f…`):<br>- 22,972 of 22,972 covered once, 0 short;<br>- every receipt `replayed`, one part, its `.olean` at C's build record before and after;<br>- caps and threads the plan's; driver held before and after and equal to its build's;<br>- each launch's walk of a sibling's folders WALKED on all 310 launches (each piece's replay and its own dispatcher build, form (b));<br>- `rejected` `[]` | roster `tree` COMPLETE, 22,972 built, 22,972 replayed, `rejected` `[]` | AGREE |
| §4 `N70.C3.Wire.wire` | **WHOLE**:<br>- the walk (`walk.json`, `42aa6e3a…`): closure 22,967 (KttRankSix 117, N70 15,354, SigmaN 7,496), 76 upstream imports resolved, none unresolved, members equal to the job's `walk.json` closure;<br>- the roster (`roster.json`, `e992a55d…`): WHOLE, short `[]`, global `[]`, each module with one good receipt of this batch and one of C's production (`replay-production.json`, 22,972) | walk WHOLE 22,967 / 76; roster WHOLE, `[]`, `[]` | AGREE |
| §4 `N70.C3.WireA.wire` | **WHOLE**: closure 22,964 (114, 15,354, 7,496), 76 upstream; roster WHOLE | the same | AGREE |
| §4 the joins | **JOINED**: N70 15,355 of 15,355, SigmaN 7,496 of 7,496. No compiled module imports either check file, and neither is compiled | `probe-join-N70` JOINED 15,355; `probe-join-SigmaN` JOINED 7,496 | AGREE |
| §5 the re-hash | **EQUAL** (`rehash.json`, `dc6e46df…`): 68,916 equal (22,972 each of `.olean`, `.olean.hash`, `.trace`) against C's 51 build records, by GNU `sha256sum` 9.12 | `rehash.json` 68,916 equal, 22,972 ×3, problems none | AGREE |
| §5 the traces | **HELD**: 22,972 traces held, one `lean` (the shared toolchain's) 22,972 times; 16 traces whose imports are Lake's nil hash, read as healthy | `traces.json` 22,972 / 22,972, the same one `lean`, problems none | AGREE |
| §5 the links | Each of C's 51 build jobs' toolchain links (`work/<job>/vol/toolchain`) targets `/srv/slr/shared/lean/toolchain` in both listings, and its run log's `toolchain_bin` and launch count equal the job's | `traces.json` `links.<job>.resolves_to` the same path for all 51 | AGREE. The target string is read at the laboratory; a resolution beyond it is the job's first reading alone |
| §6 N70 | **CERTIFIED** (`sweep-N70.json`, `73f9c7e1…`):<br>- 15,357 files;<br>- head `ed4328bd…` recomputed from `commit.txt`;<br>- `tree.txt` `0ccb6c07065ef4cf4e112f3dd48525da3abaaf92`, equal to the tree of the labelling reader's own laid copy of C's package (`homelay-C-1.json`);<br>- the stripped probe held to `strip.json`;<br>- the token table of 968 tokens names this job's probe launch (`c3a-a30-sweep`, `tt-N70`), and the returned probe output is the bytes it names;<br>- stops 259:16 for both check files;<br>- every one of the 378,657 hits read at the laboratory against its laid copy: 378,463 outside the named files, each in a comment as the labelling reader's lexer reads it (generated `prefix` 252,747 and `admit` 125,715; the one hand-written `N70/C3/Wire.lean:37` `tactic`, in a comment); 194 hand-written hits in the named files;<br>- no generated token other than `prefix` and `admit`;<br>- every step exit 0 or the sweep's 3 | `word-N70.json` CERTIFIED, the same figures | AGREE |
| §6 SigmaN | **CERTIFIED** (`sweep-SigmaN.json`, `cd18d15e…`): 7,496 of 7,496 files, 0 hits, its own token table (968 tokens, `tt-SigmaN`) | `word-SigmaN.json` CERTIFIED | AGREE |

**The read plan's §8 word** (record `audit.json`, `0238f41ce649fe315c27bcafdc189e33a4afd82a8aa1198ae3c7f3d25dc3e7f3`):
- **`N70.C3.Wire.wire` PASSED**;
- **`N70.C3.WireA.wire` PASSED**;
- alarm `[]` in both readings.

Each wire's row:
- §1 HELD, the admission included;
- §2 PASS, with the binding HELD;
- §3 COMPLETE;
- §4 WHOLE, with both joins JOINED;
- §5 EQUAL and HELD;
- §6 CERTIFIED for both roots, with both hand readings bound.

**The sentence, for `N70.C3.Wire.wire`** (the degree-four plan's §8, with c₃'s names and figures; `<n>` = 22,967):

> The post-production audit of c₃ (`lean-20261129-c3audit`, on `lean-20261123-c3prodc` at `b1a14be0…`, read in place) for `N70.C3.Wire.wire`: its statement is `HBeta 3` by the kernel, `HBeta` the library's at `19a6ead` by the binding read at the laboratory, with its axioms within `propext`, `Classical.choice`, `Quot.sound` and no forbidden dependency; all 22,972 compiled modules replayed by the kernel in place through the sealed dispatcher, each receipt's `.olean` digest equal to C's build record before and after its replay; its closure (22,967 modules) whole by an independent walker on the launch's search path, against C's 51 build records and both receipt sets; C's folder unchanged between the batch's start and its end, its two listings equal over their declared roots (both project folders whole, C's `out/` and C's jobs' toolchain links); its launch inputs, the shared toolchain and the packages' metadata equal to C's records at both. No record binds the order of each launch's search path, or the packages' bytes, between those two observations.

[The record's sentence names the library's commit by its id in the project's own copy, `19a6ead`; in the public Lean repository that commit is `ac2ad58`.]

For `N70.C3.WireA.wire`, the same sentence with its own name and `<n>` = 22,964.

**On check 3, what is independent and what is not.** At c₃ the exact replay is the sealed mechanism byte for byte: the dispatcher (driver `9392349f…`, C's own), `exact_replay.py` and the runner (`4c9f2f82…`, C's own). It is a second kernel replay by the same sealed dispatcher, read by independent tools. What is independent of the sealed tools is the replay's readers and every other check: the statement and axiom checks, the walk, the re-hash, the roster and link 10.

## 4. Link 10: the two sentences, and the check files read by hand

**The sentences, verbatim from the returned sweep records (`word-<Root>.json` in the audit batch's sweep output):**
- `word-N70.json` is `ff89f8fc53634c609a993c8082973297011b96d8fb725c2e971318d88e2aa0c4`.
- `word-SigmaN.json` is `aa4d402cf048c84e394cd6c1ea8aa81411a14873ecc85610e338ddc951505d60`.
- Each is held to `RETURNED.json`, and every figure and name in it was re-derived by the labelling reader's program (§3, §6 rows).

> N70: CERTIFIED for 15355 of the 15357 files the sweep read, against the token table of 968 tokens (sha256 273fd37061e0c8185f7826057c5334386d4b81e2c3fcac5a00744793c90cf2f6) that importing N70 declares; its 378463 listed hits outside those files each lie in a comment as Lean reads it; NOT CERTIFIED: N70/C3/WireACheck.lean from 259:16, N70/C3/WireCheck.lean from 259:16 (the sweep stops reading each there); scoped tokens are not read (scoped_atoms None)

> SigmaN: CERTIFIED for 7496 of the 7496 files the sweep read, against the token table of 968 tokens (sha256 7c49f4cb01e6049a94c345ba7f43055a95fa215f376f8b4170736ed64e5a969c) that importing SigmaN declares; its 0 listed hits outside those files each lie in a comment as Lean reads it; scoped tokens are not read (scoped_atoms None)

The two probes' outputs `tt-N70.stdout` and `tt-SigmaN.stdout` are byte-equal (`fc3c357d…`), so the two token tables hold the same 968 tokens. The sweep job ended exit 0. Its MEASURED job peak was 16,632,252 KiB, 72 % of its 22,528 MB class, apart from the ESTIMATE of 14,526,435 KiB.

**The two check files: certified for 15,355 of 15,357 files; the two swept as text.**
- `N70/C3/WireCheck.lean` and `N70/C3/WireACheck.lean` were never compiled. No compiled module imports either (§4's join), so nothing certified rests on them.
- Each was first held to its delivered bytes: `1d43a1cbff77ddcad7a54b4a69093828ad7b6bf0e8f0012f5ecb2dd9a819f91e` and `ae6f4afc67a914c69284e875cf33bb2f616632a93a827b843f7bea5b4f666a9d`, as in the wire delivery's `SHA256SUMS` (`990d670f…`), in C's package and in the labelling reader's laid copy.
- Each stop is 259:16, lies inside its 373-line file, and equals the sweep record's `not_certified` position.

From line 259, column 16, to the end (line 373), each tail was read by hand. The two files differ only at line 1 (`import N70.C3.Wire` / `import N70.C3.WireA`) and line 60 (the `wire` name).
- Line 259, column 16 is inside the string literal of the `throwError` that ends `#wire_walk_clean`. Its interpolation itself holds a string (`{"; ".intercalate problems.toList}`). That is where the sweep's lexer stops.
- What follows:
  - that command's closing `logInfo`;
  - the elaborator `#wire_walk_tainted`, a walk that must reach `sorryAx`;
  - the elaborator `#wire_check` (lines 272 to 369). It checks the names, so nothing it reads is a shadow. It checks the statement: `HBeta 3` elaborated from the literal, a `theorem` with no universe parameters, structural equality, `isDefEq`, an `example … := rfl` and `#check` with `pp.all`, each run by `runCommand`. Then `#print axioms` against `collectAxioms` beyond the three, the walk, the control walk from `walk_sound` that must reach `sorryAx`, the census of the wire module's constants, and the verdict;
  - `end WireCheck`, and the one invocation `#wire_check` at line 373.
- It declares no `axiom`, `theorem`, `def`, `instance` or `opaque` of the logic. It holds no `sorry`, `admit`, `native_decide`, `implemented_by`, `extern` or `unsafe`, and changes no kernel option.
- Its one `set_option`, `pp.all true`, is inside a quotation that `runCommand` runs for a single `#check`.
- The words `theorem` (line 318) and `axiom` (line 366) occur only inside message strings.

## 5. The runner `label-record` loads (as ruled)

- **Two forms, both named beside each run.** `seam_check.py label-record` (`1fd32c4a…`) imports the runner by name. The live file is now the ninth form `df926d9a…`. C was built under the sixth form `4c9f2f82…`, which the audit batch also shipped.
- **Static reach.** From `_label_record_command`, by the labelling reader's comparison (record `runnercmp-3.json`, `a7e7c1b2…`), the reach is 54 `seam_check` definitions and 42 runner definitions. One runner function differs between the forms: **`_dry_reasons`**. The ninth form judges each library folder once, keyed by its resolved path (a review's finding). It lies on the path `bind_launch` takes for the laboratory machine's form (`_launch_problems` → `lean_run.dry_reasons`).
- **Dynamic reach.** The server-form run the label uses takes `_host_problems`. By the labelling reader's trace (records `runnertrace-sixth-wire.json` and `runnertrace-ninth-wire.json` in phase A; `runnertrace-sixth-wire.json` and `runnertrace-sixth-wirea.json` in phase B), it calls exactly two runner functions, `is_reading_file` and `_reading_line`, AST-equal in both forms.
- **The orchestrating session's ruling.** The label record of record is written on the sixth form through the labelling reader's wrapper `runnertrace.py` (`c1ec5dac160220c7ae60f41d358d48de33dfee952996a0ec401f31665d110705`), an instrument of the reader's. The plain command on the ninth form is its control.
- **The result.** The records are `label-record-wire.json` and `label-record-wirea.json` (sixth, of record) and `label-record-wire-ninth.json` and `label-record-wirea-ninth.json` (the control). **They are byte-equal**: `2b559540…` and `43b66b0c…` on both forms.

## 6. What this label does NOT cover

This section is the original's §6, in full.

- **One declaration.** Only `N70.C3.Wire.wire` (and, beside it, `N70.C3.WireA.wire`) in C's package at `b1a14be0…`, against the library at `ac2ad58`. No other declaration, package or commit is labelled.
- **What no record binds** (the degree-four plan's §8 sentence): the order of each launch's search path, and the packages' bytes, between the batch's start and end observations. Only the packages' metadata is read (§1).
- **The pinned upstream build.** Mathlib, Std, Lean and Init are outside the roster. The 76 upstream imports are resolved on the search path, but their bytes are not re-hashed.
- **A second kernel.** None is part of this label. Check 3 is a second replay by the same sealed dispatcher (§3, on check 3).
- **A resolution beyond a link's target string.** For C's toolchain links that is the job's first reading alone (the §5 links row of §3's table).
- **The two check files.** They are swept as text and read by hand from 259:16 (§4), not certified.
- **The stated residuals:**
  - **The first: no enforced read-only view** (the audit does not enforce a read-only view of C's tree): a write made and undone between the two listings, with both the file's time and its change time restored, needs control of the machine's clock or its administrator account. Every byte this label rests on is re-hashed against C's build records, and every receipt records its file's digest before and after.
  - **The second** (programs on the server that would accept malformed records no producer of this batch writes): this label does not rest on those programs. Every word here is the labelling reader's own reading, tested against those forms (`twins-4.json`).
- **New at c₃:**
  - **The generated tokens of link 10** were read on c₃'s package for the first time by this batch. Its hits are generated `prefix` and `admit` and the one hand-written `tactic`, each in a comment; the plan names no other token for c₃, and none appeared.
  - **Each launch's own walk of a sibling's folders** was read for the first time by this batch. Every one of its 314 Lean launches reads WALKED against C's own sets (record `c6.json`, `9f328b38…`): the two checks, the 155 pieces' replays and dispatcher builds, and the sweep's two probes. No job-start record came home.
  - **The binding** at c₃ is the labelling reader's carried program, not an instrument at another reader's fixed version.
  - **The label record** was written on the sixth runner form through the labelling reader's wrapper, its control on the ninth (§5).
- **What was never asked:** `leanchecker --fresh` (a replay of every declaration of the closure into an empty environment), and a laboratory re-run of the sweep.

## 7. When the receipts are committed

The original record, its records and its programs are committed by pathspec in the commit that adds it (laboratory commit `fed737c7454`). Its hash was given to the orchestrating session in the reader's message and report. **Nothing of C, D or the audit batch is released before that commit, and the release is the orchestrating session's act.** Adoption into the formal project's ledger is the orchestrating session's too.

## 8. Notes on this phase

- **Commands.** Every step ran through the reader's wrapper `rc.sh` (the laboratory's capped launcher `run_capped.py`, 4,096 MB, attack `label-c3`, arms `b-*`). Their records are in the reader's attack folder. No Lean launch, and no server command.
- **Same programs and order as the rehearsal.** Phase B ran the programs and the order rehearsed in phase A on c₄'s real audit return (records `rehearsal-c4/`), with the alarm read before every other section.
- **§5's re-hash** (`rehash.json`) is byte-equal to phase A's `rehash-C-2.json`. C's tree did not move between the two readings.
