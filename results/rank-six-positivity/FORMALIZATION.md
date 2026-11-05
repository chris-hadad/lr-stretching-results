# Formal verification: present status and exact obligations

The whole rank-six theorem is **not currently formalized in Lean, Coq or HOL**.
The proof package consists of a mathematical argument, exact finite certificates
and independent checking implementations. Native Lean work has discharged
specific components, but the complete formal theorem remains unfinished.

## Current native formal record, 5 November 2026

The committed native record reports the following status. These are attributed
native audit results: this public-record update did not build the native library,
run an axiom census or replay its proofs. The complete native formal artifact is
not exported by this public package.

| Component | Native status | Exact limit |
| --- | --- | --- |
| Rank-at-most-four LR/hive theorem | **KERNEL** | The actual lower-rank statement, including polynomial agreement and uniqueness, dimension at most three, constant one and strict coefficients for nonempty hives, and the zero empty case; no new mathematical rank-four coverage |
| c₅ coefficient layer, `hbeta_c5` | **KERNEL** | At its recorded coefficient-layer scope, without the former `CoverC5` premise |
| c₆ coefficient layer, `hbeta_c6_lib : HBeta 6` | **KERNEL**, wired into the library | The native audit reports standard axioms and 949/949 stock replay; this is reported evidence, not a fresh replay here |
| Remaining rank-six coefficient leaves, `hbeta_c1` through `hbeta_c4` | **STATED** | Their proof gaps prevent whole-rank-six kernel certification |
| Sparse infrastructure in `Certificates/Sparse/{Tree,Readers,Sigma}.lean` | 53 theorems **KERNEL**, reported in LAB-314 | Not root-imported; these infrastructure theorems establish no c₁–c₄ result |

The native labels distinguish **KERNEL** (the theorem builds with only
`propext`, `Classical.choice` and `Quot.sound`), **NATIVE** (compiled evaluation
with a named additional trust boundary), **STATED** (a compiled statement with
a `sorry` proof) and **MODULO(P)** (a proof without `sorry`, complete given the
named hypotheses P). A component's label applies to its actual statement and dependencies; it
does not certify the whole theorem.

The source cut is lab commit
`1bc99d3e94226eb2fbcbeca711ed33041ca88b33`. Committed native citations are
`formal/knowledge/FORMAL-LEDGER.md:16` (labels), `:87` (the c₅ transition),
`:272` (`hbeta_c6_lib`, its reported replay and the remaining four leaves), and
`sync/lab-outbox.md:2710–2718` (LAB-314, closed 5 November 2026). These are source
record identifiers, not public build dependencies. The c₆ record identifies
wired Lean commit `18bebe8`, merge `342f1a0` and label record `98c84f7`.
No current global axiom census is asserted here.

The mathematical theorem, native component audits and external human
mathematical review remain separate claims. Expert review is still sought.
New rank-six publication or outreach waits for complete Lean verification and
separate approval for the public action. The existing rank-six paper, tag and
assets retain their historical identities.

## Scope of a complete formalization

The following bridges must be accounted for in the complete formal theorem.
This table describes the required scope, rather than listing every row as an
unproved obligation in the current native library.

| Obligation | What must be connected, without an assumed conclusion |
| --- | --- |
| Original combinatorial object | The concrete LR coefficient equals the original hive lattice count, with its boundary convention and dilation |
| Coefficient interpretation | Polynomiality, actual degree, constant term, rational denominator clearing, empty and point cases |
| Local formula | The BV coefficient identity with the original quotient lattice and metric |
| Refined normal fan | Existence of a compatible original-ray simplicial refinement, including hidden affine equalities and lineality |
| Primitive balance | Surjectivity of lattice restriction, saturated kernels, normalized facet measures and exact quotient conormals |
| Realizability restriction | Every positive-weight cell has an actual physical-row branch whose universal closure has the required interior rank |
| Finite geometry | Complete original normal domains, complete universal cone, all branches and symmetry transports |
| Exact scalars | The scalar recurrence agrees with the mathematical BV constant, including full lattice numerators and exceptional characters |
| Certificate arithmetic | Every required rational inequality and its complete coverage, with a verified parser and computation-to-proof bridge |

A theorem that assumes the entire LR-to-certificate connection and proves only
nonnegativity of a weighted sum is useful as a lemma, but is not a formal proof
of the rank-six theorem. Likewise, a checksum verifier proves file identity
rather than the mathematical meaning or completeness of those files.

<a id="closed-native-formal-evidence-through-g3"></a>

## Historical native formal evidence through G3, October 2026

