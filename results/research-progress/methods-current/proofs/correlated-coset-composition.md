# A90 selected complete finite-index coset-kernel composition

Curated methods extract, 5 November 2026. The source mathematical conditions
and formulas below are retained. Source hashes, exact editorial ranges and
current check limits are in the supplement source map and module guide.

## 1. Literal complete theorem

Let a rational Euclidean space split orthogonally as `V = direct_sum_a V_a`, with one fixed rational positive-definite metric. Let `C = product_a C_a`, where each `C_a` is a closed, pointed, rational simplicial cone with apex zero and full dimension in `V_a`. Let `Gamma = direct_sum_a Gamma_a`, where each `Gamma_a` is a full lattice in `V_a`, and let `Lambda` be a finite-index sublattice of `Gamma`. Set `H = Gamma/Lambda`.

The component class map is the actual homomorphism `Gamma_a -> Gamma -> H`; it need not be injective or surjective. For every `g in H`, retain the entire meromorphic exponential sum

    S_(a,g)(xi_a) = sum_(x in C_a intersect Gamma_a, [x]=g) exp(<xi_a,x>).

Let `pi_a` be metric holomorphic projection and put

    tau_a(g) = [degree zero] pi_a S_(a,g).

Empty component classes have kernel zero and remain in the roster. A nonzero class is a translated lattice residue; its kernel is not an ordinary apex-zero component alpha. Then

    alpha(C,Lambda) = sum_(g_1+...+g_s=0 in H) product_a tau_a(g_a).

Every group element, residue and closed-cone endpoint is included. There is no prefactor `1/|H|` in this coset convolution. An equivalent correlated-character formula has that prefactor, together with the full Fourier sum. No assumption on the sign of any kernel or on realizability by hive face volumes is made.

The ordinary product is instead

    product_a alpha(C_a,Gamma_a) = product_a sum_(g in H) tau_a(g).

Thus the ordinary product sums every convolution coefficient, while the desired scalar selects the zero class. These expressions need not agree, and their difference has no universal sign. An elementary complete illustration uses two orthogonal closed rays, Gamma=Z^2 and index three. The one-dimensional class kernels are `(1/2,1/6,-1/6)`. For `Lambda_plus={x+y=0 mod 3}`, the zero convolution is `7/36`; for `Lambda_minus={x-y=0 mod 3}`, the second class map reverses the nonzero classes and the zero convolution is `11/36`. The ordinary marginal product is `1/4` in both cases, giving differences `-1/18` and `1/18`. This is a written local consequence of the one-dimensional formula, not an additional provider-class replay or an ordinary original.

## 2. Derivation from the complete exponential sum

In a common convergence region, every `x in C intersect Gamma` has one component tuple `(x_a)`. It lies in `Lambda` exactly when `sum_a [x_a]=0`. Partitioning each complete component lattice sum by its actual class gives

    S(C,Lambda) = sum_(sum g_a=0) product_a S_(a,g_a).

The group is finite, so the identity extends to meromorphic germs. This partition includes all boundary points. In particular, the zero component point belongs to its actual zero class and is not assigned to an open cone.

The lattice in this statement is the full counting lattice. In normal coordinates for a literal independent row matrix `U`, it is `U Z^m`, with metric `(U U^T)^(-1)`. Its index or a Gram matrix alone does not determine it. Coordinate projection onto any face complement `B` gives the full quotient lattice `U_B Z^m`; the face lattice is the actual saturated intersection inside `U Z^m`. This is the accepted A88 transverse-lattice theorem and the A89 complete character-recurrence contract.

## 3. Why complete scalar extraction commutes with this sum and orthogonal product

Metric holomorphic projection is linear. Its polar terms have denominators made from independent linear forms `xi(v_i)` and holomorphic numerator depending only on directions orthogonal to `span(v_i)`. It retains the holomorphic germ and kills those polar terms.

The accepted complete local Euler–Maclaurin identity writes the exponential sum of the apex-zero lattice cone as its full holomorphic BV germ plus one term for every positive-dimensional face. For a face `F`, that term is the normalized face integral multiplied by the holomorphic transverse germ evaluated on the metric-orthogonal quotient. The integral has poles along the independent face rays; the transverse germ depends only on their orthogonal complement. Every positive-dimensional face term is therefore a polar term. Applying metric holomorphic projection to the complete identity gives

    pi S(C,Lambda) = mu(C,Lambda).

This explains precisely why the projection characterization retains the proper-face corrections: they appear with their actual face-lattice normalizations in the complete identity before projection kills them. Nothing is inferred from pole cancellation alone. The analytic premise is the already accepted complete BV Euler–Maclaurin theorem and its metric-orthogonal transverse convention, not a provider program or its result label.

For orthogonal blocks, decompose each component germ into its holomorphic part and its sum of polar terms. In a product containing a polar term, collect the pole directions from each block. Their union is independent across blocks. Each numerator is orthogonal to its own pole directions and, by block orthogonality, to the other blocks' pole directions. Holomorphic factors from other blocks also depend only on directions orthogonal to these poles. The entire product term is therefore polar. The only surviving term is the product of the holomorphic parts:

    pi product_a S_(a,g_a) = product_a pi_a S_(a,g_a).

