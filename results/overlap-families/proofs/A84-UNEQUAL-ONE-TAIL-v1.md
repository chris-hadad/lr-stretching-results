# A84: complete unequal-row fixed bases with one detached tail

Curated mathematical proof, 5 November 2026. The mathematical argument and
hypotheses below retain their source scope. Source hashes, editorial omissions
and replay limits are recorded in [the source map](../SOURCE-MAP.json) and the
[current module guide](../README.md).

## 1. Entire family, actual base and exact restricted operation

Let L=1, b>c>=1, h,g>0, h+g<=c, 0<=j<=b, s>=j, u,v,k>=b, and
w>=b+c-h-g-j be integers. Retain the original labels and physical zero rows:

    d=(u,v,k,s,w), e=(h,g,j,0), N=5,
    lambda_N=d_N, lambda_i=lambda_(i+1)+d_i-e_i,
    mu_i=lambda_i-d_i, nu=(sum_i d_i-b-c,b,c,0,0).

Lambda is outer. The A83 partition, containment, full tableau/chain equivalence
and saturated integer lattice proofs apply unchanged, with their exact physical
floors. Put H=min(h,g), G=max(h,g), S0=H+G, A=c-S0, delta=b-c,
U=b-j, V=max(b-s,0). Reversal of the overlap order is complete-character
symmetry; it does not erase the original row labels. P_s is the entire
stretching polynomial of the displayed original. P_j always reconstructs the
ACTUAL fourth-width-j original with its own content, not a formal slice.

The selected new claims are:

1. Every actual fixed original P_j in this L=1 unequal-row domain is strictly
   positive through its prior actual degree.
2. If U<=secondmin{H,G,delta}, the entire operation P_s-P_j is coefficientwise
   nonnegative. If U>V it is strict in every degree 1 through 5; if U=V it
   is zero. Thus every complete original in this restricted moving domain is
   strict through its actual degree.

The ordered prior degrees here are 2 if U=0,A>0, 0 if U=A=0, 5 if U>V,
4 if 0<U=V<b, and 3 if U=V=b. They come from the A83 complete original chart
before the current calculations. Zero coefficients above these degrees are not
called strict. The balanced and zero-overlap boundaries retain A83's distinct
degree branches and theorem; no limit argument enlarges this new claim.

## 2. Whole fixed-original difference and every reflected endpoint

Let P_j^0 be the actual same-width fixed original with overlaps (0,H+G,j),
including its physical rows and unchanged content. A83 pays it completely.
In two character variables z,w put D=(1-z)(1-w), h_q=h_q(z,w), and
r_q=h_q-zw h_(q-1), with negative indices zero. The identity

    r_(Ht) r_(Gt)-r_((H+G)t)=zw D h_(Ht-1)h_(Gt-1)

in the complete A83 character gives

    Delta_j=P_j-P_j^0
      =[z^(bt-1)w^(ct-1)](1-w/z)h_(Ht-1)h_(Gt-1)h_(jt)/D^(L+1). (1)

The whole difference, not an individual positive root term, is the object to
be paid. For p=L, retaining both h_j endpoints and reflecting the full
H-by-G rectangle gives the supported finite expression

    sum_(q=0)^(Ht-1) sum_(r=0)^(Gt-1)
       [ A_p(At+1+q+r) A_p(Ut-1-q-r)
        -A_p((A+delta)t+2+q+r) A_p((U-delta)t-2-q-r) ], (2)

where A_p(z)=product_(i=1)^p(1+z/i), and each product retains its actual
nonnegative coefficient-extraction arguments. Terms outside support are absent.
One can derive the second term by q->Ht-1-q,r->Gt-1-r before summing;
this preserves the entire rectangle and its multiplicity.

For p=1 define F11(X,Y)=sum_(v=0)^Y(v+1)A_1(X+v)A_1(Y-v) on its
actual support. Finite power summation gives its whole continuation

    F11(X,Y)=(X+1+Y/2)A_3(Y).

Rectangular inclusion-exclusion in (2) now gives, with W=U-delta,

    Delta_j=sum_(R=0,H,G,S0) epsilon_R
      [ F11((A+R)t+1,(U-R)t-1) [U>R]
       -F11((A+delta+R)t+2,(W-R)t-2) [W>R] ],          (3)
    epsilon=(+1,-1,-1,+1).

The occurrences stay labeled when H=G. Both full continuations vanish at their
support walls; no absent sector is continued to negative height. To verify the
reflected finite endpoint directly, use
F11(X,C-X)=F11(-X,C)+F11(C-X+2,X-2). The full baseline for X<0 is
F11(-X,C); its affine dependence on R cancels over all four labeled occurrences.
This recovers (3) without dropping a reflected sector.

