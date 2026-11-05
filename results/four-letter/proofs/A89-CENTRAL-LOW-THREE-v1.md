# A89 independent reconstruction of the complete central low-three theorem

Curated mathematical proof, 5 November 2026. The mathematical argument and
hypotheses below retain their source scope. Source hashes, editorial omissions
and replay limits are recorded in [the source map](../SOURCE-MAP.json) and the
[current module guide](../README.md).

## 1. Exact scope

For integers m >= 3, s > 0, 0 <= d0 < d1 <= s and one common u >= 3s + 2d1, retain the literal lambda-outer originals

    lambda_d = (ms+6u, ms+5u, ms+4u, ms+3u, ms+d, (m-1)s, ..., s),
    mu       = (ms+3u, ms+2u, ms+u, ms, (m-1)s, ..., 0),
    nu_d     = ((m-3)s+6u, s+3u, s+2u, s+u+d).

Let P_d(t) be the entire ordinary stretching polynomial. Put eta = d1-d0 and h = u-3s-d0-d1; then h >= eta. The independently reconstructed bounds are

    [t]   (P_d1-P_d0) >= (27187/39366) eta > 0,
    [t^2] (P_d1-P_d0) >= 2s eta + (3/2) eta h > 0,
    [t^3] (P_d1-P_d0) >= 4s^2 eta + 4s eta h > 0.

The actual d=0 parent at that same u is the previously accepted A82 four-letter original. Consequently the first three nonconstant coefficients of every admitted central parent are positive. The central physical rank is m+4 and actual degree is 3m+3. These results concern all indices in this particular family; they do not prove whole rank seven, degree-four-and-higher central positivity at arbitrary m, an arbitrary-original reduction, the interior returning-pair strip, or unrestricted KTT. They do not reconstruct or adopt the other U12 claims.

If s=0 then d=0 only, the complete polynomial is 1+ut, and there is no positive width step. The point/segment face is separate.

## 2. Reconstruct the original before extracting coefficients

Write S=st, D=dt, U=ut. The literal partition inequalities hold directly: the outer gaps are U between the first four rows, then 3U-D, then S+D, and S between later tails; the content gaps are (m-4)S+3U, U, U-D, all nonnegative in the stated domain. Inner containment and skew/content total mS+12U+D are exact. The final zero of mu remains.

For an LR tableau let x,y,z be the deficits in the first-letter counts of rows 2,3,4, and retain every labeled tail triple (b_i,c_i,e_i), i=0,...,m-1. Let B,C,E be their totals. All variables are nonnegative and

    x+y+z+B+C+E = 3S+D,
    D <= b_0+c_0+e_0 <= S+D,
    b_i+c_i+e_i <= S  (i >= 1).

The first four rows are exactly

    (3U,0,0,0),
    (U-x,2U+x,0,0),
    (U-y,p,2U+y-p,0),
    (U-z,U+S-x-B-p,S-y-C+p,U+S+D-E).

The first tail has first entry S+D-b_0-c_0-e_0, all other tails have first entry S-b_i-c_i-e_i. There is no sorting or unlabeled-tail quotient.

Use the literal adjacent-column and worst ballot-prefix tests

    mu_(i-1)-mu_i + sum_(j<k) a_(i-1,j)-sum_(j<=k) a_(i,j) >= 0,
    sum_(r<i) a_(r,k)-sum_(r<=i) a_(r,k+1) >= 0, k=1,2,3.

Substitution in rows 2 through 4 leaves exactly the p interval

    L = max(0, y-x, S-C-x, y+C-S, S-x-B+y-z, y-S-D+E),
    q = min(y-x, S-x-B, y-S-D+E),
    L <= p <= U+q.

For example row-four column test 3 gives p >= y-S-D+E after eliminating the total, and row-four 3/4 ballot gives p <= U+y-S-D+E. These are both retained. The other noninterval top conditions are x,y,z <= U, p <= 2U+y, p <= 2U-2x, E <= U+S+D, and 2U >= S+x+y-B. They follow from the total, U >= 3S+2D, and p <= U+y-x. In particular x+y <= 3S+D <= U.

The first interface's four column slacks are

    b_0+c_0+e_0-D,
    U-z-D+c_0+e_0,
    2U+S-z-x-B-p-D+e_0,
    2U-S-2D+E.

The third is at least U-z-D+e_0 by the retained p upper bound; the others follow from the same resource total and stable height. Later rows are detached, so their column tests follow from their full row lengths and nonnegative entries. The first tail-ballot family is bounded below by 3U-4S: subtract the number of still unread ones, at most mS, from the content difference. The other two full-prefix families have lower bounds U-B and U-D-C. Both are nonnegative because B,C <= 3S+D. Thus every tail prefix is paid.

