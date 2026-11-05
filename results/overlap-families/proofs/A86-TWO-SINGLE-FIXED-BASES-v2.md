# A86: actual unequal fixed bases throughout the two-single region

Curated mathematical proof, 5 November 2026. The mathematical argument and
hypotheses below retain their source scope. Source hashes, editorial omissions
and replay limits are recorded in [the source map](../SOURCE-MAP.json) and the
[current module guide](../README.md).

## 1. Complete physical original and theorem

For every integer L>=1, b>c>=1, h,g>0, h+g<=c, 0<=j<=b, choose three
labeled widths u,v,k>=b and L labeled widths w_i>=b+c-h-g-j. Retain the
physical rows and all allowed zeros. For a fourth width s>=j define

    d=(u,v,k,s,w_1,...,w_L), N=L+4,
    e_1=h, e_2=g, e_3=j, e_i=0 for 4<=i<N,
    lambda_N=d_N, lambda_i=lambda_(i+1)+d_i-e_i,
    mu_i=lambda_i-d_i, nu=(sum_i d_i-b-c,b,c,0,...,0).

Lambda is outer. P_s is the COMPLETE stretching polynomial of this original.
P_j always reconstructs lambda, mu AND nu with s=j, leaving the other literal
widths and labels fixed. It is an actual original, not a formal slice with
unchanged content.

Put H=min(h,g), G=max(h,g), A=c-H-G>=0, delta=b-c>0, U=b-j and p=L.
Let a_1<=a_2<=a_3 be the three occurrences H,G,delta in order, counting ties.
Assume

    0<=U<=min(a_3,a_1+a_2).                              (T2)

Then P_j is strictly positive in every ordinary degree through its PRIOR
actual degree: L+1 for U=0,A>0; zero for U=A=0; and 2L+2 for U>0.
Its constant is one. The j=0 corner cannot occur in (T2), since it would
force U=b=A+H+G+delta>a_1+a_2.

The inherited complete partition/containment proof, determinant and full
ballot-chain count, saturated integer difference lattice, and prior exact
degrees are A83 ORIGINALS-AND-BASES-v1.md sections 1-3. Their hypotheses are
exactly the physical hypotheses above. No row deletion, sorting of partitions,
shape conjugation, residue change or loss of labels is used. Ordering H,G is
symmetry of the complete character; both literal overlap orders remain.

The actual merged original P_j^0 keeps the SAME labeled widths and content,
replaces the first two overlaps by (0,H+G), and reconstructs lambda and mu.
It is physically legal on the same floors. A83 sections 4a-4b pay its entire
polynomial strictly, both for j>=A and j<A. Because delta>0, P_j^0 and P_j
have the same ordered actual degrees in (T2). We prove the entire comparison
Delta=P_j-P_j^0 nonnegative, then include P_j^0 exactly once.

## 2. Full comparison, supports and scalar shifts

Let D=(1-z)(1-w), h_q=h_q(z,w), r_q=h_q-zw h_(q-1), with negative indices
zero. The complete character identity r_(Ht)r_(Gt)-r_((H+G)t)
=zwD h_(Ht-1)h_(Gt-1) gives

    Delta=[z^(bt-1)w^(ct-1)](1-w/z)
                    h_(Ht-1)h_(Gt-1)h_(jt)/D^(p+1).

Keeping BOTH endpoints of (1-w/z)h_(jt) and reflecting the WHOLE rectangle
gives the exact supported finite sum

    Delta=sum_(q=0)^(Ht-1) sum_(r=0)^(Gt-1)
      {A_p(At+1+q+r) A_p(Ut-1-q-r)
       -A_p((A+delta)t+2+q+r) A_p((U-delta)t-2-q-r)},       (1)

where A_m(v)=prod_(i=1)^m(1+v/i), and each product is present only when both
coefficient-extraction arguments are nonnegative. The shifts ONE and TWO
are literal; the reflected term is not removed.

With d_m(v)=prod_(i=0)^(m-1)(v+i)/m!, d_0=A_0=1, define the complete
weighted convolution F_pp(X,Y)=sum_(v=0)^Y(v+1)A_p(X+v)A_p(Y-v), zero
for Y<0 on its support. Rectangular inclusion-exclusion yields all eight
LABELED occurrences

    Delta=sum_(R=0,H,G,H+G) eps_R
      {F_pp((A+R)t+1,(U-R)t-1) [U>R]
       -F_pp((A+delta+R)t+2,(U-delta-R)t-2) [U>delta+R]},  (2)
    eps=(+1,-1,-1,+1).

The four rectangles remain separate occurrences at H=G. Fix strict supports
before continuing polynomials. The exact complete summation is

    F_pp(X,Y)=sum_(k=0)^p d_k(X)
      {(p-k+1)A_(2p+2-k)(Y)-(p-k)A_(2p+1-k)(Y)}.         (3)

Rising addition and (v+1)A_r(v)=(r+1)A_(r+1)(v)-rA_r(v), followed by
full finite Vandermonde, prove (3). Both finite endpoints remain.
At every strict-support wall, each full continuation in (2) is zero:
Y=-1 gives A_m(-1)=0 for m>=1, and Y=-2 gives A_m(-2)=0 for m>=2;
the indices in (3) have these ranges. Thus using closed chambers below is
consistent with genuine support, including simultaneous births.

## 3. Both overlap singles: complete all-p payment

Suppose max(H,G)<=U<=min(H+G,delta). Put

    e=H+G-U, x=U-G, y=U-H,
    H=e+x, G=e+y, U=e+x+y.

All three slopes are nonnegative. The third single and all pairs in (2) are
absent on strict support. Suppress t throughout the algebra: every A,e,x,y
is ultimately replaced by its physical slope times t. The ENTIRE field is

    F_pp(A+1,U-1)-F_pp(A+H+1,y-1)-F_pp(A+G+1,x-1).       (4)