## 3. Full ordinary payment of the fixed comparison

Set C=A+U and, for r>=1,

    T_r(X)=X_+^r-(X-H)_+^r-(X-G)_+^r+(X-S0)_+^r.

Expand every term of (3), with each strict support fixed before continuation.
The result is exactly Delta_j=sum_(i=1)^4 c_i t^i, where

    c1 = T1(U)/2+T1(W)/3,
    c2 = C T1(U)/3+7T2(U)/12+C T1(W)/6-T2(W)/12,
    c3 = C T2(U)/2-T3(W)/3,
    c4 = [2C(T3(U)-T3(W))-(T4(U)-T4(W))]/12.          (4)

All five slots including the zero constant are exact, not fitted from original
values. The independent finite-convolution construction verifies the entire
symbolic formula and its supported field evaluations.

Here is the unbounded sign proof. Put phi(q)=T1(q), the convolution density
of the intervals [0,H] and [0,G]. It is nonnegative, symmetric about S0/2,
and weakly increases up to that midpoint. Integration gives

    T2(X)=2 integral_(0)^X phi(q)dq,
    T3(X)=6 integral (X-q)_+ phi(q)dq,
    T4(X)=12 integral (X-q)_+^2 phi(q)dq.

Thus T1>=0 and T2 is increasing, so c1>=0 and
7T2(U)-T2(W)>=6T2(U)>=0 because U>=W. This pays c2 entirely.
For 0<=W<=S0, pairing q and W-q on [0,W] shows
integral_0^W(W-2q)phi(q)dq<=0, hence T3(W)<=3W T2(W)/2.
For W>=S0, symmetry gives exactly T3(W)/T2(W)=3(W-S0/2).
Both imply

    T3(W)<=3[W+(W-S0)_+]T2(W)/2.

For W<0 all these terms vanish. The literal parameter identity W-S0=A-j
gives A>=(W-S0)_+, and U>=W. Therefore C>=W+(W-S0)_+; monotonicity
T2(U)>=T2(W) proves c3>=0.

For c4 define

    Dstar=integral[(U-q)_+-(W-q)_+]phi(q)dq,
    Nstar=integral[(U-q)_+^2-(W-q)_+^2]phi(q)dq.

If W<=0 then Nstar<=U Dstar. If 0<W<=S0, use delta=U-W:

    Nstar-U Dstar=delta integral_0^W(W-2q)phi(q)dq
                               -integral_W^U q(U-q)phi(q)dq<=0.

If W>=S0, both full supports are included and symmetry gives
Nstar=(U+W-S0)Dstar. Consequently in every case

    T4(U)-T4(W)<=2[U+(W-S0)_+](T3(U)-T3(W))
               <=2C(T3(U)-T3(W)).                     (5)

This proves c4>=0 with every adverse term paid by its complete partner.
At U=0, Delta_j=0. Since delta>0, the merged and unmerged fixed originals
have the same ordered actual-degree branch above. A83's complete strict
merged base therefore pays every degree of the actual P_j, including the
point and upper-corner degree losses. No restriction on the position of j
relative to A or on the actual fixed-base chamber is required.

## 4. Complete first and sole-single prefix payment

Use A83's whole eight-mask prefix Q(Z), on 0<=Z<=b, with P_s=P_j+Q(U)-Q(V).
Every mask remains in this identity even when absent on a particular chamber.
For n=L+1>=2, expand in d_K(At), where d_r(z)=(z)_rise_r/r!, d0=1,
put r=n-K, D0=n+r+1. The entire coefficient before any birth is

    f_r(Z)=(r+1)d_(D0)(Z)-r d_(D0-1)(Z)
          =[(r+1)Z+n] d_(D0-1)(Z)/D0.                 (6)

It is ordinary nonnegative and so is its derivative. For a sole active single
mask of width a, put x=Z-a and epsilon=1 for a=H or G, epsilon=0 for
a=delta; put R=r-epsilon,T=R+1. The complete coefficient is

    q_epsilon=sum_(i=0)^R d_i(a)[(i+epsilon)d_(D0-i)(x)
                                    -(i+epsilon-1)d_(D0-i-1)(x)]
       +(r+1)d_T(a)d_(D0-T)(x)
       +sum_(i=T)^(D0-1)[(r+1)d_(i+1)(a)-r d_i(a)]d_(D0-1-i)(x). (7)

Empty ranges are literal. The final i=D0-1 term stays in the primitive even
though its derivative vanishes. A born sector is never replaced by a jet.

For the exact derivation, rising addition and Vandermonde applied to the whole
weighted F convolution give

    F_(alpha,beta)(X,Y)=sum_j d_j(X)[(alpha-j+1)A_(alpha+beta+2-j)(Y)
                                       -(alpha-j)A_(alpha+beta+1-j)(Y)].

