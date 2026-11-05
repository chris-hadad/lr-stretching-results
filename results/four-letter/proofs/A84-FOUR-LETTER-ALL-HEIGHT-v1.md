# A84: the complete detached four-letter family at every admitted height

Curated mathematical proof, 5 November 2026. The mathematical argument and
hypotheses below retain their source scope. Source hashes, editorial omissions
and replay limits are recorded in [the source map](../SOURCE-MAP.json) and the
[current module guide](../README.md).

## 1. Literal original, prior degree and claim

For integers m >= 3, s > 0, u >= s, retain the physical lists

    lambda = (ms+6u, ms+5u, ms+4u, ms+3u, ms, (m-1)s, ..., s),
    mu = (ms+3u, ms+2u, ms+u, ms, (m-1)s, (m-2)s, ..., 0),
    nu = ((m-3)s+6u, s+3u, s+2u, s+u).

Lambda is outer. All lists are partitions without sorting, containment holds,
and the skew/content size is ms+12u. The physical outer rank is m+4. Write
C_m(S,U) for the entire LR count and C_(m;s,u)(t)=C_m(st,ut).

The selected theorem is strict ordinary positivity in every degree 0 through
the actual degree d=3m+3 for this complete family. At s=0 the actual original
is 1+ut, with the degree-one and point cases separate. Full height gains are
also strict in degrees 1 through d for every positive increment when u>=2s.
No full height-gain theorem is asserted below 2s. This closes this literal
family, not arbitrary four-letter originals, whole rank seven or KTT.

The accepted A82 root proof FOUR-LETTER-HEIGHT-v1.md, sections 2-3, gives the
complete integer tableau chart BEFORE its stable-height simplification. Retain
all 3m labeled tail entries (b_i,c_i,d_i), x,y and p, eliminate z with coefficient
one from x+y+z+B+C+D=3S, and fill each tail as
(S-b_i-c_i-d_i,b_i,c_i,d_i). Its four top rows are

    (3U,0,0,0), (U-x,2U+x,0,0), (U-y,p,2U+y-p,0),
    (U-z,U+S-x-B-p,S-y-C+p,U+S-D).

Use ALL original column and worst ballot-prefix inequalities in that proof,
not only its simplified stable interval. Projection and inverse are integral;
the difference lattice is saturated Z^(3m+3), with no residue restriction.

The following strict point extends the prior-degree proof to U>=S. Put
q=S/(m+1), every tail non-one entry and x,y,z equal to q, and p=U/2.
The tail ones are S-3q>0. The top rows become

    (3U,0,0,0), (U-q,2U+q,0,0),
    (U-q,U/2,3U/2+q,0), (U-q,U/2,U/2,U+q).

Every nonforced top inequality in A82 equation (4) is strict: the potentially
tight upper bounds reduce to U, 2U-2q, 2U+q, and U+q or larger, while the
largest lower bound is 0. The additional slack 2U-(S+x+y-B) is positive
because S+x+y-B=3q. Tail columns are disjoint. The three worst ballot slacks
at tail i are respectively 3U-5q+(i-1)(S-4q), U-q, U-q. For m=3 the first
has zero i-slope and remains positive; for m>3 that slope is positive.
Thus a rational relative open box has dimension d before any arithmetic.
The complete all-grade formulas below have degree at most d and match every
integer grade, including empty births. Their lattice-point growth therefore
proves the actual degree without fitting or a new polynomiality premise.

## 2. Whole character and the internal signed root identity

The top Jacobi-Trudi matrix is H_(3U+(j-i)(U+1)), 0<=i,j<=3, in four
variables X_k. Put Y_k=X_k^(U+1), D_k=product_(l!=k)(X_k-X_l).
Partial fractions give H_d=sum_k X_k^(d+3)/D_k, including exactly the
negative indices -1,-2,-3 here, where Vandermonde interpolation makes the
sum zero. The matrix factors as [Y_k^(-i)] diag(Y_k^3/D_k) [Y_k^j].
Its determinant is Delta(Y)^2/Delta(X)^2=s_(3U,2U,U,0)^2; equality at
coincident variables follows as a polynomial identity. The m lower rows are
detached horizontal strips of length S. Thus the complete character is
s_(3U,2U,U,0)^2 h_S^m. Four variables lose no desired coefficient because
nu has four parts. Weyl's alternant formula gives
all six positive-root factors (1-r^(U+1))^2/(1-r). Put H=U+1 and

    g(q)=1 for 0<=q<H, -1 for H<=q<2H, and 0 otherwise.

