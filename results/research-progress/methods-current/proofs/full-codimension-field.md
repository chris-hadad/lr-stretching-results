# Every complete full-codimension normal system has a strict rational field

Curated methods extract, 5 November 2026. The source mathematical conditions
and formulas below are retained. Source hashes, exact editorial ranges and
current check limits are in the supplement source map and module guide.

## Exact statement

Let L = Z^d with one rational positive-definite metric, d >= 1. Let N be any
finite list of distinct oriented primitive integral covectors. Let R be the
complete set of independent d-subsets I of N, and S the complete set of
independent (d-1)-subsets J of N. All dependent complements are retained as
part of the declared domains. For each J choose a primitive integral generator
k_J of ker(J) intersect L; this saturated kernel has rank one. For I = J + n,
put

    g_(I,J) = abs(n dot k_J) > 0,
    u_(I,J) = (n dot k_J) / g_(I,J) in {-1,1}.

Let B have rows R, columns S, entry u_(I,J) when J is a facet subset of I, and
zero otherwise. Let alpha_I be the complete homogeneous BV scalar of the
normal cone sigma_I = pos(I), with its original lattice and fixed metric.
Equivalently, it is the scalar of the polar transverse tangent cone. The same
normal/tangent convention as accepted Pro027 proof 025 is used throughout.

If R is nonempty, there exists a rational vector h indexed by ALL S such that

    beta = alpha + B h,              beta_I >= 1 / |R| > 0.       (1)

Every support has one shared h_J, with no dependence on its incident completion.
There is no bound on h. A rational beta and a finite exact linear system for h
are specified below. If R is empty, the assertion is vacuous. Repeated original
rows, labels, positive primitive divisors, zero rows and physical offsets stay
bound to the original presentation; passing to N does not delete those bindings.

## 1. Full-codimension balance gives constant complete coverage

Allow arbitrary real signed weights y_I, and assume B^T y = 0. Define, away
from all cone boundaries,

    m_y(x) = sum_(I in R) y_I 1_(x in sigma_I).

Consider the finite central hyperplane arrangement consisting of span(J) for
every J in S. Every facet of every sigma_I lies in this arrangement. Thus m_y
is constant on each full-dimensional arrangement chamber.

At a generic point x of one arrangement wall H, excluding all other distinct
hyperplanes and all proper faces of facet cones inside H, a summand can jump
only through a facet pos(J) with span(J) = H and x in relint(pos(J)). Orient
crossing H using the chosen k_J. A completion n lies on its positive side
exactly when n dot k_J > 0. The jump contributed by all cones incident to this
literal support J is therefore

    sum_(I contains J) y_I sign(n_(I minus J) dot k_J)
       = (B^T y)_J = 0.                                      (2)

This is exactly where the saturated quotient and its primitive divisor are
essential: in rank one the primitive quotient coordinate is +/-1, regardless
of abs(n dot k_J). Using the unnormalized integer would not give this jump.
If several different supports lie in H and their facet cones overlap at x,
each contributes its own zero in (2); no disjointness is assumed. A cone whose
interior crosses H contributes zero jump, as required. Multiple walls meet
only on the excluded lower-dimensional set.

The adjacency graph of full-dimensional chambers of a finite real hyperplane
arrangement is connected: a generic polygonal path between two chamber points
crosses finitely many walls at such generic points. Consequently

    m_y(x) = c(y) for every x outside the arrangement.         (3)

This proves more than a statement about positive weights or a single fan.
It covers arbitrary signed balanced weights on the complete tuple complex,
including overlapping cones and every coplanar support.

## 2. The complete BV pairing is the same constant

Use the common rational fan refinement of all sigma_I given by the hyperplane
arrangement. Because R is nonempty, the arrangement contains the d independent
facet hyperplanes of one full-dimensional simplicial cone, so its chambers
are pointed. If necessary, subdivide chambers rationally into pointed simplicial
cones. This is an analytic common refinement, not a replacement of N in B or
an assertion that new rays are original hive normals.

The accepted BV dual-solid valuation convention adds alpha over all
full-dimensional cells of a normal-cone subdivision. Lower-dimensional normal
cells have polar cones containing a line and have zero ambient dual-solid value.
Thus no wall, intersection or lower-dimensional overlap term is discarded from
an ordinary primal-cone inclusion-exclusion formula: the dual-solid formula is
the specific analytic identity being used.

