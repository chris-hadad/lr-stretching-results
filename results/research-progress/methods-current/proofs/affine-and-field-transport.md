# A92 D1: complete affine alternatives and integral normal-system transport

Curated methods extract, 5 November 2026. The source mathematical conditions
and formulas below are retained. Source hashes, exact editorial ranges and
current check limits are in the supplement source map and module guide.

Scope of this supplement: the source per-chart theorem/API is retained below.
Historical population counts identify its original source domain; the complete
census and field obligations are not exported or claimed here. Only the full
mask-87 API control is selected for replay.

## Complete original and the affine alternative

Start with exactly the 1,158 A91 field charts other than mask 13637. The four Horn/empty terminals and the accepted selected family retain their existing treatment. Each chart retains its original 63 labeled physical rows, full boundary forms, zeros, integral O and C, saturated Z7 lattice with integral coordinate-selection inverse, source witness and all recorded count-symmetry preimages. The raw full source remains embedded unchanged in every result record. No boundary is made strict and no ambient chart bound is substituted for actual degree.

Write each chart slack at physical stretch as

    s_i(t b,z) = a_i z + t beta_i(b).

Let y consist of seven z coordinates followed by three blocks of six adjacent partition gaps and the last part. All gap/last-part coordinates are nonnegative; prescribed zero gaps equal zero. Trace is the equality with gap coefficient vector

    (1,2,3,4,5,6,7,-1,-2,-3,-4,-5,-6,-7,-1,-2,-3,-4,-5,-6,-7).

The exact row vector in these coordinates is (a_i, prefix(beta_i)), with a separate prefix sum on each seven-part block. Starting from the independently accepted A91 retained row set, process every nonzero retained row exactly once in increasing original row order. Every physical zero-normal row remains retained throughout.

For current row r, the first possible certificate is the exact identity

    D s_r = sum_j c_j s_j + t sum_k d_k g_k(b) + t sum_e f_e E_e(b),

where D is a positive integer, every c_j and d_k is a nonnegative integer, f_e is an arbitrary integer, and j ranges only over the other currently retained original rows. Check all 28 integer coordinates. Only then remove r. Later removals can substitute their identities into earlier ones. The strict processing order makes this an acyclic proof, composed with the already checked A91 DAG. Induction proves equality of the whole original and final polytopes at every t >= 0 in the same saturated counting lattice. Empty and boundary cases are included automatically. This is not a claim of equality of isolated supports or leading volumes.

If no implication is certified, require the other exact alternative: an integer vector y_r with

    v_r y_r < 0,
    v_j y_r >= 0 for every other then-active row j,
    every allowed gap/last-part coordinate >= 0,
    every prescribed zero gap = 0, and trace = 0.

All these tests are integer arithmetic. A floating LP status is never an alternative. An unresolved numerical proposal stops the complete result. The vector y_r violates its named original row: it is not a legal hive original and is not evaluated by an LR oracle. It proves that this row cannot be implied by the remaining inequalities on the full closed family.

## What a checked separator proves geometrically

Let w be the existing rational strict source witness in the same chart-and-gap coordinates. All retained nonzero slacks at w are positive. Let a = v_r w > 0 and b = -v_r y_r > 0. The symbolic convex combination

    p = (b w + a y_r)/(a+b)

satisfies row r at equality and all other final retained nonzero rows strictly. It preserves all closed partition conditions, trace and the prescribed equalities. Every previously removed row holds by its exact implication identity. Fix the resulting boundary coordinates. Since a_r is nonzero, a small relative open neighborhood in the row-r hyperplane has dimension six in z and satisfies all other retained nonzero rows strictly; a small displacement to the positive side of row r gives dimension seven. Zero rows impose only boundary conditions. Thus row r defines a genuine facet of the entire original at this legal rational boundary. Clearing denominators yields a legal integral boundary with the same facet geometry.

This is an existence theorem obtained from the exact alternative and the already named source witness. The construction does not export or name a new partition triple, perform a new LR call, or count a new ordinary original. It does not assert that the source witness's own fixed boundary has this facet. Distinct final rows may represent the same primitive direction; final direction deduplication retains every original row binding and positive divisor.

