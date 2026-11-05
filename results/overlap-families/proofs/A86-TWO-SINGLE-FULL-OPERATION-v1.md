# A86: the complete two-active-single, no-pair unequal-row operation

Curated mathematical proof, 5 November 2026. The mathematical argument and
hypotheses below retain their source scope. Source hashes, editorial omissions
and replay limits are recorded in [the source map](../SOURCE-MAP.json) and the
[current module guide](../README.md).

## 1. Literal original, complete operation and exact new domain

Let L>=1 and let the following be integers:

    b>c>=1, h,g>0, h+g<=c, 0<=j<=b, s>=j,
    u,v,k>=b, w_i>=b+c-h-g-j (1<=i<=L).

Keep the labeled physical lists, including every permitted zero:

    d_rows=(u,v,k,s,w_1,...,w_L), e_rows=(h,g,j,0,...,0), N=L+4,
    lambda_N=d_rows_N,
    lambda_i=lambda_(i+1)+d_rows_i-e_rows_i,
    mu_i=lambda_i-d_rows_i,
    nu=(sum_i d_rows_i-b-c,b,c,0,...,0).

Lambda is outer. P_s(t) is this complete stretching polynomial on its original
integer stretch t. P_j reconstructs lambda, mu AND nu at s=j, with all other
physical widths unchanged. It is the actual terminal original, included once.
Set

    H=min(h,g), G=max(h,g), A=c-H-G, delta=b-c,
    U=b-j, V=max(b-s,0), n=L+1.

Ordering the two overlaps uses symmetry of the COMPLETE character only; it
never identifies the two original labeled row lists. Order the THREE threshold
occurrences H,G,delta, counting ties, as a0<=a1<=a2. Define

    B=min(a2,a0+a1).                                      (T)

The operation theorem is:

    If U<=B, then P_s-P_j is coefficientwise nonnegative.
    If U>V, it is strict in every degree 1,...,2L+3.
    If U=V, it is identically zero. Its constant is always zero.

The full physical original, actual base, every endpoint and every mask remain
in this statement. The accepted A85 operation required U<=a1. Since B>=a1,
(T) enlarges that domain, with genuine new open chambers whenever B>a1.
Occurrence-counted ties remain literal and may make the enlargement empty.

The prior saturated integer chart and exact degrees are those proved in A83
`root-science/ORIGINALS-AND-BASES-v1.md`, sections 1-3. Briefly,
lambda_i-lambda_(i+1)=d_i-e_i and mu_i-mu_(i+1)=d_(i+1)-e_i prove the
partition and containment assertions under the displayed floors. Three long
widths ensure nu_1>=b, and the size equation holds. The complete determinant,
all ballot constraints, and integer two-row-chain chart were established there.
Every forced affine equality has coefficient one, so the actual residual
lattice is saturated, without a parity or residue selection. The relative
interior dimension gives the prior actual degree before this coefficient work.
No physical row or lattice is changed here.

On (T), B<=a2<H+G+delta<=b, so j=0 and the upper-corner fixed branch are
impossible. The ordered prior degrees are therefore:

| Guard | Prior actual degree |
| --- | --- |
| U=0,A>0 | L+1 |
| U=A=0 | 0 |
| U>V | 2L+3 |
| 0<U=V | 2L+2 |

At U=0 the full original is A_(L+1)(At), or 1 if A=0. Physical s may still
exceed b: clipping is an identity of counts, not deletion of its physical row.
Balanced and zero-overlap branches retain their distinct accepted A83 domains;
no limit assertion enlarges the positive-overlap unequal domain above.

## 2. Whole eight-mask identity and first/sole chambers

Write

    d_r(z)=(z)_rise_r/r!, A_r(z)=d_r(z+1), d_0=A_0=1,
    F_(alpha,beta)(X,Y)=sum_(v=0)^Y(v+1)A_alpha(X+v)A_beta(Y-v).

A finite F is zero for Y<0. Its complete polynomial continuation on its
actual supported ray is

    F_(alpha,beta)(X,Y)=sum_(j=0)^alpha d_j(X)
       [(alpha-j+1)A_(alpha+beta+2-j)(Y)
                         -(alpha-j)A_(alpha+beta+1-j)(Y)]. (1)

