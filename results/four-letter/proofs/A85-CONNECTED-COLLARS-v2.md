# A85 connected first-tail originals: complete bases, height gains and width gains

Curated mathematical proof, 5 November 2026. The mathematical argument and
hypotheses below retain their source scope. Source hashes, editorial omissions
and replay limits are recorded in [the source map](../SOURCE-MAP.json) and the
[current module guide](../README.md).

## 1. Literal objects, theorem and boundaries

For integer m >= 3, s > 0, 0 <= delta <= s retain the lists, without sorting,

    lambda = (ms+6u, ms+5u, ms+4u, ms+3u, ms+delta, (m-1)s, ..., s),
    mu = (ms+3u, ms+2u, ms+u, ms, (m-1)s, (m-2)s, ..., 0),
    nu = ((m-3)s+6u, s+3u, s+2u, s+u+delta).

Lambda is outer. In the geometry below u >= 2s; all positivity and operation
domains selected here lie in the smaller stable region u >= 3s+2delta.
The physical rank is m+4 and the skew/content size is ms+12u+delta. The original
lattice is saturated Z^(3m+3). For every selected stable original its actual
degree, established before sign arithmetic, is d=3m+3. At delta>0 the top four rows and first tail form a connected
five-row component; the later m-1 tails remain detached.

Let I_m(S,U,D) be the entire LR count, with S=st, U=ut, D=delta*t.
Put n=3m+2, d=n+1 and

    E_j(S) = product_(i=1)^j (1+3S/i),
    e_(j,r) = [S^r]E_j(S), H_n = sum_(i=1)^n 1/i.

The reconstruction proves the following complete statements.

1. For every m>=3, the stable original has the exact all-grade polynomial
   formula in sections 3–4, including both full threshold moments, all labeled
   caps and the distinguished first-tail lower bound. Its complete height gain
   is v t Q_m(st,delta*t), strict in degrees 1 through d for v>0.
2. For m=3 or 4, every original with u>=3s+2delta is strictly positive in all
   ordinary degrees 0 through d. At fixed height, every width difference from
   0<=delta0<delta1<=s is strict in degrees 1 through d when
   u>=3s+2delta1; its constant is zero.
3. For every m>=3 and every admitted width, u>=(20m^12+2)s gives

       I_(m;s,u,delta)(t) >=_coef Q_m(st,delta*t)+(5/12)st E_n(st).

   In particular every ordinary coefficient in degrees 0 through d is positive.
4. For every m>=3, put K_m=ceil(6000m^15 H_n+5). At any fixed u>=K_m s,
   eta=delta1-delta0>0, the complete width difference satisfies

       [t] gain >= eta*27187/39366,
       [t^k] gain >= eta*s^(k-1)*e_(n-1,k-2)>0, 2<=k<=d,
       [t^0] gain = 0.

   The actual detached base at delta=0 and the same s,u is paid by the accepted
   A84 theorem. The integral width map, its inverse on its image, composition,
   both endpoints and termination are proved in section 10.

These collars are conservative sufficient bounds, not recommended computational
heights. They do not close the natural stable boundary at m>=5, the returning
constraints below that boundary, arbitrary four-letter originals, whole rank
seven, or unrestricted KTT. Positive endpoint originals alone do not sign an
unasserted difference.

At s=0 the physical domain forces delta=0, and the complete original is 1+ut.
Its point and degree-one cases are separate. A zero width step is exactly zero;
no positive width step is admitted at s=0. A zero height step is exactly zero.

## 2. Original geometry, saturated lattice and prior actual degree

For sorted rows let a[i,k] be the count of letter k. Retain nonnegativity,
all row/content sums, and every inequality

    mu_(i-1)-mu_i+sum_(j<k)a[i-1,j]-sum_(j<=k)a[i,j] >= 0,
    sum_(r<i)a[r,k]-sum_(r<=i)a[r,k+1] >= 0, k=1,2,3.

The first line is imposed at every adjacent row and all four letters. The
second checks the worst reading-word prefix at every row and each adjacent
letter pair. These are the full tableau conditions, not a projection that
forgets ballots or an overlap.

