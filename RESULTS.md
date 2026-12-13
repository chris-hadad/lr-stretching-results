# Results and open questions

Unless an entry explicitly names a numerator or residue constituent, coefficient signs refer to ordinary powers of the stretching parameter.
A negative local weight, auxiliary quotient, mixed parameter coefficient or
root-location property is not, by itself, a counterexample to KTT positivity.

Dated documents in this collection — proof files, source notes, verification records, novelty assessments and papers — record what was known on their date. Where one says that unrestricted KTT positivity is open, that no negative coefficient is known, or which research directions come next, [Current status](README.md#current-status) supersedes it. The research program ended in December 2026.

Start with the [rank-six paper](papers/rank-six/README.md) or jump to a category:

- [Identification from boundary ties](#identification-from-boundary-ties)
- [Main theorem and coefficient certificates](#main-theorem-and-complete-coefficient-certificates)
- [Numerator and classical-type counterexamples](#numerator-and-classical-type-counterexamples)
- [Positive families](#positive-families-at-arbitrary-size)
- [Geometry and coefficient behavior](#geometric-reductions-and-coefficient-behavior)
- [Examples and obstructions](#explicit-examples-and-realization-obstructions)
- [Exact computations](#exact-computations)
- [Research record and external check](#research-record-and-external-check)
- [What remains open](#what-remains-open)

## Identification from boundary ties

On the relative interior of a tie face, the boundary ties determine all forced rhombi whenever one weight is regular or the extended test (GT) succeeds. Each forced rhombus then has a fixed matching on its homogeneous motions and the complete motion space admits a basis of disjoint class indicators. The statement is uniform for $n\ge2$ and includes all Horn-strict boundaries in this class. Type-A saturation supplies the affine integral offset at integral feasible boundaries. On this class, with a comparison of the two constructions, the theorem proves King, Tollu and Toumazet's 2006 degree conjecture (Conjecture 5.2) for primitive triples; the comparison has one author and one independent reading ([comparison and standing](results/hive-identification/REGULAR-WEIGHT-THEOREM.md#verification-and-scope)). An earlier [isolated-tie theorem](results/hive-identification/ISOLATED-TIES.md) proves identification for every Horn-strict feasible boundary at rank $n\ge5$ when every maximal constant block on all three sides has length at most two; it is accepted in the proof campaign's record after one fresh reading by the model family that wrote it. General Horn-strict identification and the proposed coefficient consequences are open. [Theorem and verification conditions](results/hive-identification/REGULAR-WEIGHT-THEOREM.md)

## Main theorem and complete coefficient certificates

| Result | Established scope | Verification and limit |
| --- | --- | --- |
| [Whole ordinary rank at most six](results/rank-six-positivity/README.md) | Every ordinary coefficient is nonnegative at every size and boundary, and strictly positive through actual degree for nonempty hives | Complete original-lattice proof, all exact finite premises and independent internal AI-assisted mathematical review; [paper](papers/rank-six/README.md) and [verification](results/rank-six-positivity/VERIFYING.md). Whole rank seven remains open. |
| [Exact closure and legal realization](results/rank-six-positivity/GEOMETRY.md) | At every rank, retained independent physical branches occur for some legal integral boundary/refinement; at rank six, 103 positive identities generate every closure | Complete small certificate for all `2^45` physical row sets, minimum-six obstruction to the old calculus, and an exact constructive API. No field compression or every-boundary realization claim. |
| [Original finite box](results/finite-box/README.md) | Every legal balanced triple with maximum trimmed length seven and outer area at most 30 is coefficient-nonnegative | Complete original cover, whole-count reductions and 624,314 accepted terminal identities; explicit external rank-five theorem premise. Whole rank six is settled by the separate theorem above; whole rank seven remains open. |
| [Universal rank-six c2 and c3](results/rank-six-positivity/PROOF.md#4-the-exact-finite-premises) | Each has a lower bound of 1/200,000,000 times the complete actual two-/three-face lattice-volume sum | Complete finite fields and exact analytic inputs; coefficient-specific components of the whole rank-six theorem. |
| [Rank-six c4/c5 and actual-degree consequences](results/rank-six-coefficients/README.md) | Universal nonnegative c4/c5 at every rank-six area and boundary; whole nonnegativity through actual degree five at rank six and degree four at rank seven | Complete independent reconstruction of both finite fields, all 333,769 local types and every incidence; standalone replay about 10.4 minutes on the recorded host. The later whole-rank theorem closes c1,c2,c3; this earlier module retains its exact standalone scope. |
| [Ambient coefficient protection](results/structural-positivity/README.md#normal-corrections-and-boundary-classes) | For every n≥6, with D_n=(n−1)(n−2)/2, c_(D_n−4) has a positive complete face-volume lower bound whenever its actual degree reaches that index | The repaired rank-floor proof and complete B13/B14 gate extend the historical 34-roster rank-6…12 evidence to all n. See the [proof](results/structural-positivity/proofs/A006-ALL-RANK-AMBIENT.md) and [replay](tooling/ambient_band/README.md). The protected indices are ambient, not the top five actual coefficients of every degeneration. |
| [All actual cubics through rank seven](results/families-and-obstructions/README.md#positivity-at-arbitrary-size) | Every whole LR polynomial of ordinary rank at most seven and actual degree at most three is coefficient-nonnegative at every size | Complete 8,520-witness and orbit certificates included; distinct from the coordinate-bound sufficient classes. |
| [Boundary-coordinate classes](results/structural-positivity/README.md#normal-corrections-and-boundary-classes) | At arbitrary size: rank at most seven with the specified coordinate bound at most four, and rank at most six with bound at most five after tensor symmetry | Complete boundary-aware finite certificates. These sufficient classes do not exhaust whole rank six or every actual quartic/quintic. |

## Numerator and classical-type counterexamples

| Result | Exact claim | Verification and boundary |
| --- | --- | --- |
| [Rank-eight negative numerator](results/numerator-counterexample/README.md) | P(t)=C(t+4,4)(t²+5t+30)/30, degree 6, P(1)=6 and G(z)=1−z+z² | Hand degree/count certificate, independent tableau and hive reconstruction through t=12. All ordinary coefficients positive; no global minimum-rank or worldwide novelty claim. |
| Rank-twelve negative numerator | Outer (4³,3⁶,2³), both inner partitions (3³,2³,1³): P(t)=C(t+8,8)(t²+9t+90)/90, degree 10, P(1)=10 and G(z)=1−z+z² | Computed by two engines from the raw triple (an LR-coefficient program and an Ehrhart computation on an independently built hive polytope), with an exact degree certificate; the reproduction package is held in the research archive. All ordinary coefficients positive; no novelty claim. |
| [Type C3 and type B3](results/classical-stretching/README.md) | C3 odd constituent (n²−1)/8; a distinct B3 witness has minimum quasiperiod 4 | Raw-weight character reconstruction and all-n symbolic lattice-count certificate, conditional on classical formulas and counting software. These are not type-A LR polynomials. |
| [Complete transfer and auxiliary examples](results/compensation-examples/README.md) | A negative LR content gain between positive complete endpoints; whole integral Z4/Z7 Ehrhart negatives with full lattice and outside mass | Entire polynomials and independent counts; no LR identification of the auxiliary polytopes. |
| [Hive-identification criterion](results/hive-identification/README.md) | Identification iff coordinatewise-product closure of the complete tangent kernel iff fixed pairings on every forced rhombus | Elementary function-algebra proof, saturated lattice argument, six positive controls and one Horn-tight failure. Uniform Horn-strict IC remains open. |

## Selected complete families and operations

| Result | Established complete scope | Proof and reproduction boundary |
| --- | --- | --- |
| [Near-highest-weight families](results/near-highest/README.md) | At any rank, the prefix-deficit test gives an exact flow count. Runs of at most three positive deficits give strict positivity through the sum of the individual flow dimensions. | Self-contained tableau and flow argument, exact three-cut formula and a complete signed projection example. Longer runs have an open sign question. |
| [Every two-row-inner family](results/two-row-inner/README.md) | Either inner partition length<=2, arbitrary outer rank/area; strict nonpoint coefficients through actual degree; complete content-majorization cover | Self-contained character/cycle/parity proof and complete trusted finite controls |
| [All-size transportation c1](results/transportation-developments/README.md#the-full-linear-coefficient-at-every-table-size) | Entire double-cut linear coefficient at every active p,N>=2; all higher-class first jets zero at their original offsets | Complete Pro029/A006 primitive/wall proof and credited two-class dependency; no arbitrary higher signs |
| [Complete C22 bridge](results/transportation-developments/README.md#c22-is-a-full-table-with-every-budget-and-cap-retained) | Every cap/budget pattern has paid c1; all coefficients at <=3 positive caps or the one-positive-budget boundary | Full table inverse, saturated lattice, true degree and existing 4-by-5/two-row-inner premises |
| [Triangle-free / one triangle](results/transportation-developments/README.md#selected-width-overlap-families-at-arbitrary-column-count) | Three positive rows, specified 0<A<=B, every positive column>=A; triangle-free at arbitrary count, or exactly one triangle plus isolates N>=4; strict through actual degree | Every singleton/pair/triple and high tail kept; full A73-A79 chain and fixed certificates |
| [Low/interacting overlap](results/overlap-families/README.md) | Exact FR044/A66/A71 width/overlap floors and ordered degree strata; paid effective-cap operations | Full proofs and interacting certificate; complete absorber/A71 numerical closure included |
| [Root-square operations](results/root-square/README.md) | Height u>=max(3,m-2)s; separate fixed-u=2s raw-index law at m>=3; degree 2m+1, gains with their true degrees | Complete moments, masks, selected finite bridge and symbolic uniform tail; exceptional negative E gain paid by J |
| [Four-letter original cover](results/four-letter/README.md) | m >= 3, s > 0, u >= s with every ordinary coefficient strictly positive, physical rank m+4 and degree 3m+3; complete positive height gains start at u >= 2s | Full original chart, all ballot families/capacities, two arithmetic representations and complete finite/free-variable certificates |
| Closed rank-seven family | λ = (a,a,b,b,c,d,e) as the outer partition, μ = (f,f,g,g,h,h,i), ν = (j,j,j,k,l,m,n), any nonnegative integers with each side weakly decreasing and \|λ\| = \|μ\| + \|ν\|: every ordinary coefficient is nonnegative; one family, not all of rank seven | Accepted in the proof campaign's record, computer-assisted: members of actual degree seven by a finite certificate that a second, independent implementation replayed in full in December 2026 (two internal readings, no located defect), members of degree at most six by the rank-seven degree-six result; certificate held in the research archive, not exported ([status note](results/research-progress/RANK-SEVEN-DEGREE-SIX.md#the-december-2026-accuracy-check)) |

The [A83 complete low-overlap generator and three-factor boundary](results/overlap-families/README.md#complete-original-generators-a83) retain their exact union, auxiliary and actual-gain scopes, accepted at the actual internal scientific/public review gate.

The [dated record](results/research-progress/README.md) includes the restricted
c2 results, stable quotient, affine/tournament constructions, complete normal
components and compensated method obstructions. Its native research entries remain
qualified source reports. The Lean [formalization](results/rank-six-positivity/FORMALIZATION.md)
was ended on 11 December 2026, short of an unconditional kernel-checked proof
of the rank-six theorem.

## Positive families at arbitrary size

| Result | Established scope | Verification and limit |
| --- | --- | --- |
| [Layered triangle positivity at unbounded rank](results/layered-triangle/README.md) | Layers `(A,b^r)`, integers `r>=3`, `b>=1`, `A>=(r-3)b`; positive layers have ordinary rank `2r+4` and degree `3r+1`; `r=3,A=0` trims to rank eight and degree seven | Complete analytic proof and all 136,332 finite coefficient slots, 342 holdouts and four corruption controls. Arbitrary unequal layer widths remain open. |
| [All 4×5 transportation margins](results/transport-four-by-five/README.md) | Every coefficient positive through actual degree for all balanced nonnegative margins, transpose and active subrectangles; whole LR lift of rank at most eight | Complete 52-batch certificate and analytic boundary argument; separate 47-file companion data. This is a family theorem, not whole rank-eight LR positivity. |
| [Five-capacity LR families](results/five-capacity/README.md) | All coefficients positive through actual degree for the complete family with at most five coupled capacities; whole LR lift of rank at most seven | Full original-lattice proof, 26,332 subsets, 961 freshly computed local types and complete rational fields; all walls and zero parameters included at their stated scopes. |
| [Whole three-letter LR families through rank six](results/three-letter-rank-six/README.md) | Every coefficient through actual degree for every feasible rank<=6 triple with one inner partition of length<=3, all areas and walls; full stabilized quotients inside the family | Complete original lattice/model, 1,149,016 normal subsets, 395,657 independently reproduced local values and four exact fields; standalone reproduction. The separate whole-rank theorem now covers its complement; these family-specific tools and bounds remain useful. |
| [Whole transportation and capped LR families](results/transport-capped/README.md) | Every ordinary coefficient for all balanced nonnegative 3-by-5 transportation margins and the stated family with at most four coupled capacities; all walls and degree drops | Complete 22,063-subset / 16,848-local-value proof, three rational fields and independent whole counts; includes positive whole stabilized quotients along every actual direction dimension r>=1 in these exact families. Whole rank seven remains open; the separate theorem covers rank at most six. |
| [Gap-three and two-row families](results/structural-positivity/README.md#whole-families) | Complete specified gap-three quadrant/cone; arbitrary positive weights in the slope-two and slope-three two-row channels | Whole-count identities and sign proofs, with finite numerical premises checked. General gap three remains open. Higher-slope coefficient positivity is covered by the separate [all-two-row-inner theorem](results/two-row-inner/README.md); the older replay retains its narrower formulas. |
| [Two-bank families](results/structural-positivity/README.md#whole-families) | All ordinary coefficients for the g=1, h=0 family at every m≥2; a positive linear coefficient throughout the full stated capped g domain | Exact whole formulas including walls. Other gaps and h>0 retain their open coefficient ranges. |
| [Transportation family and cone](results/structural-positivity/README.md#whole-families) | Every integer-h endpoint family is positive; the complete homogeneous nonnegative-parameter cone has c1≥5279u/360 and positive c16,c17,c18 | Seven endpoint polynomials and unused checks verified. Middle coefficients c2,...,c15 at noninteger v/u remain open. |
| [Uniform central two-row tensors](results/families-and-obstructions/README.md#positivity-at-arbitrary-size) | All n≥3, g≥1 with ng even, at the exact displayed ordinary triple | Symbolic all-parameter proof, both parities and independent finite controls. The later [FR044 theorem](results/two-row-inner/README.md) covers unequal feasible two-row-inner originals with complete degree/point classification. |
| [Matching layers and strict gaps one/two](results/families-and-obstructions/README.md#positivity-at-arbitrary-size) | Unbounded matching layers through min(q,r)=5; complete specified strict gap-one and gap-two strata | Exact shifts, full tableau identities and all 637 gap-two profiles. Larger matching layers and general gap three remain open. |
| [Rank-six Horn release](results/families-and-obstructions/README.md#positivity-at-arbitrary-size) | The complete displayed source–sink boundary family for 0≤s≤2M | Exact bivariate certificate with independent determining values and unused checks; not all rank-six triples. |
| [Clipped rank-eight region](results/families-and-obstructions/README.md#a-complete-rank-eight-positive-region) | The entire specified LR family across 0≤S≤2M | Complete tableau/lattice map and 253-term clipped-region polynomial; no whole-rank-eight assertion. |
| [Transportation c1 and near-corner theorems](results/families-and-obstructions/README.md#transportation-coefficient-theorems) | Small sides, 4-by-4 and 4-by-5 c1; unbounded cut regions; all coefficients in the near-corner family | Complete mathematical domains, source and independent 154-chamber 4-by-5 certificates included. |
| [Coupled-simplex cones and sparse constructor census](results/families-and-obstructions/README.md#positive-geometric-models-and-a-complete-constructor-census) | Two entire positive lattice models; all 5,861 original-box keys in the specified positive-R two-support grammar | Complete ray/maps and all 614 positive vectors included; the constructor census retains its finite scope. |
| [Three local rank-six cones](results/families-and-obstructions/README.md#three-earlier-local-rank-six-cones-with-their-full-domains) | Complete positive whole-count formulas and negative-real roots on their exact closed ray cones | All three 17-ray domains, parameter forms and integer lattice certificates supplied. |
| Guarded three-capacity family | One explicit family of LR triples at every rank: λ = (M+R₂, M+R₃, C₁,…,C_n), μ = (M, M, C₂,…,C_n, 0), ν = (M, R₂, R₃), built from A, B ≥ 0, column sums c₁,…,c_q of which at most three are positive (S = Σc_j), followed by r ≥ 1 column sums d_l ≥ A+B+2S (the guard), with n = q+r, M = S+Σd_l, R₂ = M−A−S, R₃ = M−A−B−2S and C_j the suffix sums of (c₁,…,c_q, d₁,…,d_r). At stretch t the coefficient counts the nonnegative integer tables with three rows, row sums t(A+S), t(B+S) and tR₃, and column sums tc₁,…,tc_q, td₁,…,td_r; every coefficient of its polynomial through the actual degree is strictly positive. The degree is 2(q₊+r−1) when S > 0, with q₊ the number of positive c_j; when S = 0 it is 2(r−1), r−1 or 0 as both, one or neither of A and B are positive | Proof by the proof campaign; re-read in December 2026 by two model families, no located defect; 303 sample triples of the family recomputed from the raw triple, every coefficient strictly positive, each whole polynomial by at least one of two programs built on different counting models and 140 by both. Two readings, not the four the project's rule asks of a theorem it adopts; the complete derivation is held in the research archive. Not formalized in Lean; a family, not a general case of the conjecture; novelty not assessed. |

The [current methods supplement](results/research-progress/methods-current/README.md) gives complete conditional field, lattice/coset, quotient-map, strict-margin and diagonal-BV interfaces, plus exactly two closed fan systems with twenty independent raw-triple controls. Its [reproduction guide](results/research-progress/methods-current/REPRODUCING.md) separates the checked small controls from unexported populations and inherited analytic premises.

## Geometric reductions and coefficient behavior

| Result | Established scope | Verification and limit |
| --- | --- | --- |
| [Complete five-height hive representation](results/five-height-hives/README.md) | Original rank-at-most-six hives with all 45 rows, two six-branch polygon kernels, one interval, 229 labelled projected comparisons and an integral lift; original-coordinate treewidth exactly five | Complete structural proof and small exact kernel, strict-field and projection controls. Fiber positivity alone does not sign a moving weighted sum. |
| [All-rank gap caps and zero-prefix reduction](results/gap-cap/README.md) | Whole-count-preserving gap cap/factorization; sharp outer-area bound `2 floor(n²/2) H` and at most `(n−1) F_(n+1)` closed rational pieces | Complete original-coordinate proof, all 65 rank-six matrix pieces and 32 binary vertices. Denominators remain unbounded; no finite unrestricted integer-search theorem follows. |
| [Entire saturated quotient positivity](results/rank-six-quotients/README.md) | Complete stabilized quotients along positive-dimensional feasible whole directions with final ordinary rank at most six; also the stated eventual segment threshold | Explicit stabilization, saturated-lattice transfer and parent coefficient bounds. A quotient is not assigned an ordinary LR rank. |
| [Stable flow–hive correspondence](results/structural-positivity/README.md#whole-families) | Complete integer affine map and interior-generation theorem on the specified stable M≥s≥0 domain | Geometric/counting theorem, with prior CRY/LR specialization credited. It does not prove all-rank coefficient positivity. |
| [Linear-coefficient nonconcavity and addition defect](results/linear-coefficient-geometry/README.md) | Actual rank-six c1 is neither concave nor superadditive: exact Jensen defect 1/336 and addition defect −1/168 | Strict original hives, six complete first-jet evaluations, exact rows/cuts/duals and a separate wall identity. The coefficients themselves remain positive. Earlier A14/Pro031 obstruction credited. |
| [Addition with a common two-row inner slot](results/linear-coefficient-geometry/TWO-ROW-ADDITION.md) | c1 is superadditive and monotone at every ambient rank for feasible whole parents with a two-row inner factor in the same fixed slot | Complete paired-interface proof, exact gains and whole-count controls. Independently changing slots or tensor symmetries is outside the theorem. |
| [Coefficient cone](results/coefficient-cone/README.md) | Sharp positive c1/c2 bounds on a rank-18 cone; c1 and sqrt(c2) are concave and superadditive | Exact complete chamber/wall verification. Higher coefficients in that cone remain unresolved. |
| [Two-row nonconcavity](results/two-row-nonconcavity/README.md) | Every index j≥2 admits raw weight-concavity failure | All-index argument and exact controls. Rooted-coefficient concavity and balancing monotonicity are not refuted. |
| [Interior surplus and its limits](results/families-and-obstructions/README.md#interior-surplus-theorems-and-their-limit) | Low-defect surplus/shifted-interior positivity, and full-polynomial positivity under an additional reflection law | Complete symbolic proofs and an integral negative-polytope challenge showing why the stronger conclusion needs its hypotheses. |
| Minimum-rank negatives | A minimum-rank ordinary negative coefficient has rank at least seven and no proper multiplicity-one essential Horn factorization | Accepted in the proof campaign's record; it uses the factorization of the polynomial only (the statement for the polytope itself is open); [statement and argument](results/research-progress/MINIMUM-RANK-NEGATIVES.md) |
| Ternary facet normals | For a full-dimensional period-one rational polytope in a specified saturated lattice Z^d, d ≥ 2, whose primitive inward facet normals have entries in {−1, 0, 1}: c_(d−2) is at least 1/12 times the complete normalized codimension-two face-volume sum, and strictly positive. In a full-dimensional saturated coordinate-identification hive the local two-cone bound improves to 1/20 | Accepted in the proof campaign's record; it applies with the actual primitive normals and lattice basis of a chart, so a hive that is not full-dimensional needs its actual chart. The 1/12 bound is proved in [section 6 of the transport-cone proof](results/structural-positivity/proofs/root/TRANSPORT-CONE-LINEAR-COEFFICIENT.md#6-a-direct-third-highest-coefficient-protection); the 1/20 bound in [the mass-index lemma](results/finite-box/proofs/sources/ORIGINAL/verification/local-cones/MASS-INDEX-LEMMA.md), whose own page still says it "remains subject to independent review"; the proof campaign accepted it later |

## Explicit examples and realization obstructions

| Result | Established scope | Verification and limit |
| --- | --- | --- |
| [Primitive rank-24 rectangular example](results/families-and-obstructions/README.md#a-primitive-rectangular-lr-polynomial) | The complete p=4,q=5 degree-20 polynomial is positive, with true codegree three | Full primitive-grading/section-ring premises and exact vector; no unrestricted rectangular-family theorem. |
| [Positive cone and root threshold](results/hurwitz-cone/README.md) | Degree 31; all 528 bivariate coefficients positive; an infinite region has roots in the open right half-plane | Full standalone exact reproduction. This refutes universal Hurwitz stability, not KTT positivity. |
| [R18 anchor](results/hurwitz-counterexample/README.md) | K_((7t,6t,5t),(t^18)) has 32 positive coefficients and exactly two roots in the open right half-plane | Full standalone exact reconstruction and root certificates; no minimum-rank claim. |
| [Parabolic A3](results/parabolic-a3/README.md) | Full LR realization; q1≥0 in every root direction for 24 multiplicity systems, q2≥0 for 16 | Complete specified chambers and exact reproduction. Other systems and higher coefficients remain open. |
| [Negative graphs and genuine LR faces](results/families-and-obstructions/README.md#negative-graphs-genuine-lr-faces-and-precise-obstructions) | Complete circulation sign families, including degree 18 with c1=−251/102; integral embeddings into LR faces | Entire graph/face result with evidence. The degree-480 LR parent remains uncomputed; no whole-LR negative is claimed. |
| [Precise realization obstructions](results/families-and-obstructions/README.md#negative-graphs-genuine-lr-faces-and-precise-obstructions) | Specified Euler-isometric quiver embeddings and direct affine-lattice flow realizations are impossible | The no-go scopes leave other maps, projections and equal-count constructions open. |

The structural section supplies the accepted theorem catalog, full selected
source proofs and [standalone family checks](results/structural-positivity/replay/README.md).
Two-row finite proof cases and bounded character comparisons are freshly
computed. The gap-three and transport algebra checks use historical count
inputs; the separate [fresh-count guide](results/structural-positivity/replay/FRESH-COUNTS.md)
reconstructs every required count. The [structural certificate guide](tooling/structural_certificates/README.md)
provides the complete normal-atlas and boundary-mask data and replay. The
[dependency map](results/structural-positivity/replay/DEPENDENCIES.md) states
each route's analytic premises and exact limits. The finite-box package has
its own exhaustive reproduction interface.
The five older small modules run from the repository root with:

```sh
python3 -B reproduce.py
```

## Exact computations

| Computation | Exact result and scope | Engines and limits |
| --- | --- | --- |
| Linear coefficient of the A₆ Kostant partition function | For every β in the A₆ root cone, the linear coefficient of t ↦ K(tβ) is nonnegative, certified at all 9,737 rays of its chamber complex; the interior minimum is 1494803/360360, at the ray (1,0,0,0,0,0,−1) of the highest root | Exact, two engines, checked inside this project only: the ray list was confirmed by an independent enumeration, and the program computing the coefficient at every ray reproduces an earlier independent census on all 1,700 of its rows. The reduction to rays uses the closed-chamber polynomiality of the Kostant partition function (cited). A statement about the Kostant partition function; its reading as a rank-seven LR class depends on a transfer identity recorded, unaudited, in the [research record](results/research-record/README.md). |
| The rank-four type-cone complex of the hive model | 67,769 chambers and 513 rays; at every ray every coefficient is nonnegative, and the linear coefficient vanishes only at the 18 point rays; an atlas of all 67,769 chamber polynomials (29,199 distinct) | The chamber count agreed between two independent programs; the 513 ray polynomials agree across four engines; the atlas passed its registered checks. Rank four is already covered by the rank-six theorem: the complex and the atlas are the content. |
| The rank-seven hive cone | 1,321 extreme rays (36 heights, 63 rhombus inequalities, gauged dimension 33) | Three engines: two polyhedral libraries (PPL and Normaliz) and an independent double-description implementation. |

The programs and data behind these computations are held in the project's research archive and are not reproduced in this repository.

## Working with the results

The [families and obstructions collection](results/families-and-obstructions/README.md)
provides the precise statements, complete selected proof/certificate files and
verification limits for the additional major results. Its historical source
records are mathematical evidence, not new portable executions. The
[tool collection](tooling/README.md) supplies complete scalar methods,
selected whole-polynomial interfaces, geometric constructors and independent controls.
A successful scalar comparison verifies that value; it does not certify a
whole polynomial or its coefficient signs. Large positive panels retain their
exact finite scopes and are not extrapolated to all-size claims.

## Research record and external check

The [research record](results/research-record/README.md) keeps the program's lower-standing material: results read once rather than under the four-reading rule, results not yet read, computations at lower standing, the refutation register, the mechanism atlas, methods and tools, and the conjectures with their status after the external claim. Its entries carry their own labels and are not part of this catalog. The [check record](results/external-counterexample-check/README.md) states what was checked of an external preprint's counterexample claim, and at which standing.

## What remains open

Whole ordinary rank seven remains open. In this collection it is covered at every size through actual degree four by the [standalone actual-degree proof](results/rank-six-coefficients/LOW-DEGREE.md), through outer size 30 by the [finite box](results/finite-box/README.md), and on the families above. The [degree-six status note](results/research-progress/RANK-SEVEN-DEGREE-SIX.md) records a computer-assisted extension to actual degree six, accepted in the proof campaign's record; the complete certificate is held in the research archive and was not exported before the program ended. A December 2026 accuracy check re-checked it in part (two internal readings, no located defect); the [status note](results/research-progress/RANK-SEVEN-DEGREE-SIX.md#the-december-2026-accuracy-check) states what was and was not re-checked. At actual degree seven the results accepted in the proof campaign's record cover the quadratic, cubic and quartic coefficients, so the linear coefficient is the first open one there; the [research record](results/research-record/README.md#r1-1) adds, at one internal reading with its recorded conditions, positivity through actual degree four at every rank up to ten (R1.1).

An external preprint (see [Current status](README.md#current-status)) claims triples with 372 and 374 rows at which the linear coefficient is negative. Four internal AI readings of its proof located no defect. The project's verification work records the claim as not confirmed here: its rule asks for two programs built on different counting models, and a program built on a different counting model agrees with the other programs at both triples for stretches 1 to 7 and does not reach the linear coefficient. The counterexample search records the claim as verified locally. Unrestricted KTT positivity is not settled in this collection. The preprint's smallest claimed example has 73 rows, and it does not determine the least rank at which a negative coefficient occurs. Whether one occurs at any rank from seven to 72 is open; the rank-six theorem excludes rank six and below.

The [December guide](results/research-progress/DECEMBER-2026.md) records how the allowable operations, wall jumps and signed contributions change on the complete original partitions. It gives the retained hypotheses and the first unresolved cases.

The [selected search originals](results/research-progress/SEARCH-EVIDENCE.md) include complete positive polynomials for which a matched move decreases one or more ordinary coefficients. Some moves reverse their sign at fixed degree as the original changes. A degree-fifteen rank-seven interior has agreement of two independent counting models at grades zero through eighteen. The search preserves its withheld grades and its partial second counts.

Within rank six, smaller certificates, simpler positive constructions and
stronger structural explanations remain mathematical questions. Higher-rank
three-letter, transportation, layered and capped families retain their exact
individual domains and open complements.

**Questions this record makes precise.**

- Whether a program built on a different counting model reproduces the preprint's two linear coefficients; the [check record](results/external-counterexample-check/README.md) estimates about 1.1 × 10⁹ CPU-seconds for this project's second counting model to reach them.
- The least rank at which an ordinary coefficient can be negative: the rank-six theorem excludes rank six and below, and the preprint's smallest claimed example has 73 rows.
- The linear coefficient at rank seven and actual degree seven, the first open coefficient there ([status note](results/research-progress/RANK-SEVEN-DEGREE-SIX.md)).
- A verification of the argument for the coefficient theorem on the one-regular-weight class, which four rounds of readings rejected ([research record, R3.1](results/research-record/README.md#r3-1)).
- The identification property at every Horn-strict boundary, beyond the identification theorem's class, conjectured in the [research record, R2.17](results/research-record/README.md#r2-17).

The research program that produced this collection ended in December 2026. The
collection records its findings at their stated evidence level. Its last planned
update, in December 2026, brought the amended rank-six paper and the status of
the Lean formalization at its end. It is no longer updated, except for a dated
correction to [Current status](README.md#current-status), the [check record](results/external-counterexample-check/README.md) and the paper's identifiers. The rank-six theorem
is published as a computer-assisted proof; its Lean formalization was ended on
11 December 2026, before it reached an unconditional kernel-checked proof, and
no journal submission has been made. The regular-weight
identification result has internal mathematical review and no Lean
formalization. Journal suitability and novelty require external assessment;
neither follows from internal review.
