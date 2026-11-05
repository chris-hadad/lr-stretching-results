# A85 joint-payment lane: terminal obstruction and third-layer payment

Curated mathematical proof, 5 November 2026. The mathematical argument and
hypotheses below retain their source scope. Source hashes, editorial omissions
and replay limits are recorded in [the source map](../SOURCE-MAP.json) and the
[current module guide](../README.md).

## 1. Complete object and inherited exact reduction

Use the root-owned A83 THREE-FACTOR-BOUNDARY-v1.md, together with A84
THREE-FACTOR-KERNEL-v1.md. All statements below concern the full primitive

    E_(n;k,l,m)(A,z) = [u^n v^(n+1)] (v-u)
                       (1-u)^(-A-2)(1-v)^(-z) r_k r_l r_m,
    r_i = h_i(u,v)-uv h_(i-1)(u,v), r_0=1,
    F_(n;k,l,m)(x,z) = (partial_z E at FIXED A)|_(A=x+z).

Here n >= 0 and 0 <= k,l,m <= n. Keep all constant primitives. Let
K=k+l+m and d=2n-K. The exact full pair reflection preserves d and the
entire E, decreases n, and terminates at a zero/constant branch or a canonical
triple with every pair sum <= n. Such a triple satisfies n <= 2d. Thus every
nonzero case with d <= 12 reduces to n <= 24. If d < 0 the reduction must
reach a zero branch. The n=0 primitive is 1 and its derivative is zero.
Auxiliary permutations and reflections do not change physical LR row labels,
physical prefactors, the original lattice or the original actual degree.

Write q_(N,M-1) for the A83 full primitive and, to avoid an offset ambiguity,
write Dcal_(N,M)=partial_z q_(N,M-1) at fixed A. Explicitly, for N>=M>=1,

    q_(N,M-1) = A_N(A)d_M(z)
                -A_(M-1)(A+1)[d_(N+1)(z)-d_N(z)],
    A_r(w) = product_(i=1)^r(w+i)/r!,
    d_r(w) = product_(i=0)^(r-1)(w+i)/r!.

At M=0 the primitive is A_N(A), whose derivative is zero. Invalid indices
are zero before differentiation. For sorted k<=l<=m, the complete organizer is

    E = sum_s [B_s q_(N_s,M_s-1)
               -C_s q_(N_s-1,M_s-1)+W_s q_(N_s-2,M_s-1)],
    N_s=n-s, M_s=n-K+s, C_s=U_s+V_s,
    B_s = #[max(0,s-m), min(k,s,k+l-s)],
    U_s = #[max(0,s-m+1), min(k,s,k+l-s-1)],
    V_s = #[max(0,s-m), min(k-1,s,k+l-s-1)],
    W_s = #[max(0,s-m+1), min(k-1,s,k+l-s-2)].

Each interval cardinality is max(0,upper-lower+1). Zero multiplicities are
removed before nominal indices are evaluated. In particular C_s <= 2B_s;
C_s=0 when N_s=M_s, and W_s=0 when N_s<M_s+2.

## 2. Unbounded obstruction to complete sector positivity

Take the ENTIRE triple (n;2,2,2), for every integer n>=5. Its complete
organizer has exactly these four labeled sectors:

| s | N_s | M_s | B_s | C_s | W_s |
| --- | --- | --- | --- | --- | --- |
| 0 | n | n-6 | 1 | 2 | 1 |
| 1 | n-1 | n-5 | 2 | 4 | 2 |
| 2 | n-2 | n-4 | 3 | 3 | 0 |
| 3 | n-3 | n-3 | 1 | 0 | 0 |

Every corresponding q term remains in E, including M=0 constants and the
actual M<0 absence at n=5. This table plus section 1 is a complete unbounded
representation, not a selection of derivative occurrences.

The full Dcal constant after A=x+z is

    c(N,M) = [x^0 z^0]Dcal_(N,M) = 1/M + M/[N(N+1)].       (1)

This follows from d'_r(0)=1/r, A_N(0)=1 and A_(M-1)(1)=M.
The ENTIRE s=2 derivative sector has constant

    3[c(n-2,n-4)-c(n-3,n-4)]
      = -6(n-4)/[(n-3)(n-2)(n-1)] < 0.                    (2)