Choose the first i-1 entries of top rows i=2,3,4 and the first three entries
of the first m-1 tails. The row sums fill their last entries; the content sums
fill the last tail. All fills have integer coefficients, and projection onto
the chosen entries is their inverse. Thus the difference lattice is exactly
Z^(6+3(m-1)); there is no congruence condition or lattice-index divisor.

A rational strict point, written before coefficient reconstruction, is

    (3U,0,0,0),
    (U-2S/5,2U+2S/5,0,0),
    (U-2S/5,U-S/2,U+9S/10,0),
    (U-2S/5,S/2,U-2S/5,U+3S/10),

followed by m tails

    (S-9S/(5m),3S/(5m),S/(2m),7S/(10m)),

with D added to the fourth entry of the first tail only. All row/content sums
are exact. All nonforced entries are positive. In the notation of section 3,
x=y=z=2S/5, B=3S/5, C=S/2, E=7S/10+D and p=U-S/2. The six lower forms have
maximum S/10 and the three upper offsets have minimum 0; hence p is strict
between them at U>=2S. The additional top bounds have positive slack, including
2U-(S+x+y-B)=2U-6S/5. The first shell lower and upper slacks are 9S/(5m) and
S-9S/(5m). Its other interface slacks are respectively

    U-2S/5+6S/(5m),
    U+S/10+7S/(10m),
    2U-3S/10-D >= 27S/10.

Later columns are disjoint. At tail index j=0,...,m-1, the three ballot slacks
are affine in j; their minima are at the corresponding endpoint. Their lower
bounds are

    3U-8S/5-3S/(5m),
    U-S/10-S/(2m),
    U-D-S/(2m) >= S-S/(2m).

All are positive. Thus the full tableau polytope contains a rational relative
open box of dimension d. It is bounded by row/content sums. In its saturated
chart, scaling this box gives at least a positive constant times t^d lattice
points for all sufficiently large t, while boundedness gives O(t^d).
Sections 3–4 produce an exact polynomial of degree at most d agreeing at every
integer grade in the stable domain. These two facts prove actual degree d
without importing an external stretching-polynomiality theorem, assuming
integral vertices, or fitting a polynomial from counts. The wider U>=2S strict geometry is not
used here to assert a separately reconstructed polynomial below the stable region.

## 3. Complete stable interval and two moments

Let x,y,z be top first-letter deficits. Write the labeled tail triples as
(b_i,c_i,e_i), and B=sum b_i, C=sum c_i, E=sum e_i. The first tail has length
S+D and the others length S. Define the complete set Omega by

    x+y+z+B+C+E = 3S+D,
    D <= b_0+c_0+e_0 <= S+D,
    b_i+c_i+e_i <= S, 1<=i<=m-1,

with every coordinate nonnegative. The first lower bound is the original
interface column a[5,1]<=S. It cannot be omitted.

Every tableau over this configuration is reconstructed as

    (3U,0,0,0), (U-x,2U+x,0,0),
    (U-y,p,2U+y-p,0),
    (U-z,U+S-x-B-p,S-y-C+p,U+S+D-E),

followed by the complete tails. For U>=3S+2D, the full remaining interval is

    L <= p <= U+h,
    L = max(0,y-x,S-C-x,y+C-S,S-x-B+y-z,y-S-D+E),
    h = min(y-x,S-x-B,y-S-D+E).

Here is the sufficiency check retaining the original constraints. The shell
lower bound gives x+y+z<=3S. Thus x,y,z<=U and E<=U+S+D. The extra top ballot
2U>=S+x+y-B and the old bounds p<=2U-2x, p<=2U+y follow. Substitution in every
other top inequality gives exactly the displayed interval. The four first
interface slacks are

    b0+c0+e0-D,
    U-z-D+c0+e0,
    2U+S-z-x-B-p-D+e0,
    2U-S-2D+E.

