# A86 complete two-single unequal-row generator

Curated mathematical proof, 5 November 2026. The mathematical argument and
hypotheses below retain their source scope. Source hashes, editorial omissions
and replay limits are recorded in [the source map](../SOURCE-MAP.json) and the
[current module guide](../README.md).

## Complete original and theorem

Take integers L>=1, b>c>=1, h,g>0, h+g<=c, 0<=j<=b and s>=j.
Choose three labeled widths u,v,k>=b and L labeled widths
w_i>=b+c-h-g-j. Keep the physical row list and all permitted zeros:

    d=(u,v,k,s,w_1,...,w_L), N=L+4,
    e_1=h, e_2=g, e_3=j, e_i=0 for 4<=i<N,
    lambda_N=d_N, lambda_i=lambda_(i+1)+d_i-e_i,
    mu_i=lambda_i-d_i, nu=(sum_i d_i-b-c,b,c,0,...,0).

Lambda is outer; the physical row count is N, including allowed trailing zeros.
P_s denotes the whole stretching polynomial. P_j reconstructs ALL of lambda,
mu and nu with fourth width j. Define

    H=min(h,g), G=max(h,g), A=c-H-G, delta=b-c,
    U=b-j, V=max(b-s,0).

Let r1<=r2<=r3 be the three OCCURRENCES H,G,delta in order, with ties counted,
and let B=min(r3,r1+r2). If U<=B, then:

- The actual fixed original P_j is strictly positive through its prior actual
  degree: L+1 when U=0,A>0; zero when U=A=0; 2L+2 when U>0.
- The ENTIRE gain P_s-P_j is zero when U=V, and strict in every degree
  1,...,2L+3 when U>V, with zero constant.
- The entire P_s is strict through its prior actual degree. The moving branch
  U>V has degree 2L+3; the unchanged positive-U branch has degree 2L+2.
  The U=0 axis is A_(L+1)(At), including its separate point case.

Every original has constant one, and coefficients above its actual degree
vanish. The upper-corner j=0 branch is impossible here, since
U=b=A+H+G+delta>B. Balanced b=c and zero-overlap boundaries retain the separate
accepted A83 theorems and their degrees; no limit argument enlarges this domain.

This extends A85's U<=r2 first/sole subcover. Because B>=r2 it includes that
whole cone and additionally both-overlap and overlap-plus-delta single-mask
chambers until the third single or first pair is born. Ties can make the extra
open interval empty, without deleting either labeled occurrence at a wall.

## Exact proof join and whole-original obligations

Read these two COMPLETE selected proof bodies, not only this join:

1. [the fixed-base proof](A86-TWO-SINGLE-FIXED-BASES-v2.md) proves the entire fixed
   comparison with the actual merged original P_j^0. Both reflected endpoints,
   all four labeled rectangle inclusions, strict supports and scalar shifts
   remain. An exact rising insertion identity pays the two-overlap field for
   every p=L. The mixed overlap/delta field equals that entire field plus the
   positive complete convolution G_pp, retaining the reflected shift two.
   The paid actual merged original supplies strictness through the same prior
   degree, and is included once.
2. [the full-operation proof](A86-TWO-SINGLE-FULL-OPERATION-v1.md) proves the complete
   operation for every n=L+1. Its whole primitive H_D+J_(D-1)-H_(D-1), in
   e=a+b-Z, x=Z-a, y=Z-b, is differentiated in the ACTUAL direction
   -partial_e+partial_x+partial_y at fixed labeled widths. The complete
   lower adverse layers are bounded by the actual terminal H_(D-1), with a
   total budget strictly below one. The retained low constant and distinct
   terminal terms pay every derivative degree, including chamber closure faces.

The common complete identity is

    P_s=P_j+Q(U)-Q(V),

where Q is the complete supported eight-mask prefix, with both Weyl partners
and the physical cap cancellation from the accepted A83 original derivation.
Each full born sector has zero continuation at its actual wall. Splitting the
coefficient integral at those walls therefore loses no endpoint term. Every
nontrivial [V,U] interval contains an open first, sole or two-single chamber
with strict K=0 reserve. The other terms are nonnegative. Joining the paid
actual P_j gives the complete polynomial theorem, not a statement about a
selected fiber or auxiliary sector.

The original partition/containment, full determinant/ballot-chain equivalence,
saturated integer chart and PRIOR actual-degree proof are the complete accepted
[the A83 original and bases](A83-ORIGINALS-AND-BASES-v1.md), sections 1–3.
Its actual merged-base sections 4a–4b supply the base used above. Accepted A84
and A85 first/sole payments appear explicitly in the two selected proofs.
Ordering H,G uses complete-character symmetry only; literal physical row order,
labels, zeros and saturated original lattice are retained. No residue is dropped.

Reverse unit steps s->s-1 preserve all physical floors and fixed U<=B,
reconstruct their own partitions/content, and decrease s-j to zero. Steps above
b clip only the count and may have zero gain; their literal rows remain and
termination still holds. Composition uses actual intermediate originals.

## Root reconstruction of the two decisive payments

For the fixed base, on sigma=D0-1=p+r+1>=2r+1 the two index pairs l+i and
l+j cannot both be <=r. If the minimum m is <=r, there is a unique bottleneck;
raising either of its coordinates increases the upper weight by one, and its
total index is m. Thus the insertion recurrence contributes exactly D0*m to
the lower weight. Above r it leaves the nonnegative reserve sigma-r. This
verifies the full positive identity, including all terminals and all r=0
branches. The mixed F-G identity follows by reindexing the ENTIRE second sum,
so every finite endpoint, including v=0, survives.

For the operation, the two cutoff weights depend on l+j and l+i. In the
three-direction derivative their shifted copies cancel exactly, leaving the
unshifted alpha. This yields every term of the whole derivative. Coordinate
monotonicity gives sigma H_sigma<=(sigma+1)H_(sigma+1) once H_sigma is
nonnegative. Only q=2,...,r can be adverse; the exact terminal budget is

    S_(n,r)=sum_(q=2)^r (n+r)(r+1-q)/[(r+1)(n+r+1-q)q(q-1)] <1.

The inequality follows from the positive difference
(r+1)+q(n-1), term by term, and the complete telescope
sum_(q=2)^r 1/[q(q-1)]=1-1/r. Empty r=0,1 sums are zero. Hence the actual
terminal pays ALL adverse layers together. Positive coefficientwise bounds
were used only where their complete H_sigma was already signed. No local
s-sector positivity assumption enters. The complete adverse (n;2,2,2) sector
and its true terminal are preserved as distinguishing controls.
