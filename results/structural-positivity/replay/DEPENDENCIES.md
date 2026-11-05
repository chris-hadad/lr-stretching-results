# What proves each statement, and what the replay checks

Every polynomial uses ordinary ascending monomial coefficients and lambda as
the outer partition. The table separates a proved all-parameter identity from
its finite numerical premises. Historical count values are portable inputs;
checks of those values against a reconstructed polynomial do not independently
regenerate the underlying counts.

| Result or premise | Complete local argument and input | Replay coverage | Remaining dependency or limit |
|---|---|---|---|
| Suffix-sum LR lift, arbitrary positive weights | [unequal-weight two-row proof](../proofs/pro027/019-UNEQUAL-WEIGHT-NONCENTRAL-POSITIVITY.md), sections 1 and 3; [slope-three proof](../proofs/root/SLOPE-THREE-PROOF.md), complete count derivation | Separate integer product recurrence versus polynomial cap formulas on a bounded profile roster | Classical skew-Schur product and two-variable extraction are analytic premises; this is a full count identity, not a new general hive-coordinate equivalence |
| Slope-two all-rank positivity, `n>=5` | The unequal-weight two-row proof, section 4, coefficientwise remainder and bound | Exact formulas and bounded complete character checks | The all-rank inequality is the proof; no finite rank panel replaces it. Prior degree is `n-2` |
| Slope-three all-rank positivity, `n>=6` | Slope-three proof: profile minimum, coefficient ratio bounds, analytic `d>=21` range and required `d=4,...,20` cases | All 17 finite vectors, 221 ambient coefficient entries; explicit degree-three exception | The count formula and later sign argument have the distinct contributions described in PROVENANCE.md. Higher slopes and general two-row-inner shapes lie outside this replay; their coefficient positivity follows from the separate [all-two-row-inner theorem](../../two-row-inner/README.md) |
| Weighted-GT degree, lattice and true-interior premises for gap three | [Weighted-GT interiors](proofs/WEIGHTED-GT-INTERIORS.md), sections 2–3, with [General height](proofs/GENERAL-HEIGHT.md), complete staircase proof | Strict positive degree-ten bases are reconstructed in the exact prior space | Dimension is proved using a strict point, not equation counting alone. Rassart polynomiality and rational Ehrhart reciprocity are external classical inputs |
| Complete gap-three eight-term count | [complete gap-three formula](../proofs/pro027/001-COMPLETE-GAP3-CLUSTERS.md), complete expansion and cap intersections; elementary interval and path-cancellation details in [Delta-two branching](proofs/DELTA-TWO-BRANCHING.md), sections 2–4 | The original algebra command does not enumerate the signed count; the separate [fresh-count route](FRESH-COUNTS.md) does so at the four required finite bases | The earlier gap-two positivity conclusion is not imported; only its fully stated elementary identities enter. The general gap-three count identity is broader than this positive family |
| Initial gap-three axis and quotient | [002](../proofs/pro027/002-QUOTIENT-LATTICE-AND-ZERO-GRADE.md), [003](../proofs/pro027/003-SHARP-AFFINE-THRESHOLD.md), [004](../proofs/pro027/004-UNBOUNDED-RANK6-POSITIVITY.md) | Reconstruct `P00,P10,P20`; derive `Q0` by exact division; preserve `W0` and its four negative coefficients | Full quotient polytope and cancellation arguments supply all-grade applicability. The `x=0` wall cannot be removed |
| Whole integer quadrant, axes and corner | [005](../proofs/pro027/005-COMPLETE-QUADRANT-AND-DUALITY.md), [006](../proofs/pro027/006-QUOTIENT-MOMENTS-AND-POSITIVE-CERTIFICATE.md), [008](../proofs/pro027/008-INITIAL-WALLS-AND-POSITIVE-DIFFERENCES.md) | The original algebra command reconstructs four parent vectors from 32 historical determining and eight unused positive values, with exact factors, 169 finite moment controls and differences. The separate fresh-count route regenerates those nodes | Full branching, determinant duality and wall identities remain analytic. Both interpolation algorithms in the original algebra command share its historical inputs |
| Homogeneous gap-three cone and every zero-parameter boundary | [007](../proofs/pro027/007-HOMOGENEOUS-CONE-AND-BOUNDARIES.md), all five sections; factor formulas in 006 | All 40 joint coefficients, independent-width normalization, rectangle/segment/point boundary polynomial and complete staircase comparisons | The proof gives independent widths and saturated boundary inverse; a rational substitution into a quadrant theorem would not suffice |
| Four gap-three numerical bases | [data/gap-three.json](data/gap-three.json); verified aggregate `F2627-GAP3-AGGREGATE-001`; [fresh-count guide](FRESH-COUNTS.md) and [record](FRESH-COUNTS-VERIFICATION.json) | The algebra command keeps 40 historical positive inputs; the separate complete signed Jacobi–Trudi counter freshly regenerated all 32 determining and eight unused nodes, then compared full vectors and algebra | The all-parameter branching, quotient and hinge identities remain analytic proofs; neither command extrapolates a finite grid into the theorem |
| Full endpoint LR/table identity, actual dimension and codegree | [011](../proofs/pro027/011-COMPLETE-RANK10-CAP-RELEASE-FAMILY.md), complete tail construction, saturated chart and cap formula; [012](../proofs/pro027/012-INDEPENDENT-WHOLE-MODELS-AND-CHALLENGES.md), full models | Literal endpoint triples and seven strict grade-seven witnesses checked; the fresh counter also retains all 189 signed assignment groups at every required positive node | Classical Hall adjunction/Pieri, network total unimodularity and Ehrhart reciprocity remain analytic premises. Finite agreement does not independently prove the whole LR/table identity |
| Seven endpoint vectors, complete positive shells and sharp stabilization | [data/transport.json](data/transport.json); verified aggregate `F2627-TRANSPORT-AGGREGATE-001`; [fresh-count guide](FRESH-COUNTS.md) and [record](FRESH-COUNTS-VERIFICATION.json) | The algebra command uses historical nodes to reconstruct seven vectors, 133 positive coefficients and 108 positive nonconstant differences. The separate fresh counter regenerated 84 determining and 14 unused positive nodes with all 189 signed groups per node | Grade-zero constants, roots `-1,...,-6`, the full LR/table identity and cap stabilization remain proved premises; fresh finite counts do not replace them |
| Homogeneous transport linear bound `e1>=5279u/360` | [Homogeneous transportation coefficient proof](../proofs/root/TRANSPORT-CONE-LINEAR-COEFFICIENT.md), sections 1–5; seven exact endpoint coefficients above | Exact endpoint premise only | Complete cut-wall analysis, support-function/Minkowski equality and classical first-coefficient additivity are analytic. Higher mixed coefficients do not follow from endpoint interpolation |
| Transport `e16>0` corollary | Homogeneous transportation coefficient proof, section 6, citing the complete two-normal quotient-lattice formula in the short-normal coefficient proof | Not regenerated by the endpoint replay | Existing accepted theorem retained in the parent catalog. Its separate BV source dependency is mapped below; it is not needed for endpoint positivity or the `e1` bound |

