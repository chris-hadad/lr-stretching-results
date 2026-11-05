# Complete six-coordinate field transfer through the normal cover

Status: ROOT_DERIVATION_PENDING_INDEPENDENT_SCIENTIFIC_GATE.
The complete geometric cover has been checked, but this document does not assert
that every retained field has passed. It states the exact implication required
when those finite certificates are available.

## Geometric input and preserved originals

The full chart check retains 1,398 selected presentations, 16,022 recorded
preimages and 88,074 original labeled rhombus rows. The 22 extra-boundary-rank
presentations take the separate closed Horn/empty terminal. The other 1,376
presentations contain 1,174 distinct literal oriented normal lists. The checked
signed cover displays 920 groups and retains 689 complete field obligations.
These are presentation and certificate counts, not a chamber or polynomial census.

The cover is pinned by
results/raw/SLR-ASTRA088-20261015-001/cover/full-001/MANIFEST-v1.json,
SHA-256 12cccdd426df5bb6977153dd19f14cbcdb400470ef4f4d889e897fd423cd5620.
Its summary SHA-256 is
2e64aac0c154ec85ee4050c6a4adb0b1e628a0a77be01e301cad1031694ab5b5.
The independently authored cover verifier checks complete source joins and every
displayed map; it does not need to prove that this cover has minimum size.

For every surviving source chart S there is one retained chart R, one signed
permutation U of the six ambient coordinates, and an injection sigma of its
complete primitive normal list such that

    U n_i = n^R_{sigma(i)}          for every source normal i.       (1)

The same U applies to the whole oriented list. It is integral, orthogonal and
unimodular. No independent sign choice is made for individual normals. Every
original zero row, repeated direction, positive primitive divisor, label,
boundary form and physical preimage remains bound in the original chart.
This does not assert that the two original hive fibers or their affine boundary
families are isomorphic. Only their complete relaxed normal-field obligations
are related by (1).

## Saturated supports and the pulled-back field

Fix q in {3,4,5}. A source support J has q-1 independent normals. Let K_J be the
six-by-(7-q) integer matrix whose columns are the selected saturated basis of

    {z in Z^6 : n_j^T z = 0 for every j in J}.

The retained support J* = sigma(J) has a corresponding saturated basis K*.
Equation (1) maps the entire source kernel lattice bijectively onto the retained
kernel lattice. Therefore there is an integral unimodular matrix T_J with

    K* = U K_J T_J.                                               (2)

This is an equality of saturated lattice bases, not a rational-span comparison.
Its inverse is also integral. For i outside J such that I = J union {i} is
independent, the raw quotient covector satisfies

    (K*)^T n^R_{sigma(i)} = T_J^T K_J^T n_i.

A unimodular integral matrix preserves the positive gcd of all coordinates:
each vector is an integral linear combination of the other through the inverse.
Consequently their primitive quotient covectors satisfy

    u^R_{I*,J*} = T_J^T u^S_{I,J}.                               (3)

If h^R_{J*} is the functional in the retained complete field, set

    h^S_J = T_J h^R_{J*}.

Then (h^S_J)^T u^S_{I,J} = (h^R_{J*})^T u^R_{I*,J*}. One h^S_J is shared by
every incident source tuple; no tuple receives a separately fitted correction.
Ambient U also preserves the standard metric and the entire projected counting
lattice, so the homogeneous local scalars of I and I* are equal. This use needs
only the accepted ambient integral-orthogonal invariance; the separately proved
transverse scalar equivalence is not needed to justify whole-field transport.

Thus every corrected source row is exactly its retained corrected row:

    alpha^S_I + sum_(J facet of I) (h^S_J)^T u^S_{I,J}
      = alpha^R_{I*} + sum_(J* facet of I*) (h^R_{J*})^T u^R_{I*,J*}.

Strict positivity on the retained full list proves strict positivity on the
source full list. The retained list may contain additional normals, but a row
for I* involves precisely its q supports obtained by removing one member.
Restricting to the source list therefore removes no term of a retained row that
is being used. Extending a field by zero to a larger list has no such guarantee
and is not an allowed converse.

## Application to each whole original

A source presentation uses its saturated chart h = O b + C z. The standard
metric on z is legitimate: it has a rational positive-definite extension to
the original coordinate space, as recorded and checked by the chart field
contract. A single compatible metric is used throughout that presentation's
scalar, support and correction identities. Different presentations need not
share one metric or conventional-hive coordinate realization.

For each actual six-dimensional original in the chart, the complete refined
normal-cycle theorem expresses c_(6-q) using its nonnegative saturated face
volumes and all required normal refinements. At each support the primitive
balance identity makes the total correction vanish. Hence the corrected field
pays exactly c3, c2 and c1 for q3, q4 and q5, respectively, within that same
original and coefficient. Positive, zero and adverse uncorrected rows all remain
in the simultaneous system. Abstract balancing data are not asserted to be
realizable original face volumes.

The scalar compression used to evaluate these rows has its separate complete
Gram/image-lattice witness and independent replay obligations. It does not
transport field vectors between unmatched charts. Closed Horn/empty cases,
lower-dimensional boundaries, c4 from short normals, intrinsic c5/c6 and c0
are handled in SIX-COORDINATE-REDUCTION-v1.md and its accepted dependencies.

## Required finite conclusion

Every one of the 689 retained obligations must have a complete independent
q3/q4/q5 domain, exact occurrence-scalar join and strict rational field. A failed
or unresolved obligation is retained; neither a successful subcover nor the
hard calibration completes this premise. A balanced exact dual may instead
obstruct a declared full field system, but it does not establish an LR negative
or certify the remaining fields. Root adoption awaits the complete selected
finite evidence and the fresh independent scientific gate.
