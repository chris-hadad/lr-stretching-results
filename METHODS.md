# How the results were found and checked

This page preserves the finite-box method and adds the 25 September 2026
[whole-rank-six proof](results/rank-six-positivity/README.md). The first is an
exhaustive bounded-domain argument; the second is a complete original-hive
normal-cycle argument at every size. Their computational premises and
reproduction scopes are separate.

The finite-box result began as a search for a negative ordinary coefficient.
Repeated positive examples did not justify a theorem. The useful change was
to make the original bounded domain explicit and attach a sufficient proof
to every input. This account explains the mathematical development, the
computational responsibilities and the limitations of the resulting evidence.

For the broader July-to-September collaboration across models and research
environments, see [AI assistance and the research process](AI-ASSISTANCE.md).

## From a boundary tie to the full motion space

Two adjacent equal parts on the boundary of a hive force a pair of original rhombi flat. A linear identity propagates flatness to the opposite pair at an interior vertex. To prove that this finite propagation finds *every* forced row, one needs a feasible system of rhombus slacks strictly positive on all the remaining edges. Under (GT), which includes one regular side, the proof constructs such slacks and passes to each boundary in the relative interior of the same tie face. The fixed pairings on the forced rows then describe the full homogeneous motion space. The worked Horn-tight control shows exactly where the relative-interior condition enters. [Definition, proof and examples](results/hive-identification/REGULAR-WEIGHT-THEOREM.md)

The [near-highest-weight argument](results/near-highest/README.md) uses two distinct adjacent-gap inequalities to check the column and reading-word conditions on original tableaux. Only after these checks do the unsigned flows give the whole tensor multiplicity. The separate [search examples](results/research-progress/SEARCH-EVIDENCE.md) keep entire physical counts alongside the signed sums used in one counting model.

## From search to a finite proof

1. **Fix the original question.** Use λ as the outer partition, remove trailing
   zero parts, and retain all legal balanced triples through length seven and
   outer area thirty. Separate trivial zero/one cases and Ferudun's all-size
   theorem through length five. The remaining original rank-six/seven census
   has 651,229,702 identities under its documented enumeration conventions.
2. **Reduce entire counting problems.** Delete empty skew rows, clip inactive
   gaps, apply tensor/determinant symmetries and positive dilation, and use
   proper Horn factorization with its hypotheses. Tableau bijections and
   representation identities justify these operations for every stretch;
   matching a few counts is insufficient. Each reduction records its original preimages and scale.
3. **Prove the actual geometry.** Reconstruct all hive inequalities and the
   corresponding tableau system, retain the full integer lattice, and certify
   the actual affine hull before counting relative-interior points. A chart's
   number of coordinates can exceed its actual dimension.
4. **Use expensive counts where they matter.** Known high-coefficient signs
   and reciprocity let a small determining set constrain the remaining
   coefficients. Exact interpolation often leaves one unknown interior count.
   Rigorous lower and upper bounds suffice when every possible value in the
   interval makes all remaining coefficients nonnegative.
5. **Change methods for the difficult remainder.** The final 495 targets use
   complete polynomial vectors and unused positive checks. The proof does
   not force interval completion onto cases where full counting is clearer.
6. **Close the literal domain.** Join each required proof to its exact original
   triple, reductions, geometry and count records. Verify the complete expected
   identity sets and their complements, including earlier dependencies.
   An empty final list or equal cardinalities alone would not establish this.

The [research note](papers/finite-box.md) explains why these steps imply the
theorem. The [detailed proof](results/finite-box/PROOF.md) supplies the formulas,
exact population table and links into preserved source proofs.

## Failures that changed the verification

| Observation | Why it matters mathematically | Resolution and retained limit |
|---|---|---|
| A simple quintic linear-coefficient sufficient bound could be negative for a positive polynomial | A failed lower bound is not a negative coefficient | The third interior term gives the stronger exact identity |
| Strictifying an oversized affine chart can count the wrong interior | Reciprocity requires the true relative interior and actual dimension | Forced equalities, a saturated integer inverse and a strict witness certify the final hull |
| Fractional split syntax could skip an integer point in a supplied upper-bound tree | An incomplete partition cannot certify a global upper bound | The independent checker requires integral splits and checks both children; retained trees pass |
| Some unused checks at large grades were unnecessarily expensive | A timeout supplies no value and cannot be counted as agreement | Every determining node was retained; a fixed first-two-unused-positive-grades rule gave 80 recounted replacements for 40 parents; original larger-grade observations remain supplemental |
| Aggregation and metadata assembly timed out despite completed numerical work | Completed counts are not a completed identity join | The failed attempts were retained; authenticated caching adaptations completed the exact union under separately stated metadata limits |
| An auxiliary gap-three polynomial has negative ordinary coefficients while its parent is positive | Auxiliary negativity need not survive the full LR count | Both objects are retained at their precise scopes; the auxiliary sign does not transfer to the complete LR polynomial |