Let Omega contain nonnegative outer CHARACTER flows x,y,z and all labeled
tail triples with their coupled capacities and x+y+z+B+C+D=3S. These flows
are not pointwise identified with the preceding tableau deficits. Put
a=x+B-S, b=y+C-S, c=z+D-S, so a+b+c=0 and each is at least -S.
The three internal roots give exactly

    K_U(a,b,c)=sum_q g(q)g(U+a-q)g(q+b),
    C=sum_Omega g(x)g(y)g(z) K_U(a,b,c).                 (1)

Here and below sums retain every integer endpoint and repeated labeled term.
For K0(P,Q)=max(0,min(P,Q)+1), P=U+a and Q=U-c, expansion of the three
squared numerators gives sum_(i,j,k=0)^2 gamma_i gamma_j gamma_k
K0(P-(i+j)H,Q-(j+k)H), gamma=(1,-2,1). Because P<3H and Q<2H, the
complete surviving sum is

    K0(P,Q)-2K0(P-H,Q)-2K0(P,Q-H)+2K0(P-H,Q-H)
                      +K0(P-2H,Q)+2K0(P-2H,Q-H).

Its six unsigned quantities are respectively

    H+min(a,-c)+(c-H)_+, a_+, (-c)_+-(b-H)_+,
    min(a,-c)_+, (a-H)_+, (a-H)_+.

These reductions use U+b+1>0 and H+a>0 and include every tie. Summing over
all six permutations, with multiplicity, gives

    sum_sigma K(sigma(a,b,c))
      =6H-8(a_++b_++c_+)+12((a-H)_++(b-H)_++(c-H)_+).

Simultaneously permute the three flows and the three non-one coordinates in
EVERY labeled tail. This preserves Omega, every cap, and its outer weight.
Consequently the ENTIRE count is

    C=H Wtilde-4 Jtilde+6 Etilde,                       (2)
    Wtilde=sum_Omega g(x)g(y)g(z),
    Jtilde=sum_Omega g(x)g(y)g(z)(x+B-S)_+,
    Etilde=sum_Omega g(x)g(y)g(z)(x+B-S-H)_+.

The weighted mean of x+B-S is zero; Jtilde may equally use (S-x-B)_+.
The weighted quantities need not have nonnegative ordinary coefficients.

## 3. Exhaustive lower-band formula, caps, moments and births

Put n=3m+2, v=2S-U, w=3S-2U, and assume S<=U<=2S. Since 3H>3S, the
COMPLETE outer expansion is

    1-2 sum_i [flow_i>=H]+sum_i [flow_i>=2H]
                                   +4 sum_(i<j)[flow_i,flow_j>=H].

Let T1=3S-H and T2=3S-2H. At T1 at most one labeled tail cap fails; at
T2 every tail cap is automatic. Let A1 count capped configurations at T1,
A2 count all configurations at T2, X sum (x+B-S)_+ at T1, and E sum
(x+B-S-H)_+ in unweighted Omega. If Jres is the negative part at T1,
symmetry gives Jres-X=(H/3)A1. Directly translating every outer occurrence yields

    Wtilde=W-6A1+15A2,
    Jtilde=J-4Jres+4H A2,
    Etilde=E-2X+(H/3)A2.

For example only y/z single shifts survive in Jtilde's negative part; the
two y/z second shifts and their pair have total coefficient 6 and moment
(2H/3)A2. In Etilde only the x single shift contributes -2X; its second
shift contributes (H/3)A2. All excluded moments are zero by their full support.
The coefficient 15 counts three second shifts and three pairs of weight 4.
Thus no pair or same-flow second shift has been merged away. With
a_k(Z)=product_(r=1)^k(1+Z/r), a_0=1, and b_n(Z)=Z a_(n-1)(Z)/n,

    C=H W-4J-(2H/3)b_n(S+v)+(2mH/3)Pcap+H A2+4X+6E, (3)
    Pcap=sum_(j=0)^2 c_j binom(v+3m-2,3m+j),
    (c0,c1,c2)=((S+3)(S+2)/2,S+3,1),
    A1=b_n(S+v)-m Pcap,
    A2=binom(w+n-2,n) on w>=0, and identically 0 on w<0.

