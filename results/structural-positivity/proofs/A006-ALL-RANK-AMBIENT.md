# All-rank ambient codimension-four compensation for entire LR polynomials

Current exposition of the accepted all-n result, with the quantitative rank-floor repair integrated. The original source version and its correction retain separate provenance.

## 1. Whole-LR statement

Let n>=6 and put

    D_n=(n-1)(n-2)/2,     k=D_n-4,
    epsilon_*=102306547/304687500000 >1/3000.

For balanced nonnegative integral partitions lambda,mu,nu of maximum trimmed length at most n, with lambda OUTER, let H_b be the ENTIRE conventional hive in its original D_n interior coordinates and let

    P_b(t)=c^(t lambda)_(t mu,t nu)=sum_j c_j(b)t^j.

Then

    c_k(b) >= epsilon_* sum_(ALL actual k-faces F of H_b) vol_Z(F).       (1)

Here vol_Z gives a fundamental parallelepiped of the actual saturated face lattice volume one. It is not multiplied by k!. The same statement with 1/3000 in place of epsilon_* follows. If the positive-stretch family is empty, its polynomial and the face sum are zero. If the nonempty hive has actual degree below k, both sides are zero. Otherwise the coefficient is strictly positive. There is no area bound, full-dimension assumption, codegree assumption, reflection condition or coordinate-identification restriction.

In particular, the new indices are c62 at rank13 and c74 at rank14. The argument proves (1) for EVERY n>=6, not merely those two ranks. Combining it with the accepted ambient top-four protection yields nonnegativity of the five AMBIENT highest coefficients c_(D_n-4),...,c_(D_n) at every such n. A coefficient in this range is strictly positive when the nonempty actual degree reaches its index. This is not protection of the five ACTUAL-degree highest coefficients of every lower-dimensional hive. For example, an actual degree-twenty rank13 hive has c62=0; this theorem does not by that fact decide its c16.

## 2. Preserve the full correction rule

Use all original hive normals N_n and the same 399 boundary-tagged templates from accepted proof 038. For each matching independent triple J, let v_J be its supplied support-local vector; all unmatched triples have vector zero. For I=J union{a}, use the primitive quotient divisor

    g_J(a)=index(I)/index(J)

and the correction (v_J dot a)/g_J(a). It is evaluated in the full saturated quotient, not on an unnormalized ambient row. Sum EVERY selected facet contribution, including changes to initially positive cones. Let alpha_I be the complete transverse BV constant and alpha'_I its fully corrected value.

The accepted gate A gives raw connected minima 1/2,1/9,1/144 for q=1,2,3 at all ranks, by full-rhombus compression to ranks at most5,7,9. If an independent quadruple is coordinate-disconnected and untouched, its orthogonal coordinate-lattice components give products at least

    1/288, 1/81, 1/36, 1/16

for partitions 3+1,2+2,2+1+1,1+1+1+1. All exceed epsilon_*. This uses an actual orthogonal integer-lattice direct sum. A disconnected Gram graph alone is not used.

The accepted gate C covers every quadruple with at least one nonzero individual correction at every rank. Such a configuration has full-rhombus triangular span at most nine and can be compressed, retaining all boundary and first-interior-layer flags, to rank at most 15. Its complete corrected value is at least epsilon_*. A change that cancels with another change does not remove a cone from C. The Unit12 independent extension/primitive-index checks at 13 and 14 additionally reproduce all 5,808 affected quadruples per rank, but do not replace the source's universal C proof or numerical prerequisites.

For connected quadruples, the complete corrected configuration can be compressed by capping the three FULL-rhombus boundary gaps at TWO. Its span is at most eight, so the target rank is at most14. Every template flag, dot product, saturated index and primitive quotient factor survives. The accepted B gates cover ranks6 through 12, and Unit12 proof 001 covers 13 and 14 with corrected minimum epsilon_*.

### Preserve the rank floor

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


