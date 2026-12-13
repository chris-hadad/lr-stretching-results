# Littlewood–Richardson coefficient positivity

Proofs, exact computations and open questions about the coefficients of
stretched Littlewood–Richardson polynomials.

For partitions λ, μ and ν, with λ the outer partition, let
$`P(t)=c^{t\lambda}_{t\mu,t\nu}`$ for positive integers t. These integer values
come from a polynomial with rational coefficients. The King–Tollu–Toumazet
positivity conjecture asks whether its coefficients in ordinary powers of t
are always nonnegative. This repository is the record of an AI-assisted research project: the [AI-assistance account](AI-ASSISTANCE.md) and [provenance](PROVENANCE.md) describe who did the work and how it was checked.

## Current status

*12 December 2026.* A preprint by Y. Xin, *Counterexamples and prescribed coefficients in stretched Littlewood–Richardson polynomials* (Zenodo, version 1, 26 November 2026, [doi:10.5281/zenodo.24435502](https://doi.org/10.5281/zenodo.24435502)), claims triples whose linear coefficient is negative, with outer partitions of 372 and 374 parts (its Theorem 1). If that is correct, the King–Tollu–Toumazet positivity conjecture is false.

Two checks were made in this project, and their records use different words.

- The counterexample search (Codex) records the claim as "verified locally": two programs of its own regenerate both coefficients exactly.
- The verification work (Claude-based) records it as "not confirmed here": its rule asks for two programs built on different counting models. Every program that reaches these coefficients uses the preprint's kind of formula. A program built on a different counting model agrees with those programs on the counts at both triples for stretches 1 to 7 and does not reach the linear coefficient.

Four internal AI readings of the proof, in two model families, located no defect. Nothing computed here contradicts the claim. [The check record](results/external-counterexample-check/README.md) states what was and was not checked. The results proved here keep their stated scopes; the claimed examples lie far above rank six. The research program has ended. The rank-six theorem is proved by its computer-assisted proof, which is the result's main verification. A [Lean formalization](results/rank-six-positivity/FORMALIZATION.md) of it was ended on 11 December 2026, before it reached an unconditional kernel-checked proof; the [Lean library](https://github.com/chris-hadad/KttRankSix) is published at that exact status under the Apache-2.0 licence.

## Main result

**Main result: every ordinary coefficient is nonnegative when all three
partitions have length at most six, at every size and boundary.** The
[rank-six proof](results/rank-six-positivity/README.md) combines a complete
original-lattice normal-cycle argument with exact rational certificates.
The decisive realizability restriction removes sign constraints only after
proving their actual edge weights are zero. It yields a positive lower bound
of **1/2,000,000 times total actual lattice edge length** for the linear
coefficient.

The result includes nonsimple and lower-dimensional hives, padded lower ranks,
and every empty, point and actual-degree case. Whole rank seven remains open.
For unrestricted KTT positivity, see [Current status](#current-status). [The manuscript](papers/rank-six/README.md) develops
the geometric mechanism, scalar algorithms, coefficient assembly and provenance.
The strengthened theorem gives **strict positivity through the actual degree**
for every nonempty hive. Its complete exact finite premises have been checked,
with independent internal AI-assisted review and explicit source and execution records.

Alper Ferudun's rank-five theorem and normal-correction approach are important
antecedents, alongside the classical hive, polynomiality and Berline–Vergne
results. [Related work](results/rank-six-positivity/NOVELTY.md) and the
[contribution map](results/rank-six-positivity/CONTRIBUTIONS.md) distinguish those
inputs from the new mathematical and algorithmic steps.

## What this repository establishes

Each result holds on the scope beside it, at the standing beside it. "Internal AI review" means review by AI models inside this project. None of these results has had external human review, and none is claimed as historically new unless its own page says so.

| Result | Scope | Standing | Details |
|---|---|---|---|
| Every ordinary coefficient is nonnegative, and strictly positive through the actual degree for nonempty hives; the linear coefficient is at least 1/2,000,000 times the total actual lattice edge length | Every triple whose three partitions have at most six parts, at every size and boundary | Computer-assisted proof with exact arithmetic and independent implementations; independent internal AI review. A Lean formalization, ended on 11 December 2026, has no unconditional proof: Lean's kernel accepts the positivity statement for the tableau-count polynomial, without the quantitative bounds, only as a consequence of four certificate statements, for c₁ to c₄; those for c₄ and c₃ are kernel-checked in separate packages under the limits their records state, and no record shows them applied to that theorem ([status at the stop](results/rank-six-positivity/FORMALIZATION.md), [Lean library](https://github.com/chris-hadad/KttRankSix)) | [Rank six](results/rank-six-positivity/README.md) |
| Every ordinary coefficient is nonnegative | Partitions with at most seven parts and outer size at most 30 | Computer-assisted proof with independent AI-assisted review and exact checks; uses Ferudun's rank-five theorem as a premise | [Finite box](results/finite-box/README.md) |
| Every ordinary coefficient is nonnegative | Rank at most seven and actual degree at most four, at every size (degree at most three has a separate complete certificate) | Public proofs and certificates | [Low degree](results/rank-six-coefficients/LOW-DEGREE.md) · [Actual cubics](results/families-and-obstructions/README.md#positivity-at-arbitrary-size) |
| Every ordinary coefficient is nonnegative | Rank at most seven and actual degree at most six, at every size | Accepted in the proof campaign's record, computer-assisted; re-checked in part in December 2026 (two internal readings, no located defect; [what was and was not re-checked](results/research-progress/RANK-SEVEN-DEGREE-SIX.md#the-december-2026-accuracy-check)); the complete certificate is held in the research archive and was not exported before the program ended | [Status note](results/research-progress/RANK-SEVEN-DEGREE-SIX.md) |
| The quadratic, cubic and quartic coefficients are nonnegative | Rank at most seven and actual degree seven, at every size; the linear coefficient is open there | Accepted in the proof campaign's record, computer-assisted; in December 2026 the cubic and quartic certificates were replayed in full and the quadratic was spot-checked only (two internal readings, no located defect; [details](results/research-progress/RANK-SEVEN-DEGREE-SIX.md#the-december-2026-accuracy-check)); certificates held in the research archive, not exported | [Status note](results/research-progress/RANK-SEVEN-DEGREE-SIX.md) |
| The ties of the boundary determine every rhombus that is flat throughout the hive fibre, with fixed sign pairings and one coordinate per class; with a comparison of the two constructions this proves King, Tollu and Toumazet's 2006 degree conjecture (Conjecture 5.2) for primitive triples of the class | Every rank n ≥ 2; boundaries in the relative interior of their tie face (by the Knutson–Tao–Woodward facet theorem, every Horn-strict boundary is one) with one regular weight, or passing the test (GT) | Proof; after one correction, four fresh internal AI readings in two model families located no defect; no Lean formalization; the comparison with the 2006 conjecture has one author and one independent reading, not four ([details](results/hive-identification/REGULAR-WEIGHT-THEOREM.md#verification-and-scope)) | [Theorem](results/hive-identification/REGULAR-WEIGHT-THEOREM.md) |
| Every ordinary coefficient is nonnegative, and strictly positive through the actual degree | Every rank, when either inner partition has at most two parts | Self-contained proof and complete finite controls | [Two-row inner](results/two-row-inner/README.md) |
| Positive families at unbounded rank: the full linear coefficient of every transportation table, four-letter originals, layered triangles, low-overlap generators, root-square heights and others | Each family's stated domain | A proof per module with its own verification route; the guarded three-capacity family is stated in the catalog without a module, at the standing given there | [Catalog](RESULTS.md) |
| Strict positivity through the actual degree | Near-highest weights whose runs of positive prefix deficits have length at most three, at every rank | Informal research note; two fresh Codex readings; the four readings of the project's rule were not completed | [Near-highest weights](results/near-highest/README.md) |
| The coefficient at ambient index D_n − 4 is at least 1/3000 times its complete face volume | Every n ≥ 6, at that ambient index only | Repaired proof and finite-gate replay | [Ambient band](results/structural-positivity/proofs/A006-ALL-RANK-AMBIENT.md) |
| Counterexamples to the KTT numerator conjecture: every ordinary coefficient positive, reduced numerator 1 − z + z² | One rank-eight triple and one rank-twelve triple | Rank eight: exact certificate, hand argument and two counting models, reproducible here. Rank twelve: computed by two engines from the raw triple; the reproduction package is held in the research archive. Not Lean; no external review | [Numerator witness](results/numerator-counterexample/README.md) · [Rank twelve](RESULTS.md#numerator-and-classical-type-counterexamples) |
| Classical-type witnesses: a type C3 odd constituent (n²−1)/8 and a type B3 quasiperiod four | Classical tensor multiplicities, not type-A LR polynomials | Computer-assisted, under stated classical and software premises | [Classical stretching](results/classical-stretching/README.md) |
| Positive coefficients with roots in the open right half-plane, so universal Hurwitz stability fails | A rank-18 example and a positive cone | Full standalone exact reproduction | [Hurwitz example](results/hurwitz-counterexample/README.md) |
| Exact computations: the linear coefficient of the A₆ Kostant partition function at all chamber rays, the rank-four chamber complex, the rays of the rank-seven hive cone | As each states | Exact; each checked by a second independent program inside this project only, as its entry states; programs and data held in the research archive | [Exact computations](RESULTS.md#exact-computations) |
| Results read once, results not yet read, computations at lower standing, refutations, and conjectures with their status | As each entry states | Lower standing; each entry labelled | [Research record](results/research-record/README.md) |
| An internal check of an external counterexample claim | Theorem 1 of the preprint under [Current status](#current-status), and two of its smaller examples | Internal, not a proof or an external review. For Theorem 1, four internal AI readings located no defect, and the coefficients are reproduced through one counting model, so the claim is not confirmed under this project's verification rule (the counterexample search records it as verified locally). The two smaller examples rest on one program, not yet checked by a second method | [Check record](results/external-counterexample-check/README.md) |

**Standings.** The Standing column and the [research record](results/research-record/README.md) use these terms or their longer forms. *Proved and verified under the four-reading rule*: four fresh internal AI readings, of the whole proof and lemma by lemma, by two model families, located no defect. *Accepted in the proof campaign's record*: accepted by the project's Codex-run proof campaign under its own procedure, not read under the four-reading rule. *Read once*: one fresh internal AI reading. *Not independently read*: checked only inside the work that produced it. *Computed by one program* or *by two*: exact arithmetic unless the entry says otherwise. *Conjectured*: stated with its evidence, not proved. The research record also uses *not verified*, *refuted*, *open*, *sketched* and *recorded as a route statement*, defined in its [How to read an entry](results/research-record/README.md#how-to-read-an-entry). The four-reading rule dates from November 2026; results established earlier, including the rank-six theorem, carry the review described on their own pages.

## Which hive rhombi are forced flat?

**At every rank $n\ge 2$, a boundary with one regular weight determines all its forced rhombi from the positions of the ties**, provided it lies in the relative interior of its tie face. Every Horn-strict boundary satisfies this face hypothesis. Regular means all $n$ parts differ, including padded zeros. The proof extends to additional tie patterns passing the test (GT).

Mark two rhombi at each boundary tie, then propagate the marks across adjacent pairs. The marked rhombi are exactly those flat throughout the fibre. On each, a fixed matching pairs opposite signs in every motion preserving the boundary. The interior heights consequently fall into disjoint classes that move together, giving one coordinate for each free class. This is a structural result about an entire family of hives. Whether the same conclusion holds at *every* Horn-strict boundary, and what ordinary coefficient signs follow from it, remain separate questions. The corrected proof received four internal readings by two AI model families. On its class the theorem, with a comparison of the two constructions, proves King, Tollu and Toumazet's 2006 degree conjecture; the comparison has one author and one independent reading ([comparison and standing](results/hive-identification/REGULAR-WEIGHT-THEOREM.md#verification-and-scope)); no priority is claimed, and external human review remains open. [Theorem, argument and worked examples](results/hive-identification/REGULAR-WEIGHT-THEOREM.md) · [Algebraic criterion and seven fixed controls](results/hive-identification/README.md)

## Explicit stretching obstructions and current verification

A [rank-eight LR witness](results/numerator-counterexample/README.md) has positive ordinary coefficients but reduced numerator **1−z+z²**, refuting the separate KTT numerator conjecture. Its degree-six certificate and two raw-input counting models run in the Python standard library. The numerator already appears in matrix invariant theory; the note's contribution and search limits distinguish that prior work from the LR identification.

A separate [type-C3 stretching witness and type-B3 period-four example](results/classical-stretching/README.md) concern classical tensor multiplicities. They are accompanied by independent character and exact symbolic lattice-count models, with the published conjecture versions identified precisely.

[Complete compensation examples](results/compensation-examples/README.md) retain positive LR endpoints around a negative transfer gain and the full lattice of auxiliary negative Ehrhart polynomials.

The [ambient coefficient band](results/structural-positivity/proofs/A006-ALL-RANK-AMBIENT.md) holds for every n≥6, with a repaired rank-floor argument and a self-contained [finite-gate replay](tooling/ambient_band/README.md). Its historical 34-roster computation still covers ranks 6–12.

The Lean formalization of the rank-six theorem was ended on 11 December 2026, before it reached an unconditional kernel-checked proof. Lean's kernel accepts the theorem, stated for the tableau-count polynomial as positivity alone without the paper's quantitative bounds, as a consequence of four certificate statements, for the coefficients c₁ to c₄; the library proves the statements for c₅ to c₁₀. Its public form holds no placeholder: the earlier unconditional theorem and every statement whose proof was a placeholder were removed, and the four open statements are hypotheses of the top theorem. The statements for c₄ and c₃ are kernel-checked in separate packages under the limits their records state, and no record shows those packages applied to the conditional theorem. c₂'s certificate was built twice and never audited, and carries no label; c₁'s was never built as a Lean proof. [Formal statement and status at the stop](results/rank-six-positivity/FORMALIZATION.md) · [Lean library](https://github.com/chris-hadad/KttRankSix)

## Developments after the rank-six release

The collection now includes [every two-row-inner LR family at arbitrary rank](results/two-row-inner/README.md),
with complete paid content majorization; [all-size transportation c1 and selected
higher-coefficient/overlap families](results/transportation-developments/README.md);
[low-overlap originals and operations](results/overlap-families/README.md);
[distinct root-square height and raw-index operations](results/root-square/README.md);
and [an entire four-letter family and paid height cover](results/four-letter/README.md).
The detached four-letter original has strictly positive coefficients through degree 3m+3, at physical rank m+4, for every m >= 3, s > 0, u >= s; its complete positive height gain starts at u >= 2s.
These results extend complete positive families to unbounded ranks, each on its
stated family.

The [complete low-overlap generators](results/overlap-families/README.md) include the earlier union hg=0 OR b=c and the later unequal two-single subcover, each with its exact long/tail floors, complete fixed parents and whole gains.

[The dated progress and obstruction record](results/research-progress/README.md)
preserves the A55-A83 history and adds the selected later family, obstruction and identification results, with qualified native/formal progress.
Each new module states its complete proof dependencies and precise portable
reproduction limits. The earlier scientific rank-six release/tag/assets retain
their immutable identity.

At rank seven the research archive records a computer-assisted proof, accepted in the proof campaign's record, of ordinary nonnegativity for every original of actual degree at most six, at arbitrary area. The public collection supplies the [all-area proof through degree four](results/rank-six-coefficients/LOW-DEGREE.md), the [finite-box proof](results/finite-box/README.md) and a [degree-six status note](results/research-progress/RANK-SEVEN-DEGREE-SIX.md) identifying the additional certificate obligations. The complete certificate is held in the research archive and was not exported before the program ended. A December 2026 accuracy check re-checked it in part (two internal readings, no located defect); the [status note](results/research-progress/RANK-SEVEN-DEGREE-SIX.md#the-december-2026-accuracy-check) states what was and was not re-checked. Whole rank seven remains open.

The [current methods supplement](results/research-progress/methods-current/README.md) supplies complete proof interfaces and small exact controls for full-codimension fields, correlated cosets, quotient maps, coefficient certificates and two closed fan cells. It states the retained classical premises and does not claim a full population replay or a whole-rank theorem.

The [December progress guide](results/research-progress/DECEMBER-2026.md) traces the all-rank family results, exact compensation and failed sign criteria through the near-highest-weight argument. A [near-highest-weight formula](results/near-highest/README.md) counts the whole multiplicity by unsigned flows when the prefix deficits fit both adjacent input gaps. Every ordinary coefficient is positive through the actual degree if each consecutive run of positive deficits has length at most three. A separate [search record](results/research-progress/SEARCH-EVIDENCE.md) compares complete polynomials at selected original triples, including a rank-seven degree-fifteen interior checked by two counting models. Those finite observations answer questions about the sampled triples.

## Start here

| Your purpose | Suggested route |
|---|---|
| Check the external counterexample claim | [Current status](#current-status), [check record](results/external-counterexample-check/README.md) |
| See lower-standing results and conjectures | [Research record](results/research-record/README.md) |
| Read the main result | [Rank-six statement](results/rank-six-positivity/README.md), [paper and PDF](papers/rank-six/README.md), [complete proof guide](results/rank-six-positivity/PROOF.md) |
| Verify it yourself | [Routes, data and costs](results/rank-six-positivity/VERIFYING.md); begin with the [five-second closure certificate](tooling/whole_rank_six/closure/README.md) |
| Explore other theorems | [Organized result catalog and open questions](RESULTS.md), with proof and verification links for every result |
| Count or construct examples | [Tool guide](tooling/README.md), [reproduction instructions](REPRODUCING.md), and [small examples](examples/sign_completion.py) |
| Understand the method and process | [Mathematical algorithms](results/rank-six-positivity/ALGORITHMS.md), [AI assistance](AI-ASSISTANCE.md), [formalization status](results/rank-six-positivity/FORMALIZATION.md) |
| Trace credit and evidence | [Contribution map](results/rank-six-positivity/CONTRIBUTIONS.md), [provenance](PROVENANCE.md), [references](REFERENCES.md) |

## Earlier results and reusable tools

The [complete finite-box theorem](results/finite-box/README.md) covers every
legal balanced triple of length at most seven and outer area at most thirty.
It remains a separate result with its own proof, data and external rank-five
premise. The [transportation and capped families](results/transport-capped/README.md)
include positive families above rank six. The [three-letter theorem](results/three-letter-rank-six/README.md)
retains its stronger family-specific bounds and count tools. The
[c4/c5 module](results/rank-six-coefficients/README.md) remains a compact
standalone component of the whole rank-six proof.

New supporting work includes the [complete five-height hive representation](results/five-height-hives/README.md),
an [unbounded-rank layered positive family](results/layered-triangle/README.md),
and [complete saturated quotient consequences](results/rank-six-quotients/README.md).
The collection also includes [all 4×5 transportation margins](results/transport-four-by-five/README.md),
[five-capacity LR families](results/five-capacity/README.md),
[all-rank gap caps](results/gap-cap/README.md), and
[sharp linear-coefficient obstructions and restricted addition](results/linear-coefficient-geometry/README.md).
Each has its own precise mathematical domain and verification route.

## Small reproducible checks

With Python 3.11 or later, from the repository root:

```sh
python3 -B examples/sign_completion.py
python3 -B reproduce.py
```

The first command derives the quintic coefficient identities used in the proof
and checks an illustrative lattice-simplex polynomial. The second runs the
five earlier standalone modules: a Hurwitz-instability example, its infinite
positive cone, parabolic A3 certificates, a coefficient cone, and two-row
nonconcavity. Both use only the Python standard library and make no network
requests. Neither reproduces the finite-box theorem.

For the complete small rank-six components, use
`python3 -B tooling/whole_rank_six/verify.py small --out /path/to/new-small-run`
with C++17 and GMP. This checks c6–c9; it does not certify the lower-coefficient
components. `python3 -B tooling/whole_rank_six/roster_count/verify.py --out /path/to/new-roster-count`,
with Python and a C compiler, counts the supports the linear certificate is
indexed by from the paper's definitions and compares them with the published
numbers; it computes no scalar or field. The [main verification guide](results/rank-six-positivity/VERIFYING.md)
separates this short route from the larger original-action checks and full
scalar regeneration. [REPRODUCING.md](REPRODUCING.md) gives the distinct routes
for the earlier finite box, families and other independent modules.

## What else is in the collection?

The result catalog includes unbounded positive families, normal-correction
theorems, actual low-degree results, transportation models and exact obstacles
to possible proof strategies. For example, an entire LR polynomial can have
positive ordinary coefficients and roots with positive real part. That
refutes universal Hurwitz stability without refuting coefficient positivity.
A negative graph polynomial, local weight or auxiliary quotient is also kept
distinct from a negative coefficient of an entire LR polynomial.

Every catalog entry links its hypotheses, mathematical argument, available
certificates, reproduction level and open complement. The guides distinguish
fresh counts, complete certificate replay, analytic premises and historical
controls, so readers can choose the evidence relevant to their question.

This is substantially AI-assisted research directed by Chris Hadad. The
[AI-assistance account](AI-ASSISTANCE.md) describes the models, research
environments, persistent plans and shared process used since July 2026. Separate
implementations and AI reviews have checked the stated finite premises and
arguments; external human mathematical review is still sought, and an offer of
review or a question can be made by opening an issue on this repository
(https://github.com/chris-hadad/lr-stretching-results/issues). No institutional
endorsement or historical novelty determination is implied. This collection is
the final record of a research program that ended in December 2026. Its last
planned update, in December 2026, brought the amended rank-six paper and the
status of the rank-six theorem's Lean formalization at its end. It is no longer
updated, except for a dated correction to the
[current status](#current-status) paragraph, the [check record](results/external-counterexample-check/README.md) and the paper's identifiers. Dated documents in this collection record what was known on their date; where one says that unrestricted KTT positivity is open, that no negative coefficient is known, or which research directions come next, [Current status](#current-status) supersedes it. See [versions and citation](SHARING.md) for citing a precise
research note, source snapshot or dataset.


## License

Software and executable examples are available under [MIT](LICENSE).
Research notes, proofs, documentation and data are available under
[CC BY 4.0](LICENSES/CC-BY-4.0.txt). See [licensing and attribution](LICENSING.md)
for the scopes, release archives and credit information.