The first is retained. The third is bounded below by U-z-D+e0 using
p<=U+S-x-B; the others follow from U>=3S+2D. Every later column remains paid
by its full row capacity. For a tail prefix with preceding totals Aprev,
Bprev,Cprev,Eprev and current row (a,b,c,e), all three ballot slacks are

    3U-(x+y+z)-S+B-Bprev-b+Aprev,
    U-(B-Bprev)+(C-Cprev-c),
    U-D-(C-Cprev)+(E-Eprev-e).

They are at least 3U-4S, U-B and U-D-C, respectively, and B,C<=3S+D.
Thus every prefix passes. Conversely, the tableau inequalities imply the
configuration conditions and interval, so the construction is bijective.

L>=h. The 18 differences of a lower form and an upper offset have the following
bounds, in their displayed order, on the nonnegative simplex of total 3S+D:

    3S+D   2S+D   S+D
    0      2S+D   S+D
    S      3S+D   2S+D
    2S+D   S+D    3S+2D
    S      3S+D   2S+D
    2S     S      0.

Each is obtained by substituting the total equation and taking the largest
remaining variable coefficient. Therefore 0<=L-h<=3S+2D<=U, and no interval
is clipped or silently dropped. Its number of integer completions is U+1+h-L.

Let Q=|Omega| and J_a=sum_Omega(x+B-a)_+. Permuting deficits, or simultaneously
permuting the three coordinates in every labeled tail, preserves every cap
and the first shell. Put

    A=y-x, F=y+C-S, p0=x+C-S, q0=y+E-S-D, r0=z+B-S.

The total equation gives p0+q0+r0=0. Direct expansion gives

    L=F_+ +max(0,-p0,q0),
    h=A+min(0,S-B-y,x+E-S-D).

After exchanging x/y and B/C, minus the last minimum has the same sum as
max(0,p0,-q0). The two maxima sum to the range of 0,-p0,q0, namely
(|p0|+|q0|+|r0|)/2. The p0 and r0 distributions agree, F has the p0
distribution, and sum A=0. Consequently

    sum(L-h)=3J_S+J_(S+D),
    I=(U+1)Q-3J_S-J_(S+D).

This is an orbit-sum identity, not a pointwise replacement of fiber lengths.
Now define BOTH complete negative moments M_a=sum_Omega(a-x-B)_+.
Symmetry gives sum(x+B)=(S+D/3)Q, so

    J_S=M_S+(D/3)Q, J_(S+D)=M_(S+D)-(2D/3)Q,
    I=(U+1-D/3)Q-N, N=3M_S+M_(S+D).                 (1)

Nothing in this equality asserts positive ordinary coefficients of a moment.

## 4. Exact full shell formula, support and degree

In this section z marks x+B and w the total configuration weight. Let
A=1-z, B0=1-w, C0=1-zw, and

    T_l=C0*A+l*C0*A*B0-C0*z*B0+z^(l+2)*B0^2.

The full capped triple series is

    f_L(zw,w,w)=[A^2-w^(L+1)T_(L+1)]/[A^2 B0^2 C0].

Indeed the exact-total-r contribution is
w^r[(r+1)-(r+2)z+z^(r+2)]/(1-z)^2. Summing the tail r>=L+1 and subtracting
from the unrestricted geometric series proves the identity. Since f_-1=0,

    f_(S+D)-f_(D-1)=w^D[T_D-w^(S+1)T_(S+D+1)]/[A^2 B0^2 C0].

In particular T_0=A^2 and D=0 is exact. A negative moment adds (1-z)^-2 and
extracts z^(a-1); shifting w^D leaves total 3S. Thus

    M_a=[z^(a-1)w^(3S)]
       [T_D-w^(S+1)T_(S+D+1)] [A^2-w^(S+1)T_(S+1)]^(m-1)
       /[A^(2m+2)B0^(2m+2)C0^(m+1)], a=S,S+D.       (2)