Its W multiplicity is actually zero; no W term was dropped. Thus a sufficient
proof that every complete s sector is ordinary nonnegative is false at every
n>=5, even though the full parent need not be negative.

The actual s=3 terminal has constant 1/(n-3)+1/(n-2). Their sum is

    [2n^2-13n+29]/[(n-3)(n-2)(n-1)] > 0.                 (3)

Indeed at n=5+v the numerator is 14+7v+2v^2. The other two sectors have
nonnegative constants: zero when M<=0; otherwise the exact second difference is

    c(N,M)-2c(N-1,M)+c(N-2,M)
      = 6M/[(N-2)(N-1)N(N+1)].                            (4)

Consequently the FULL parent constant is positive at every n>=5, with all
adverse contribution in (2) explicitly paid by its own terminal (3), and
(4) additionally retained. At n=6 the four complete constants are

    0 + 1/30 - 1/5 + 7/12 = 5/12.

The complete E and F for n=5,...,9 were reconstructed by sector and frozen
before joining the already frozen direct-rectangle parents. Every coefficient
of each whole E and F matches. Their whole F fields are nonnegative; this
finite whole-field fact is not extrapolated to n>=10. The unbounded claims in
this section are exactly (1)-(4) and the complete organizer table.

### Physical meaning of the same-occurrence payment

In the full physical last-chamber expansion this triple has the actual
occurrence k=l=2, ell=3, hence prefactor

    d_2(Ht)d_2(Gt)d_3(delta t),

and the physical derivative adds t. Its degree-four contribution is its
auxiliary constant times HG delta/12. Therefore (2) gives an adverse
same-occurrence slot

    -HG delta (n-4)/[2(n-3)(n-2)(n-1)],

and the actual s=3 terminal pays it according to (3), multiplied by the SAME
positive HG delta/12. Integration over a full last-chamber interval additionally
multiplies this slot by U-V. This is a compensated decomposition inside one
actual prefactor occurrence. It is **not a theorem about the entire physical
degree-four coefficient**, which also receives every other k,l,ell occurrence.
No original ordinary-negative coefficient or LR candidate follows.

The route change is precise: a successful all-layer argument must transport
payment between s sectors, including actual terminal sectors. Enlarging an
H atom to its entire local B-C+W sector does not suffice.

## 3. Full third homogeneous layer at every index

Let T_(N,M) be the total-degree N+M-3 layer of Dcal_(N,M). The full six-term
formula is

    T_(N,M) = 1/[N!(M-1)!] *
      [ a A^(N-2) z^(M-1) + b A^(N-1) z^(M-2)
        + c A^N z^(M-3) - e A^(M-3) z^N
        - f A^(M-2) z^(N-1) - g A^(M-1) z^(N-2) ],        (5)

where

    a = N(N+1)(N-1)(3N+2)/24,
    b = N(N+1)(M-1)^2/4,
    c = (M-1)(M-2)(3M^2-7M+2)/24,
    e = { [M(M+1)/2-1]^2 - [M(M+1)(2M+1)/6-1] }/2,
    f = N(N-2)(M-1)(M+2)/4,
    g = N(N-1)^2(3N-10)/24.

A zero multiplier removes its term before a nominal negative exponent is
evaluated. Formula (5) follows by taking the first three elementary-symmetric
coefficients of EVERY rising product in q, including the +d'_N endpoint.
The verifier also checks (5) against direct full q expansion for all
1<=M<=N<=12, 78 pairs, without using those checks as its unbounded proof.

Let P_(N-1,M) be the complete second layer of Dcal_(N-1,M), as in A83.
For N>=7 and 1<=M<=N-1, the following is an exact coefficient inequality:

    T_(N,M) - 2P_(N-1,M) >=_coef 0 after A=x+z.           (6)

