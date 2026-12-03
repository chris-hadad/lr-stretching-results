# Littlewood–Richardson coefficient positivity

Proofs, exact computations and open questions about the coefficients of
stretched Littlewood–Richardson polynomials.

For partitions λ, μ and ν, with λ the outer partition, let
$`P(t)=c^{t\lambda}_{t\mu,t\nu}`$ for positive integers t. These integer values
come from a polynomial with rational coefficients. The King–Tollu–Toumazet
positivity conjecture asks whether its coefficients in ordinary powers of t
are always nonnegative.

**Main result: every ordinary coefficient is nonnegative when all three
partitions have length at most six, at every size and boundary.** The
[rank-six proof](results/rank-six-positivity/README.md) combines a complete
original-lattice normal-cycle argument with exact rational certificates.
The decisive realizability restriction removes sign constraints only after
proving their actual edge weights are zero. It yields a positive lower bound
of **1/2,000,000 times total actual lattice edge length** for the linear
coefficient.

The result includes nonsimple and lower-dimensional hives, padded lower ranks,
and every empty, point and actual-degree case. Rank seven and unrestricted KTT
positivity remain open. [The manuscript](papers/rank-six/README.md) develops
the geometric mechanism, scalar algorithms, coefficient assembly and provenance.
The strengthened theorem gives **strict positivity through the actual degree**
for every nonempty hive. Its complete exact finite premises have been checked,
with independent internal AI-assisted review and explicit source and execution records.

Alper Ferudun's rank-five theorem and normal-correction approach are important
antecedents, alongside the classical hive, polynomiality and Berline–Vergne
results. [Related work](results/rank-six-positivity/NOVELTY.md) and the
[contribution map](results/rank-six-positivity/CONTRIBUTIONS.md) distinguish those
inputs from the new mathematical and algorithmic steps.

## Which hive rhombi are forced flat?

**At every rank $n\ge 2$, a boundary with one regular weight determines all its forced rhombi from the positions of the ties**, provided it lies in the relative interior of its tie face. Every Horn-strict boundary satisfies this face hypothesis. Regular means all $n$ parts differ, including padded zeros. The proof extends to additional tie patterns passing the test (GT).

Mark two rhombi at each boundary tie, then propagate the marks across adjacent pairs. The marked rhombi are exactly those flat throughout the fibre. On each, a fixed matching pairs opposite signs in every motion preserving the boundary. The interior heights consequently fall into disjoint classes that move together, giving one coordinate for each free class. This is a structural result about an entire family of hives. Whether the same conclusion holds at *every* Horn-strict boundary, and what ordinary coefficient signs follow from it, remain separate questions. The corrected proof received four internal readings by two AI model families. Historical priority and external human review remain open. [Theorem, argument and worked examples](results/hive-identification/REGULAR-WEIGHT-THEOREM.md) · [Algebraic criterion and seven fixed controls](results/hive-identification/README.md)

## Explicit stretching obstructions and current verification

A [rank-eight LR witness](results/numerator-counterexample/README.md) has positive ordinary coefficients but reduced numerator **1−z+z²**, refuting the separate KTT numerator conjecture. Its degree-six certificate and two raw-input counting models run in the Python standard library. The numerator already appears in matrix invariant theory; the note's contribution and search limits distinguish that prior work from the LR identification.

A separate [type-C3 stretching witness and type-B3 period-four example](results/classical-stretching/README.md) concern classical tensor multiplicities. They are accompanied by independent character and exact symbolic lattice-count models, with the published conjecture versions identified precisely.

[Complete compensation examples](results/compensation-examples/README.md) retain positive LR endpoints around a negative transfer gain and the full lattice of auxiliary negative Ehrhart polynomials.

The [ambient coefficient band](results/structural-positivity/proofs/A006-ALL-RANK-AMBIENT.md) holds for every n≥6, with a repaired rank-floor argument and a self-contained [finite-gate replay](tooling/ambient_band/README.md). Its historical 34-roster computation still covers ranks 6–12. The maintained Lean proof derives the rank-six target from four explicit certificate bounds. Separate packages now have kernel-checked proofs for the degree-three and degree-four bounds. The maintained unconditional theorem still has four placeholders, and the degree-one and degree-two packages remain open. [Formal statement and dated records](results/rank-six-positivity/FORMALIZATION.md)

## Developments after the rank-six release

The collection now includes [every two-row-inner LR family at arbitrary rank](results/two-row-inner/README.md),
with complete paid content majorization; [all-size transportation c1 and selected
higher-coefficient/overlap families](results/transportation-developments/README.md);
[low-overlap originals and operations](results/overlap-families/README.md);
[distinct root-square height and raw-index operations](results/root-square/README.md);
and [an entire four-letter family and paid height cover](results/four-letter/README.md).
The detached four-letter original has strictly positive coefficients through degree 3m+3, at physical rank m+4, for every m >= 3, s > 0, u >= s; its complete positive height gain starts at u >= 2s.
These results extend complete positive families to unbounded ranks while retaining
the open whole-rank-seven and unrestricted questions.

[The dated progress and obstruction record](results/research-progress/README.md)
preserves the A55-A83 history and adds the selected later family, obstruction and identification results, with qualified native/formal progress.
Each new module states its complete proof dependencies and precise portable
reproduction limits. The earlier scientific rank-six release/tag/assets retain
their immutable identity.

At rank seven the research archive records an internally verified, computer-assisted proof of ordinary nonnegativity for every original of actual degree at most six, at arbitrary area. The public collection supplies the [all-area proof through degree four](results/rank-six-coefficients/LOW-DEGREE.md), the [finite-box proof](results/finite-box/README.md) and a [degree-six status note](results/research-progress/RANK-SEVEN-DEGREE-SIX.md) identifying the additional certificate obligations. The complete degree-six certificate collection is held in the research archive. Whole rank seven remains open.

The [current methods supplement](results/research-progress/methods-current/README.md) supplies complete proof interfaces and small exact controls for full-codimension fields, correlated cosets, quotient maps, coefficient certificates and two closed fan cells. It states the retained classical premises and does not claim a full population replay or a whole-rank theorem.

The [December progress guide](results/research-progress/DECEMBER-2026.md) traces the all-rank family results, exact compensation and failed sign criteria through the near-highest-weight argument. A [near-highest-weight formula](results/near-highest/README.md) counts the whole multiplicity by unsigned flows when the prefix deficits fit both adjacent input gaps. Every ordinary coefficient is positive through the actual degree if each consecutive run of positive deficits has length at most three. A separate [search record](results/research-progress/SEARCH-EVIDENCE.md) compares complete polynomials at selected original triples, including a rank-seven degree-fifteen interior checked by two counting models. Those finite observations answer questions about the sampled triples.

## Start here

| Your purpose | Suggested route |
|---|---|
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
components. The [main verification guide](results/rank-six-positivity/VERIFYING.md)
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
arguments; external human mathematical review is still sought. No institutional
endorsement or historical novelty determination is implied. This collection records initial findings and provides a basis for
further results. See [versions and citation](SHARING.md) for citing a precise
research note, source snapshot or dataset.


## License

Software and executable examples are available under [MIT](LICENSE).
Research notes, proofs, documentation and data are available under
[CC BY 4.0](LICENSES/CC-BY-4.0.txt). See [licensing and attribution](LICENSING.md)
for the scopes, release archives and credit information.


The [complete low-overlap generators](results/overlap-families/README.md) include the earlier union hg=0 OR b=c and the later unequal two-single subcover, each with its exact long/tail floors, complete fixed parents and whole gains.
