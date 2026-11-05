# Independent A84 four-letter symbolic algebra

Curated mathematical proof, 5 November 2026. The mathematical argument and
hypotheses below retain their source scope. Source hashes, editorial omissions
and replay limits are recorded in [the source map](../SOURCE-MAP.json) and the
[current module guide](../README.md).

## Kernel normalization, complete envelopes and coverage

For `d=2m+3+q` and `L=d-2-p`, the shifted binomial in Eq. 10 has factors
`v-1-k,...,v+L+p-k`. Remove the complete consecutive positive block
`v+1,...,v+L`. The remaining factors are
`(v)_fall_(k+2) (v+L+1)_rise_(p-k)`, while
`d!/L!=(L+1)_rise_p d(d-1)`. This gives Eq. 11 as a whole polynomial identity,
including the strict factors `v(v-1)`.

The first construction expands the displayed Eq. 11 numerator. A second
construction forms the remaining factors directly from this cancelled binomial
block, with a separate recurrence for the `binom(q,k)` coefficients. Their
complete ordinary v coefficients agree in all 80 case/degree rows. Both use
exact polynomial arithmetic, with unbounded variables retained.

For p=3 and p=5, the cases are `q=0,...,p-1` with
`m=max(3,q)+x`, and `q=p+y,m=p+y+x`, for x,y >= 0. These cover every
m >= 3 and 0 <= q <= m. Every denominator has nonnegative coefficients and a
positive constant. For each ordinary v degree, `U3_degree*D-N` for p=3 and
`N+N5_degree*D` for p=5 has nonnegative coefficients. The complete bounds
include degree zero and every degree through p+2; exterior degrees vanish
identically. There are 24 p=3 upper rows and 48 p=5 lower rows.

The eight p=1 controls use q=0,m=3+x and the stronger bulk domain
q=1+y,m=1+y+x. The requested bulk domain is its subset x+y >= 2.
This avoids losing the m=q and m=q+1 cases by shifting the bulk origin to 3.
The p=1 numerator agrees identically, for symbolic m,q, with
`-(2m+1-q)v+(2m-2q)v^2+(q+1)v^3`. Its quadratic and cubic coefficients
are nonnegative under q <= m. The linear reserve is retained.

## Direct reconstruction of H1

The code expands every term of Eq. 23: five q terms and all 28 h,a,i positions
of r, including the zero binomial positions. It clears the common positive
polynomial denominator

`E=(3m-3)(3m-2)(3m-1)(3m)(3m+1)(3m+2)(3m+3)`.

Each r term has S degree at most `i+2-h <= 5`; q has degree at most four.
Consequently H1 has degree at most five. This is a direct expansion with
symbolic m, rather than interpolation or sampled m values.

The reconstructed H1 numerator divides exactly by
`(3m-3)(3m)(3m+3)`, leaving the denominator
`D=(3m-2)(3m-1)(3m+1)(3m+2)`. Each of the six resulting rational coefficients
agrees exactly with its reported Eq. 23 expression. After m=x+3, both the
reconstructed lower numerators and `Hbar_degree*D-H1_numerator_degree` have
nonnegative coefficients. All six coefficients therefore satisfy
0 <= H1_degree <= Hbar_degree for every m >= 3. The full higher S tail is
identically zero.

## Telescoping and scalar reserves

With `a=2m+q+1` and `f(q)=-q/[a(a+1)]`, clearing the three positive factors
proves `f(q)-f(q+1)=kappa_q`. The endpoints q=0,m+1 give
`sum kappa_q=1/[3(3m+2)]`. The numerator of kappa is positive because
`2m+1-q >= m+1` on 0 <= q <= m.

Summation by parts with weights m-q+1 gives
`e_m=-sum(q=1,...,m+1)f(q)`. Set j=2m+1+q and use
`q/[j(j+1)]=1/(j+1)-(2m+1)(1/j-1/(j+1))`. The exact endpoints give

`e_m=H_(3m+3)-H_(2m+1)-(m+2)/(3m+3)`

`=sum(j=2m+2,...,3m+3)(3m+3-j)/[j(3m+3)]`.

