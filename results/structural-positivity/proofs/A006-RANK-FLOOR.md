# Rank-floor-preserving normal compression

Root derivation during Astra006, 13 September 2026. This strengthens the
organization of the Pro027/Pro029 finite-horizon argument. It preserves the
original source proofs, numerical certificates and exception census.

## Why the quantitative argument needs this step

The accepted predecessor aggregate at
`sessions/FRONTIER-026-027/science/F2627-NORMAL-AGGREGATE-002/result.json`
records a positive minimum `11/628992` on the rank-five B control. This is
smaller than both `1/3000` and `102306547/304687500000`. Excluding only the
132 negative rank-five configurations does not by itself establish the
asserted uniform lower bound after compression to rank five. No numerical
disagreement is asserted: the complete rank-six-through-twelve B minima and
the new B13/B14 minima are all the latter epsilon. The missing quantitative
step can be supplied without another rank-five exception enumeration.

## General geometric lemma

Let an original full-rhombus configuration occur at rank n>=n0. Suppose its
three nonnegative full-boundary gaps are g_1,g_2,g_3, its triangular span is r,
and a boundary rule is preserved when every gap is replaced by min(g_i,c).
Here c>=1; the rule may use all vertex distances below c, along with directed
relative geometry. The usual compressed rank is

    n' = r + sum_i min(g_i,c).

If n'>=n0, keep it. If n'<n0, then n>n', so at least one gap was shortened.
That compressed gap is exactly c. Increase that gap by n0-n', obtaining
rank n0. A gap moving from c to a larger value changes no boundary layer
whose distance is smaller than c. It changes no directed relative geometry.
The original interior normal matrix is therefore preserved up to coordinate
translation, permutation and unused zero columns, exactly as in the original
compression proof. The full saturated normal and dual quotient lattices,
metric, matching template flags, ambient dot products and primitive index
ratios are preserved.

Consequently, if r<=R, every configuration occurring at rank n>=n0 is
represented at some rank in

    n0 <= n'' <= max(n0,R+3c).

This is a proof for every original configuration, not an inference from the
counts of exception types. For c=2, the preserved layers are the full boundary
and first interior layer. If the changed gap is the left gap, translate all
vertices in i and increase n by the same amount; the other gaps remain fixed.
The bottom gap is analogous in j. If it is the opposite gap, increase n only.
These explicit operations preserve all three advertised flags.

## Complete codimension-four consequence

Use n0=6 and c=2. A connected four-rhombus union has span at most eight, so
every corrected connected configuration at any rank n>=6 has an identical
representative at a rank in 6 through 14. It never needs a rank-five value.
Every affected configuration, including a disconnected one, has span at
most nine and therefore an identical representative in ranks 6 through 15.

The complete accepted B6 through B12 arrays and freshly verified B13/B14
arrays have corrected minimum

    epsilon = 102306547/304687500000.

The complete accepted affected C6 through C15 arrays have the same minimum.
An untouched disconnected quadruple is an orthogonal integer-lattice product
of the accepted smaller connected cones; its lower bounds are 1/288, 1/81,
1/36 and 1/16. All exceed epsilon. These three cases exhaust all independent
quadruples at every n>=6. The complete refined-normal-cycle theorem therefore
gives

    c_(D_n-4) >= epsilon sum_(all actual (D_n-4)-faces) vol_Z(F),
    D_n=(n-1)(n-2)/2.

All original whole-hive, period-one, saturated lattice, fixed-metric, compatible
refinement and hidden-stratum premises are unchanged. The coefficient and sum
are zero for empty families or smaller actual degree, and the coefficient is
strictly positive otherwise. This protects an ambient index, not the top five
actual-degree coefficients of every degeneration or all ordinary coefficients.

The rank-five negative and small-positive observations remain valid diagnostics.
Their complete 192 preimage audit remains useful checked evidence, but this
proof no longer needs exception-by-exception nonliftability. The quantitative
rank-floor lemma supplies the stronger transfer directly. This is a root repair
and simplification, not a claim that Pro029 performed an additional computation.

## Next-layer use

The same lemma applies to a future first-layer-sensitive quintuple rule: any
connected five-rhombus configuration at rank at least six has a representative
in ranks 6 through 16. It supplies neither a new rule nor any local quintuple
value. The affected-disconnected upper horizon still needs the actual new
template support bound. No codimension-five sign theorem follows here.
