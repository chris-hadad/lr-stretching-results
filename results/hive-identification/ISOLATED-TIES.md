# Isolated ties, complete forcing support and saturated hive charts

**Final edition, December 2026. Accepted in the proof campaign's record (A101) after one fresh reading by the model family that wrote it, not read under this project's four-reading rule. It has had no external review; no formal-verification or novelty claim is made.**

This derivation independently reconstructs a full-height certificate supplied by a provider record of the proof campaign, and supplies the complete cone-duality-to-fiber argument and a direct coordinate-identification proof for its explicit row set. No provider program is used. IC is the identification property of [section 1 of the module page](README.md#1-complete-object-and-hypotheses). The classical ordered-real Horn cone theorem is a cited premise, as the source cites it: Knutson, Tao and Woodward (KTW), *Honeycomb model II* ([arXiv math/0107011](https://arxiv.org/pdf/math/0107011)), sections 3.3, 6 and 8. This project did not re-read those sections for this page.

## 1. Original system and theorem

For n>=5 retain every vertex (i,j), i,j>=0, i+j<=n, and every original rhombus, at all anchors i+j<=n-2:

    a_ij = H(i+1,j)+H(i,j+1)-H(i,j)-H(i+1,j+1),
    b_ij = H(i,j+1)+H(i+1,j+1)-H(i,j+2)-H(i+1,j),
    c_ij = H(i+1,j)+H(i+1,j+1)-H(i+2,j)-H(i,j+1).

There are 3n(n-1)/2 rows. This is the uniform-anchor presentation of the usual three physical families; b_ij is physical B(i,j+1), c_ij is C(i+1,j). Fix H(0,0)=0. Boundary increments are lambda along (0,k), mu along (k,0) and nu along (n-k,k), so lambda is outer and the trace identity holds identically. Every original endpoint remains; no partition-end row is substituted for a rhombus or vice versa.

Let T_lambda,T_mu,T_nu be subsets of 1,...,n-1, with no two consecutive indices on any one side. Their indicators are l_k,m_k,v_k, extended by zero at k=0,n. Thus every constant spectrum block has size at most two. The seed pairs are

    lambda k: a_(0,k-1), b_(0,k-1),
    mu k:     a_(k-1,0), c_(k-1,0),
    nu k:     b_(n-k-1,k-1), c_(n-k-1,k-1).

Each pair sums to its literal adjacent boundary gap. Let y_T sum these pairs, retaining multiplicities. Put M=n-2 and

    o=l_1 m_1,    l=l_(n-1) v_(n-1),    r=m_(n-1) v_1.

The complete maximal support among z>=0 with zR=y_T R is the seed union S together with

    o: b_10,c_01;
    l: a_(1,M-1),c_(0,M-1);
    r: a_(M-1,1),b_(M-1,0).                         (J)

It contains 2|T|+o+l+r distinct rows. This is a support count, not a rank or degree formula.

For every nonempty hive fiber whose exact ties are T and whose boundary is strict on every proper essential multiplicity-one Horn facet, its entire forced set is J. Consequently its full affine hull is an identification chart. At integral boundaries it has an integral affine origin and saturated lattice z+D Z^d, with disjoint class-indicator columns D and an original-coordinate selector Q satisfying QD=I. This proves IC at this exact arbitrary-rank class. It does not prove IC with arbitrary consecutive ties or ordinary c1 positivity in unbounded degree.

## 2. A complete strict-complement height certificate

Let Q(i,j)=-(i^2+ij+j^2), whose every original rhombus is one. Define d by boundary dips d(0,k)=l_k, d(k,0)=m_k, d(n-k,k)=v_k and by three possible interior dips

    d(1,1)=o, d(1,n-2)=l, d(n-2,1)=r,

with zero elsewhere. Set H=Q-d. The three corner vertices have dip zero. The exact slacks are

    sigma_a=1-d(i+1,j)-d(i,j+1)+d(i,j)+d(i+1,j+1),
    sigma_b=1-d(i,j+1)-d(i+1,j+1)+d(i,j+2)+d(i+1,j),
    sigma_c=1-d(i+1,j)-d(i+1,j+1)+d(i+2,j)+d(i,j+1).

The boundary gaps are 2-2l_k+l_(k-1)+l_(k+1), and analogously for m,v. They vanish exactly on T and are positive elsewhere.

For clarity the boundary-only slacks, with h=i+j and indicator brackets, are

    a: 1-[j=0]m_(i+1)-[i=0]l_(j+1)
         +[i=0]l_j+[j=0]m_i+[h=M]v_(j+1),
    b: 1-[i=0]l_(j+1)-[h=M]v_(j+1)
         +[i=0]l_(j+2)+[h=M]v_(j+2)+[j=0]m_(i+1),
    c: 1-[j=0]m_(i+1)-[h=M]v_(j+1)
         +[j=0]m_(i+2)+[h=M]v_j+[i=0]l_(j+1).

Nonadjacency makes the noncorner zeros exactly the seeds. The only possible negative rows are a_00=1-l_1-m_1, b_(0,M)=1-l_(n-1)-v_(n-1), c_(M,0)=1-m_(n-1)-v_1. They are minus one precisely at active corners.

At the origin an interior dip at (1,1) adds one on a_00,a_11,b_01,c_10 and subtracts one on a_01,a_10,b_00,b_10,c_00,c_01. Under o=1, the latter six boundary-only values are 2,2,1,1,1,1; a_00 is minus one and all other increased rows are positive. The final zeros there are exactly a_00,b_00,c_00,b_10,c_01. The exact new relation is b_00+c_00=b_10+c_01.

The rotation (i,j)->(j,n-i-j) permutes the full original row system. Applying it once and twice to this complete ten-row calculation gives the other two corner repairs, with respective exact relations

    a_(0,M)+c_(0,M)=a_(1,M-1)+c_(0,M-1),
    a_(M,0)+b_(M,0)=a_(M-1,1)+b_(M-1,0).

No row is affected by two interior repairs when n>=5. The differences between repair vertices are (0,n-3), (n-3,0), (n-3,-(n-3)), up to sign. Original rhombi have only unit-edge differences and opposite-vertex differences (1,1),(1,-2),(2,-1), up to sign. The sets do not meet when n-3>=2. Thus all three local calculations apply simultaneously. Every row is nonnegative, exactly J is zero, and every row outside J is at least one.

Every extra row in J has the displayed actual seed-diamond history. Conversely a zero side of any valid two-row diamond forces its other side to be zero, so the zero set is closed. Starting from y_T, fire each active corner diamond in amount 1/2. The debit rows are disjoint and each has weight at least one. All seed coefficients remain positive and the extra coefficients become positive; this gives a nonnegative same-flux vector supported on all J. Any same-flux z satisfies zRH=y_TRH=0, so positivity of RH outside J forces its support into J. Both inclusions prove maximal support, without any assumption of pointwise connectivity of the coefficient polytope.

The explicit affine shift H(i,j)+2ni+3nj gives positive integral partitions:

    lambda_k=3n-2k+1-l_k+l_(k-1),
    mu_k=2n-2k+1-m_k+m_(k-1),
    nu_k=2n-2k+1-v_k+v_(k-1).

Their sizes are 2n^2,n^2,n^2 and their last parts are n+1+l_(n-1), 1+m_(n-1), 1+v_(n-1). This is a feasible exact-tie witness. It need not itself be Horn-strict, and no such extra claim is used.

## 3. Why maximal seed support is the whole forced set

Use the complete cone of all real full heights with RH>=0 and H(0,0)=0, and its boundary projection B. No nonnegative-final-part constraint is added to this cone: determinant shifts allow the ordered-real formulation and preserve the fiber equations. KTW identifies this image with the ordered-real Horn cone; its facets are dominance gaps and the proper multiplicity-one Horn facets, modulo trace. Section 8 supplies the equivalence for real, not only integral, spectra. In KTW's zero-sum convention the outer spectrum becomes (-lambda_n,...,-lambda_1); this reverses its tie indices but preserves the no-consecutive condition and the facet description.

At the boundary in the theorem, every vanishing valid boundary functional is a nonnegative combination of precisely the tied dominance gaps, modulo trace, because all the other facets are strict. Let original row i be zero on the whole nonempty fiber. Linear-programming duality applied to its maximum gives a vector w>=0 with w_i>0 such that wR is the pullback of a valid boundary functional theta and theta(b)=0. More explicitly, the optimum of R_i H is zero, so its dual supplies R_i plus a nonnegative combination of the other rows as a boundary functional. This argument uses boundedness of the objective, not a generic full-dimensional fiber.

Write theta as sum alpha_k gap_k with alpha_k>=0 on the tied gaps. Each gap has the exact seed-pair representation. Choose L>=max alpha_k, positive. Then

    w + sum_k (L-alpha_k)y_k

is nonnegative, has positive i coefficient and full flux L y_T R. Division by L places row i in the maximal seed support J. If there are no ties, theta is zero on the trace space; evaluation on the strictly positive Q rules out a nonzero nonnegative row stress, so there is no forced row. The reverse inclusion is immediate: y_T R vanishes on the boundary, and every nonnegative same-flux representation forces each row in its support to vanish. Therefore the entire forced set is J.

This is the complete dependency bridge. It does not infer an essential Horn facet from an arbitrary positive-product Horn equality, and it does not use a finite stored Horn list. Artificial zero endpoints are retained in the raw boundary but do not become facets of the ordered-real cone. The trace relation is preserved by the full-height boundary map; when represented in independent boundary columns it must be restored explicitly.

## 4. Direct identification and lattice proof for J

On a fixed boundary, each seed pair consists of one equation identifying two first-layer interior heights up to an integral boundary constant, with its companion implied by the zero adjacent gap. At an endpoint a first-layer height is instead fixed to a boundary constant. This follows immediately by substituting the boundary values into the three displayed seed pairs, without deleting either original row.

For the origin corner, the seeds fix H(1,1) to a boundary constant. The added equation b_10=0 then reads

    H(2,1)-H(1,2)=H(2,0)-H(1,1).

Its companion c_01 follows from the exact diamond relation. Thus the corner adds an identification of two coordinates with a boundary constant. The two rotations give the same conclusion at the other corners. These are all J rows. Accordingly the full forced affine system is a graph of difference equations x_i-x_j=k_ij and anchored coordinates x_i=k_i.

Nonemptiness makes all cycle sums and anchor compatibilities consistent. At an integral boundary every k is integral. Set one selected coordinate in each unanchored component to zero, propagate its integer differences, and retain anchored components; this constructs an integral affine origin. The free motions are disjoint component indicators, with original-coordinate selector QD=I. Every integral solution has integral selected coordinates, so the full lattice is exactly z+D Z^d and is saturated. No claim that this convenient affine origin is feasible is needed. The actual degree is d, obtained from the complete kernel, not from |J| or a grade-one count.

An affine hull of a polyhedron is cut out by its inequalities tight everywhere; all other inequalities admit a common strict relative-interior point. Since section 3 identifies all such inequalities, this graph is the complete affine hull, not a selected subspace. The equivalence of [section 2 of the module page](README.md#2-a-finite-dimensional-algebra-characterization) then gives fixed opposite-sign motion pairings on each forced original rhombus. Alternatively they follow by substitution of the component indicators in each original four-term equality.

## 5. Scope controls, verification and remaining problem

The unchanged recipe fails at n=4 with T_lambda={1,3}, T_mu={1}, T_nu={3}: c_01=-1. This refutes only that recipe below its n>=5 domain; it is neither a feasible hive nor an IC counterexample. A consecutive-tie insertion is also outside the theorem. Support-exhaustion failure alone would still not refute IC: additional equalities may only merge coordinate classes.

The fixed checks of the proof campaign's record (five positive constructions and one out-of-domain control) are held in the research archive and are not exported. They preserve every original row and height, exact boundary/trace values, seed multiplicities, full same-flux identity, strict complement, graph kernel and saturated selector. They include the three-corner n=5 case, the n=6 all-odd case, a noncorner third-side insertion at n=7, a larger sparse pattern and the n=4 failed extension. These are named controls, not a pattern census, and not part of the proof. The generic proof above carries the arbitrary-rank statement.

The precise remaining IC target is a full canonical support or kernel theorem for consecutive ties on all three sides, with a complete Horn-strict countermodel as its falsifier. The present result does not suggest reaching it by adding one favourable block size at a time: what is needed is a proof of an operation for arbitrary blocks, or the complete eligible obstruction. The missing bridge from identification to the linear coefficient c1 is a separate question.