The independent gap-three checker was separately written from the complete
mathematics and accepted numerical inputs. `exact.py` and `gap_algebra.py`
select its exact polynomial functions, with the original execution wrapper and
filesystem dependencies removed. `reproduce.py` supplies a new reader adapter,
explicit identity checks, two-row product controls and transport replay. This
is reuse of an accepted verification implementation, not a new blind or
independent mathematical derivation. The two interpolation algorithms are
arithmetically separate and use the same data.

The selected family formulas were developed with GPT 6 Pro assistance.
Codex supplied independent finite verification, the slope-three sign
extension and the homogeneous transportation linear-bound proof. The
arbitrary-height and weighted staircase arguments are earlier contributions
identified in the source map. Per Alexandersson's GT/reciprocity work, Alper Ferudun's
positivity/correction methods and classical Schur/Ehrhart theory remain
antecedents. See the repository [references](../../../REFERENCES.md) and
[provenance](../../../PROVENANCE.md). These family proofs do not use Ferudun's
rank-at-most-five theorem to assert positivity at their higher ranks. No
worldwide novelty or external human endorsement is claimed.

## External theory and exact source locators

The local arguments supply the special-family hypotheses. The following
established theory is cited, not independently reproved by a Python run:

- Rassart, *A polynomiality property for Littlewood–Richardson coefficients*,
  arXiv `math/0308101`: stretched-LR polynomiality.
- Rational Ehrhart–Macdonald reciprocity, for example Beck–Ehrenborg,
  arXiv `math/0504230`, as identified in the retained staircase proof.
- Classical Schur, Pieri, Hall-adjunction and Jacobi–Trudi identities. The
  selected Delta-two proof includes the elementary branching, three-letter
  interval and determinant cancellation used by the gap-three proof.
- Bernstein–McMullen multivariate Ehrhart polynomiality, as cited in Haase,
  Juhnke-Kubitzke, Sanyal and Theobald, *Mixed Ehrhart polynomials*, Theorem 2.1;
  the linear-coefficient additivity is also explicit in Böröczky–Ludwig,
  *Minkowski valuations on lattice polytopes*, Theorem 22 and Corollary 23.

The repository reference notes give precise primary-source locations.
Those citations support the stated mathematical premises without establishing
novelty for every component.

The optional transport BV corollary's earlier mathematical source is [the short-normal coefficient proof](../../finite-box/proofs/sources/ORIGINAL/sources/PROOFS/023-SHORT-NORMAL-COEFFICIENT-POSITIVITY.md).
Its hash is in SOURCE-MAP's `mapped_nonreplayed_dependencies`. That source is
not required to reproduce the endpoint vectors and is not freshly checked
by this module.

## Remaining reproduction limits

The normal atlas and P06/P07/P08 finite mask checks now have a separate
[structural certificate adapter](../../../tooling/structural_certificates/README.md)
with source-identical checkers and manifested data. Its accepted campaign
run completed all four finite joins through 664 children in a 572.497-second
report span. The final public adapter separately completed all 664 children and four
finite joins in 467.749 seconds, with complete process exit. The finite population includes 34
rosters, 1,508,387 independent occurrences, 34,761 dependent occurrences,
127,467 incidences and 5,480 complete types. These are certificate
populations, not LR triples. An independent campaign F025 check has passed
all 294,912 rank-six and rank-seven forcing-table records, with 10 positive
controls and 21 refusals. Its
[public sibling guide](../../../tooling/structural_certificates/f025/README.md)
documents the original row-order check. The normal/mask adapter does not
rerun this separate prerequisite. These forcing calculations give sound
dimension upper bounds, not actual dimension or a universal closure theorem.

The connected rank-thirteen/fourteen calculation is complete in the [additional finite gate](../../../tooling/ambient_band/README.md). The [rank-floor-preserving proof](../proofs/A006-ALL-RANK-AMBIENT.md) gives the all-n≥6 consequence. This is distinct from the historical atlas replay and inherits its exact scalar premises. The protected indices remain ambient `D_n-4,...,D_n`, not the top five actual coefficients of every degeneration.

The original gap-three and transportation `reproduce.py` commands reconstruct
complete algebra from historical values. The separate
[fresh-count package](FRESH-COUNTS.md) supplies complete counters and the
finite query/assignment identities for those same required nodes. It does
not independently prove the all-parameter analytic identities.