For connected quadruples use n0=6, c=2 and R=8, hence ranks 6 through 14. For affected quadruples R=9, hence ranks 6 through 15. This avoids both the negative and the smaller positive rank-five constants. The old rank-five exception check is retained as a diagnostic, but is not the quantitative transfer proof.

These alternatives exhaust every independent quadruple at every n>=6. Therefore

    alpha'_I >= epsilon_* >0                                            (2)

holds for all of them. The equality of a finite minimum with epsilon_* is a property of this local rule and its certified rosters, not a claim that the numerical constant is sharp among WHOLE LR coefficients or every possible correction rule.

## 3. The entire coefficient and actual face volumes

Apply accepted proof 025, the complete refined-normal-cycle theorem, in the original lattice L=Z^{D_n} and its one fixed coordinate metric. Its exact hypotheses include bounded rational polytopes, period-one stretching, compatible simplicial refinements and hidden affine strata. The whole LR/hive correspondence, polynomial stretching and actual degree equal to hive dimension are adopted original source premises.

For clarity, the full bridge is as follows. First clear the vertices by a common positive dilation Q. LR period collapse gives P_b(Qt), so the ordinary coefficient and every k-face volume scale by Q^k. It suffices to prove the integral case, not to assume every undilated hive vertex integral.

There is a compatible pointed simplicial refinement of the complete normal fan using the original normal rays, also when the actual hive lies in a hidden affine subspace. The source obtains it from a generic infinitesimal loosening only as a geometric fan construction: no coefficient of the perturbed polytope and no coefficient-limit argument is used. Each q=4 refined cone lying in an actual k-face normal cone receives that face's ENTIRE saturated lattice volume; all other q-cones have weight zero. Thus every actual face, and every needed top-dimensional subdivision cell, is retained.

For every refined three-cone tau the complete weighted primitive-conormal balance is

    sum_(sigma contains tau, dim sigma=4) w_sigma u_(sigma/tau)=0.

When tau is an actual (k+1)-face normal cone this is its full lattice-normalized boundary balance. Inside a subdivided k-face normal cone, equal face volumes multiply opposite primitive quotient directions. In every remaining case the weights are zero. This includes lineality and hidden strata. Restriction to the saturated tangent lattice is surjective; the gcd factor in g_J(a) is precisely what removes the would-be quotient index.

The BV dual solid valuation and local Euler–Maclaurin formula give

    c_k(P)=sum_sigma w_sigma alpha_sigma.

Adding all facet corrections changes the right side by zero, by the complete balances, so

    c_k(P)=sum_sigma w_sigma alpha'_sigma.

All weights are nonnegative and each actual k-face has at least one top-dimensional subdivision cone. Equation (2) proves (1). A nonempty polytope of actual dimension at least k has a k-face of positive actual lattice volume, giving the strictness statement. Lower actual dimension and empty families are separately zero.

These are complete face-volume identities, not an assertion that arbitrary abstract balanced weights are realizable by hives. The source analytic inputs are Berline–Vergne Proposition 13, Proposition 14, Definition 22, Corollary 23 and Theorem 26; the compatible refinement and saturated primitive balance are the accepted Pro027 proof 025. This unit does not claim to have independently reproved the full analytic theory.


## Portable evidence and inherited premises

The [63-stage verifier](../../../tooling/ambient_band/README.md) includes every required finite input. It verifies exact lattice-valued reuse and complete B13/B14 correction coverage, retaining zero events and the full untouched complement. It uses the accepted B12/C scalar values; it does not recalculate their Laurent expansions. The original [normal-cycle proof](pro027/025-COMPLETE-REFINED-NORMAL-CYCLE.md), [lattice-reuse proof](pro027/029-EXACT-LATTICE-ISOMETRIES-AND-FINITE-CERTIFICATE.md), [boundary compensation](pro027/038-INTRINSIC-BOUNDARY-PATCH-COMPENSATION.md), and [historical finite horizon](pro027/042-CODIMENSION-FOUR-THROUGH-RANK-TWELVE.md) remain separate explicit premises.