Every summand is nonnegative. Replacing j in its denominator by 2m+2 and
summing the complete numerator sequence 0,...,m+1 yields
`e_m <= (m+2)/[12(m+1)]`. The difference from 5/48 is
`(m-3)/[48(m+1)]`, which is nonnegative for m >= 3. No harmonic-value panel
is used. The independent telescope for `1/[d_q(d_q-1)]` gives
`1/[6(m+1)]` with both endpoints retained.

The other scalar reserves were checked after clearing their positive
denominators and substituting m=x+3. In particular
`(3m+3)(3m+2)-44m=(m-3)(9m-2)`, and the E2, X0 and A2 denominator reserves
retain their exact m=3 boundaries.

## Complete cap and ratio coefficients

The complete three-term Pcap factors through the binomial recurrence into
`v(v-1)a_(3m-2)(v) B/[(3m)(3m-1)]`. All five ordinary v slots of its
cleared numerator agree with
`0,-B0,B0-B1,B1-B2,B2`. At m=x+3 the complete S coefficients prove
`0<=B0<=c0`, `B0-B1>=0`, `B1-B2>=0`, and `B2>=0`.
The factor `2/[9(3m-1)]<=1/36` is checked at its exact boundary.
The displayed Eq. 22 expression also gives 0 <= p_m <= pbar coefficientwise.
The strict v=0,1 births remain present.

All 21 Eq. 30 affine identities agree exactly with their cross products and
have nonnegative coefficients at m=x+3. In addition, the complete degree-zero
through degree-three coefficients of each of the seven ratio differences
were checked after clearing the entire positive product denominators.
For P, its literal newly inserted factors have slopes
`1/(m+1),2/(2m+3),1/(m+2)`. Their matched cross differences against Rstar
are exactly 0,1,1; every coefficient of the whole rational product difference
was also checked. The ten complete subtracted prefactors in Eq. 29 have
nonnegative coefficients and use these verified ratios. The main prefactor
identity retains the complete E0 reserve:
`(S+1)(1+3S)-6*(5/48)S=1+(27/8)S+3S^2`.

## Factor hypotheses and analytic reach

For Eq. 15, at any threshold z > 0 the left slope count is
`min(l,floor(A/z))+min(k,floor(B/z))`, at most
`min(l+k,floor((A+B)/z))`. Sorted slope matching proves full coefficient
comparison for A,B >= 0, including zero slopes and empty products.

For Eq. 16 assume A >= B >= 0. If A < z, both left counts vanish. Otherwise
their sum is at most `floor(A/z)-1+floor(B/z)`, at most
`floor((A+B)/z)-1`, and at most l+k. This is the shifted right count.
Sorted matching therefore proves the full comparison with the r=2 start.
Extra positive right factors are inserted only in the forward direction.

On a fixed homogeneous lower-band ray, write U=S+zeta and v=S-zeta with
0 <= zeta <= S. Thus S+v <= 2S, U+v=2S, A=U-S=zeta >= 0,
S+U >= v, and A+v=S. The exact l+L length identities and the E0 shifted
endpoint through r=n-1 are checked; R_m adds the factor through r=n.
The A=0 prefactor for X1 vanishes at every l>0 while its l=0 value stays one.

For E2 set N=n-6 >= m. The formal coefficient of z^N in
`(1-z)^(-A)(1-z)^(-v-1)` proves the whole Vandermonde sum
`sum(l=0,...,N)(A)_rise_l/l!*a_(N-l)(v)=a_N(A+v)`.
Every omitted l>m term has nonnegative ordinary coefficients for A,v >= 0.
This proves the truncated bound for every index without numerical m samples.
On w<0 A2 is identically zero; its polynomial from the w>=0 chamber is never
continued across that boundary.

The Eq. 31 induction algebra follows conditionally from these complete ratio
and prefactor comparisons. Root integration still owns the complete G19 base,
finite two-chamber bridge, inherited geometry and W sign, the complete Eq. 1
character/cap derivation, and the inherited Unit 4 equality for J1. This lane
checks positivity of the displayed Q/R factors, but does not reprove that
inherited J1 equality. It makes no whole-family adoption claim.