Taking the constant of the resulting holomorphic product gives the product of its constants. Applying this to every complete coset tuple in Section 2 proves the theorem. Without the metric-orthogonal splitting, these cross-block polar assertions fail; the theorem makes no claim in that case.

## 4. Exact finite numerator and projection formulas

Choose rational ray coordinates and positive integral periods `d_i` with `d_i e_i in Lambda`. For each component and every group element, use the entire finite set

    P_(a,g) = {p in Gamma_a : 0 <= p_i < d_i for every i, [p]=g}.

Every denominator shift has zero group class. Consequently

    S_(a,g)(z) = sum_(p in P_(a,g)) exp(p.z) / product_i (1-exp(d_i z_i)).

The numerator is half-open solely to choose unique residues; the cone remains closed. For the geometric factor, the coefficient of `z^(n-1)` is

    -d^(n-1) B_n(p/d) / n!.

In component dimension `r`, the degree-zero part uses every weak composition `sum_i n_i=r`, with `n_i>=0`. These are all the terms that can contribute a holomorphic constant. Each factor has pole order at most one; higher Taylor orders cannot contribute to total degree zero.

An independent exact constant projector acts on a Laurent atom `product_i z_i^e_i`, with `e_i>=-1` and `sum e_i=0`. Let `P={i:e_i=-1}`, choose `j` with `e_j>0`, and let `M` be the metric of the ray vectors. Decompose the numerator ray against the current pole span:

    c = M[P,P]^(-1) M[P,j].

Its orthogonal remainder cannot cancel a pole. At degree zero, any term containing that remainder still has a polar factor after all possible cancellations, and its holomorphic constant is zero. Thus

    R_M(e) = sum_(i in P) c_i R_M(e - e_j + e_i),
    R_M(0) = 1.

Every recursion removes a pole. This is the finite degree-zero form of the metric projection used above. It does not assume a diagonal metric. The A90 producer computes geometric coefficients with exact Bernoulli polynomials and chooses the first available numerator. The separate replay computes them by formal division of `z/(1-exp(d z))` times `exp(p z)`, uses Sage rational matrices, and chooses the last available numerator. The accepted A89 complete Euler–Maclaurin path independently checks the full and both marginal alphas, including every face quotient, normalization, compatible projected covector and cancelled Laurent pole.

## 5. Literal retained physical example and its complete lattice

The provider-selected physical row tuple is `I=(0,1,2,3,10,31)` in the original `Z^15`. The six rows, in their original fifteen-coordinate lattice, are

    -e1,
     e1-e2,
     e2-e3,
     e3-e4,
    -e4+e5+e9,
     e5-e9.

The provider groups the three rhombus orientations. A89 interleaves those orientations. The fresh geometric reconstruction builds all 63 full 36-height rows, all original fifteen-coordinate normals and all 21-coordinate boundary forms, then computes the complete row permutation. The selected tuple becomes A89 row IDs `(0,1,3,5,23,26)`. No row number was equated across conventions without its literal stencil join. The recorded original-row geometry agrees with every A89 `SYSTEM-v1.json` row.

The Gram matrix is block diagonal: a five-dimensional tridiagonal block with diagonal `(1,2,2,2,3)` and successive adjacent entries `(-1,-1,-1,+1)`, followed by the one-dimensional block `(2)`. The counting metric is its inverse. The only nonzero ambient columns are `0,1,2,3,4,8`; their square determinant has absolute value two. Every original column has even coordinate sum. The full image is therefore exactly

    Lambda = {y in Z^6 : y1+...+y6 is even}.

Both projected component images have index one. Thus `Gamma=Z^5 direct_sum Z`, `H=Z/2`, and each component class is the parity of its coordinate sum. The complete A89 trace also certifies the HNF by full image containment and every maximal minor, rather than guessing a coordinate basis.

With every period equal to two, the full Gamma numerator has 64 points and the full Lambda numerator has 32. The five-dimensional component has 32 points, with 16 in each class; the line has one point in each class. The complete computed kernels are

    tau_five(0) = 2687/64800,    tau_five(1) = 331/32400,
    tau_line(0) = 1/2,         tau_line(1) = 0.

Both convolution coefficients are retained:

    (tau_five * tau_line)(0) = 2687/129600,
    (tau_five * tau_line)(1) = 331/64800.

Their sum is the ordinary marginal product `3349/129600`. Therefore

    alpha_full - alpha_five*alpha_line = -331/64800.

The true full scalar and false ordinary product are both positive. This is a failure of ordinary local product composition, not an ordinary negative stretching coefficient.

The supplied full-height closure witness was checked on all 63 physical slacks. Its complete zero set is `(0,1,2,3,5,10,25,31)` and has interior rank six. The nonnegative forcing relation is checked as an equality of all 36 original height coordinates. This verifies the stated retained local closure control. It does not produce a legal partition triple, an actual positive face volume, or a complete original coefficient. The example is a six-normal cone in the unreduced `Z^15` hive, not automatically the A89 seven-coordinate q6 coefficient obligation.