Here is a complete symbolic certificate for (6). For M>=3 factor out the
positive A^(M-3)z^(M-3)/[N!(M-1)!], and put R=N-M. The remaining homogeneous
polynomial is

    p A^(R+3) + q A^(R+2)z + r A^(R+1)z^2
      + a0 z^(R+3) + b0 A z^(R+2) + c0 A^2 z^(R+1),       (7)

with

    p = (M-1)(M-2)(3M^2-7M+2)/24,
    q = N(N-3)(M-1)^2/4,
    r = N(N-1)(3N^2-19N+2)/24,
    a0 = -e,
    b0 = -N(N-6)(M-1)(M+2)/4,
    c0 = N(N-1)(-3N^2+37N-82)/24.

At N>=7, p,q,r are nonnegative. After A=x+z every coefficient at x-degree
j>=3 is therefore nonnegative: the other three terms have x-degree <=2.
For j=0,1,2 the EXACT remaining coefficient is

    f_j(M,R) = p binom(R+3,j)+q binom(R+2,j)+r binom(R+1,j)
               +a0 [j=0]+b0 [j<=1]+c0 binom(2,j).         (8)

The machine-readable UNBOUNDED-SHIFT-CERTIFICATE-v1.json supplies all ordinary
coefficients of (8) on these exhaustive domains: M=7+a,R=b; and each
M=3,4,5,6 with R=7-M+b, a,b>=0. Every displayed coefficient is nonnegative.
These are exact polynomial identities, so they certify unbounded variables,
not integer sampling. This also covers a harmless superset with R=0.

For M=2, (7) is divisible by A z before the nominal negative prefactor is
applied. The remaining polynomial is

    q A^(N-1) + r A^(N-2)z + b0 z^(N-1) + c0 A z^(N-2).

Only x-degrees 0,1 need checking, and their exact coefficients are
q binom(N-1,j)+r binom(N-2,j)+b0[j=0]+c0. Their nonnegative expansions at
N=7+b are in the same certificate. For M=1 the polynomial is simply
r A^(N-2)+c0 z^(N-2); r>=0 and

    r+c0 = N(N-1)(9N-40)/12 > 0.

Their shifted expansions are retained too. Altogether there are 19 exact
polynomial domains and 141 nonzero nonnegative rational coefficients. The
certificate-generating code directly implements (7)-(8), using a small
Fraction polynomial implementation without external algebra packages.

For d>=13, every supported B term with M>=1 has N+M=d and N>=M, hence
N>=7. If C>0 then N>=M+1. A83 already proves P>=0 and L>=0 (indeed each
full single Dcal is positive). The complete third layer at s is therefore

    B T_(N,M) - C P_(N-1,M) + W L_(N-2,M)
      = B(T-2P)+(2B-C)P+W L >=_coef 0.                   (9)

When C=0 and N=M, use the established positivity of the whole Dcal; when W=0
its nominal index is never evaluated. Every M=0 primitive stays in E and
contributes zero derivative. Thus (9) pays the whole layer including all
actual W and terminal contributions. The exceptional d<=12 domain is paid
by section 4. No all-layer analogue of (6) is claimed; section 2 shows why
actual cross-s payments remain essential at lower layers.

## 4. Entire deficit band d <= 12, with complete finite proof

Canonical reduction n<=2d proves that it suffices to check the full finite
set 0<=n<=24, 0<=k<=l<=m<=n, all pair sums<=n and 0<=d<=12.
There are exactly 588 rows. Counts at d=0,...,12 are

    1, 2, 5, 8, 14, 20, 30, 40, 55, 70, 91, 112, 140.

The primary independently expands the entire r product in the rectangle,
uses both (v-u) endpoints to form E in A,z, differentiates at fixed A, and
then substitutes A=x+z. The secondary independently expands every complete
q primitive in the B-C+W organizer. BOTH entire E and F arrays were frozen
before the join read either array. They agree on all 31,545 nonzero primitive
slots and 29,532 nonzero derivative slots; every F coefficient is nonnegative.

This proves the WHOLE auxiliary theorem F>=_coef0 whenever d<=12, including
all reflected-zero and constant branches. It is a finite proof with a proved
canonical reduction, not an extrapolation from small original rank. It also
supplies the entire d<=12 exceptional domain of section 3. Together with (9)
and A83's two leading layers, the top THREE homogeneous layers of F are
nonnegative at all indices. Lower layers at d>=13 remain open.

