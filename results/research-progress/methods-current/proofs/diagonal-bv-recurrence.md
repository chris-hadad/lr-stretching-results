# Exact q6 scalar extraction from the complete face recurrence

Curated methods extract, 5 November 2026. The source mathematical conditions
and formulas below are retained. Source hashes, exact editorial ranges and
current check limits are in the supplement source map and module guide.

## Scope and shared analytic premise

The target remains every one of the 2,737,895 full q6 Gram/image types, every 79,831,009 original independent row and all 40,177,748 support coordinates, including the existing 6,030 rational additions and their exact zero extension. Dependent complements, occurrence memberships, same-permutation transport and whole-original coefficient balance stay under their existing contracts.

A88 ACCEPTANCE.md lines 20–23 adopts SEXTIC-THEOREM-v2.md and TRANSVERSE-SCALAR-INVARIANCE-v1.md. The former explicitly identifies the BV face recurrence and normal-cycle theorem as shared analytic premises. The latter transports the complete homogeneous germ, not just a scalar, through a full counting-lattice isometry. The present calculation uses that same rational positive-definite metric, saturated quotient convention and homogeneous zero apex.

For precision, the needed analytic facts are the unique face recurrence with zero-dimensional terminal one and analyticity of its local germ at zero. These are Proposition 12, Proposition 18 and Theorem 19 of Berline–Vergne, *Local Euler-Maclaurin formula for polytopes*, [arXiv:math/0507256v3](https://arxiv.org/html/math/0507256v3). The recurrence is S = sum_F mu(transverse F) I(F); isolating the apex has a minus sign. The projected dual covectors use the same scalar product throughout nested quotients. Thus the constant Laurent coefficient along any admissible generic ray equals mu(0). These are existing shared analytic premises, not a claim of new independent proof of BV analyticity.

The new assertion is an exact algebraic extraction from that complete recurrence. It does not assume that a computed pole happened to cancel, that a panel of values agrees, or that a higher child jet equals the child's constant alpha. Its implementation and replacement evidence contract require fresh root selection and review.

## Complete geometric data

Let d=6, E={1,...,d}, and let v_i be the full linearly independent primitive tangent rays in their exact counting lattice L. For each F contained in E put q_F=d-|F|. The quotient L/(L intersect span F) is saturated, with the exact projected metric. For j outside F write the complete quotient ray as d_(F,j) u_(F,j), where d_(F,j)>0 is the gcd of every projected coordinate and u_(F,j) is primitive. Let xi_F be the projected generic covector, and set

    a_(F,j) = <u_(F,j), xi_F>,             a_(F,j) != 0.

Let P_F be every integral point in the half-open parallelepiped of the primitive rays u_(F,j), with the exact full quotient lattice. For p in P_F put b_(F,p)=<p,xi_F>. These are literal signed rational phases. No symmetry or positivity of a or b is assumed.

For F strictly contained in G put s=|G-F| and

    lambda_(F,G) = (-1)^s i_(F,G) / product_(j in G-F) a_(F,j),

where i_(F,G) is the full saturated index of the projected primitive face. The already proved index identity gives

    i_(F,G) = m(G) / (m(F) product_(j in G-F) d_(F,j)),
    m(F) = [L intersect span F : sum_(j in F) Z v_j],  m(empty)=1.

Both divisions must be checked exactly and positively; i_(F,G)=0 is an error in this independent simplicial domain, not a terminal or an omitted face. The geometric verifier retains every normal, kernel, lattice/image witness, orientation, quotient basis, primitive divisor, generic pairing and numerator point. The full-face terminal has q_E=0, S_E=mu_E=1.

These are exactly the inputs of native_scalar_index_v1.cpp lines 242–290, 295–351, 403–470 and 510–553, and native_trace_check_index_v1.cpp lines 55–81, 118–163 and 212–296. Neither scalar data nor full geometry are inferred from an equal Gram determinant or image index.

## Lemma 1: one coefficient index closes under the entire recurrence

Along t xi_F the exact generating function is

    S_F(t) = sum_(p in P_F) exp(b_(F,p) t)
             / product_(j outside F) (1-exp(a_(F,j) t)).

The complete face recurrence is

    mu_F(t) = S_F(t)
              - sum_(F strictly contained in G) lambda_(F,G) t^(-|G-F|) mu_G(t).

Nested quotient transitivity identifies the child germ in this formula with the globally indexed G quotient evaluated at xi_G. Define

    M_F(t) = t^(q_F) mu_F(t),      R_F(t) = t^(q_F) S_F(t).

Since q_G=q_F-|G-F|, multiplication by t^(q_F) gives the identity

    M_F(t) = R_F(t) - sum_(F strictly contained in G) lambda_(F,G) M_G(t).   (1)

No coefficient order is mixed. These are formal power series: R_F has no negative power because each denominator has a simple pole and there are q_F denominators; induction through (1) establishes the same property for M_F even without using analyticity of mu_F. Taking the linear map [t^d] yields

    z_E = 0                      (d>0),
    z_F = r_F - sum_(G>F) lambda_(F,G) z_G,
    r_F = [t^d] R_F(t),           z_F = [t^d] M_F(t).                      (2)

Processing larger F first is a triangular exact recurrence. It retains every G>F term, including its identity and zero terminal contribution. At the root,

    z_empty = [t^d](t^d mu_empty(t)) = [t^0] mu_empty(t) = alpha.          (3)

The last equality uses the shared analytic premise. Equations (1)–(2) do not need a new analyticity assumption. Uniqueness of the complete meromorphic recurrence and exact geometry identify the calculated series with the accepted BV germ; BV analyticity then supplies the relation to alpha.

This is visible directly in the old code: its child array position is

    k - q_F + |G-F| + q_G = k.

The old code computes k=0,...,6; the proposed scalar certificate computes k=6 only. For a q-dimensional proper quotient, z_F is its homogeneous Taylor coefficient of degree 6-q along the actual projected covector. In particular, its constant local scalar is generally the wrong replacement.

A diagnostic example is a one-dimensional primitive half-line, with pairing a. Its germ is

    1/2 - a t/12 + a^3 t^3/720 - a^5 t^5/30240 + O(t^7).

As a q=1 child of a d=6 calculation, its required z_F is -a^5/30240, not 1/2 and not zero. This tests the most tempting invalid scalar-cache shortcut.

## Lemma 2: exact sixth coefficient from four centered moments

For one positive-dimensional quotient suppress F and write q=q_F, a_1,...,a_q for its nonzero pairings. Set

    A = sum_i a_i,             z_p = b_p - A/2,
    c2 = -sum_i a_i^2/24,
    c4 =  sum_i a_i^4/2880,
    c6 = -sum_i a_i^6/181440,
    M_j = sum_(p in P_F) z_p^j,     j=0,2,4,6.

Then

    r_F = (-1)^q / product_i a_i *
          [ M6/720 + c2 M4/24
            + (c2^2/4 + c4/2) M2
            + (c2^3/6 + c2 c4 + c6) M0 ].                              (4)

Proof: work in Q[t]/(t^7), with rational nonzero a_i. Put H(x)=x/(exp(x)-1). Its exact truncated polynomial is

    H(x) = 1 - x/2 + x^2/12 - x^4/720 + x^6/30240 mod x^7.

The identity follows either by multiplying by (exp(x)-1)/x or by formal reciprocal recursion; it involves no numerical transcendental operation. Formal logarithm gives

    log H(x) = -x/2 - x^2/24 + x^4/2880 - x^6/181440 mod x^7.

Since t/(1-exp(a_i t))=(-1/a_i) H(a_i t), the p summand in R_F is

    (-1)^q / product_i a_i *
    exp(z_p t + c2 t^2 + c4 t^4 + c6 t^6) mod t^7.

Its degree-six coefficient is the sum of the seven degree partitions

    z_p^6/720 + z_p^4 c2/24 + z_p^2 c2^2/4 + c2^3/6
    + z_p^2 c4/2 + c2 c4 + c6.

Summing over every p proves (4).

No odd point moment has been assumed zero. The linear Bernoulli term shifts b_p to z_p=b_p-A/2. Expanding z_p^6, z_p^4 and z_p^2 back into b_p includes all odd raw moments with their exact coefficients. The disappearance of odd powers of z_p in the degree-six expression follows from the absence of odd powers greater than one in log H, not from pairing the point set or reversing orientations. For odd root dimensions, odd centered moments remain necessary.

For dimensions d<=6, the same proof gives r_F=(-1)^q/product(a_i) times sum_p P_d(z_p), where

    P0 = 1
    P1 = z
    P2 = z^2/2 + c2
    P3 = z^3/6 + c2 z
    P4 = z^4/24 + c2 z^2/2 + c2^2/2 + c4
    P5 = z^5/120 + c2 z^3/6 + (c2^2/2+c4) z
    P6 = z^6/720 + c2 z^4/24 + (c2^2/4+c4/2) z^2
         + c2^3/6+c2 c4+c6.

Equivalently, n P_n = z P_(n-1) + 2 c2 P_(n-2) + 4 c4 P_(n-4) + 6 c6 P_(n-6), with negative subscripts zero. A d=0 input is the distinct terminal alpha=1; it must not use z_E=0.

## Exact replacement for pole and higher-coefficient traces

A new certificate may replace numerical checks of 192 negative Laurent coefficients and 441 stored mu coefficients per q6 type with the proof above plus a complete exact check of the 63 scalar values z_F. This is valid under the existing shared analytic premise, provided the complete new contract below is independently checked. It is an explicit change of evidence contract, not an assertion that the old full-trace checker accepted missing fields.

The replacement proves the target scalar without recomputing unrelated coefficients because (1) is diagonal in k. Proving the target by induction does not use correctness of any k!=6 numerical value. Analyticity guarantees those true negative coefficients vanish, as it did conceptually in the baseline; a smaller numerical verifier now checks only quantities needed for the scalar, while retaining enough independently checked geometry to know that it is evaluating the theorem's exact recurrence.

The new evidence must not claim 192 numerically verified poles, seven computed coefficients per face, byte equality with old full traces, or acceptance under the old schema. Its honest statement is: complete geometric and numerator-point verification; all 63 degree-six raw coefficients; all 665 complete face-transition identities; all 63 scalar diagonal recurrence values; alpha identity by Lemma 1 and the shared analytic premise. All physical input/output/source/roster coverage checks remain. Old traces remain immutable historical evidence.

The zero-dimensional terminal participates in 63 face events and contributes zero at degree six. It may be eliminated from arithmetic only after the complete terminal identities and event census have been checked; it may not be erased from coverage.

## Minimal independent checker and unresolved finite obligations

A small arithmetic checker can be independent of the closed-moment implementation: reconstruct the complete point phases; form each exact polynomial H(a_i t) through degree six by the explicit Bernoulli coefficients above; convolve these with the exponential numerator through degree six; extract its top coefficient and the prefactor (-1)^q/product(a_i). It need not generate denominator reciprocals by the same algorithm, reconstruct other mu coefficients, or share an accumulation helper. Its private seven-term temporary polynomials are not higher child mu jets. It independently evaluates (2) on the complete face DAG and compares alpha only after finishing the literal input derivation.

That arithmetic kernel is small. A complete geometric checker is not replaced by the small kernel: it must still verify literal normal binding; positive rank and every maximal-minor index; both unimodular/saturated kernel constructions; complete normal-image HNF containment plus index; the induced metric; all 63 quotient kernels and their primitive projected rays/divisors; projected covectors; nonzero pairings; all half-open lattice points with determinant-many distinct integral points; all 665 signed index/prefactor events; the terminal and global face identities; full literal type and occurrence joins. Existing separately authored geometric predicates may be preserved with fresh source pins, but generator and checker must not share unverified derived state.

A future implementation must still supply: (a) a fresh precise schema and formal coverage mapping from the old obligation to these items; (b) independent source review of the algebraic and analytic interface; (c) differential controls against complete old traces on every geometry-selected known/tail case chosen by root; (d) mutation refusals at every surviving geometric and arithmetic predicate; (e) measured end-to-end time/RSS/storage; and (f) every full type and final field obligation after fresh owner authority for large execution. None is completed by this note.