The violated-tail multiplicity binom(S+3+r,2) expands as
c0+c1 binom(r,1)+binom(r,2); its strict residual total is v-2, proving Pcap.
At w=0,1 the supported A2 polynomial is zero. At v=0,1, Pcap, X and E
vanish. No negative-top continuation revives an absent chamber.

The accepted A82 complete cap and moment identities, with every labeled
zero/one/two-cap term, are

    W=binom(3S+3m+2,3m+2)-m sum_(j=0)^2 c_j binom(2S+3m-1,3m+j)
          +binom(m,2)sum_(h=0)^4 d_h binom(S+3m-4,3m-2+h),
    d_h=[z^h](c0+c1 z+z^2)^2,
    J=J0-mJ1+binom(m,2)J2,
    J_j=sum_(h=0)^j sum_(a=0)^(j-h) (-1)^h binom(j,h)binom(j-h,a)(S+1)^a
       *sum_(i=0)^(2m+1-h-a) binom((2-j)S+2m+2-j-a,2m+1-h-a-i)
          binom(j+h+1+i,i)binom(S+m+1,m+h+2+i).          (4)

For both new upper moments put Q=v-1, K=T-j(S+1). The low-coordinate
subtotal is at most v-2<=S-2. A specified violating b-entry is therefore
translated by S+1-c_i-d_i>0. If r is the unselected low subtotal, this gives

    Phi_j(T,Q)=sum_(r=0)^(v-2) binom(r+2m-2j+1,2m-2j+1)
                      binom(v-2-r+2j+1,2j+1)binom(K-r+m,m).

All required K>=v-2. Expanding the final binomial in z=v-2-r, or instead
in r with alternating differences, gives two full finite expressions:

    Phi_j=sum_(i=0)^m binom(K-Q+m+1,m-i)binom(2j+1+i,i)
                                             binom(Q+2m+2,2m+3+i),
    Phi_j=sum_(i=0)^m (-1)^i binom(2m-2j+1+i,i)
                          binom(K+m-i,m-i)binom(Q+2m+2,2m+3+i),
    X=Phi0(T1,Q)-m Phi1(T1,Q),
    E=Phi0(3S,Q)-m Phi1(3S,Q)+binom(m,2)Phi2(3S,Q).      (5)

These give degree at most d, all initial empty births and all later grades.
At 2U=3S the two lower chambers join exactly; at U=2S the extra v-corrections
vanish. At S=U=0 equations (3)-(5) give 1.

## 4. Complete kernel envelopes with unbounded indices

Set A=K-v+2, l=m-q. Vandermonde in rising factors gives

    binom(A+z+m,m)=sum_(q=0)^m (A)_rise_(m-q)/(m-q)! * binom(z+q,q).

The five A values for X0,X1,E0,E1,E2 are S+1, 0, S+U+2, U+1, U-S.
All prefactors are ordinary nonnegative on a physical lower-band ray, including
the value 1 for l=0,A=0. The remaining lift, for p=1,3,5, is

    T_(m,p,q)(v)=sum_(k=0)^p binom(p,k)binom(q,k)binom(v+d_q-2-k,d_q),
    d_q=2m+3+q, L=d_q-2-p,
    T=a_L(v) F_(p,m,q)(v)/(d_q(d_q-1)),
    F=v(v-1)sum_(k=0)^p binom(p,k)binom(q,k)
               (v-2)_fall_k (v+L+1)_rise_(p-k)/(L+1)_rise_p. (6)

The product generating series for binom(z+p,p)binom(z+q,q) has numerator
sum_k binom(p,k)binom(q,k)y^k; convolution proves the entire identity (6).
The residual birth factor is not declared positive. Exact coefficient bounds are

    F_(3,m,q) <= U3=7v/30+v^2+4v^3/9+2v^4/9+v^5/36,
    F_(5,m,q) >= -N5=-(v+1361v^2/1680+427v^3/1080).     (7)