Consequently, if every final nonzero row has such a separator, its primitive direction is necessary somewhere in that entire closed family. A further universal deletion of that direction by stronger affine Farkas identities cannot succeed. This is an obstruction to the row-deletion mechanism at this domain, not an LR negative or a failure of an arbitrary metric/field/quotient mechanism.

## Exact complete-list equivalence under GL(7,Z)

For a complete distinct oriented primitive normal list N, viewed as an m by 7 integer row matrix of rank seven, define

    Q_N = transpose(N) N,
    P_N = N inverse(Q_N) transpose(N).

P_N is the exact rational projection onto the column space of N. It is invariant under N -> N U for every invertible rational U. Give each normal a graph vertex with diagonal entry P_ii and give every pair the exact rational edge label P_ij. A row permutation identifies these complete weighted graphs if and only if the two complete lists are related by one invertible rational matrix U. Indeed, equal projections identify the column spaces; since both normal matrices have full column rank, the change-of-basis U exists uniquely. Conversely, such a change leaves the projection unchanged. No independent normal sign or ray rescaling is allowed.

The cheap vertex invariant used before graph matching is the multiset of pairs (P_ii, sorted complete row of P). Unequal invariants soundly exclude graph isomorphism. Equal invariants do not certify an equivalence. Exact complete weighted graph matching is still required.

The construction computes an integer left inverse L_N with L_N N = I when the normal rows generate all of Z7. For an actual matched row ordering M, U = L_N M is integral. The target left inverse similarly proves U inverse integral. Both matrices and the entire row identity are checked explicitly. Thus the rational graph equivalence is exactly a GL(7,Z) equivalence when both full normal lattices have index one. A non-index-one case is not silently promoted: the executable refuses an unresolved nontrivial equality comparison and would need a separately priced complete lattice-isomorphism branch. Same-size distinct GL classes cannot have signed-permutation containment, because an injection between equal finite lists is a bijection.

A displayed map uses the row convention

    n_source U = n_target,
    z_source = U z_target.

The two complete hive families are not claimed to be affine-isomorphic. The map relates their complete normal-field obligations only. Every original boundary form, label, zero and physical preimage stays attached to its own chart.

## Metric, lattice and full shared-field transport

Choose the target chart metric G_target = I. Use

    G_source = inverse(transpose(U)) G_target inverse(U).

Then U is an isometry from target primal coordinates to source primal coordinates. Its two integral lattice inclusions preserve the entire counting lattice, and the row identity preserves full normal-image lattices. All proper faces, residues, numerator points and homogeneous transverse scalar data are transported together. A Gram matrix or lattice index alone is not used as a scalar-equality witness.

For a source support J, use its entire saturated kernel basis K_source, and the entire saturated target basis K_target for the mapped support. There is a unimodular integral basis change T_J satisfying

    K_target = inverse(U) K_source T_J.

Both lattice inclusions are required. The full restricted covectors satisfy u_target = transpose(T_J) u_source after primitive division because an integral unimodular matrix and its inverse preserve the gcd of every coordinate. Set h_source = T_J h_target. This preserves every correction pairing. One vector remains shared across all incident tuples; no tuple-specific fitting is introduced.

If a whole mapped source list is contained in a target list, restrict the target field to the source supports. Each source q-tuple uses exactly its q codimension-one supports, so no term of a used target inequality is lost. A field on a smaller list is never extended by zero to a larger list. The accepted complete normal-cycle argument then cancels the transported corrections inside the same coefficient of the same original. The c5 short-normal payment can use the original standard metric separately; a coefficient need not share a metric with the q3 through q6 field payments.

A GL equality map followed by literal containment is already a complete witnessed cover map. General GL containment is strictly stronger and is not decided by complete-list equality. A different representative coordinate choice can expose additional containments; a failure of the selected representative's literal check proves no arbitrary-GL noncontainment theorem.