Each of the three q offsets is itself a lower form, so L >= q. On the entire six-coordinate simplex of total 3S+D, the exact maxima of the eighteen lower-minus-upper differences are the entries of

    3S+D   2S+D   S+D
    0      2S+D   S+D
    S      3S+D   2S+D
    2S+D   S+D    3S+2D
    S      3S+D   2S+D
    2S     S      0.

This follows directly by taking the largest variable coefficient in each affine difference. It even proves the bounds on the larger uncapped simplex. Therefore 0 <= L-q <= 3S+2D <= U and the entire integer fiber has U+1+q-L points; there is no clipping or endpoint deletion.

The chart consists of x,y,z, all 3m tail coordinates, and p, with one coefficient-one total equation. Eliminate z. Projection from the original tableau and reconstruction have integral coefficients and are inverse, so the actual counting lattice is saturated Z^(3m+3).

For s>0, take x=y=z=5S/6, p=U/2, all tail b_i=c_i=e_i=S/(6m), and add D to e_0. The first four rows become

    (3U,0,0,0),
    (U-5S/6,2U+5S/6,0,0),
    (U-5S/6,U/2,3U/2+5S/6,0),
    (U-5S/6,U/2,U/2,U+5S/6).

The tail first entries are S-S/(2m). Every unforced nonnegativity, column, and ballot inequality is strict. In the first tail the ballot slacks are 3U-10S/3-S/(6m), U-S/(6m), U-D-S/(6m); the first increases by S-2S/(3m) for each later tail, and the last two are unchanged. The interface's first slack is S/(2m). The top tests reduce to positive combinations of U and S at U >= 3S+2D. This remains strict at d=0, d=s, and the stable-height boundary. The dimension is therefore exactly 3m+3, before any coefficient computation. The full finite identities below give polynomial degree at most 3m+3, so the ordinary actual degree equals this dimension. No fitted degree is used.

## 3. Derive the complete two-moment original directly

Let Omega be the full capped shell above, a=x+C, Q=sum_Omega 1, and M(T)=sum_Omega (T-a)_+. Set

    p0=x+C-S, q0=y+E-S-D, r0=z+B-S; p0+q0+r0=0,
    A=y-x, F=y+C-S.

Expanding the six forms gives the pointwise identities

    L = F_+ + max(0,-p0,q0),
    q = A + min(0,S-B-y,x+E-S-D).

The shell is preserved by arbitrary deficit permutations and by a common permutation of the three coordinates in every labeled tail. In particular exchanging x,y and B,C turns the negative of the last minimum into max(0,p0,-q0) in the full sum. Sum A=0. The sum of those two maxima is the range of (0,-p0,q0), equal to (|p0|+|q0|+|r0|)/2.

All unshifted aggregate variables have mean S+D/3. Thus, writing the moments with their complete common distribution,

    sum (a-S)_+ = M(S)+(D/3)Q,
    sum |a-S| = 2M(S)+(D/3)Q,
    sum |a-S-D| = 2M(S+D)-(2D/3)Q.

It follows that sum(L-q)=3M(S)+M(S+D)+(D/3)Q. Therefore the entire original, at every integer grade including zero, is

    P = (U+1-D/3) Q - 3M(S) - M(S+D).

This derivation starts from the full max/min interval and keeps the returning interval terms. It also independently recovers the U09 central boundary identity; it does not apply the former one-cap loss outside its domain. The mixed-loss interior theorem is not required as an additional unverified premise of this central calculation.

## 4. Complete marginal organizer, labels, zero strips, and pair births

Put a0=1-z, b0=1-w, c0=1-zw and

    T_l = c0 a0 + l c0 a0 b0 - c0 z b0 + z^(l+2) b0^2.

A tail with subtotal at least l has normalized generating series

    sum_(h>=l) w^(h-l) sum_(a=0)^h (h-a+1) z^a
      = T_l / (a0^2 b0^2 c0).

One finite proof uses T_0=a0^2 and

    T_l-w T_(l+1) = b0^2 c0 ((l+1)-(l+2)z+z^(l+2)),

together with the finite triangular sum in z. The free top variables contribute 1/(b0^2 c0), and the positive-part moment contributes 1/a0^2.

