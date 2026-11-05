# A99: two exact closure circuits and two complete boundary cones

Curated methods extract, 5 November 2026. The source mathematical conditions
and formulas below are retained. Source hashes, exact editorial ranges and
current check limits are in the supplement source map and module guide.

In this portable supplement the complete copied chart records are hash-bound.
Original census-file and line hashes remain provenance; the whole private
census is neither a runtime dependency nor a current census claim.

## Objects and exact scope

The two masks are 158621 and 580341 in the frozen X/E7 rank-8 census. Lambda is
outer. Boundary coordinates are
`b = (lambda[1..8], mu[1..7], nu[1..7])`, with `mu_8 = nu_8 = 0`.
Interior hive coordinates are `(i,j)` in lexicographic order, `i,j >= 1`,
`i+j <= 7`. Original rhombus row identifiers are zero-based in the canonical
84-row system. `FROZEN-v1.json` binds the complete source files, exact source
lines and their hashes. The other four frozen masks are not included in the
scientific conclusions below.

The two K1 conclusions concern the complete closed legal boundary strata with
the named zero gaps, wherever the displayed four-coordinate charts apply.
The L1 conclusions concern the two exact closed normal-fan cells stored as
`fan.G` and `fan.E` in the v3 results. These cells have full dimension in their
respective mask spans, but are not claimed to exhaust those strata.

## Saturated complete charts

Write every original inequality as `A x + B b >= 0`. The records preserve all
84 rows, including rows that become zero normals. The independently rebuilt
triangular-grid rows in `a99_readback_v2.py` agree entry by entry with the
producer's canonical `hive.py` construction.

For each source implicit set I, `rank A_I = 17`. Its stored strictly positive
multiplier y satisfies `y A_I = 0`, while `y B_I` vanishes on the complete mask
boundary span. Nonnegativity therefore forces every row in I to equality for
every feasible boundary in that span. A rational point at the source boundary
has exactly I tight, proving actual dimension four there.

The chart is `x = T b + K z`, with `K` a 21-by-4 integer matrix. It satisfies
`A_I K = 0` and has an explicit integer coordinate-selection left inverse Q,
`Q K = I_4`. Since the kernel has dimension four, every integral kernel point
has integral chart coordinates `Q x`; this proves saturation, not merely
linear independence. The offset T solves the entire forced system on the
mask span. The independent readback supplies an integer block map P for all
integral boundaries satisfying the zero gaps and checks that `T P` is integral.
Thus integral legal boundaries have integral affine offsets, including when
the displayed unrestricted T contains halves. Every lattice point is retained.

The full chart is `N z + D b >= 0`, where `N = A K` and `D = A T + B`.

## The rank-uniform local closure implication

Let the first two rhombus slacks be

`A(i,j) = h(i+1,j) + h(i,j+1) - h(i,j) - h(i+1,j+1)` and

`B(i,j) = h(i,j) + h(i+1,j) - h(i,j+1) - h(i+1,j-1)`.

Whenever the four rhombi exist, direct cancellation gives

`A(i,j) + B(i,j) = A(i+1,j-1) + B(i+1,j)`.

Both sides equal `2 h(i+1,j) - h(i+1,j-1) - h(i+1,j+1)`. This identity holds
at every rank, independently of the boundary and lattice. If one pair of
nonnegative slacks is zero, the opposite pair is zero. Consequently, if a
proposed codimension-three face contains one zero slack whose partner in this
identity is already forced, and the opposite pair raises the restricted
normal rank to four, that face cannot be a positive-length edge in a
four-dimensional chart.

For mask 158621 the exact original identity is

`s57 + s60 = s44 + s45`.

Row 60 is in I. The target rows are `(69,57,70)`, with chart normals
`(-1,1,0,-2), (0,2,0,-1), (0,1,0,-1)`. They are a common signed coordinate
permutation of the mass-lemma normals. Their rank is three. Target tightness
forces rows 44 and 45 tight; the resulting rank is four.

