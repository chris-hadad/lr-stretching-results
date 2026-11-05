# Hive identification as a one-rhombus pairing problem

Root derivation, 31 October 2026; curated with portable exact controls on 5 November.
This proves a rank-uniform equivalence and a complete certificate test. It does
not prove IC, intrinsic top-coefficient positivity at all ranks, or unrestricted
KTT. The finite check uses six fixed Horn-strict controls and one Horn-tight
control, not a census.

## 1. Complete object and hypotheses

Let H(b) be a nonempty hive fibre of any rank, with integral partition boundary
b=(lambda,mu,nu), lambda outer, and the complete original rhombus inequalities

    A x + B b >= 0.

Fix the usual integer hive-coordinate lattice. Boundary coordinates are fixed;
their homogeneous motions are zero. Let I be exactly the rhombi vanishing on
every point of H(b), and let W=ker(A_I). A relative-interior point of the fibre
has exactly I tight. Thus aff(H(b))=x0+W, and W is its full tangent space.
Removing a zero row, a dependent row or a boundary coordinate before identifying
I is not permitted in the certificates below.

For rational data, I can be certified by a rational x0 with precisely I tight
and a vector y strictly positive on I such that

    y A_I = 0,     sum_(i in I) y_i (B b)_i = 0.

Every feasible slack is nonnegative, so the positive combination forces all I
to zero. The strict relative-interior point proves there are no additional
implicit rows. These two checks establish the actual dimension; no polynomial
fit or dimension guess is involved.

IC asks for a partition of the interior coordinates into a grounded class and
independent free classes, so that each coordinate equals a boundary-dependent
constant or one selected free coordinate plus such a constant, in the complete
saturated affine lattice. In homogeneous terms, W must be spanned by disjoint
0/1 class indicators. Horn-strict means strict on every proper multiplicity-one
essential Horn facet; partition ties are allowed. The equivalence below holds
for every nonempty fibre; Horn strictness enters only the unproved final lemma.

## 2. A finite-dimensional algebra characterization

For a real linear subspace W of R^m, the following are equivalent:

1. W is spanned by disjoint nonempty coordinate-class indicators, with all
   other coordinates identically zero.
2. W is closed under coordinatewise multiplication.
3. W is closed under coordinatewise squaring.

The forward implication is immediate from disjoint indicators. Squaring implies
multiplication by polarization: 2uv=(u+v)^2-u^2-v^2, coordinatewise.

For the converse, regard each coordinate as a linear functional on W. Ground
the zero functionals and group identical nonzero functionals into classes. Take
u in W whose distinct nonzero class values alpha_C are all different and
nonzero. Such u exists: the finitely many forbidden equalities are proper
linear hyperplanes, which cannot cover W. For each class C, choose a polynomial

    p_C(t) = (t/alpha_C) product_(D != C) (t-alpha_D)/(alpha_C-alpha_D).

Its constant term is zero. Closure under products and linear combinations puts
p_C(u) in W. It is exactly the indicator of C. Every vector of W is constant
on these classes and zero on the ground, so these indicators span W. This also
covers W=0, with no free classes. For rational W, u and all p_C can be rational.

This is a direct proof of the familiar finite function-algebra principle; no
claim of worldwide novelty is made for that algebraic fact.

## 3. The obstruction is one original rhombus

Write the four vertices of an original rhombus as a,b on its positive diagonal
and c,d on its negative diagonal. A motion u in W obeys

    u_a + u_b = u_c + u_d

on every forced rhombus, including zero boundary motions. Direct expansion gives

    u_a^2 + u_b^2 - u_c^2 - u_d^2
       = 2 (u_a-u_c)(u_a-u_d).                  (1)

Consequently square closure is equivalent to the following pairing property:
for EACH forced original rhombus, either

    u_a=u_c and u_b=u_d for EVERY u in W,

or

    u_a=u_d and u_b=u_c for EVERY u in W.       (2)

To see that one fixed pairing must hold, (1) says W is contained in the union
of the two hyperplanes u_a=u_c and u_a=u_d. If neither hyperplane contains W,
choose one vector violating the first and one violating the second. Either one
already violates both, or their sum does. This contradicts the vanishing
product. The other equality in each pairing follows from the forced row.
Conversely either fixed pairing makes (1) zero, so all squares remain in W.

Thus a non-identification tangent space has a certificate consisting of ONE
forced original rhombus and ONE rational tangent motion u satisfying

    (u_a-u_c)(u_a-u_d) != 0.                    (3)

This is minimal in the local carrier sense: one defining rhombus already
certifies failure. It is not a claim of a minimum possible rank or boundary
size for an IC counterexample.