For first-cap choice f in {0,1} and k selected later caps, f+k <= 2, the complete contribution at threshold T=S or S+D is

    (-1)^(f+k) binom(m-1,k)
    [z^(T-1) w^((3-f-k)S-f-k)]
    T_(D+f(S+1)) T_(S+1)^k
      /((1-z)^(4+2k) (1-w)^(2m+2) (1-zw)^(m+1)).

All three violations would require D+3(S+1)>3S+D. Pair sectors begin strictly at S>=2. This proves the exact five physical multipliers 1, -1, -(m-1), m-1, binom(m-1,2), with no higher intersection omitted by heuristic.

The new organizer expands each T into all four terms, before cancellation, at both thresholds. It regenerates all 208 occurrences, including every affine prefactor, raw exponent, denominator, sign and physical multiplicity. Exactly 56 are structurally zero, because their homogeneous z target is nonpositive and their constant target negative. The other 152 require 36 orientation swaps. All alpha and beta-alpha homogeneous slopes are nonnegative after orientation. Denominator powers are positive for m>=3; both zero-strip constants alpha(0)+a+c-1 and (beta-alpha)(0)+b-1 are nonnegative at m=3 and have nonnegative affine slope. This binds the polynomial formulas to the initial empty grades and closed axes, not merely to eventual values.

The live kernels are

    Psi_(a,b,c)(alpha,beta) = [z^alpha w^beta] (1-z)^(-a)(1-w)^(-b)(1-zw)^(-c).

Their two complete finite formulas are

    sum_(j=0)^(b-1) binom(beta-alpha+b-1,b-1-j)
       binom(a+j-1,j) binom(alpha+a+c-1,a+c+j-1),

    sum_(j=0)^(b-1) (-1)^j binom(c+j-1,j)
       binom(beta+b-1-j,b-1-j) binom(alpha+a+c-1,a+c+j-1).

They follow by Vandermonde and finite differences from the literal common-exponent convolution. The two calculations are independent arithmetic representations of an auxiliary count; they are not two bare-triple LR oracles.

## 5. Independently derive all 65 unbounded kernel maps

Write alpha=At-r and beta=Bt-q. The complete selected expansion is

    A f t + (A^2 g+AB h)t^2 + (A^3 u+A^2B v+AB^2 w)t^3 + O(t^4).

The new implementation derives all six functions for all 65 distinct layouts over Q(m), with independent formal harmonic variables H_m,H_2m,H_3m,H_m^(2),H_2m^(2),H_3m^(2),Tplus,Tminus. No sampled indices determine a symbolic function.

When b is bounded, the code multiplies the entire small left falling product and isolates the unique zero of the right product in the forward identity. Its left slope is B-A, so all -l1 and -2l2 terms survive. With C=a+c-r-1 and ell_j=H_C-H_(r+j-1), the zero-containing right product has coefficients proportional to 1, ell_j, and (ell_j^2-H_C^(2)-H_(r+j-1)^(2))/2. This follows by expanding all nonzero positive and negative factors around their unique zero.

When a is bounded, the inverse identity gives the rational weight

    w_j = (c)_(a-r) (j+1)_(r-1)/(c+j)_a,
    epsilon=(-1)^(r-1), N=b-1.

The code obtains its exact partial fractions by residues over Q(m), verifies their full sum back to w_j, constructs V_j from cumulative residues, and verifies V_j-V_(j+1)=w_j. It uses full finite summation by parts for q=0. For q=1 and q=2 it retains every endpoint directly. In particular for q=2 the left factor has

    n=0: 1;  n=1: -1+Bt;
    n>=2: -Bt/[n(n-1)] + B^2t^2(1-H_(n-2))/[n(n-1)] + O(t^3).

Thus neither the penultimate negative constant nor its positive linear term is discarded.

Every remaining sum is a rational weight times one harmonic number. The new reducer changes variable to the actual harmonic index, takes exact rational partial fractions, and evaluates unweighted reciprocal sums by finite harmonic differences. For fixed poles it reduces H_j/(j+z) to H_(j+z)/(j+z) and a finite rational correction. For variable poles it uses

    T(L,z)=sum_(j=0)^(L-1) H_j/(j+z),
    T(L,z+1)-T(L,z)
      = H_L/(L+z) - (H_L-sum_(k=1)^L 1/(k+z))/z.

Length changes retain the actual last term H_L/(L+z). The convolution base is T(L,-L)=-(H_L^2-H_L^(2)), while T(L,1)=(H_L^2-H_L^(2))/2. All generic poles and endpoints are separated for m>=10; finite products separately cover every lower index. The only remaining unbounded masters are Tplus=T(2m,m) and Tminus=T(2m,-3m).