Three strict cap violations cannot coexist since 3(S+1)>3S. Select k ordinary
caps and l in {0,1} distinguished upper caps, k+l<=2, with the full multiplier
(-1)^(k+l) binom(m-1,k). There are k+1 T factors: the distinguished parameter
is D when l=0 and S+D+1 when l=1; every other parameter is S+1.
Before expanding those factors, denominator powers are (4+2k,2m+2,m+1), and
the exponent targets are (a-1,(3-k-l)S-k-l). The four T terms respectively

    remove powers (1,0,1);
    remove powers (1,1,1) and multiply by the parameter;
    remove powers (0,1,1), shift z by 1 and negate;
    remove powers (0,2,0), shift z by parameter+2.

These rules reconstruct 104 occurrences per threshold, hence 208 total,
without grouping away labels or signs. Set X=S-D,Y=D. Exactly 56 have a
negative constant exponent and nonpositive X,Y coefficients, so are identically
empty BEFORE polynomial continuation. Each of the 152 others has an orientation,
possibly exchanging (alpha,a) and (beta,b), satisfying

    alpha=A1-r, beta=A1+G-q, A1,G>=0, A1+G<=3S,
    1<=r<=6, -2<=r-q<=4,
    a,b,c>0, alpha(0)+a+c-1>=0, beta(0)-alpha(0)+b-1>=0.

There are 36 exchanged occurrences. All denominator powers are affine in m,
with slopes exactly (0,2,1) or (2,0,1); the constant inequalities at m=3
therefore prove the support conditions for every m>=3. The complete support
records are in SUPPORT.json, not just a favorable subset.

The remaining coefficient kernel is

    Psi_(a,b,c)(alpha,beta)=[z^alpha w^beta](1-z)^-a(1-w)^-b(1-zw)^-c.

Two whole finite expansions are

    sum_(j=0)^(b-1) binom(beta-alpha+b-1,b-1-j)
       binom(a+j-1,j) binom(alpha+a+c-1,a+c+j-1),       (3)

    sum_(j=0)^(b-1) (-1)^j binom(c+j-1,j)
       binom(beta+b-1-j,b-1-j)
       binom(alpha+a+c-1,a+c+j-1).                    (4)

They follow by expanding respectively in alpha-r or r in the direct common
exponent convolution. The strip conditions above ensure nonnegative tops for
initial empty terms; their tops are below every bottom and they are exactly
zero. This is not generalized negative-top continuation.

A third complete expansion, used for the bounds, sets M=a+b+c-2 and c0=r-q:

    Psi=sum_(ell=0)^(b-1) binom(G+c0+ell-1,ell)
       *sum_(k=0)^min(a-1,b-ell-1) binom(a-1,k)binom(b-ell-1,k)
          binom(A1+M-ell-r-k,M-ell).                  (5)

Apply rising Vandermonde to the beta-alpha factor in the direct convolution.
The product of two binomial series has numerator
sum_k binom(a-1,k)binom(b-ell-1,k)y^k and denominator
(1-y)^(a+b-ell-1). The remaining c series gives (5).
For an initially negative alpha, the last constant top is nonnegative because
M-ell-k>=a+c-1>=r, so this third expression also preserves every empty birth.

Every kernel has degree at most M. Each numerator choice removes two powers,
except the parameter-prefactor choice, which removes three powers and restores
one affine degree. Thus each full term has degree at most 3m+3, without
truncation; (2)–(5) agree at every integer grade. Together with Q below, this
completes the degree argument in section 2.

## 5. The complete slope and its all-index signs

Shifting the distinguished shell total D+j gives

    Q_m(S,D)=W_m(S)+D V_(m,2)(S)+D(D+1)V_(m,1)(S)/2,  (6)

because binom(D+j+2,2)=binom(j+2,2)+D(j+1)+D(D+1)/2.
Here V_(m,r) has three free coordinates, m-1 capped triple groups and one
capped r-group, total 3S; V_(m,3)=W. Every label and strict shift is retained.

Put N_r=3m+r and a_j(Z)=product_(i=1)^j(1+Z/i). Complete zero/one/two-cap
inclusion-exclusion is

    V_(m,r)=a_(N_r-1)(3S)-S p_(m,r)(S)a_(N_r-4)(2S)
                         +S(S-1)q_(m,r)(S)a_(N_r-7)(S). (7)

