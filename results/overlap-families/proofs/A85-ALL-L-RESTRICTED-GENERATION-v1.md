# A85: complete unequal first/sole-mask generation for every tail count

Curated mathematical proof, 5 November 2026. The mathematical argument and
hypotheses below retain their source scope. Source hashes, editorial omissions
and replay limits are recorded in [the source map](../SOURCE-MAP.json) and the
[current module guide](../README.md).

## 1. Complete original theorem and physical domain

For every integer L>=1, b>c>=1, h,g>0, h+g<=c, 0<=j<=b and s>=j,
choose three labeled widths u,v,k>=b and L labeled widths
w_i>=b+c-h-g-j. Keep all physical rows and permitted zeros:

    d=(u,v,k,s,w_1,...,w_L), e=(h,g,j,0,...,0), N=L+4,
    lambda_N=d_N, lambda_i=lambda_(i+1)+d_i-e_i,
    mu_i=lambda_i-d_i, nu=(sum_i d_i-b-c,b,c,0,...,0).

Lambda is outer. Put

    H=min(h,g), G=max(h,g), S=H+G, A=c-S>=0,
    delta=b-c>0, U=b-j, V=max(b-s,0).

Impose exactly

    U <= secondmin{H,G,delta}.                            (T)

The second minimum counts occurrences, including equal widths. P_s denotes
the complete stretching polynomial of this displayed original. Its fixed base
P_j reconstructs lambda, mu AND nu at s=j. Under (T):

* P_j is strictly positive in every ordinary degree through its prior actual
  degree.
* The entire operation P_s-P_j is coefficientwise nonnegative. It is zero
  for U=V and strictly positive in degrees 1,...,2L+3 for U>V.
* Hence the complete P_s is strictly positive from its constant one through
  its prior actual degree.

The ordered degrees in this cone are L+1 for U=0,A>0; zero for U=A=0;
2L+3 for U>V; and 2L+2 for 0<U=V. The upper-corner fixed degree 2L+1
cannot occur here: j=0 would force U=b=A+H+G+delta, strictly larger than
the second minimum of the three positive widths. The balanced/zero-overlap
boundaries remain in the separately proved A83 domains, without a limit claim.

This is an unbounded-rank complete generating subcover, not a sign claim for
an isolated favorable sector. It extends A84's L=1 restricted original theorem
to every L>=1. Its new fixed-base payment is joined below to the full all-n
operation proof, with physical reverse termination. It does not prove general
unequal-row generation or whole rank seven.

The exact partition/containment, full tableau-chain equivalence, original
saturated integer lattice, all ballot constraints and PRIOR actual-degree
arguments are A83 ORIGINALS-AND-BASES-v1.md sections 1-3. Those arguments
apply unchanged to every original above; no lattice enlargement, row deletion,
shape conjugation or unlabeled capacity identification occurs. Ordering H,G
is only symmetry of the whole character and preserves each literal original.

## 2. Entire comparison with the actual merged original

Let P_j^0 be the actual fixed original with the same labeled widths and content,
but overlaps (0,S,j,0,...). A83 sections 4a-4b prove its complete strict
positivity, on both sides of j=A, at its own actual degree. Because delta>0,
that degree is exactly the degree of P_j in each branch above.

Set p=L, D=(1-z)(1-w), h_q=h_q(z,w), and
r_q=h_q-zw h_(q-1), with negative indices zero. The complete character and
r_(Ht)r_(Gt)-r_(St)=zw D h_(Ht-1)h_(Gt-1) give

    Delta=P_j-P_j^0
      =[z^(bt-1)w^(ct-1)](1-w/z)h_(Ht-1)h_(Gt-1)h_(jt)/D^(p+1). (1)

Using BOTH terms of (1-w/z)h_(jt)=z^(jt)-z^(-1)w^(jt+1), and reflecting
the ENTIRE Ht-by-Gt rectangle in the first term, yields

    Delta=sum_(q=0)^(Ht-1) sum_(r=0)^(Gt-1)
       { A_p(At+1+q+r) A_p(Ut-1-q-r)
        -A_p((A+delta)t+2+q+r) A_p((U-delta)t-2-q-r) }.       (2)

Here A_p(x)=prod_(i=1)^p(1+x/i), and a term is present only when both
coefficient-extraction arguments are nonnegative. Reflection preserves the
whole rectangle and its multiplicities. In particular the negative endpoint
in (2) is compulsory, including its scalar shift two.

Define the complete finite weighted convolution

    F_pp(X,Y)=sum_(v=0)^Y(v+1) A_p(X+v) A_p(Y-v),