All 390 derived coefficient functions match the supplied complete kernel arrays exactly as formal rational/harmonic expressions. The 65 newly derived six-function maps are saved, not replaced by a status label. Applying every affine prefactor and physical multiplier reconstructs every one of the 208 signed rows and both full moments. A prefactor p0+p1*t+p2*t^2 contributes its p0*cubic + p1*quadratic + p2*linear partner; the kernel constant is proved zero, so p3 contributes zero. No higher kernel coefficient is asserted zero.

## 6. Full finite master relation and its direction

For positive integers n,c let A=H_(n+c-1)-H_(c-1), B=H_(n+c-1)^(2)-H_(c-1)^(2). Then

    T(n,c)+T(n,-n-c)
      = H_n(1/c-1/(n+c)) - (A^2-B)/2 - A/(n+c).

For the c=1 base, the complete finite convolution is

    sum_(j=0)^(n-1) H_j/(n-j)
      = sum_(k,l>=1,k+l<=n) 1/(kl)
      = sum_(r=2)^n 2H_(r-1)/r = H_n^2-H_n^(2).

Apply it also at n+1 and remove the actual final H_n term. Both sides at c=1 become -(H_n^2-H_n^(2))/2+H_n-2H_n/(n+1). For the step in c, the positive master uses the displayed T shift. The positive magnitude of the negative master has step

    (H_n+H_(n+c)-H_c)/(n+c+1) - H_n/(c+1),

obtained by interchanging finite sums and using partial fractions. Substituting A'=A+1/(n+c)-1/c and B'=B+1/(n+c)^2-1/c^2 into the proposed right side gives exactly the difference of these two steps. The newly authored free-variable rational check proves that identity; the 144 integer checks are corroboration only.

At n=2m,c=m, the resulting elimination of Tminus agrees with the full field. The remaining Tplus coefficient is nonzero and negative in each of its three degree-two slots. Its sign is independently proved from the complete shifted numerator/denominator arrays before any bound is applied.

Termwise H_j <= H_(2m) gives

    0 <= Tplus <= H_(2m)(H_(3m-1)-H_(m-1)).

The difference is at most 2, since 1/(j+m)<=1/m and sum_(j=0)^(2m-1)(H_(2m)-H_j)=2m. Only the upper bound is needed. Because the three complete coefficients are negative, this substitution gives a lower bound on the complete field. It is not a cancellation claim or an ordinary-sign inference from positive point counts.

## 7. Independently reconstruct the complete shell and fixed-height field

The distinguished tail's excess subtotal h>=0 has binomial multiplicity

    binom(D+h+2,2) = binom(h+2,2)+D(h+1)+D(D+1)/2.

Hence Q=V_3+D V_2+D(D+1)V_1/2. For V_r there are 3m+r coordinates of total 3S, grouped into three free top coordinates, a distinguished r-coordinate capped group and m-1 three-coordinate capped groups. Translating each selected violation by S+1 gives the complete single and pair functions

    C_g = sum_(i=0)^(g-1) binom(S+g,g-1-i)
                            binom(2S+N-g-1,N-g+i),
    C_gh = sum_i sum_j binom(S+g,g-1-i) binom(S+h,h-1-j)
                            binom(S+N-g-h-1,N-g-h+i+j+1),
    N=3m+r.

Thus V_r=binom(3S+N-1,N-1)-(m-1)C_3-C_r+binom(m-1,2)C_33+(m-1)C_3r. The pair formula includes residual S-2. All 30 first/second-order sector coefficients are independently rederived by their unique-zero falling products, then compared to the data; this does not assume a positive sign for either pair coefficient.

Set X=S-D,Y=D and let B=P at U0=3S+2D. Direct differentiation at fixed S,U gives

    H=(-partial_X+partial_Y)B-2Q,
    P_D=H+(U-3S-2D)Q_D.

The subtraction 2Q is compulsory. With v_r=[S]V_r, w_r=[S^2]V_r and G=v_2+v_1/2, the entire degree-two field is

    H_[2] = (w_2+w_1/2-w_3/3+3G)S^2
             +(v_1+3+(4/3)G)SD+(3/2)D^2
             +(partial_X-partial_Y)[3M(S)+M(S+D)]_[3].

All terms in this expression, its two-master form, and its one-master reduction are exact independently checked identities. The complete shell derivative has [degree 1]Q_D=G S+D, where

    G=(9/2)H_(3m)
      +(-3645m^5+15795m^4-23787m^3+13977m^2-1920m-484)
       /(972m^5-3564m^4+3996m^3-1044m^2-456m+160).