For c_(g,j)=binom(S+g,g-1-j), exact normalized single/pair contributions are

    ell_g=[(2S+N_r-3)_rise_(3-g)/(N_r-3)_rise_(3-g)]
       *sum_(j=0)^(g-1) 2 c_(g,j)(2S-1)_fall_j/(N_r-g)_rise_(j+1),

    b_(g,h)=[(S+N_r-6)_rise_(6-g-h)/(N_r-6)_rise_(6-g-h)]
       *sum_(j=0)^(g-1)sum_(k=0)^(h-1)
         c_(g,j)c_(h,k)(S-2)_fall_(j+k)/(N_r-g-h)_rise_(j+k+2),

    p=(m-1)ell_3+ell_r,
    q=binom(m-1,2)b_(3,3)+(m-1)b_(3,r).

The specified single violation has residual total 2S-1 and the specified pair
S-2. Expanding their group multiplicities and convolving free coordinates gives
these formulas. At S=0, and at S=0,1 for pairs, their original binomials have
nonnegative tops below bottoms. No canceled factor revives an absent term.
The displayed products give prior degrees at most 2 for p and 4 for q.

The independent rational engine reconstructs every p and q coefficient as a
function of SYMBOLIC m. It uses their proved auxiliary degrees, not a fitted
original or sampled indices. Clearing positive denominators after m=x+3 proves
p<=pbar and 0<=q<=qbar for each r=1,2,3, with

    pbar_1=2+13S/7+10S^2/21,
    qbar_1=1/2+5S/6+11339S^2/20160+391S^3/2016+101S^4/4032,
    pbar_2=2+28S/15+9S^2/20,
    qbar_2=1/2+5S/6+3209S^2/5600+1157S^3/6300+17S^4/800,
    pbar_3=2+2S+S^2/2,
    qbar_3=1411/1320+4457S/2520+40049S^2/36960
                                     +1009S^3/3465+51S^4/1760.

Every complete rational coefficient, numerator/denominator and shifted residual
is in SYMBOLIC.json. Let G be (7) with its negative terms replaced by
-S pbar a_(N_r-4)(2S)-S qbar a_(N_r-7)(S). Then

    V-G=S(pbar-p)A+S(qbar-q)B+S^2 qB >=_coef 0.

The m-to-m+1 main ratio has slopes 3/(N_r+i), i=0,1,2. It dominates the other
two ratios with slopes 2/(N_r-3+i) and 1/(N_r-6+i); cross-products differ by
N_r-9+i and 2N_r-18+2i, nonnegative for every admitted index. Therefore
G_(m+1)-R_main G_m>=0. The complete m=3 start for r=1 is strict in all 10 slots.
For r=2 and r=3, the complete starts G-E_(N_r-1)/4 are strict in all 11 and
12 slots. The latter subtraction has exactly the same main ratio, so the same
induction proves

    V1 strict in degrees 0..3m,
    V2 >=_coef E_(n-1)/4,
    W >=_coef E_n/4.                                 (8)

All are strict through their full degrees. Equation (6) now signs every
coefficient of Q through degree n on any s>0,0<=delta<=s. Formula (1) then
proves the complete stable height gain v t Q; this alone is not a claim that
an unpaid low baseline is positive.

## 6. Natural stable bases and fixed-height widths for m=3,4

Define the entire two-variable baseline

    B_m(X,Y)=I_m(X+Y,3X+5Y,Y),
    H_m=(-partial_X+partial_Y)B_m-2Q_m(X+Y,Y).          (9)

The direction holds S fixed; subtracting 2Q removes the height change. From
(1) and (6), at fixed S,U,

    partial_D I=H_m(X,Y)+(U-3S-2D)Q_D,
    Q_D=V2+(D+1/2)V1.                               (10)