zero for Y<0. Rectangular inclusion-exclusion in (2) gives

    Delta=sum_(R=0,H,G,S) epsilon_R
       {F_pp((A+R)t+1,(U-R)t-1)[U>R]
        -F_pp((A+delta+R)t+2,(U-delta-R)t-2)[U>delta+R]},    (3)
    epsilon=(+1,-1,-1,+1).

The four occurrences stay labeled at H=G. Supports are fixed before polynomial
continuation. Under (T), the only possible active terms are the first term,
a sole H/G subtraction, or the sole reflected delta subtraction. No pair
threshold lies in the interior. At equality all born full continuations vanish.

For a transparent independent summation, rising addition and complete weighted
Vandermonde give, with d_m(x)=(x)_rise_m/m!, d_0=1,

    F_pp(X,Y)=sum_(k=0)^p d_k(X)
       {(p-k+1)A_(2p+2-k)(Y)-(p-k)A_(2p+1-k)(Y)}.          (4)

Indeed (v+1)A_r(v)=(r+1)A_(r+1)(v)-r A_r(v), and full convolution
with A_p(Y-v) supplies (4), including its last endpoint.

In the rest of the proof t is suppressed; every a,x,A denotes its corresponding
physical slope times t. Write r=p-k and D0=p+r+2, and set

    g_k(y)=(r+1)d_(D0)(y)-r d_(D0-1)(y)
           =[(r+1)y+p+1]d_(D0-1)(y)/D0.                  (5)

The ENTIRE uncut term in (3) is sum_(k=0)^p A_k(A)g_k(U).
Every g_k has nonnegative ordinary coefficients and retains its zero constant.

## 3. Complete all-p payment of each chamber

### Before the first birth

When U<=min(H,G,delta), (5) is the complete comparison. It is nonnegative
coefficientwise. This includes every first-wall equality, where any absent
sector has zero continuation. U=0 gives Delta=0.

### Sole H or G birth

Let a be that overlap and x=U-a>=0. The reflected term and the other overlap
terms are absent. By A_k(A+a)=sum_(l=0)^k A_(k-l)(A)d_l(a), the complete
coefficient of A_k(A) is

    q_H=g_k(a+x)-sum_(l=0)^r d_l(a)g_(k+l)(x).             (6)

Expanding d_m(a+x) and collecting the entire range gives

    q_H=sum_(i=0)^r a d_i(a)d_(D0-1-i)(x)
       +sum_(i=r+1)^(D0-1)
           [(r+1)d_(i+1)(a)-r d_i(a)]d_(D0-1-i)(x).       (7)

Here is the full cancellation: for 1<=i<=r, the uncollected coefficient is

    i d_i(a)[d_(D0-i)(x)-d_(D0-1-i)(x)].

Pair its negative occurrence with the next positive i+1 occurrence. Up to
i=r this uses (i+1)d_(i+1)-i d_i=a d_i. The initial positive occurrence
is a d_(D0-1)(x). Above r the remaining multiplier is

    (r+1)d_(i+1)(a)-r d_i(a)
       =[(r+1)a+i-r]d_i(a)/(i+1)>=_coef 0.                (8)

Equations (7)-(8) account for every occurrence once. The terminal i=D0-1
is present and has d_0(x)=1; it is not discarded because it is constant in x.
All coefficients of (7) are nonnegative.

### Sole reflected delta birth

Now a=delta and x=U-delta>=0, while U<=H,G. The entire negative term
of (3), after taking the coefficient of A_k(A), is

    B=sum_(l=0)^r A_l(a)
       {(r-l+1)[d_(D0-l)(x)-d_(D0-l-1)(x)]
        -(r-l)[d_(D0-l-1)(x)-d_(D0-l-2)(x)]}.             (9)

This includes BOTH shifts in A_m(x-2)=d_m(x)-d_(m-1)(x).
Substitute A_l(a)=sum_(i=0)^l d_i(a), interchange the full finite ranges,
and telescope. The complete result is

    B=sum_(i=0)^r(r-i+1)d_i(a)[d_(D0-i)(x)-d_(D0-i-1)(x)]. (10)

Thus q_delta=g_k(a+x)-B has the exact positive form

    q_delta=sum_(i=0)^r d_i(a)
                 [i d_(D0-i)(x)-(i-1)d_(D0-i-1)(x)]
          +(r+1)d_(r+1)(a)d_(D0-r-1)(x)
          +sum_(i=r+1)^(D0-1)
                 [(r+1)d_(i+1)(a)-r d_i(a)]d_(D0-1-i)(x). (11)