The unused-check change was selected from node locations, without choosing
grades by favorable values. The 1,854 retained original numerical sites and
80 replacements were independently counted. Expected polynomial values at
new grades are labeled predictions until recounted; old observations are not
rewritten. The [verification record](results/finite-box/REPLAY.json) and
[adaptation account](results/finite-box/code/ADAPTATIONS.md) bind the actual
implementations and earlier incomplete attempts.

## Who did what, and what “independent” means here

Chris Hadad directed the research and supplied computational resources. GPT 6 Pro proposed much of
the mathematics, proof development, data and source programs. Codex developed
and ran separate checkers, rederived consequential arguments, organized the
evidence and integrated the results. Earlier work with Codex and Claude
supplied specific geometric, counting and certificate prerequisites. The
[provenance account](PROVENANCE.md) retains those result-specific attributions.

For the finite box, verifiers saw the proposed proofs and numerical data;
this is not described as blind verification. Independently written programs,
different complete counting representations and fresh AI reasoning sessions
provide different checks. They share some mathematical premises and source
identities. They are not independent human peer review. The isolated earlier
Hurwitz example has a separately documented bare-triple blind reconstruction;
that independence claim does not transfer to every later module.

## What a reader can inspect

The repository supplies mathematical proofs, complete selected certificates
and numerical inputs, independently written code, source maps and reproduction
instructions. Stable record identifiers connect each input to the same
mathematical object in its proof and verification output. The exposition uses
mathematical names; the source maps preserve the original identifiers.

The portable finite-box route regenerates its required finite premises. It
still cites universal theorems, including Ferudun's result, rather than
claiming to reproduce all their earlier external generators. Some broader
structural certificates are currently available as source proofs and scoped
records rather than complete standalone execution packages. Their dependency
maps identify that remaining work. No missing premise becomes a theorem merely
because a program prints success.

External mathematical review and novelty assessment remain open; the FrontierMath
problem from which the work began has since been removed from Epoch's list. The strongest
immediate contribution is a specific, checkable result with methods other
researchers can scrutinize and extend.

## From a smaller full model to an unbounded family

For the three-letter rank-six result, the useful reduction was a complete
seven-coordinate model with an integer inverse. Its local weights included
negative values, so pointwise positivity failed. Full rational correction
fields redistributed those weights through the original primitive lattice
relations. Every original row was then checked exactly. Solver timeouts
changed the computational method; they were not interpreted as mathematical
obstructions.

The interior translation and full affine compensation were developed as
distinct whole-object explanations. Deliberately dropping the affine offsets
produced false negative controls. Exact whole-hive and tableau comparisons
checked the correct formulas, including zero interiors and unused positive
grades. The [full argument](tooling/three_letter_certificates/PROOF.md) explains
why a finite original-normal certificate covers every parameter boundary in
the stated unbounded family.

## From an abstract field to whole-rank-six positivity

The earlier rank-six normal-cycle identity expressed each coefficient as a
balanced sum of local weights times actual saturated face volumes. Exact
fields already protected higher coefficients, but the first-coefficient
search stalled when it required a nonnegative corrected weight on every
abstract nine-normal support. That was a sufficient sign system, including
supports that cannot carry an edge of an original hive.

An Opus 5.5 consultation proposed testing realizability. The follow-on E2
exploration classified the original supports and produced a rational field
that is positive on the retained ones. A subsequent Codex/Astra proof showed
why every positive-weight cell of the complete original refinement has a
retained physical-row branch. This implication holds through ties, hidden
affine strata, nonsimple cones and lower-dimensional boundaries. The field
remains one balanced rational field on the complete normal list; rows omitted
from its sign test have zero actual edge weight, rather than being deleted
from the identity.