If K is any rational basis matrix for W, a complete exact test is

    T_r = K^T diag(A_r) K = 0   for every r in I.             (4)

A nonzero diagonal entry yields a basis-column witness. If only an off-diagonal
entry is nonzero, the sum of the two corresponding columns yields a witness.
No random search for the motion is necessary. The test is independent of which
basis of W was chosen.

The motion is physically meaningful. At a certified relative-interior hive x0,
set epsilon to the minimum of 1 and slack_i/(2|A_i u|) over nonzero A_i u.
Every such row is outside I and has positive slack. Then x0 +/- epsilon u are
both complete feasible hives with the SAME boundary, while u squared fails
the forced rhombus. A failure of IC is not an ordinary coefficient negative.

## 4. Saturation and the affine offset

Let C have the disjoint class indicators as columns and Q select one coordinate
from each class. Then Q C=Id, and

    W intersect Z^m = C Z^d.

Indeed, any integral motion in W has integer selected coordinates, and C Q u=u.
This proves the full motion lattice, rather than only a rational vector-space
basis or a finite-index sublattice. For an integral feasible LR boundary, the
type-A saturation theorem supplies an integral hive x*. The affine chart
x=x*+Cz therefore gives the complete integral affine lattice. Equivalently,
subtract the selected coordinates from x* in each free class and leave grounded
coordinates unchanged; this gives an integral offset with selected slots zero.
The coordinate differences are constant over the fibre and boundary-dependent.

This use of type-A saturation is explicit. The abstract algebra equivalence
does not itself prove an affine lattice point exists. Empty fibres have the
zero counting polynomial and no relative-interior certificate; they are outside
IC's nonempty statement. Point fibres have W=0 and an integral constant chart.
Ranks with no interior coordinates are covered by that convention. Boundary
ties, zero parts and duplicate or zero rhombus rows remain in the full system.

## 5. Sound local propagation, and what it does not prove

One inexpensive sufficient operation begins with every boundary motion grounded.
For each forced row, collect its coefficients by current coordinate class. A
one-class residual forces that class to ground; a two-class residual with
opposite equal coefficients identifies the two classes. Iterate, recording the
original row and the exact quotient relation for every merge. Every merge is
a consequence of a forced equation, so the resulting class space contains W.
If its dimension equals m-rank(A_I), equality follows and the indicator chart
is complete and saturated.

This operation is sound at every rank. Its completeness on every Horn-strict
fibre is not proved. Nor is its failure alone a counterexample to IC: global
linear combinations could identify classes that this local operation misses.
The invariant test (4), with the complete equality kernel, decides that issue.

The precise remaining lemma is:

> At every Horn-strict nonempty hive boundary, each rhombus forced flat on the
> whole fibre has one of the two fixed motion pairings (2).

Equivalently, any unpaired forced rhombus must imply some proper
multiplicity-one Horn equality of the boundary. This is the missing
honeycomb/puzzle step. A claim only that a degenerate vertex has a
one-dimensional motion space is insufficient unless its direction is one of
the two required pairings. A one-dimensional non-axis line can violate (1).
The original E7 discussion is retained as SOURCE motivation, not a proof of
this sharper statement.

KTW, *The honeycomb model of GL(n) tensor products II*, Theorems 3--5 and its
section 6 facet formulation, provide the classical Horn/puzzle setting. Their
generic largest-lift statements on regular facets do not, without another
argument, prove (2) at arbitrary Horn-strict boundaries with partition ties.
Primary text: https://arxiv.org/abs/math/0107011.

## 6. Portable complete controls

Run `python3 -B results/hive-identification/reproduce.py` from the repository root. Python 3.11 and its standard library suffice. The checker independently regenerates every geometric rhombus, boundary constant, rank, kernel product, pairing merge and saturated selector for six fixed rank-eight fibres and one Horn-tight control. It checks the complete supplied 8,752-row Horn data, including all 8,499 multiplicity-one inequalities. Roster completeness is an accepted historical premise, not a new enumeration by this command. Twelve altered inputs must be refused by the actual checker.

The six positive controls have actual dimension four and pass identification. The seventh has the same dimension, but row 19 has motion values (0,0,1,-1), square residual -2 and two complete feasible endpoints at epsilon=1/2. It is Horn-tight, so it illustrates the need for the Horn hypothesis rather than refuting uniform Horn-strict IC. The designated facet's seven-cell Grassmannian LR multiplicity is independently counted as one. No whole stretching polynomial or sign is inferred for that large boundary.

All complete mathematical data and public hashes are in `data/` and SOURCE-MAP.json. No producer/provider program is imported. The finite function-algebra principle is classical; no worldwide novelty is asserted. This is a structural reduction and a reproducible test, not a new whole-rank positivity announcement.