Rising addition, (v+1)A_r(v)=(r+1)A_(r+1)(v)-r A_r(v), and complete
Vandermonde prove (1), including the last finite endpoint.

A83 proves the complete physical prefix identity

    P_s=P_j+Q(U)-Q(V),
    Q(Z)=sum_(etaH,etaG,etaD in {0,1})(-1)^q
       F_(n-m,n-1+m)((A+R)t+q,(Z-R)t-q-1),                (2)
    m=etaH+etaG, q=m+etaD,
    R=etaH H+etaG G+etaD delta.

Each mask has its strict actual support Z>R, fixed before continuation. Its
scalar offsets q and -q-1 occur ONCE and are not stretched. Both Weyl
endpoints and the complete physical cap involution are part of the accepted
identity; a single reflected partner may not be dropped. All eight labeled
occurrences in (2) stay in the full formula at ties and at either endpoint.

Suppress t in the algebra and expand the entire prefix in d_K(A), 0<=K<=n.
Put r=n-K and D=n+r+1. Before any birth its entire coefficient is

    f_r(Z)=(r+1)d_D(Z)-r d_(D-1)(Z)
          =[(r+1)Z+n]d_(D-1)(Z)/D.                       (3)

For one active width a, put x=Z-a and epsilon=1 for an overlap, epsilon=0
for delta. Set R0=r-epsilon. The ENTIRE subtracted single, including its
shifted reflected endpoint, is

    S_epsilon(a,x)=sum_(i=0)^R0(R0-i+1)d_i(a)
                                  [d_(D-i)(x)-d_(D-i-1)(x)]. (4)

An empty range is literal. To obtain (4), extract d_K(A) in (1), so the
shifted factor becomes d_i(a+1)=A_i(a). Replace A_m(x-2) by
 d_m(x)-d_(m-1)(x) in BOTH orders. Substitute A_i(a)=sum_(l=0)^i d_l(a)
and telescope the whole finite range. The initial and final occurrences give
exactly (4); the terminal negative multiplier is zero, not an omitted endpoint.
This derivation applies equally to the reflected delta single.

The accepted first/sole payment can also be read directly. With R0=r-epsilon
and T0=R0+1, the complete f_r(a+x)-S_epsilon(a,x) is

    sum_(i=0)^R0 d_i(a)[(i+epsilon)d_(D-i)(x)
                              -(i+epsilon-1)d_(D-i-1)(x)]
     +(r+1)d_T0(a)d_(D-T0)(x)
     +sum_(i=T0)^(D-1)[(r+1)d_(i+1)(a)-r d_i(a)]d_(D-1-i)(x). (5)

For r=0 and epsilon=1, the literal middle term is d_D(x), and the other
ranges retain their stated meaning. The brackets factor respectively as

    [(i+epsilon)x+D-2i-epsilon]d_(D-i-1)(x)/(D-i),
    [(r+1)a+i-r]d_i(a)/(i+1).

They have nonnegative coefficients on their actual index ranges, with
D-2i-epsilon>0 and i-r>=0. The physical derivative here acts on x alone.
Thus (3) and (5) pay the complete first/sole derivative at every n,r. All
constant-in-x terminal primitives remain in Q at BOTH physical endpoints.

For K=0,r=n,D=2n+1, the first chamber supplies strict derivative degrees
0,...,2n. In a sole overlap chamber, the i=0 term d_(2n+1)(x) does so on
an open interval x>0. In a sole delta chamber, the distinct i=0 and i=1
terms supply (1+a)d_(2n)(x), whose derivative gives the same strict range
on the physical ray a>0,x>0. Restore the physical factor t at the end.

## 3. Exact both-single primitive and every total layer

Let a,b0 be the two active labeled widths. Use epsilon1=epsilon2=1 for two
overlaps. For overlap plus delta choose a to be the overlap and b0=delta,
so (epsilon1,epsilon2)=(1,0). Put

    e=a+b0-Z, x=Z-a, y=Z-b0,
    a=e+y, b0=e+x, Z=e+x+y.                               (6)

The no-pair chamber has e>=0,x>=0,y>=0, with positive actual widths a,b0.
The complete coefficient of d_K(A) is exactly

    q_r=f_r(e+x+y)-S_epsilon1(e+y,x)-S_epsilon2(e+x,y).    (7)