The locally authored forward and inverse constructions (3),(4) agree in every
coefficient of BOTH complete moment polynomials at m=3,4. They independently
produce all B and H fields. A third reconstruction with (5) also agrees on
all full moment slots. Every B monomial of total degree 0..d and every H
monomial of degree 0..d-1 is positive: 91+136 base slots and 78+120 derivative
slots, 425 in total. No zero or exterior slot is counted as positive.

On X=(s-delta)t,Y=delta*t the pure monomials pay every degree even at delta=0
or delta=s. Since Q_D is positive, (10) signs the whole fixed-height derivative
throughout u>=3s+2delta. Integrating the coefficient functions over the full
interval delta0..delta1 proves the asserted complete gain. Also

    I=B_m((s-delta)t,delta*t)+(u-3s-2delta)t Q_m(st,delta*t)

pays every complete parent in this stable region. There is no extrapolation
from these two indices to m>=5.

## 7. All-index complete absolute shell bound and parent collar

All comparisons in this section are ordinary coefficient comparisons on a
physical ray S=st,D=delta*t, with 0<=delta<=s. They are not comparisons in
independent S,D coordinates.

For 0<=c<j, isolate the zero factor in binom(Z+c,j). The other absolute integer
intercepts, after sorting, are dominated by 1,...,j-1. Consequently

    |binom(Z+c,j)|_coef <= (Z/j)a_(j-1)(Z).

For -2<=c0<=4,

    |binom(G+c0+ell-1,ell)|_coef <= binom(ell+3,3)a_ell(G),

because |c0-1+i|<=i+3 and each factor is bounded by
(i+3)(1+G/i). For nonnegative homogeneous A1,G, sorted slope matching gives

    a_j(G)a_k(A1) <=_coef a_(j+k)(A1+G).

At any positive slope threshold z, the number of left slopes above threshold
is at most min(j+k,floor(G/z)+floor(A1/z)), which is bounded by the corresponding
right count. This proves the factor matching without cancellation.

Apply these three bounds to the ENTIRE sum (5). Let M=a+b+c-2. The last
binomial has bottom M-ell and intercept between 0 and M-ell-1. Since
M-ell>=a+c-1, A1<=3S and A1+G<=3S, the full kernel is bounded by

    |Psi|_coef <= [3/(a+c-1)]binom(a+b+2,b-1) S E_(M-1)(S). (11)

The exact summations used here are

    sum_k binom(a-1,k)binom(b-ell-1,k)=binom(a+b-ell-2,a-1),
    sum_ell binom(ell+3,3)binom(a+b-ell-2,a-1)=binom(a+b+2,b-1).

Every affine prefactor is bounded by 1+2S. Absorb each into the next E factor
using 1+2S<=(2M/3)(1+3S/M), then the analogous inequality with M+1, and so on.
For f prefactors the bound is multiplied by product_(i=0)^(f-1)2(M+i)/3.
Because M+f<=d, the final positive product is bounded by E_n. Keeping every
raw labeled multiplicity, assign weight 3 to the M_S terms and weight 1 to
the M_(S+D) terms, and define the exact rational sum

    C_m=sum_(152 active rows) weight*binom(m-1,k)
       *3/(a+c-1)*binom(a+b+2,b-1)
       *product_(i=0)^(f-1)2(M+i)/3.                  (12)

One of a,b is a fixed integer <=8. Thus each binomial has a fixed bottom
(use its complement if necessary), and (12) is an exact bounded expression
in unbounded m. The independent rational engine builds all 152 rows directly
from (2). Clearing denominators in 5m^12-C_m and substituting m=x+3 gives a
strictly positive full 20-coefficient numerator and an 8-coefficient positive
denominator. The complete coefficients, not sampled values, are preserved.
This proves

    |N_m(st,delta*t)|_coef <= C_m st E_n(st)
                           <= 5m^12 st E_n(st).       (13)

From (8), Q>=W>=E_n/4. Splitting (1) as Q+(U-D/3)Q-N, the complete original
therefore obeys

    I >= Q+[(u/s-delta/(3s))/4-5m^12]st E_n(st).