The last range follows by pairing each negative i occurrence with the positive
i+1 occurrence; its first unpaired positive is the middle term. No endpoint
is omitted. Its first bracket equals

    [i x+D0-2i]d_(D0-i-1)(x)/(D0-i)>=_coef 0,              (12)

because i<=r<=p and D0-2i>=p-r+2>0. Its last bracket is (8), with
positive constant i-r. Formula (11) remains valid at r=0, with literal empty
ranges, and at x=0. In particular its terminal i=D0-1 remains necessary.

These are complete polynomial identities at every p>=1, 0<=k<=p, rather
than bounded index checks. Multiplying by the nonnegative A_k(At) and summing
proves Delta>=_coef 0 everywhere in (T), including all coincident walls.
The paid actual P_j^0 is included ONCE and supplies strictness through the
actual fixed degree, including the A=0 and U=0 branches.

## 4. Complete operation, strict degrees and reverse termination

A83's full cap involution and exact eight-mask prefix give

    P_s=P_j+Q(U)-Q(V),
    Q(Z)=sum_(etaH,etaG,etaD in {0,1})(-1)^m0
       F_(n-m,n-1+m)((A+R)t+m0,(Z-R)t-m0-1),              (13)
    n=L+1, m=etaH+etaG, m0=m+etaD,
    R=etaH H+etaG G+etaD delta.

Every mask remains in this identity and is present on its actual strict
support Z>R. The finite upper endpoint, physical cap, Weyl partners and
once-only scalar shifts are those proved in A83. Condition (T) ensures every
open chamber of [V,U] has at most one active single mask and no active pair.

A84 UNEQUAL-ONE-TAIL-v1.md section 4 proves the ENTIRE physical derivative
in precisely these first/sole chambers for every n>=2, not only n=2.
For clarity, after expansion in d_K(A), r=n-K and D1=n+r+1, the first
primitive is

    f_r(Z)=(r+1)d_(D1)(Z)-r d_(D1-1)(Z)
           =[(r+1)Z+n]d_(D1-1)(Z)/D1.                   (14)

For a sole width a, x=Z-a, let epsilon=1 for H/G and zero for delta,
R1=r-epsilon and T1=R1+1. The complete primitive is

    sum_(i=0)^R1 d_i(a)[(i+epsilon)d_(D1-i)(x)
                         -(i+epsilon-1)d_(D1-i-1)(x)]
       +(r+1)d_T1(a)d_(D1-T1)(x)
       +sum_(i=T1)^(D1-1)[(r+1)d_(i+1)(a)-r d_i(a)]
                                     d_(D1-1-i)(x).       (15)

The first bracket is
[(i+epsilon)x+D1-2i-epsilon]d_(D1-i-1)(x)/(D1-i), with strictly positive
constant for its actual index range. The last bracket is
[(r+1)a+i-r]d_i(a)/(i+1), with nonnegative constant. The same finite
whole-range telescoping as A84 proves (15), including r=0, empty ranges and
the i=D1-1 terminal. Thus differentiation at fixed a, fixed A signs the
whole physical derivative. The factor t is restored on the LR ray.

Strictness extends to every n using the DISTINCT K=0 branch, whose prefactor
is one even at A=0. Then r=n,D1=2n+1:

* In the first chamber, [(n+1)Z+n]d_(2n)(Z)/(2n+1) has strict coefficients
  in degrees 1,...,2n+1. Its derivative is strict in degrees 0,...,2n.
* In a sole H/G chamber, (15)'s i=0 term is d_(2n+1)(x). Its derivative
  is strict in degrees 0,...,2n whenever x>0.
* In a sole delta chamber, the DISTINCT i=0 and i=1 terms supply
  (1+a)d_(2n)(x). On the physical ray their derivative is
  (1+at)d'_(2n)(xt), strict in degrees 0,...,2n for a,x>0.

The physical derivative factor t makes all degrees 1,...,2n+1=2L+3
strict. Every U>V interval contains an open subinterval in an applicable
chamber; the remaining chambers add nonnegative coefficients. Every born full
sector has zero continuation at its wall, as in A83, so coefficientwise
integration over [V,U] retains complete endpoint primitives. Equal/coincident
births at U cause no missing open interval. At U=V the difference is zero.

Finally s->s-1 for s>j preserves all original physical floors, the cone (T),
all labels and zero rows, and decreases s-j. Each step reconstructs its own
content. For s>b the full counts clip to P_b; these zero-gain physical steps
still terminate. The complete operations compose through their actual
intermediate originals and finish at the strictly paid P_j. This establishes
the theorem in section 1, with its lattice and actual degree intact.