After expansion in the nonnegative factors A_k(A), put r=p-k and
D0=p+r+2. The coefficient is

    q=g_r(e+x+y)
      -sum_(a=0)^r d_a(e+x)g_(r-a)(y)
      -sum_(a=0)^r d_a(e+y)g_(r-a)(x),                  (5)
    g_(r-a)(z)=(r-a+1)d_(D0-a)(z)
                            -(r-a)d_(D0-a-1)(z).

Equation (5) is full rising addition in A_k(A+H) and A_k(A+G).
For v=(l,i,j), write |v|=l+i+j and phi_v=d_l(e)d_i(x)d_j(y). Collect
EVERY occurrence on both layers. The result is exactly

    q=H_(D0)(alpha)-H_(D0-1)(beta),                     (6)
    H_m(w)=sum_(|v|=m) w(v)phi_v,
    alpha(v)=min(r+1,l+i,l+j), beta(v)=min(r,l+i,l+j).

Indeed before simplification the top weight is
r+1-(r-l-i+1)_+-(r-l-j+1)_+, and the lower weight is
r-(r-l-i)_+-(r-l-j)_+. On their actual layers D0 and D0-1, two prefixes
cannot both activate: l+i<=r and l+j<=r would imply |v|+l<=2r, whereas
D0-1=p+r+1>=2r+1. This gives the displayed minima. No low, terminal or
coincident occurrence is removed by that simplification.

Here is a positive identity for the ENTIRE two-layer expression. Let
sigma=D0-1, z=(e,x,y), and E_a be the three unit multiindices. The exact
rising recurrence gives

    D0 H_(D0)(alpha)
      =sum_(|v|=sigma) phi_v sum_(a=1)^3 (z_a+v_a)alpha(v+E_a). (7)

Define m(v)=min(l+i,l+j). If m<=r there is exactly ONE bottleneck pair;
the other pair sum is >=r+1. Increasing either coordinate of the bottleneck
pair increases alpha from m to m+1. Those coordinates have total index m.
Increasing the remaining coordinate leaves alpha=m. Consequently

    sum_a v_a alpha(v+E_a)=sigma*m+m=D0*beta(v).

If m>=r+1, all three new alpha values equal r+1, beta=r, and the same
sum minus D0*beta is sigma-r>=0. There is no unresolved tied bottleneck:
l+i=l+j<=r is IMPOSSIBLE on |v|=sigma>=2r+1. Ties above r are in the
second case. This statement concerns summation indices, not physical width
labels; physical H=G is fully allowed and both subtractions remain.

Thus (6)-(7) give the explicit whole positive decomposition

    q=(1/D0)sum_(|v|=sigma) phi_v
       {sum_a z_a alpha(v+E_a)+E(v)},                   (8)
    E(v)=0 if m(v)<=r; E(v)=sigma-r if m(v)>=r+1.

Every coefficient in (8) is nonnegative. This includes r=0, all e,x,y=0
faces, and every terminal index. Multiplying by A_k(A) and summing the
complete k=0,...,p range proves (4) coefficientwise nonnegative for every
p>=1, without interpolation in p or a finite sign panel.

## 4. One overlap plus delta: the complete reflected endpoint

Suppose H and delta are the active singles and
max(H,delta)<=U<=min(G,H+delta). The case G and delta active is obtained
by full character symmetry. Put e=H+delta-U, x=U-delta, y=U-H, so
H=e+x, delta=e+y, U=e+x+y. The entire field (2) is

    F_pp(A+1,U-1)-F_pp(A+H+1,y-1)-F_pp(A+delta+2,x-2).    (9)

For the COMPLETE finite convolutions, reindex v->v+1 in the second term:

    F_pp(X,Y)-F_pp(X+1,Y-1)=G_pp(X,Y),
    G_pp(X,Y)=sum_(v=0)^Y A_p(X+v)A_p(Y-v).               (10)

The v=0 endpoint is precisely what remains along with the full sum; no jet
or truncated endpoint is substituted. Therefore (9) equals the full field
(4), using the second width delta instead of G, PLUS

    G_pp(A+delta+1,x-1)
      =sum_(k=0)^p A_k(A+delta)d_(2p+1-k)(x).            (11)

This is nonnegative in all A,e,x,y, and zero at x=0. Equation (10) preserves
the reflected scalar shifts TWO and MINUS TWO exactly. The full HH payment
(8) plus the whole positive field (11) pays every coefficient of (9).

## 5. Domain joins, complete original and reverse termination

Condition (T2) means at most two singles are strictly active and no pair is
strictly active. Before the second birth, A85's complete first/sole proof
applies. Once two singles are active, their labels are either both overlaps
(section 3) or one overlap and delta (section 4). All boundary continuations
vanish as established after (3), including simultaneous single and pair births.
There is no missing open chamber or omitted labeled tie. An absent sector is
never extended into negative height.

At U=0 the comparison is zero. The actual original is A_(L+1)(At), or one
when A=0, with its own lower degree. At U>0 the whole comparison is paid,
and the actual merged original P_j^0 supplies strict coefficients in every
degree 0,...,2L+2, exactly the original's prior degree. This includes A=0.
No separate sign assertion about one extracted factor is the final theorem.

For the moving theorem, root must join this actual fixed base exactly once
to its independently proved full operation. The legal reverse steps s->s-1
preserve the literal floors and (T2), since U=b-j stays fixed, and decrease
s-j. Every intermediate original reconstructs its own content. Steps above
b may have zero gain but still terminate. This lane supplies the actual
terminal P_j and does not infer a moving-gain theorem from the fixed comparison.