These hold for every integer m>=3, 0<=q<=m. To prove the quantifier, clear
the positive denominator in (6). For q=0,...,p-1 take m=max(3,q)+x; for
q>=p take q=p+y,m=p+y+x. At p=3,5 these cases cover the whole allowed domain.
Every coefficient of the upper residual cD-N and lower residual N+eD is
nonnegative as a polynomial in x,y>=0. The independent sparse Fraction
certificate rebuilds all numerators and checks every residual, including zero
and exterior v-degrees. This is symbolic arithmetic in UNBOUNDED m,q.

For p=1 retain its sharper full expression

    T=a_(2m+q)(v)[-(2m+1-q)v+(2m-2q)v^2+(q+1)v^3]
                            /((2m+q+1)(2m+q+2)(2m+q+3)).

Only its linear term is adverse. With kappa_q=(2m+1-q) divided by that
denominator and n=3m+2, exact telescoping and summation by parts give

    sum_q kappa_q=1/(3n),
    sum_q(m-q+1)kappa_q
      =sum_(j=2m+2)^(3m+3)(3m+3-j)/(j(3m+3))
      <=(m+2)/(12(m+1))<=5/48.                         (8)

The first telescope is f(q)-f(q+1), f(q)=-q/((2m+q+1)(2m+q+2)).
The second bound replaces every j by 2m+2 and sums 0 through m+1.

## 5. Payment of every upper-moment term

All remaining coefficient comparisons are on complete ordinary t-polynomials
after S=st,U=ut, s<=u<=2s. No independent-S,U coefficient order is asserted.
For nonnegative homogeneous A,B, sorting positive slopes proves

    a_l(A)a_k(B)<=a_(l+k)(A+B).                         (9)

At any positive threshold z the left slope count is at most
min(l+k,floor(A/z)+floor(B/z))<=min(l+k,floor((A+B)/z)). If A>=B>=0,
the same count with the first A factor omitted gives the shifted comparison

    product_(r=2)^(l+1)(1+A/r) a_k(B)
        <=product_(r=2)^(l+k+1)(1+(A+B)/r).             (10)

If A<z both left counts vanish; otherwise the available bound is
floor(A/z)-1+floor(B/z)<=floor((A+B)/z)-1. This explicitly uses A>=B.
No polynomial is cancelled as a sign equivalence.

Put R=product_(r=2)^n(1+3S/r), M=a_n(3S)=(1+3S)R,
P=a_(m+1)(S)a_(2m+1)(2S). Applying (7)-(10) to the five whole Phi terms yields

    X0 >= -S/(3n) a_(n-2)(2S) >= -S/33 a_(n-2)(2S),
    E0 >= -(5/48) S R,
    6m E1 <= U3(S) a_(n-4)(2S),
    4m X1 <= (U3(S)/11) a_(n-4)(S),
    6binom(m,2)E2 >= -(3/4)N5(S)a_(n-6)(S).            (11)

For X0 the factor is a_l(S) and l+2m+q=n-2. For E0 the factor is
(l+1)product_(r=2)^(l+1)(1+(S+U)/r); use S+U>=v and S+U+v=3S in
(10), then the weighted identity (8). For E1 use U+v=2S and
sum_q1/(d_q(d_q-1))=1/(6(m+1)). For X1, A=0 leaves only q=m;
(3m+3)(3m+2)-44m=(m-3)(9m-2)>=0 gives its factor 1/11.
For E2, N=n-6>=m and A=U-S>=0. All product factors are nonnegative and

    sum_(l=0)^m (A)_rise_l/l! a_(N-l)(v)
       <=sum_(l=0)^N (A)_rise_l/l! a_(N-l)(v)=a_N(S).

Combine this with d_q(d_q-1)>=(2m+3)(2m+2) and
6binom(m,2)/((2m+3)(2m+2))<=3/4. This proves all of (11), retaining
each signed cap partner. Nonnegative integer moment values were never used
to infer ordinary coefficient signs.

## 6. Unweighted baseline and every other correction