At u>=(20m^12+2)s the bracket is at least 5/12. The constant is Q(0,0)=1;
every degree 1..d is paid by st E_n. This proves the full parent collar.

## 8. A separate full derivative bound and all higher width coefficients

It would be invalid to differentiate (13) as a coefficientwise inequality of
parameter functions. Instead use a finite-degree derivative estimate. If a
polynomial p of degree <=d satisfies |p(rho)|<=B on [0,1], expand
p((z+1)/2) in Chebyshev polynomials T_j(z). Cosine orthogonality gives
|a_j|<=2B for j>=1. The identity
T'_j(cos theta)=j sin(j theta)/sin theta and induction on the sine addition
formula give |T'_j|<=j^2, including the endpoints by continuity. Hence

    |p'(rho)| <= kappa_d B,
    kappa_d=2d(d+1)(2d+1)/3=(2m+2)(3m+4)(6m+7).      (14)

Write the entire degree-k coefficient of N(st,delta*t) as
s^k f_k(delta/s). Its degree in delta/s is at most k, and (13) bounds it by
C_m e_(n,k-1) on the whole interval. Applying (14) to every whole coefficient,
with the correct loss of one homogeneous degree, proves

    |N_D(st,delta*t)|_coef <= C_m kappa_d E_n(st).     (15)

For the other adverse derivative term we need a full upper bound on Q.
In the exact mixed-group cap identity, each single g-group is bounded by
(2^g-1)E_(N_r-1) and each pair by 49E_(N_r-1). To see this, apply the absolute
binomial bound above to the residual binomial, then bound each group prefactor
binom(S+g,k) by binom(g,k)a_k(S). The residual and prefactor degrees total
N_r-1; slope matching pays them by E_(N_r-1). Sum all labeled singles and
pairs. Thus for Kcap=1+7m+49binom(m,2),

    0<=V_(m,r)<=Kcap E_(3m+r-1).

Using (6), D<=S and the full next-factor comparisons gives

    0<=Q<=L_m E_n, L_m=Kcap(n+3)(n+5)/18.             (16)

Let R_m=L_m/3+C_m kappa_d. The complete polynomial
500m^15-L_m/3-5m^12 kappa_d has all 16 coefficients strictly positive at
m=x+3. This independently reconstructed full residual proves R_m<=500m^15.

Differentiate the entire (1), keeping S,U fixed:

    I_D=(U+1-D/3)Q_D-Q/3-N_D,
    Q_D=V2+(D+1/2)V1>=E_(n-1)/4.

Only established positive terms are discarded, giving

    I_D >=_coef (U-D/3)E_(n-1)/4-R_m E_n.             (17)

The adjacent complete coefficients satisfy

    e_(n,r+1)<=3H_n e_(n-1,r), 0<=r<=n-1.            (18)

Multiply the elementary symmetric coefficients of the first n-1 slopes by
their sum to obtain (r+1)e_(n-1,r+1)<=3H_(n-1)e_(n-1,r), then add the last
3/n factor. This includes the top degree, with no omitted endpoint.
Since dI/d(delta)=t I_D(st,ut,delta*t), (17)–(18) pay every degree k=2..d by

    s^(k-1)e_(n-1,k-2)[(u/s-delta/(3s))/4-3H_n R_m].

For u>=ceil(6000m^15 H_n+5)s the bracket is at least 7/6, hence at least 1.
The remaining linear coefficient is paid separately in the next section.

## 9. Complete linear width coefficient at every index

The higher-degree bound (17) does not sign its constant. In an oriented
kernel write alpha=alpha1*t-r, beta=beta1*t-q. Its constant is zero. Isolating
the unique zero in the last binomial of (3) gives its full linear coefficient

    alpha1 sum_(j=0)^(b-1) binom(b-1+r-q,b-1-j)binom(a+j-1,j)
                      (-1)^(r+j-1)Beta(a+c-r,r+j),    (19)