The physical derivative at FIXED a,b0 is

    L=-partial_e+partial_x+partial_y.                    (8)

Changing all three coordinates in the positive direction would be the wrong
operation. Equation (7) retains BOTH full singles; for the mixed type this
includes the complete reflected delta subtraction with its own epsilon=0.

For a triple v=(l,i,j), let sigma=l+i+j and

    phi_v=d_l(e)d_i(x)d_j(y),
    alpha(v)=r+1-(r-epsilon1-l-j+1)_+
                 -(r-epsilon2-l-i+1)_+,
    J_sigma=sum_(|v|=sigma) phi_v,
    H_sigma=sum_(|v|=sigma) alpha(v)phi_v.                (9)

Here z_+=max(z,0) only applies to these integer cutoff weights. Complete rising
addition in (7) gives the exact ENTIRE primitive

    q_r=H_D+J_(D-1)-H_(D-1).                              (10)

There are no discarded lower primitive layers: (10) is in rising-product
coordinates, whose factors themselves contain every ordinary degree. This
identity includes all constant-in-coordinate endpoints.

The derivative identity d'_m(z)=sum_(a=0)^(m-1)d_a(z)/(m-a) follows directly
from differentiating (1-w)^(-z). For every integer q>=1 the cutoff structure
satisfies the EXACT identity

    -alpha(l+q,i,j)+alpha(l,i+q,j)+alpha(l,i,j+q)=alpha(l,i,j). (11)

Each cutoff depends on precisely two coordinates, so its two shifted
occurrences cancel and leave its unshifted occurrence. Applying (11) to BOTH
complete layers of (10) proves

    L q_r = H_(D-1)
       +sum_(sigma=0)^(D-2)
            [(D-sigma)J_sigma-H_sigma]/[(D-sigma)(D-sigma-1)]. (12)

Thus the full rising weight is alpha at sigma=D-1 and
(D-sigma-alpha)/[(D-sigma)(D-sigma-1)] at every lower sigma. Some of these
weights are negative. Their positivity is NOT an assumption of this proof.
The actual highest total layer H_(D-1) is compulsory.

## 4. Complete terminal payment at all indices

The following pays the WHOLE derivative (12), rather than selected layers.
The integer weight alpha is coordinatewise nondecreasing and alpha<=r+1.
For every sigma>=n+1 it is also nonnegative. To check the last statement,
if neither cutoff is positive it is r+1; if only one is positive it is
nonnegative. If both are positive, its exact value is

    alpha=sigma+l-r-1+epsilon1+epsilon2>=0.

All higher layers used below therefore have nonnegative ordinary coefficients.
The terminal H_T, T=D-1=n+r, is nonnegative as well. At r>=1 this follows
from the same cases, since T>=r+1; at r=0 the only possible mixed cutoff
makes alpha equal to 0 or 1, while the two-overlap alpha is 1.

The elementary rising recurrence is

    z d_m(z)=(m+1)d_(m+1)(z)-m d_m(z).

Apply it to EVERY occurrence of H_sigma. With z0=e+x+y, the exact sum is

    (z0+sigma)H_sigma
      =sum_(|v|=sigma+1) phi_v sum_(a=1)^3 v_a alpha(v-unit_a)
      <=_coef (sigma+1)H_(sigma+1).                       (13)

Terms with v_a=0 are absent before a negative index is considered. The
inequality is exactly coordinatewise monotonicity of alpha; it does not
assume a positive derivative of e. For sigma>=n+1, H_sigma>=0, so (13)
implies by iteration

    H_sigma <=_coef [T/sigma] H_T, sigma<=T.              (14)

There is no division by zero in this range.

Write q=D-sigma in (12). If q>=r+1, every coefficient q-alpha in its
rising expansion is nonnegative. Only q=2,...,r can be adverse. For these
q, sigma>=n+1, and the pointwise bound alpha<=r+1 gives

    H_sigma-q J_sigma
       <=_coef [(r+1-q)/(r+1)] H_sigma
       <=_coef [(r+1-q)T/((r+1)(D-q))] H_T.               (15)

Each original occurrence is still present; (15) bounds its entire adverse
layer against the actual complete terminal. Consequently the explicit
all-layer budget is

    L q_r >=_coef (1-S_(n,r)) H_T
       +sum_(q=max(2,r+1))^D [q J_(D-q)-H_(D-q)]/[q(q-1)],       (16)
    S_(n,r)=sum_(q=2)^r T(r+1-q)/[(r+1)(D-q)q(q-1)].