After taking d_K(A), the sole sector has full expression

    sum_(j=0)^R A_j(a)[(R-j+1)(d_(D0-j)-d_(D0-j-1))
                           -(R-j)(d_(D0-j-1)-d_(D0-j-2))](x).

Use A_j(a)=sum_(i=0)^j d_i(a), interchange the entire finite ranges, and
telescope. This becomes sum_(i=0)^R(R-i+1)d_i(a)
(d_(D0-i)(x)-d_(D0-i-1)(x)). The terminal negative multiplier is zero,
not an omitted nonzero endpoint. Subtract from the full rising addition of
(6) at Z=a+x. In the remaining range pair the negative i occurrence with
the positive i+1 occurrence. The first unpaired positive occurrence is
exactly the middle line of (7). This proves (7) for every n,r, including r=0.

Its two bracket types have the exact positive forms

    [(i+epsilon)x+D0-2i-epsilon]d_(D0-i-1)(x)/(D0-i),
    [(r+1)a+i-r]d_i(a)/(i+1).

For the first, i<=r-epsilon gives D0-2i-epsilon>=n-r+1+epsilon>0.
For the second, i>=T=r+1-epsilon gives i-r>=0. Differentiation at fixed
a therefore pays the physical direction through every ordinary degree.

For L=1 use the distinct K=0 branch, n=r=2,D0=5, whose prefactor is 1,
even at A=0. In the first chamber f2=(3Z+2)d4(Z)/5 is strict in degrees
1 through 5. In a sole H/G chamber the i=0 occurrence is d5(x), giving
strict derivative degrees 0 through 4 for x>0. In a sole delta chamber
the distinct i=0,1 occurrences give (1+delta t)d4'(xt), likewise strict
in degrees 0 through 4 because delta,x>0. Restore the physical factor t.

If U<=secondmin{H,G,delta}, every open chamber between V and U has at
most one active single; all pair masks are absent. Simultaneous first births
at the terminal wall cause no missing interval. The complete supported masks
have zero continuations at their births, as established in A83 with every
scalar shift retained. Integrating coefficient by coefficient over [V,U],
with both whole endpoint primitives, proves a nonnegative full gain; any
U>V interval has an open strict subinterval and pays degrees 1 through 5.
Joining the ACTUAL P_j once proves the restricted whole-original theorem.

Reverse steps s->s-1 preserve all literal floors and this restriction on U,
and decrease s-j. Steps above b have equal counts but still terminate. The
operations compose through their own complete intermediate originals and
terminate at the paid fixed base. The original lattice and degree are unchanged.

## 5. A complete compensated obstruction to separate correction monotonicity

The fixed comparison is positive, but its moving difference cannot be paid
separately by the same strategy. In the first chamber
0<Z<min(H,G,delta), all other correction sectors are genuinely absent. The
whole prefix of the L=1 original is Q=F21(At,Zt-1), the whole merged prefix
is Q0=G22(At,Zt-1), and their complete difference is

    DeltaQ=F12(At+1,Zt-2)
       =[((5A+2Z)t+6)/5][d4(Zt)-d3(Zt)].              (8)

The independent exact finite convolutions reconstruct all three polynomials.
Their complete coefficient table is

| Degree | Q | Q0 | DeltaQ |
| --- | --- | --- | --- |
| 0 | 0 | 0 | 0 |
| 1 | Z/10 | Z/5 | -Z/10 |
| 2 | (Z^2+A Z)/3 | 5(Z^2+A Z)/12 | -(Z^2+A Z)/12 |
| 3 | 3Z^3/8+2A Z^2/3+A^2 Z/6 | 7Z^3/24+17A Z^2/24+A^2 Z/6 | Z^3/12-A Z^2/24 |
| 4 | Z^4/6+5A Z^3/12+A^2 Z^2/4 | Z^4/12+A Z^3/3+A^2 Z^2/4 | Z^4/12+A Z^3/12 |
| 5 | Z^5/40+A Z^4/12+A^2 Z^3/12 | Z^5/120+A Z^4/24+A^2 Z^3/12 | Z^5/60+A Z^4/24 |

For every complete pair 0<V<U<min(H,G,delta), the entire operation is
Q(U)-Q(V), with its own actual fixed P_j present once in both original
endpoints. The correction's linear derivative is -1/10; the merged derivative
is 1/5 and the full original derivative is 1/10. Thus the exact same-coefficient
payment is (U-V)/5-(U-V)/10=(U-V)/10. The quadratic adverse correction is
also retained in the complete table. No negative original or LR candidate
is produced. This rules out a separate monotonicity payment of the moving
overlap correction, while keeping the full original and its compensation.
