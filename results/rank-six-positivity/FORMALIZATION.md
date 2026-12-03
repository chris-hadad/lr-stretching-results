# Formal verification of rank-six coefficient positivity

**Status at 3 December 2026.** The rank-six paper gives a computer-assisted mathematical proof. The maintained Lean library has a kernel-checked proof of the full target *assuming four explicit finite certificate statements*. Two of those inputs, at degrees four and three, have since been kernel-checked in separate packages. The library has eight placeholders, four in certificate statements that the maintained rank-six theorem still needs for an unconditional kernel proof and four in auxiliary soundness statements outside the theorem's proof path. [Paper and mathematical verification](../../papers/rank-six/README.md)

## The statement being formalized

For partitions $\lambda,\mu,\nu$ of length at most six with $|\lambda|=|\mu|+|\nu|$, the Lean proposition `KttRankSix.Statement` asserts the existence of a unique rational polynomial $P$ whose value at each integer $t\ge1$ is the number of Littlewood–Richardson tableaux with outer shape $t\lambda$, inner shape $t\mu$ and content $t\nu$. Using that count as a Schur structure constant invokes the classical Littlewood–Richardson rule. This target covers balanced triples and positive stretches. At zero stretch even an incompatible triple gives the empty tableau.

For a nonempty original hive $H$, the target gives $\deg P=d=\dim H\le10$, $P(0)=1$, and strictly positive ordinary coefficients in degrees $1$ through $d$. A point hive gives $P=1$. An empty hive gives $P=0$. The paper also discusses explicit lower bounds involving normalized face volumes and a leading-volume identity at dimension ten. Those quantitative assertions are outside the Lean target. The project compared the tableau statement again with Theorem 1.1 on 11 November, after generalizing the tableau definitions. [Paper, Theorem 1.1](../../papers/rank-six/rank-six.pdf)

## What the maintained library proves

At revision `19a6ead1b0b7f478f377d3c0edeee43ff704623a`, the separately importable module `KttRankSix.Main.OfLeaves` supplies the following checked implication, reported on 11 November. The propositions `HBeta d` are the certificate bounds on corrected local values for the supports appropriate to coefficient degree $d$.

```text
rank_six_positivity_of_leaves :
  Assembly.HBeta 1 → Assembly.HBeta 2 →
  Assembly.HBeta 3 → Assembly.HBeta 4 → Statement
```

This proof takes exactly the four displayed inputs. The library supplies degrees five through ten, the tableau-to-hive counting relation for this formulation, the polynomial and dimension statements, and the geometric argument that turns the local bounds into strict coefficient positivity. The maintained unconditional declaration `rank_six_positivity` still depends on four named theorems `hbeta_c1` through `hbeta_c4`, each with a `sorry` placeholder. A separate rank-at-most-four theorem has a kernel-checked proof covering its full tableau/hive target, including the empty case.

## Standalone coefficient proofs

The two records below attach to the named declarations in the returned packages, each checked against the same maintained revision. They certify two inputs of the displayed implication. Neither package has been integrated into the maintained unconditional proof.

| Date | Checked declaration | Exact type | Recorded audit |
|---|---|---|---|
| 20 November 2026 | `N70.C4.Wire.wire` | `KttRankSix.Assembly.HBeta 4` | 9,490 compiled modules replayed. The independent build matched the original bytes. |
| 30 November 2026 | `N70.C3.Wire.wire` | `KttRankSix.Assembly.HBeta 3` | 22,972 compiled modules replayed. The independent build matched the original bytes. |

The package label **KERNEL** records acceptance by Lean 4.34.1 with the standard dependencies `propext`, `Classical.choice` and `Quot.sound`. The audits checked the declaration's type, compared independent builds, replayed the package module roster through the same Lean kernel, and inspected dependencies. A type or axioms listing alone cannot establish this result. The pinned upstream Lean and mathlib build is part of the trust base. Its compiled imports were outside the package replay roster and were not independently rehashed. Each package audit also excluded its two inspection files from the certified source sweep and separately inspected them. The label applies to the indicated declaration in the specific package. The records do not establish a check by a second kernel of either complete declaration.

At the December source revision, degrees one and two have no corresponding package label. For an unconditional kernel theorem the program still needs these two proofs, application of the four matching inputs to the maintained implication, and verification of the resulting closed theorem and its dependencies. This public repository supplies the mathematical paper, data and verification programs. The formal results above are attributed to the native project records. This documentation update ran no Lean build or replay. External human mathematical review remains open.

**Record identity.** The formal records were read at revision `5161c21b00decdc1740d021ce521ce12ecbafc76` and the maintained Lean sources at `19a6ead1b0b7f478f377d3c0edeee43ff704623a`. The degree-four and degree-three package manifests have SHA-256 digests `258eb16863fd3c4f5e4fe513a6c22e77bdd7d1db006fa9840f6667384d794ac6` and `dd95b139ae8b619b3debd388395ec2e2fe85afa5c3b02e0337fc8360ee44afed`, respectively.

<a id="current-native-formal-record-5-november-2026"></a>

## Earlier checkpoint, 5 November 2026

The November 5 record already had the rank-at-most-four result, the degree-five certificate theorem without its former coverage premise, and the integrated degree-six theorem `hbeta_c6_lib` with 949 of 949 recorded stock replays. It also reported 53 checked sparse infrastructure theorems outside the root import. The separate package declarations and the conditional assembly described above came later.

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

For the maintained assembly and the later, separately audited degree-three and degree-four premises, see the December status above.
