# Entire stabilized quotients and the retained physical rows

Curated methods extract, 5 November 2026. The source mathematical conditions
and formulas below are retained. Source hashes, exact editorial ranges and
current check limits are in the supplement source map and module guide.

## Complete fixed system

Let L be an integer lattice, V=L tensor R, and A_1,...,A_m integral covectors. Use one fixed complete system H_b={x in V: A_i x+B_i b>=0 for every i}, with integral boundary map B. Assume the selected legal integral b and a give nonempty bounded H_b and Q=H_a. The original hive convention keeps lambda outer and every physical rhombus, zero and boundary condition. Put W=lin(Q-Q) and L_W=L intersect W. This sublattice is saturated. Let pi:V->V/W and Gamma=L/L_W. Select an integral q_0 in Q under the accepted LR saturation premise, and independently a rational relative-interior point q_* of Q. The latter need not be integral and is used only in real-polytope geometry. They have the same quotient class, since q_*-q_0 belongs to W.

Let J be ALL physical rows with A_i q_*+B_i a=0. A slack nonnegative on Q vanishes at a relative-interior point exactly when it vanishes on all Q. Thus J is exactly the globally tight row set, including zero normals if present. Every A_i for i in J annihilates W. Conversely if v is killed by all these rows, both q_*+epsilon v and q_*-epsilon v satisfy every remaining, strictly positive slack for sufficiently small epsilon. Hence v belongs to W and W=ker A_J.

Choose an integral lattice splitting s:Gamma->L and extend it linearly. Define the ENTIRE quotient polytope

    K_J(b)={z in Gamma_R: A_i s(z)+B_i b>=0 for EVERY i in J}.

No selected fiber, omitted row or normalized smaller-hive metric replaces this definition.

## Exact equality after a finite threshold

K_J(b) is nonempty: pi(H_b) is contained in it. Its recession cone is zero. Indeed, if v is a lift of a recession direction then A_J v>=0. For sufficiently small positive epsilon, q_*+epsilon v still satisfies every other direction inequality and thus belongs to Q. Therefore v belongs to W, so its quotient direction is zero. This argument uses every non-J positive slack, not a claim that a rank alone implies boundedness.

For i outside J put delta_i=A_i q_*+B_i a>0. Compactness of K_J(b) makes the minimum of A_i s(z)+B_i b finite. Choose a nonnegative integer S with

    S delta_i >= -min_(z in K_J(b)) (A_i s(z)+B_i b)

for every i outside J. Then s(z)+u q_* is in H_(b+u a) for every z in K_J(b) and every real u>=S. Conversely, any x in H_(b+u a) satisfies the J inequalities after quotient translation. Since pi(q_*)=pi(q_0),

    pi(H_(b+u a))-u pi(q_0)=K_J(b),       u>=S.

This is an equality of whole real polytopes, with the full quotient lattice Gamma fixed. At integer u the translation is integral in Gamma. At physical stretch t, the corresponding quotient is t K_J(b), with t times every boundary form; no rational translation is substituted for an integral one. Empty and zero-stretch conventions are inherited separately; nonemptiness of both selected directions was an explicit premise of this statement.

The accepted fixed-system Minkowski stabilization and saturated-fiber theorem may additionally supply H_(b+(S+u)a)=P_0+uQ and its leading full-fiber counting identity. The equality above identifies its entire quotient directly. It does not assert that its lower powers of u vanish or are positive. To identify another original with K_J(b), supply a lattice affine isomorphism and both complete systems' implication certificates. Inclusion, dimension, top coefficient or equal volume is insufficient.

## Primitive facet transport and a modulo-three necessary condition

Assume K_J(b) is full dimensional in Gamma_R and every nonzero original A_i is primitive. Every actual facet of this finite H-representation has a defining row i in J. The row lies in Gamma^*=L^* intersect W^perp and stays primitive there: divisibility by an integer greater than one inside Gamma^* would also divide it in L^*. Thus a lattice affine isomorphism from a target lattice polytope sends its primitive inward facet covector exactly to that physical row, with no independently chosen positive rescaling.

For a conventional hive in its complete interior-height lattice, every original nonzero rhombus row has coefficients in {-1,0,1}: the four physical corners are distinct, and deleting prescribed boundary coordinates does not merge interior coordinates. Distinct such rows cannot be congruent modulo 3. Consequently every full-dimensional entire saturated stabilized quotient K_J(b) identified by the tight-row theorem above has distinct primitive facet normals in distinct classes modulo 3, after any unimodular integral lattice coordinate change. This claim uses the legal whole-direction premises and the resulting tight-row H-representation; an arbitrary saturated projection is not covered. In dimension seven, the proposed rank-seven direction threshold r>=8 forces r=8 and a full seven-dimensional quotient, so this necessary condition applies to every legal direction and base, not only a selected panel. More generally it applies whenever the target fills the complete saturated quotient space; no statement is made after another restriction to a proper affine subspace.

This obstructs literal integral affine quotient realization only. An unrelated polytope with the same Ehrhart polynomial, a complete non-affine counting identity, and count-preserving tensor symmetries that are not lattice affine maps remain possible routes.