The independent campaign check rebuilt all 45 original rhombi, the universal
cone and its symmetry, checked the entire retained predicate, and evaluated
every retained inequality against the accepted exact scalar and saturated
kernel data. The accepted margin gives the explicit first-coefficient bound
in the [new proof](results/rank-six-positivity/PROOF.md). Previously accepted
bounds for the other indices, with the new compact top-coefficient check, give
strict positivity through each nonempty hive's actual degree. This is internal computer-assisted
acceptance with specified shared premises, not a formal proof assistant
artifact or external human peer review. The
[verification guide](results/rank-six-positivity/VERIFYING.md) distinguishes
the complete scientific replays from their final public-wrapper tests.

The [strengthened geometry](results/rank-six-positivity/GEOMETRY.md) gives a
constructive converse: each retained independent physical branch occurs at
some legal integral boundary in some compatible positive generic refinement.
At rank six, 103 positive identities and a small exact propositional certificate
determine every tight-row closure. This supplies a practical independent check
and witness constructor without the large field data. The
[algorithm guide](results/rank-six-positivity/ALGORITHMS.md) explains the scalar
recurrences, complete domains, original-lattice operations and field search.

## Complete-operation methods after rank six

The [new family packages](results/research-progress/README.md) use several
independent mechanisms. Marked cycles and symmetric unimodality sign the entire
two-row transfer before a terminating majorization cover. The full transport
wall induction makes every higher-class first jet vanish at its original
offset, while the C22 inverse identifies complete tables without deleting cells.
Threshold-overlap graphs organize the full singleton/pair/triple compensation;
convex profile comparisons and complete high-tail payment retain one common
coefficientwise comparison at every ordinary index.

The root-square height proof keeps the full weak-row reflection and adverse
clipping population. Its fixed-wall raw-index proof embeds the entire J component
and pays the first negative complement gain at the same coefficient. The
four-letter proof retains three ballot families, coupled physical capacities
and the complete summed moment; finite telescopers, rational majorants and
consecutive-factor recurrences extend actual paid bases uniformly in m.
Each [module guide](REPRODUCING.md#later-complete-family-packages) separates a
complete argument, indispensable certificate, fresh export and supporting sample.


## Raw witnesses, full lattices and dependency joins

The [numerator witness](results/numerator-counterexample/PROOF.md) reconstructs the same raw triple through tableaux and a full original hive, with an exact dimension certificate and an explicitly saturated chart. The [classical-type witnesses](results/classical-stretching/PROOF.md) use character recursion and a separate vector-partition model; their symbolic expressions prove the period and degree used in all-n checking.

The [complete compensation examples](results/compensation-examples/README.md) show why a negative difference or an auxiliary polynomial requires its actual whole-parent interface. The determinant-five example keeps every residue; dividing an ambient count by an index loses endpoint contributions. The [IC test](results/hive-identification/README.md) keeps every forced row and checks the entire tangent kernel, then exhibits a legal one-rhombus obstruction when identification fails.

Certificate components must also be joined by their actual mathematical keys. A complete scalar table and a complete field table can each pass while sharing no required types. Every field row must resolve to the appropriate literal lattice/metric/scalar dependency; zero-valued rows and coincident or canceling incidences remain in that join. Hashes authenticate inputs and do not replace this semantic coverage check.


## Credited mixed-volume background

For a full-dimensional rational polytope P in R^d, d≥2, with integer facet offsets and primitive normals in a fixed positively spanning set S⊂{0,±1}^d excluding zero, let L_S={x: <u,x>≤1 for every u∈S}. Then h_(L_S)(u)=1 on S: the defining inequality gives the upper bound, and a signed coordinate vector attains it. The second-leading Ehrhart coefficient is constant because the facet index is one, and the classical surface-measure identity gives

```math
2c_{d-1}(P)=d\,V(P[d-1],L_S).
```

Here V is mixed volume normalized by V(P,...,P)=vol(P). This explains monotonicity within the fixed-normal class and the standard Minkowski lower bound; it is credited background, not a new positivity mechanism. [Beck–Sam–Woods, Proposition 8](https://arxiv.org/pdf/math/0702242v3) identifies the exact facet-index condition. [Tsukerman–Veomett, Theorem 1 and equation (6)](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v24i1p26/pdf) supplies the related zonotope boundary inequality and equality case. An alcoved or hive application must still check its own normalization, actual dimension and normal set; relative normals of a degenerate hive need not retain this alphabet. No new Hilding or all-rank hive-floor announcement is made here.