The A82 accepted proof supplies strict W in degrees 0 through n, the complete
positive one-cap J1 telescoper, and p_m<=pbar=2+2S+S^2/2. Let

    p_m=(2/3)[c0+(S+3)(2S-1)/(3m+1)
                         +(2S-1)(2S-2)/((3m+1)(3m+2))],
    q_m=m/(6(3m-2))sum_(h=0)^4 d_h(S)(S-2)_fall_h/(3m-1)_rise_h,
    r_m=binom(m,2)sum_(h=0)^2 sum_(a=0)^(2-h)(-1)^h binom(2,h)
      binom(2-h,a)(S+1)^a sum_(i=0)^(3+h)binom(4,3+h-i)
        binom(2m+1-h-a+i,i)(S-2)_fall_i
                     (S+3m-3)_rise_(2-h-a)/(3m-3)_rise_(4-h-a+i).

These are full fixed-length sums, not a low coefficient jet. Put H1=(S+1)q_m-4r_m.
The complete identities (4) give

    (S+1)W-4J=(S+1)M-(8S/3)P-S(S+1)p_m a_(n-3)(2S)
                          +4mJ1+S(S-1)H1 a_(n-6)(S). (12)

Write D=(3m-2)(3m-1)(3m+1)(3m+2). All six coefficients of H1 are

    (409m^4-166m^3-179m^2+44m+12)/(18D),
    (2184m^4+2156m^3-1871m^2-439m+120)/(90D),
    (13433m^4+8578m^3+3863m^2-4826m-516)/(648D),
    (8471m^4+4606m^3-1063m^2+1834m-516)/(648D),
    (2707m^4+2390m^3-251m^2-406m+372)/(648D),
    (1661m^4+2074m^3+911m^2-86m-300)/(3240D).

Clearing positive denominators and substituting m=x+3 proves

    0<=H1<=Hbar=409/1458+603S/1540+37207S^2/110880
                         +22387S^3/110880+2599S^4/36960+367S^5/36960.

The independent symbolic checker reconstructs H1 from ALL five q and 28 r
terms and verifies these six rational identities in unbounded m, then every
majorant residual. The degree bound is five from the displayed full sums.
Thus S(S-1)H1>=-S Hbar: the retained difference is S^2 H1+S(Hbar-H1).
Since H>=S+1, the discarded difference (U-S)W is also paid.

For q=S+v=3S-U<=2S, Hq<=2S+(9/4)S^2 on every allowed ray because
r(3-r)<=9/4 for r=u/s in [1,2]. With n>=11,

    -(2H/3)b_n(q)>=-(4S/33+3S^2/22)a_(n-1)(2S).       (13)

The whole residual cap has the factorization

    Pcap=v(v-1)a_(n-4)(v) B/((3m)(3m-1)),
    B=c0+(S+3)(v-2)/r+(v-2)(v-3)/(r(r+1)), r=3m+1>=10.

Writing B=B0+B1v+B2v^2 gives numerator coefficients
-B0, B0-B1, B1-B2, B2 in degrees 1 through 4. Direct rational comparisons
give 0<=B0<=c0, B0-B1>=0 and B1-B2>=0. Only its linear part needs payment.
Because 2/(9(3m-1))<=1/36, v<=S and H<=2S+1,

    (2mH/3)Pcap>=-S(2S+1)c0 a_(n-4)(S)/36.           (14)

On w>=0, A2=w(w-1)a_(n-2)(w)/(n(n-1)) and 0<=w<=S. Hence

    H A2>=-S(2S+1)a_(n-2)(S)/110.                    (15)

On w<0 the left side is identically zero and the same lower bound is valid.
The absent second chamber is not replaced by a wrong continuation.

## 7. One complete reserve and an infinite induction

Every term in (3) is now accounted for. The result is C_(m;s,u)(t)>=G_m(st),
uniformly for s<=u<=2s, where the WHOLE auxiliary sufficient polynomial is

    G_m=(1+27S/8+3S^2)R-(8S/3)P
       -S(S+1)pbar a_(n-3)(2S)-S Hbar a_(n-6)(S)
       -(4S/33+3S^2/22)a_(n-1)(2S)
       -S(2S+1)c0 a_(n-4)(S)/36-S(2S+1)a_(n-2)(S)/110
       -(4S/33)a_(n-2)(2S)-(U3(S)/11)a_(n-4)(S)
       -U3(S)a_(n-4)(2S)-(3/4)N5(S)a_(n-6)(S).         (16)