Applying that identity to every sigma_I and collecting the common full cells C,
equation (3) gives

    sum_I y_I alpha_I
      = sum_C alpha(C) sum_(I: C subset sigma_I) y_I
      = c(y) sum_C alpha(C)
      = c(y) alpha(L*_R)
      = c(y).                                                (4)

The last value is explicit. The polar of the whole normal space L*_R is the
zero cone. Its lattice is the rank-zero lattice, its BV recurrence has the
terminal value mu({0}) = 1, and hence alpha(L*_R) = 1. This uses the same
dual-solid and ambient/subspace conventions as accepted proof 025; it does not
insert c0 = 1 as an unexplained local-field premise.

## 3. A positive rational target and one shared rational field

For each I in R choose one rational point p_I in int(sigma_I) that lies on none
of the arrangement hyperplanes. Such a point exists: a nonempty rational open
cone cannot be covered by finitely many proper rational hyperplanes. There are
exactly |R| choices, one per literal independent tuple. Set

    beta_K = (1 / |R|) sum_(I in R) 1_(p_I in sigma_K).        (5)

Membership is exact rational linear algebra: for the invertible matrix with
columns the members of K, all coordinates of its inverse applied to p_I must
be positive. Therefore beta is rational, and beta_K >= 1 / |R| because p_K is
one of the chosen points. Every tuple, including every raw positive tuple,
receives a target value.

For every y in ker(B^T), equations (3)-(5) imply

    y^T beta = (1 / |R|) sum_I m_y(p_I) = c(y) = y^T alpha.

Finite-dimensional linear algebra gives

    beta - alpha in (ker(B^T))^perp = im(B).                  (6)

All entries of B, beta and alpha are rational. The rationality of alpha uses
the fixed rational metric and the full rational lattice BV recurrence.
Gaussian elimination over Q on B h = beta - alpha therefore produces a
rational h: consistency over R for a rational linear system is equivalent to
consistency over Q. This proves (1), with exactly one h_J for each support.

The construction is finite and exact but is not claimed computationally cheap.
Choosing all p_I and solving (6) naively can be large. For an existence-based
product theorem, no numerical full-codimension block solve is needed: the
universal existence statement discharges that terminal.

## 4. Exact dual consequence and its scope

For every y >= 0 with sum_I y_I = 1 and B^T y = 0,

    alpha^T y = beta^T y >= 1 / |R| > 0.                     (7)

Thus a complete full-codimension system cannot have a nonpositive balanced dual.
This is a theorem about the complete primitive-incidence matrix B. It is not
true merely because one chosen complete fan has total local value one. The
overlap and jump arguments establish it for every balanced tuple weight.

In dimensions q < d, the support quotient has rank d-q+1 > 1. The weighted
q-cones are no longer full-dimensional coverage cells. The wall-jump proof,
the value alpha(L*_R) = 1, and (6) do not extend by relabeling dimensions.
In particular this theorem does not close the connected d=7, q=6 systems.

## 5. A limited support-local existence corollary

Fix d=q, the standard Euclidean metric, and a finite normal universe invariant
under all signed coordinate permutations. More generally the metric may be any
rational metric invariant under the chosen finite group. Average the full field
from (1) over that group. In ambient
form write H_J = h_J k_J; its incident correction is

    (H_J dot n) / abs(k_J dot n).

Integral orthogonal maps preserve saturated kernels and the displayed divisor.
The averaged field stays rational and tangent, remains strictly positive on
every complete row, and is equivariant under row reorderings and all the admitted
signed coordinate maps, including stabilizers. If coordinate r does not occur
in J, its sign flip fixes J pointwise. Equivariance forces (H_J)_r = 0. Therefore
the averaged field is automatically supported on the coordinate union of J.

For example, take the finite universe of primitive integer vectors of squared
norm at most six and at most four nonzero coordinates in Z^q. It contains every
signed-coordinate transform of a
mass-at-most-two-in-each-sign primitive chart normal. This corollary proves a
support-local rule on that full-codimension finite universe, without asserting
that every vector or tuple is a realizable hive pattern. A positive certificate
on a superset would be sufficient after the exact inclusion and whole-chart
interface; the theorem alone does not cover tuples whose active coordinate
union has dimension greater than q.

In particular an attempted adverse q-tuple entirely supported in q coordinates
cannot simultaneously have all of its support corrections forced to zero by
the admitted stabilizers. A search for that specific obstruction in three
coordinates at q=3 is mathematically futile. Any actual obstruction to the
proposed support-local rule must use a larger active coordinate union, additional
cross-pattern constraints, or a different explicitly declared template.