For mask 580341 the exact original identity is

`s42 + s41 = s54 + s58`.

Row 41 is in I. Target rows `(40,42,22)` have chart normals
`(0,1,-1,2), (0,0,-2,1), (0,0,-1,1)`. Their rank is three and adjoining rows
54 and 58 gives rank four. These identities need no boundary-equation
multiplier. `READBACK-v2.json` checks them directly in all 43 original
interior-plus-boundary coordinates.

This proves an exact K1 exclusion on each of the two complete closed mask
strata: the specified adverse three-cone cannot be the complete normal cone
of a positive-length edge. The initial source seeds merely exhibited point
collapse; the identities now prove the boundary-uniform statement.

The independent endpoint LP certificates give the same exclusion. They ask
for two distinct target-tight points at the same legal boundary and an actual
four-dimensional fibre. Both return the exact contradiction `0 >= 1` with
three nonnegative inequality multipliers and one equality multiplier.

The uniform implication does not say every occurrence of the three numerical
normals has this forced partner. An off-family falsifier is a legal occurrence
without the forced partner or without the closure-rank increase. The remaining
four frozen masks and other geometric placements are not covered here.

## Complete normal-fan cells, including their boundary

The frozen generic interior boundaries were formed deterministically within
the two mask spans. Every vertex is enumerated exactly from all original
rows. For a vertex v, four independent tight rows give its linear map `M_v b`.
The closed cone C retains every inequality

`(N M_v + D)_i b >= 0`

for every original row i and every vertex v, all co-tight consistency
equalities, all partition-gap inequalities and the trace equation. No
zero-normal row is omitted. Positive rescaling and duplicate removal of
identical boundary rows do not change the cone.

For every b in C, all mapped vertices are feasible and retain their original
co-tight normals. The complete seed normal cones cover the dual space. On
each such cone, its mapped vertex minimizes the corresponding linear
function, because that function is a nonnegative combination of tight inward
normals. Hence the mapped vertices give every support value and

`P_b = conv { M_v b : v a seed vertex }`.

This proves the represented cone exactly; it does not assume equality with
a Rassart support chamber. Support values are linear in b, so

`P_(b+c) = P_b + P_c`, and `P_(q b) = q P_b`

throughout C, including its boundary and dimension drops. Exact ray enumeration
and all-generator reconstruction separately check the H/V boundary description
and equality with the original 84-row polytope.

## Full BV coefficient and nonsimplicial cones

Use one standard Euclidean scalar product on each fixed saturated Z4 chart.
For every actual edge, keep its complete set of tight original normals. Its
normal cone is triangulated by pulling on existing extreme rays only. The
accepted Frontier025 evaluator reconstructs the saturated normal-plane lattice,
the complete fundamental-parallelepiped numerator and quotient indices, and
checks the full BV constant at two generic covectors.

Dual solid valuation adds these constants over the normal-cone triangulation;
lower-dimensional subdivision pieces vanish after polarity. This is the
accepted `PUBLIC-SOURCE-CHECK.md` application of Berline-Vergne Corollary 23, and `ADOPTION.md:91-106`.
No metric is changed from one edge to another. Both actual fans have two
nonsimplicial edge cones, each split into two full simplicial cells.

The derived functional is the complete sum

`a b = sum_e alpha(N_e) ell_e(b)`.

All 58 and 48 actual seed edges are included, with primitive directions and
exact lattice lengths. The minimum edge constants are respectively `41/1584`
and `1/144`. These are facts about these two fans, not universal local bounds.

The new triangulation wrapper passed two different diagonals of a square
three-cone, insertion of a redundant interior normal, and a common signed
coordinate permutation. It also recovers the orthant `1/8`, the four-cube
linear sum `32/8 = 4`, and the adverse `-55/1008` control. The square-cone
value is `1/18` in both triangulations.

## Closed-boundary coefficient identity without an unpinned premise