For r=0,1 the empty S is zero and the displayed low sum begins at q=2.
The q=1 terminal is H_T, never a zero-denominator summand. Every term on
the right of (16) is nonnegative.

For r>=2 the budget is strictly less than one, because

    (r+1)(D-q)-T(r+1-q)=(r+1)+q(n-1)>0,
    S_(n,r)<sum_(q=2)^r 1/[q(q-1)]=1-1/r.                (17)

For r=0,1, S=0<1. Thus (12) is ordinary-coefficient nonnegative for EVERY
n>=2, 0<=r<=n and BOTH epsilon types. Equations (10)-(17) are finite
identities and inequalities with symbolic n,r; no bounded numerical panel
supplies their unbounded conclusion. The negative lower rising weights are
paid jointly by their actual terminal, with the positive low layers retained.

## 5. Strictness, all walls, complete endpoints and reverse termination

Use the distinct K=0 branch, whose prefactor d_0(A)=1 even at A=0. Then
r=n>=2, D=2n+1,T=2n. The sigma=0 occurrence remains in the nonnegative
low sum of (16), with strictly positive constant

    [3n+2-epsilon1-epsilon2]/[(2n+1)(2n)].                 (18)

The terminal H_(2n) contains the DISTINCT positive terms

    (n+1)d_(2n)(e) and epsilon1 d_(2n)(x)=d_(2n)(x).       (19)

Because b0=e+x>0, at least one of e,x is positive. After replacing physical
coordinates by e t,x t,y t, (19), multiplied by 1-S>0, is strict in EVERY
degree 1,...,2n. Equation (18) supplies degree zero. This includes e=0,
x=0 or y=0 boundary faces as long as the two physical widths stay positive.
It also retains every labeled equal-width case. There is no false strictness
claim above the actual degree. Restoring the physical derivative factor t
makes the full two-single derivative strict in degrees 1,...,2n+1.

The exact labeled open two-single chambers are, with H<=G,

    both overlaps: G<Z<min(delta,H+G),
    overlap plus delta: max(H,delta)<Z<min(G,H+delta).     (20)

Weak upper equality belongs to their closure. The mixed chamber can use the
physically first or second overlap according to their original row order;
the complete symmetry does not erase that label. No other open two-single
chamber is possible before either the third single or first pair. The cone
U<=min(a2,a0+a1) ensures that every open subinterval of [V,U] is before
those later events. At a2=a1 or coincident pair/single thresholds some open
chambers have zero width, and their labeled sectors still remain at the wall.

Every born whole F sector in (2) has zero polynomial continuation at its
support wall. Indeed (1) has A orders at least 2n-j>=n+m, while at that
wall its scalar argument is -q-1 and q=m+etaD. Since n>=2,
n+m>=q+1, and the required zero factor occurs in BOTH A orders. The
mask is actually absent at the strict wall; the zero continuation agrees.
This includes single, pair and triple labeled births, even if several share
the terminal threshold. Thus every ordinary coefficient of Q is continuous
at every relevant wall. Derivatives may have different one-sided formulas.
No new-chamber derivative beyond the domain is asserted.

Multiply (12) by each actual nonnegative d_K(At), include all K, and restore
the factor t in differentiation with respect to physical Z. The first/sole
proof in section 2 and the full two-single proof show every ordinary
coefficient of this complete derivative is nonnegative on every open chamber
of [V,U]. Integrate coefficient by coefficient, splitting only at actual
walls. Both FULL Q(U) and Q(V) remain, including all constant primitives.
Continuity prevents any lost birth contribution. Any U>V contains an open
subinterval of a first, sole or two-single chamber. The appropriate distinct
K=0 witnesses there give strict gain coefficients 1,...,2n+1=2L+3; every
other contribution is nonnegative. At U=V the exact endpoint difference is
zero, and at physical t=0 the complete original is one and the gain is zero.