Meaningful controls retain complete fields: deleting W changes both E and F
for n6;222, and taking the derivative with x fixed adds a nonzero full
partial_A E field. Neither control discards primitive constants.

## 5. Full physical transfer and its exact limits

The complete literal original remains the A83 family. Let L>=1, b>c>=1,
h,g>0, h+g<=c, 0<=j<=b, s>=j, three labeled widths u,v,k>=b and L labeled
widths w_i>=b+c-h-g-j. Retain

    d_rows=(u,v,k,s,w_1,...,w_L), e=(h,g,j,0,...,0), N_rows=L+4,
    lambda_N=d_rows_N,
    lambda_i=lambda_(i+1)+d_rows_i-e_i,
    mu_i=lambda_i-d_rows_i,
    nu=(sum_i d_rows_i-b-c,b,c,0,...,0).

Lambda is outer. All physical zero rows, labels and ballot constraints, the
saturated integer chart, and the prior actual degrees remain as established
in A83 ORIGINALS-AND-BASES-v1.md. Put H=min(h,g),G=max(h,g),A=c-H-G,
delta=b-c,n=L+1,U=b-j,V=max(b-s,0). P_j is the ACTUAL width-j original
with its own reconstructed content, included once in

    P_s = P_j + Q(U)-Q(V).

The full Q is A83's supported eight-mask prefix, with its once-only scalar
shifts, reflected baseline cancellation, coincident labeled births and both
full endpoints. In the last chamber, Z=H+G+delta+z and x=b-Z, A=x+z. Its
complete derivative on a stretching ray is

    partial_Z Q(Z;t)
      = t sum_(k,l=0)^n sum_(ell=0)^(n+1)
            d_k(Ht)d_l(Gt)d_ell(delta t)
              F_(n;k,l,max(ell-1,0))(xt,zt).              (10)

The ell=0 and ell=1 occurrences remain DISTINCT; the physical factor t remains.
Reflections act on F while the ORIGINAL physical prefactor remains attached.
For ell>=1 that prefactor has degree k+l+max(ell-1,0)+1; for ell=0 its
degree is k+l. Thus the top three auxiliary layers pay the three highest
physical derivative degrees 2n+1,2n,2n-1, including all contributions from
lower prefactor coefficients.

For every last-chamber interval 0<=j<s<=A with H,G,delta>0, integrating (10)
therefore proves strict positive gain coefficients in degrees

    2L+3, 2L+2, 2L+1.                                    (11)

Strictness comes from the ACTUAL k=l=0, ell=0,1 occurrences, together giving
(1+delta t)t Dcal_(n,n)(At,zt). A83's exact positive expression for this
single derivative covers every degree 0 through 2n-1 when x,z>0. Every
nonempty stated interval contains such an interior. No endpoint is removed.

Further, if 1<=L<=5 then n<=6 and every factor in (10) has d<=2n<=12
(or is an exact reflected zero). Section 4 consequently pays the ENTIRE
last-chamber gain P_s-P_j, strictly in all degrees 1 through prior moving
degree 2L+3 when j<s, with zero constant. This is an unbounded physical-width
statement at these L, not a complete higher-L fixed-base theorem.

At s=j the gain is zero. At A=0 there is no nonempty stated last-chamber
interval. H=0,G=0 or delta=0 retain their separately accepted A83 boundary
theorems, not an unstated enlargement here. On the stated unequal domain the
actual moving degree is 2L+3; the actual j=0 fixed base has degree 2L+1,
and 0<j<b has fixed degree 2L+2. No degree is inferred from the auxiliary d.
Physical t=0 retains P=1 and gain zero. Legal reverse steps s->s-1 preserve
all literal floors, keep this last-chamber interval, and decrease s-j to zero;
their terminal is the complete actual P_j. This lane DOES NOT supply its
missing general-L coefficient sign. Earlier multiple-mask intervals likewise
remain an independent obligation. No whole-original claim follows without
both remaining payments; the L=1 base already belongs to A84.