The following standard lattice-polytope fact handles coefficient transfer.
For lattice polytopes Q_i, Bernstein-McMullen says that
`#((sum n_i Q_i) intersect Z^d)` is a multivariate polynomial for every
nonnegative integer tuple n. Its total-degree-one part is
`sum n_i c1(Q_i)`, as is seen by setting all but one variable to zero.
Therefore c1 is Minkowski-additive, including lower-dimensional summands.
The source is Haase, Juhnke-Kubitzke, Sanyal and Theobald, *Mixed Ehrhart
Polynomials* (9 September 2015), Theorem 2.1, PDF page 3. The author-hosted
primary PDF is pinned by `PRIMARY-SOURCE-PIN-v1.json`.

For each of the 20 primitive integral boundary generators r, the complete
polynomial was reconstructed independently by exact chart-lattice enumeration
and Buch lrcalc from the raw triple. Its degree came from exact polytope
dimension. Values through degree plus two agree; the last two were unused
checks. Each gives `c1(P_r) = a r`.

Now let integral b lie anywhere in C. Express b as a nonnegative rational
combination of its integral ray generators. Clear those denominators, and
then clear all vertex denominators of the finitely many ray polytopes. The
Minkowski identities above make the resulting polytope a sum of lattice
polytopes. Apply degree-one additivity, then divide both dilation factors
back. LR period-one polynomiality justifies
`c1(P_(m b)) = m c1(P_b)` for the rational hive polytopes. Thus `c1(P_b)=a b`
on the entire stored closed cone, including all degenerate boundary data.
No assertion that individual rational affine-face weights are constant is
used. This argument does not imply h-star nonnegativity or an integer-vertex
property for general hives.

The restricted closed-support-chamber theorem remains an available separate
route, but neither unrestricted continuity on all legal partition triples nor
an unverified type-cone/support-chamber identification is needed here.

## Exact boundary LPs, DC and legal lifting

Both functionals have exact sparse certificates
`a = G^T y + E^T z`, `y >= 0`, in all 22 boundary coordinates. The certificates
use respectively six and five nonzero inequality multipliers. The stronger
normalized actual-boundary LPs impose `sum_e ell_e(b)=1` and attain

| Mask | Minimum c1 per accounted edge length | Boundary generators |
| --- | --- | --- |
| 158621 | 5/63 | 11 |
| 580341 | 5/57 | 9 |

Exact primal minimizers and exact dual multipliers are in the verification
results. At a degenerate boundary, this normalization uses the original fan's
accounted edge lengths, which may count parallel copies. It is not silently
replaced by the degenerate polytope's own edge denominator.

DC is checked independently of legality. For the true facet set F, let L be
the support-function space cut out by every vertex's co-tight facet
dependencies, and S the image of `[N_F | D_F H]`, translations included, with
H spanning the complete mask boundary space. Containment and equal ranks
give `L=S`, of dimensions 10 and 9. Modulo four translations, the exact
deformation cones have dimensions 6 and 5 and respectively 7 and 5 rays.

Each deformation ray receives a separate exact legal-lift feasibility
certificate. Every boundary variable and every chart translation remains
free, subject to the complete mask equations and legal partition inequalities.
All original rows are checked at every shape vertex, including zero-normal
rows. The resulting whole polytopes equal the desired facet-defined shapes:
the facet rows give one inclusion and feasibility of every shape vertex gives
the reverse. Thus all kernel repair directions are retained. Conical
combination of the generator lifts proves legal lifting on each entire
deformation cone. These two finite DC and legal-lift conclusions do not prove
their rank-uniform conjectures.

## Claim ceiling

The deliverable is an explicit rank-uniform local closure implication realized
on two complete rank-8 mask strata, plus two exact actual-boundary c1
certificates and their separate DC/legal-lift certificates. It is not an
exclusion of every possible rank-8 realization of the adverse cone, not a
whole-stratum positivity theorem, and not rank-8 or unrestricted KTT. The
generic fan construction, exact polyhedral engines and all source premises
remain subject to the root's independent scientific review and adoption.