The main factor is exactly (S+1)(1+3S)-6(5/48)S. All subtracted prefactors
are nonnegative and independent of m. G_m(0)=1. Negative G slots are failures
of a sufficient bound, not negative originals; G3's adverse quadratic retains
its full positive C_(3;1,1) parent in the verification records.

Let Rstar=product_(i=0)^2(1+3S/(3m+3+i)), the exact ratio of R_(m+1)/R_m.
For each (c,j)=(2,1),(2,2),(2,3),(2,4),(1,2),(1,4),(1,6), the ratio of
a_(n-j)(cS) has three slopes dominated by Rstar because

    (3-c)(n+1+i)-3j>=0, i=0,1,2,m>=3.                 (17)

All 21 affine inequalities and their whole ratio differences are checked
symbolically. The P ratio has slopes 1/(m+1),2/(2m+3),1/(m+2); matched in
that order to Rstar's slopes the cross-product differences are 0,1,1.
For the entire negative terms f_i B_(i,m) of (16), with exact ratios R_i,

    G_(m+1)-Rstar G_m=sum_i f_i B_(i,m)(Rstar-R_i)>=0. (18)

Two independent root arithmetic representations establish all 61 coefficients
of G19 strictly positive, degree 60. Multiplication by the strictly positive
degree-three Rstar fills every next degree. Induction (18) therefore proves
strict positivity through degree 3m+3 for every m>=19. Together with the
complete lower bound, this signs every corresponding lower-band original.

## 8. Finite two-cone bridge and all upper heights

For each m=3,...,18 reconstruct (3)-(5) in the full nonnegative cones

    lower: S=a+2b,U=a+3b; a=3S-2U,b=U-S,
    upper: S=2a+b,U=3a+2b; a=2S-U,b=2U-3S.

Both substitutions are unimodular. Every a^(k-j)b^j, 0<=j<=k<=3m+3, has
a strictly positive coefficient in every one of the 32 complete fields.
The total is 23,792 slots; no omitted zero is treated as positive. On any
physical ray a=alpha t,b=beta t with alpha,beta>=0 and not both zero, the
pure monomials pay each degree even at either boundary. These two cones
cover the whole lower band. Their exact formulas join at 2U=3S.

The middle band follows directly from (1)-(2): at 2S<=U<=3S only single
outer shifts survive, the residual total 3S-U-1 is below S, and its complete
first moment is one third of that total. Therefore

    C_m(S,U)=(U+1)W-4J-(2(U+1)/3)b_n(3S-U).           (19)

Its derivative along the physical height u, with S=st and q=3s-u in [0,s], is

    partial_u C=t[W+(2/3)((ut+1)b'_n(qt)-b_n(qt))].    (20)

Write b_n(z)=sum_(j=1)^n beta_j z^j, every beta_j>0. Each term in the last
bracket is beta_j q^(j-1)[(ju-q)t^j+j t^(j-1)]>=0 because u>=q.
At q=0 the j=1 term uses q^0=1; the j>1 terms vanish, so no negative power
or undefined endpoint is introduced. W is strict in degrees 0 through n;
thus (20) is strict in all physical gain degrees 1 through d. The ACTUAL
u=2s base was paid by sections 7-8. At u=3s, b_n(0)=0, and the accepted
A82 exact full gain vt W joins it. Integrating (20) and that stable derivative
pays both complete endpoints at every u>=2s and every positive increment.

The top-row operation keeps x,y,z,p and every labeled tail fixed while adding
to rows 1-4 respectively (3V,0,0,0),(V,2V,0,0),(V,0,2V,0),(V,V,0,V).
All original inequalities have nonnegative U slopes; legality follows directly
from the unsimplified chart. Its subtraction is the inverse on the image and
increments compose. For the selected positive-gain cover, reverse unit steps
terminate at the actual u=2s original, with no count clipping. The whole lower
band is separately paid; no positivity of lower-band differences is inferred
from two positive endpoints. At s=0 the full count and gain are 1+ut and vt.