A concrete finite pilot landed in this period. The attempted core Lean LRAT
kernel reduction was blocked by opaque platform operations and partial parsing.
A separate structurally recursive 45-bit mask/trie checker was proved sound;
closed-session audits reported nine representative refutations, 6,488 additions,
166 feasible heights / 7,470 slacks and 103 row identities. These certified their
actual data and Boolean/algebraic predicates; the full hive interpretation and
geometric bridge were separate obligations. The public
[103-identity closure certificate](GEOMETRY.md) retains its finite scope. Its
recorded independent Python check covered 6,488 additions and 45 complete
formula transports; formal interpretation is a separate claim.

The earlier pilot audit reported 56 KERNEL / 9 NATIVE components; the G3 audited
run copies reported 126 KERNEL / 14 STATED claims. Those counts concern those
run copies, not wholesale adoption into the maintained library or a current
census. No fresh build is claimed for this historical account.

Later closed-session work in this period reported actual LR/hive, polyhedral
and local-weight components and a complete **rank-at-most-four kernel theorem**
on the real LR statement: polynomial agreement and uniqueness, actual dimension
at most three, constant one and strict coefficients for nonempty hives, and the
zero empty case. The recorded rank-four audit reached 32,424 constants with no
own-sorry leaves and standard axioms only. These are attributed native audit
results, with the same lower-rank scope as above.

At G3, whole rank six remained incomplete and its assembly still reached
`correction_identity` and `hbeta_c1` through `hbeta_c9` placeholders. The G3
`hbeta_c6_pkg` record was STATED with four named soundness premises:
`checkSup_sound`, `thetaField_isKernelField`, `thetaOKQ_sound` and
`betaThetaQ_sound`. G4 progressed on support soundness but did not repin or
adopt that old c₆ package or compose a whole-rank-six proof. This is the
historical G3/G4 frontier, superseded by the current status above. Residue or
unimodularity lemmas alone do not supply field, soundness and coverage bridges.

<a id="closed-g4-support-soundness-and-conditional-coverage"></a>

## Historical G4, 12 October 2026: support soundness and conditional coverage

The native formalization program closed G4 on 12 October 2026. Its audited
library recorded `checkSup_sound_gen` as **KERNEL**, together with the original
`checkSup_sound` and `checkSup_sound_nine` statements. The generalized statement
has the fixed 42-by-10 representation and explicit normal, row independence,
index, source-list and lower-state hypotheses. The original bounded instance
retains Q<=9 and unimodularity. This is checker soundness under its stated
hypotheses, not arbitrary-input or all-rank positivity. The census at that date
reported fourteen own-sorry leaves, including the then ten assembly leaves;
that historical count is not the current formal frontier.

The c₅ arithmetic pilot was built and its measured arithmetic cost reproduced,
but G4 recorded `hbeta_c5_of_cov : CoverC5 -> Assembly.HBeta5` as
**MODULO(CoverC5)**. The audit was explicitly partial: complete roster coverage,
roster/beta seams and whole-import memory checks were not completed. That G4
pilot was neither unconditional c₅ formalization nor full independent
certification of the entire pilot. The current `hbeta_c5` status above is later
evidence and no longer carries that premise.

A separate coverage checker's original general soundness statements were
kernel-refuted and narrowed. The G4 repairs required bounded key blocks, valid
45-bit masks and a matching image invariant; their soundness remained
**STATED (OPEN)** at that close. Key/root invariant and composition bridges were
then obligations. Kernel evaluation of proxy chunks did not prove checker
meaning or full roster coverage. Those refuted prototype statements are
separate from the published mathematical LR proof; no defect in that published
proof follows.

G4's recorded chunk timings and partial-pilot measurements were distinct from
a whole-layer forecast; the key join and top walk were unmeasured in Lean in
that report. They established no completion time or whole-layer resource bound.

This historical G4 account uses frozen lab commit
`913e044b684b6926dc61188f78f92ffb3da76f98` and Lean commit
`c3c5ce923a366d682d704101a2d6577e3ef86021`. Its source map records the exact native
statement/audit/source hashes. At G4, the whole rank-six and rank-four assemblies
were byte-unchanged from G3; the rank-four kernel result was unchanged.
These are attributed native source reports, rather than a fresh compilation or
adoption of the complete native library. The
[dated research record](../research-progress/README.md#qualified-native-research-and-formal-progress)
keeps native mathematical leads and their unproved hypotheses separate.

The remaining coefficient proofs must close against their target definitions
and compose into the actual rank-six statement. No completion timeline follows
from the landed components or the historical pilot measurements. The manuscript
and verification guide retain the computer-assisted assurance claim for the
mathematical proof; they do not silently treat a formal dependency as complete.
