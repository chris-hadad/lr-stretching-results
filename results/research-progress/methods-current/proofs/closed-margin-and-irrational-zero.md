# Independent root derivation of two Pro061 sign-certificate results

Curated methods extract, 5 November 2026. The source mathematical conditions
and formulas below are retained. Source hashes, exact editorial ranges and
current check limits are in the supplement source map and module guide.

Pólya/Bernstein degree elevation and strict-positive polyhedral certificates are
classical methods. The sampling argument is related to the work credited in
LITERATURE.md; the displayed cubic is a classical norm form. No priority or new
mechanism claim is made for these methods.

## Complete degree elevation with a closed positive margin

Let m >= 1, r >= 0, and p(x) = sum_{|beta|=r} p_beta x^beta be a real homogeneous polynomial. Include every degree-r slot, including zeros. Put S = sum_i x_i, b_beta = p_beta / multinomial(r; beta), and D = max b_beta - min b_beta over the entire degree-r basis. For N >= r let C_(N,alpha) be the coefficient of x^alpha in S^(N-r) p and B_(N,alpha) = C_(N,alpha) / multinomial(N; alpha).

For r >= 1, direct multiplication and factorial cancellation give

    C_(N,alpha) = sum_beta p_beta multinomial(N-r; alpha-beta),
    B_(N,alpha) = sum_beta b_beta product_i binomial(alpha_i,beta_i) / binomial(N,r).

A shifted multinomial is exactly zero when any shift is negative. Thus all source slots, including impossible draws and adverse contributions, are retained within the same target coefficient. Fix a population of N labeled objects with alpha_i objects of color i. The second expression is the mean of b_beta under r draws without replacement. Drawing with replacement has mean p(alpha/N). Conditional on all labels being distinct, the latter distribution equals the former; the probability of a collision is 1 - (N)_r/N^r. Both conditional means lie in the interval [min b,max b]. Therefore

    |B_(N,alpha) - p(alpha/N)| <= D [1 - (N)_r/N^r]
                               <= D binomial(r,2)/N.

This proof retains repeated colors: the collision event concerns individual labels. It applies to every boundary exponent, not just positive coordinates. When r = 1 there are no collisions and equality of the means is exact. When r = 0, p is constant; every normalized coefficient is exactly p, including N = 0. The zero polynomial, D = 0 and m = 1 retain those literal conclusions.

If p >= mu > 0 on the entire closed simplex S = 1, then all collected coefficients are strictly positive whenever

    N >= max(r, floor(D binomial(r,2)/mu) + 1)    for r >= 1.

For r = 0 the constant itself is the certificate. The sharper collision inequality D [1 - (N)_r/N^r] < mu is also sufficient. These are sufficient bounds, not assertions of optimal degree. Conversely a finite positive coefficient list gives p > 0 on the whole closed simplex: the multinomial monomials are nonnegative and sum to one, including on all closed faces. Compactness then supplies a positive minimum. The strict closed-margin premise cannot be replaced by positivity only at rational points or on the open simplex.

The elementary zero-slot control p = xyz, r = 3, alpha = (1,1,1), N = 3 has full D = 1/6, B = 1/6 and p(alpha/N) = 1/27. The exact error is 7/54, equal to the collision bound. Omitting the nine zero source slots falsely sets D to zero. This is an actual failure of the omitted-slot variant.

## Obstruction to every finite rational conical coefficient-sign cover

Let a > 0 satisfy a^3 = 2 and G(x,y,z) = x^3 + 2y^3 + 4z^3 - 6xyz on the entire nonnegative orthant. With A = x, B = a y and C = a^2 z,

    2G = (A+B+C)((A-B)^2+(B-C)^2+(C-A)^2).

Thus G >= 0, and its nonzero zero set is exactly the ray t(a^2,a,1), t > 0. Irreducibility of X^3-2 over Q (the rational-root test) makes 1,a,a^2 rationally independent. The vector w = (a^2,a,1) lies in no proper rational linear hyperplane. It is not proportional to a nonzero rational vector, so G is strictly positive at every nonzero rational point of the orthant.

Consider any complete finite cover of the orthant by closed rational polyhedral cones contained in it. A cone C containing w is full-dimensional, since its span is rational. Moreover w is interior to C: any proper boundary face lies in a proper rational supporting hyperplane. Take any finite rational generating roster v_1,...,v_m for C, retaining duplicates, redundant generators and zeros. For sufficiently small epsilon > 0, w - epsilon sum_i v_i remains in C. Express that remainder as a nonnegative combination of the full roster, and add epsilon to every coefficient. This gives T(u_star) = w with every u_star,i > 0, where T(u) = sum_i u_i v_i.

T has rank three, so P(u) = G(T(u)) is a nonzero polynomial. For every nonzero real polynomial Q(u), the product QP is nonzero, by the integral-domain property, and vanishes at u_star. A nonzero polynomial with all coefficients nonnegative is strictly positive at any strictly positive parameter point; with all coefficients nonpositive it is strictly negative. Therefore the complete collected coefficient list of QP contains both signs.

Consequently no such complete finite rational conical cover, even with cell-dependent nonzero polynomial multipliers of arbitrary finite degree, can make every cell's full pullback have nonnegative monomial coefficients. Multipliers need not be homogeneous or positive for this obstruction. The zero multiplier is excluded, and parameters are independent: imposing extra parameter equations changes the architecture. G already has a valid algebraic nonnegativity proof, so this excludes a particular coefficient-sign method, not other sign certificates. The same reasoning applies to S^(k-3)G for every integer k >= 3.
