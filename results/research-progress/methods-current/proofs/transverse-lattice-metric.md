# Complete transverse-lattice invariance of the homogeneous scalar

Status: ROOT_DERIVATION_PENDING_INDEPENDENT_SCIENTIFIC_GATE.
This is a mathematical lemma and a finite verification contract. It is not a
receipt for any scalar, field, LR coefficient, or global atlas calculation.
The mathematical statement below allows arbitrary ambient dimension; A88's
implemented and tested numerical contract remains six coordinates and q3/q4/q5.

## Statement

Let U be an independent q-by-m integer matrix whose rows are primitive inward
normals, and equip R^m with its standard Euclidean metric and counting lattice
Z^m. Write K_U = ker(U), G_U = U U^T, and L_U = U Z^m. The homogeneous transverse
tangent cone defined by Ux >= 0, with its projected counting lattice and induced
metric, is isometric as a lattice cone to

    (R^q_{>=0}, L_U, G_U^{-1}).

For another independent q-by-n integer matrix V, suppose one permutation matrix
P satisfies both

    G_V = P G_U P^T,                 L_V = P L_U.             (1)

Then the complete homogeneous BV local scalars of U and V are equal. Every
face, its counting lattice, every transverse quotient, and the full finite
Laurent recurrence are transported by that same isometry. No integral orthogonal
extension between the ambient spaces is required.

The statement concerns a cone with apex zero. A translated affine cone also
requires transport of its apex class or lattice coset. No translated-residue
claim is supplied here. Each normal is oriented; arbitrary independent sign
changes of its rows are not permitted.

## The quotient and its metric

The lattice K_U cap Z^m is saturated: if a positive integer multiple of z lies
in K_U, then U z = 0. Thus the quotient Z^m/(K_U cap Z^m) is free. The map x -> Ux
induces an isomorphism from that quotient onto the complete image lattice L_U.
This is an equality of lattices, not an equality merely of covolumes.

Represent the quotient orthogonally by S_U = K_U^perp. Its lattice is the
orthogonal projection pi_U Z^m, where

    pi_U = U^T G_U^{-1} U.

For y in R^q the inverse representative is x = U^T G_U^{-1} y, so

    <x_1,x_2> = y_1^T G_U^{-1} y_2.

The inequalities Ux >= 0 become y >= 0. Consequently (1) makes y_V = P y_U
an isometry carrying the whole cone and its whole lattice bijectively. This
also explains why the saturated ambient normal-plane lattice must not be
substituted for the projected primal counting lattice.

## All faces and all nested quotients

An orthant face F_A allows nonzero coordinates only in A. Its lattice is
L_U cap span(F_A), which is saturated in L_U. With B the complement of A,
coordinate deletion gives the exact quotient lattice

    L_U/(L_U cap span(F_A)) = p_B(L_U) = U_B Z^m.

The same P transports every face and commutes with each such deletion through
the induced permutation on B. It therefore transports every nested face flag.
There is no independently selected permutation for a subface.

Writing M = G_U^{-1} in A,B blocks, the quotient metric is the Schur complement

    M_BB - M_BA M_AA^{-1} M_AB = (G_U[B,B])^{-1}.

This is exactly the metric obtained by projecting perpendicular to that face.
The empty face recovers the full cone and the full face has zero-dimensional
terminal value one. Primitive positive rays, all face indices, saturated
normalized measures and the lattice points in every half-open fundamental
parallelepiped are preserved by the lattice isometry.

Transport a covector by xi_U = P^T xi_V. Exponential numerators and denominator
factors then agree term by term. Orthogonal projection commutes with an
isometry, so the projected covectors and all proper-face subtraction terms
agree as well. Induction through the entire face recurrence identifies the
Laurent series, its cancelled poles, and its constant local scalar. Generic
covectors chosen independently by two implementations need not yield identical
intermediate jets; their invariant constant agrees. Equality of raw trace
bytes is required only for controls using the same prescribed construction.

The argument uses the lattice-isometry equivariance and complete recurrence
conventions already present in accepted Pro027 proof 029 and the accepted scalar
proof. The extension from an ambient signed isometry to a complete transverse
lattice isometry is derived here; it is not attributed to proof 029 as an
already accepted higher-index implementation rule.

## A small exact certificate for the full lattice condition

Let H_V be a square integer basis matrix for V Z^n. Its basis claim can be
verified independently by requiring

    H_V^{-1} V is integral,
    abs(det H_V) = gcd(all q-by-q minors of V) > 0.           (2)

Containment follows from the first identity; equality of indices in Z^q gives
lattice equality. A column-HNF basis with positive diagonal and the stated
residue convention is convenient, but canonical minimality is unnecessary.
Every maximal minor belongs in the gcd.

For an occurrence U, verify one literal row permutation P, full Gram equality
from the literal matrices, and

    H_V^{-1} P U is integral,
    gcd(all q-by-q minors of U) = abs(det H_V).              (3)

Again, containment plus equal index proves P U Z^m = H_V Z^q = V Z^n. Thus
(2)-(3) prove the complete hypothesis (1) without storing a second HNF matrix
for every occurrence. They do not replace either lattice with its index.
For upper-triangular H_V, exact integer back-substitution with a zero remainder
at every division proves the same integrality as rational matrix inversion.
If the complete H_V is the identity, integrality follows from the already
verified integer literal columns; all source and maximal-minor checks remain.

The accepted equal-Gram/equal-index unequal-scalar falsifier must fail (3) for
every Gram-compatible permutation. A test based only on Gram and index is
inadmissible even if it passes all index-one controls.

## A88 finite coverage and separation of uses

Every q3/q4/q5 independent tuple in each retained complete field obligation has
one literal occurrence record, one representative, and one same-P witness.
Every dependent tuple is retained as a separate complementary record. Selection
and representatives are alpha-free. Primary evaluation uses actual original
representative matrices, never an HNF basis substituted for Euclidean normals.
Each representative needs a complete independent scalar trace, separate full
trace check and exact primary-value join. Every occurrence needs a complete
independent (2)-(3) and Gram witness check before its transported alpha is used.

This lemma transports local scalars only. A field is a simultaneous collection
of functionals on the saturated supports of one entire normal list. A88 checks
all its corrected rows in that chart's metric, including all positive, zero
and adverse terms. The separate signed normal-cover argument transports entire
fields only under one ambient integral orthogonal map and complete oriented
normal inclusion. The phrase "Any reuse" in the transfer section of
SIX-COORDINATE-REDUCTION-v1.md refers to that entire-field transfer; the present
lemma supplies the separately scoped scalar equivalence.

The complete refined-normal-cycle identity then pays corrections within the
same coefficient of the same original polynomial. No abstract balanced dual
is identified with realizable original-hive volumes, and no scalar equivalence
licenses merging originals or dropping physical boundaries, labels or rows.

## Source bindings and acceptance boundary

The accepted dependency bytes are pinned in
bootstrap/SOURCE-AUTHENTICATION-v1.json: Pro027 proofs 025, 028 and 029;
code/rank6_certificates/PROOF.md; and the local R3 trace helper. The staged
independent-fast/QUOTIENT-LATTICE-AND-PORT-PROPOSAL-v1.md records the earlier
six-coordinate derivation and implementation proposal. This root document
separates the dimension-independent analytic lemma from the bounded A88 code.
A fresh scientific review, explicit root adoption and complete finite evidence
remain required. No novelty, formalization, public-release or external-human
verification claim is made here.