where Beta(z,j)=(j-1)!/(z)_rise_j. When b is fixed this is already bounded.
Otherwise a<=8 is fixed. Put k=r-q and N0=b-1+k. Expanding the degree-(a-1)
polynomial binom(z*d/dz+a-k-1,a-1), applying it to (1-z)^N0 and restoring
z^-k turns the sum, after the beta integral, into

    sum_(h=0)^(a-1) (-1)^(q-1+h)binom(a-k-1,a-1-h)
                     binom(N0,h)Beta(a+c-r+N0-h,q+h). (20)

All zero binomial prefactors are removed first; every remaining beta argument
is positive. This is a bounded identity in unbounded m, not an index fit.
There are exactly 119 nonzero constant-prefactor layouts. The independent
engine reconstructs all 119 kernels and their complete signed cap
multiplicities. A separate direct finite sum check covers each at m=3,4,7.

Their whole moment width coefficients sum to

    M_S: -4(182m^6-427m^5+23m^4+257m^3+221m^2-244m+24)/(27P_m),
    M_(S+D): 2(5777m^6-17611m^5+10199m^4+9959m^3
                                   -7888m^2-580m+720)/(27P_m),
    P_m=(3m-5)(3m-4)(3m-2)(3m-1)(3m+1)(3m+2).

The full D-linear coefficient of Q is 3/2, and the prefactor of (1) subtracts
1/3. Hence the entire original linear width derivative is

    gamma_m = 7/6-3 M_S|width-M_(S+D)|width
      = (27187m^6-77585m^5+36301m^4+42877m^3
                        -17576m^2-10340m+2736)/(54P_m).

The denominator is positive on m>=3. The complete shifted numerator of
gamma_m-27187/39366 has nonnegative coefficients and positive constant;
SYMBOLIC.json retains its exact rational residual. Thus

    gamma_m >= 27187/39366 >0.

Integrating this and the complete bounds of section 8 over delta0..delta1
proves every coefficient of the all-index width-gain theorem. The parameter
integration is of polynomial coefficient functions on a proved stable region;
it is not a count of nonintegral partitions. The constant difference is zero
because both whole parents have constant 1.

## 10. Integral operations, complete bases and endpoint coverage

At fixed S,U, increasing D by an integer epsilon adds epsilon fours to the
first tail and changes no other entry. Both shell bounds translate by epsilon.
E and D increase together, so every top row, L and h are unchanged. If the new
endpoint satisfies U>=3S+2(D+epsilon), the complete sufficiency proof in
section 3 applies, so every old tableau maps to a legal new tableau. Subtracting
those fours is the integral inverse on the image. Additions compose; the image
is full-dimensional and is not called a face. The whole width difference is
the complement, not a selected fiber count.

At the same s,u, delta=0 is the ACTUAL detached original. Its entire positive
polynomial is already accepted in A84 for u>=s, including every original row,
capacity and ballot. The present width domains have u>=3s, so this exact paid
base is available without a new external theorem or a formal substitute.
One width step reaches every allowed target; equivalently reverse unit steps
on the operation image terminate at delta=0. This is a coverage statement
with actual endpoints, not a claim that every target tableau lies in the image.

The stable height operation keeps deficits, all tail entries and p, and adds
to top rows respectively

    (3V,0,0,0), (V,2V,0,0), (V,0,2V,0), (V,V,0,V).

The complete p interval gains exactly V integer completions over each Omega
configuration, proving VQ. Subtraction is its inverse on the image and height
increments compose. For m=3,4 the actual natural stable boundary is paid;
for general m the parent collar supplies a paid starting endpoint. Both
operations preserve all original constraints at their declared endpoints.

The stable endpoint condition matters. The retained control at m=3,S=1,U=2,
D=0 has rows

    (6,0,0,0),(2,4,0,0),(2,1,3,0),(2,2,0,2),
    (0,0,0,1),(0,0,1,0),(0,0,1,0).

It passes every literal constraint. Adding a four to the first tail at D=1
fails exactly the row-5 and row-6 ballot 3/4 inequalities, both with slack -1.
The local checker tests every row/content sum, entry, column and ballot.
This is a map failure below the stable endpoint; it is not an LR counterexample
or a sign claim about the complete width difference.