Every reverse move s->s-1 with s>j preserves all literal floors, all row
labels, U and the cone (T), and decreases the nonnegative integer s-j.
Reconstruct the target partitions and content at EACH step. Steps with s>b
have equal counts P_s=P_b, but still decrease s-j and terminate. The
operations compose through actual intermediate originals and terminate at
the actual P_j. The whole identity P_s=P_j+Q(U)-Q(V) includes that base
ONCE. Its independent all-L fixed-base payment is owned by A86's separate
fixed-base lane and must pass the same root scientific gate before the combined
complete-original generating theorem is adopted. This lane supplies the full
moving operation and the exact legal terminal, not an assumed positive base.

## 6. Mandatory adverse-sector control and evidence boundaries

The cross-layer payment above makes no assertion that complete s sectors of
the last-chamber three-factor organizer are positive. The mandatory A85 control
remains adverse. For every n>=5, the complete (n;2,2,2) organizer retains

    (s;N,M;B,C,W) =
    (0;n,n-6;1,2,1), (1;n-1,n-5;2,4,2),
    (2;n-2,n-4;3,3,0), (3;n-3,n-3;1,0,0).

Its full primitive q_(N,M-1) is

    A_N(A)d_M(z)-A_(M-1)(A+1)[d_(N+1)(z)-d_N(z)], M>=1;
    A_N(A), M=0; zero for invalid indices.

The derivative at fixed A, followed by A=x+z, has constant
c(N,M)=1/M+M/[N(N+1)]. Its ENTIRE s=2 sector constant is

    -6(n-4)/[(n-3)(n-2)(n-1)]<0,

and its ACTUAL s=3 terminal pays it, with their sum

    [2n^2-13n+29]/[(n-3)(n-2)(n-1)]>0.

The other two constants are retained; their second differences are
6M/[(N-2)(N-1)N(N+1)] where M>0 and zero where the primitive derivative
vanishes. At n=6 the complete sum is 0+1/30-1/5+7/12=5/12. This control
is a decomposition of an auxiliary occurrence, not an LR counterexample or
a sign theorem for an entire physical degree-four coefficient.

The fresh verifier independently constructs every complete E and derivative F
at n=5,...,9 by direct r_2^3 rectangle extraction and by all four organizer
sectors, retaining M=0 primitives and actual M<0 absences. All complete
fields agree; every tested parent F is nonnegative. This finite control does
not enlarge the earlier last-chamber theorem. In particular the present
terminal budget never asserts separate s-sector nonnegativity.

Three separately authored arithmetic routes verify the present operation:

1. `primary_v1.py` directly multiplies each whole rising primitive in (7),
   retains both complete singles, and applies the physical direction (8).
2. `secondary_v1.py` independently expands the full total-layer weights in
   (10)-(12) with separate univariate arithmetic. It preserves the terminal,
   computes the exact budget S, and checks the complete remainder of (16).
3. `checks_v1.py` constructs whole supported eight-mask F prefixes independently,
   checks them against direct FINITE weighted convolutions at grades 0,...,4,
   freezes these fields, and only then joins the two prior frozen arrays.

The two main freezes contain 50 complete fields at n=2,...,6, 8,845 primitive
slots and 6,665 derivative slots. They agree exactly. All 1,626 negative
rising weights are retained and paid. Seventy complete physical-prefix fields
with interior, A=0, e=0, x=0, y=0, coincident-width, third-birth and pair-birth
boundaries agree with the independent full representation; 350 exact finite
convolution comparisons pass. A further 290 complete gain fields retain both
full prefix endpoints and pass 1,160 finite gain comparisons. They include
A=0, all threshold orders used here, equal widths, a coincident third birth,
a pair birth, and zero-gain equality; every moving gain is strict in precisely
degrees 1,...,2n+1. These are abstract exact coefficient fields,
not new named physical originals or LR/table oracle calls.

Meaningful controls keep whole fields. Omitting EITHER overlap subtraction
changes the full derivative; using epsilon=1 for the reflected delta changes
it; replacing the physical direction by +partial_e+partial_x+partial_y
changes it; a separate wrong scalar offset -1 instead of -2 in the full
reflected delta sector changes the complete prefix; deleting that delta sector
also changes it; deleting the actual H_(D-1) terminal leaves negative ordinary
coefficients. The mandatory complete three-factor controls above preserve
all parents and sectors. These distinguish the full result from a signed
piece, an incorrectly shifted/reflected field, or a favorable truncated panel.