Using H_(3m)>=H_9 and shifting m=3+h, the full rational residual G-4 has nonnegative numerator and denominator coefficients and positive denominator constant. Its complete source certificate reverses to this independently reconstructed G.

## 8. Reverse all signs into the entire field

For m>=10 write H_(3m)=H_30+T, T>=0. The following conservative independent box contains every actual harmonic tuple:

    Delta=H_(3m)-H_(2m) in [0,5/12],
    Epsilon=H_(2m)-H_m in [0,3/4],
    J=H_(3m)^(2) in [H_30^(2),5/3],
    6m(H_(3m)^(2)-H_(2m)^(2)) in [0,1],
    2m(H_(2m)^(2)-H_m^(2)) in [0,1].

The reciprocal sums are bounded by their respective integrals. For x>=1, log x<=(x-1/x)/2 follows by differentiation with equality at 1, yielding the rational first-harmonic bounds. Also H_5^(2)+1/5<5/3 bounds the full second-harmonic sum. No decimal or unproved zeta approximation enters.

The verifier independently substitutes these affine box maps, the exact second-harmonic differences, and the proved upper bound for Tplus into the complete one-master field. For the X^2, XY, Y^2 slots it subtracts respectively 4,8,4. It reverses every shifted rational numerator/denominator array, checks every scalar sign and every strictly positive denominator constant, checks the entire 3-by-72 index namespace for each slot, and expands the full tensor Bernstein basis of degree (2,2,1,1,1).

Exactly 648 rows and 18,720 scalar coefficients reconstruct the three complete lower residuals as identities over Q(m) in all formal box variables. All numerator coefficients are nonnegative; all denominator coefficients are nonnegative with positive constant. Therefore all three residuals are nonnegative for every real m>=10 and every point of the conservative box, proving H_[2]>=_coef 4(X+Y)^2 at every integer m>=10.

For each m=3,...,9 and overlap m=10, the new code independently computes every live kernel with both complete finite falling-product identities. It applies all prefactors, sums all 208 signed rows, reconstructs Q independently, forms the complete baseline B and subtracts 2Q after differentiation. It compares the complete selected fields to each saved bridge. All 1,664 signed row comparisons and 1,040 layout/identity calculations agree. Every finite H_[2] coefficient exceeds 4,8,4 respectively; the complete H_[0] and both H_[1] coefficients also satisfy 27187/39366 and 2,2 at every bridge index. Thus no index is missing between the finite bridge and the unbounded certificate.

The same independently derived rows reconstruct the complete quadratic field H_[1]. All eight shifted certificate pairs, comprising 120 scalar coefficients, reverse exactly to its harmonic lower bound H_[1]>=2S. The constant H_[0] is reconstructed from the complete linear moments and its rational residual above 27187/39366 has an independently generated nonnegative-coefficient certificate after shifting m=3+h. Hence the lower-order dependencies are paid by this reconstruction as well.

## 9. Fixed-height integration and actual same-height base

Differentiating with respect to the unscaled physical width d introduces one factor t. The complete derivatives therefore satisfy

    [t]   partial_d P >= 27187/39366,
    [t^2] partial_d P >= 2s+(3/2)(u-3s-2d),
    [t^3] partial_d P >= 4s^2+4s(u-3s-2d).

For the last line use the complete G s+d >=4s and the nonnegative stable-height surplus throughout [d0,d1]. Integrating these exact coefficient polynomials at fixed s,u gives the bounds in section 1. This is algebraic integration between legal integral endpoint originals; no LR oracle is evaluated at fractional partitions.

The width map adds the increment as fours to the first tail. Increasing E and D together preserves earlier rows and every interval form. The first three interface slacks are unchanged; the fourth and all tail ballots hold at the final stable endpoint. Subtracting the added fours is the integral inverse on the image. This proves legality, while the full compensated coefficient calculation proves the signs.

At d=0 the displayed literal triple equals exactly the A82 detached four-letter triple at the same m,s,u. Its hypothesis is u>=3s, implied by the final stable bound. The canonical acceptance expressly adopts the full strict all-degree theorem in this domain. The supplied U10 copy of FOUR-LETTER-HEIGHT-v1.md is byte-identical to the accepted canonical proof, SHA-256 b7276a38856805248d58eeba22d6cb07cec62a99fa94ed5731bd2a6db26a8ef2. The acceptance's complete CHECKS, review-dispositions and scope hashes all match. This uses an actually accepted dependency at its literal scope; it does not newly execute its finite bases or turn the provider's audit into canonical authority.
