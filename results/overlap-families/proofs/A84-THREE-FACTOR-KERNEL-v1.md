# A84: a complete Schur-kernel reduction and compensated route obstructions

Curated mathematical proof, 5 November 2026. The mathematical argument and
hypotheses below retain their source scope. Source hashes, editorial omissions
and replay limits are recorded in [the source map](../SOURCE-MAP.json) and the
[current module guide](../README.md).

## 1. Complete object and kernel

Let n>=1, 0<=k,l,m<=n, h_i=h_i(u,v), r_i=h_i-uv h_(i-1), r0=1,
X=(1-u)^(-1), Y=(1-v)^(-1). Retain the whole primitive

    E=[u^n v^(n+1)](v-u) X^(A+2) Y^z r_k r_l r_m,
    F=partial_z E at FIXED A, followed by A=x+z, x,z>=0.

Write R=r_k r_l r_m. Insert log Y=v integral_0^1 (1-tv)^(-1)dt into
the derivative. The extraction becomes [u^n v^n]. Since R is symmetric,
average with u and v interchanged. This gives exactly

    F=[s_(n-1,n-1)] R K_(x,z),
    K=(XY)^z integral_0^1
           [X^(x+2)/(1-tv)-Y^(x+2)/(1-tu)]/(u-v) dt.    (1)

Indeed for any symmetric series S,
`-[u^n v^n](u-v)^2 S/2=[s_(n-1,n-1)]S`. The latter follows directly
from the two-variable Schur formula and holds coefficient by coefficient.
No constant primitive or compensating family was dropped. At n=0 the whole
primitive is constant and its derivative is zero.

For d_j(w)=(w)_rise_j/j!, the complete Schur coefficient of this kernel is

    c_(a,b)=[s_(a,b)]K
      =d_(a+1)(A+2)d'_(b+1)(z)-d_b(A+2)d'_(a+2)(z), a>=b>=0. (2)

This can be obtained by extracting the two antisymmetric monomials before
dividing by u-v, or directly by expanding the integrated geometric series.
Thus it retains both endpoints of the coefficient, including b=0.

## 2. Positive complete coefficient of the kernel

Put N=a+1, M=b+1 and

    P_(M,N)(w)=product_(q=M)^N (w+q+1)/q.

Use the complete A83 deleted-factor polynomial

    H_r(z)=1/r! sum_(i=0)^(r-1)(2r+1-i)
                            product_(0<=v<r,v!=i)(z+v).

It has nonnegative ordinary coefficients. The birth recurrence is exactly

    d'_(r+1)(z)=(z+r+1)d'_r(z)/r-H_r(z)/(r(r+1)).

Telescope EVERY r=M,...,N and retain the final endpoint. Equation (2) becomes

    c_(a,b)=d_(M-1)(A+2){[P_(M,N)(A)-P_(M,N)(z)]d'_M(z)
         +sum_(r=M)^N H_r(z)/(r(r+1))
                           product_(q=r+1)^N (z+q+1)/q}. (3)

At r=N the actual multiplier is 1/(N(N+1)), with the empty product 1.
After A=x+z all factors and the product difference are ordinary nonnegative.
Therefore the ENTIRE K is Schur-positive with coefficient polynomials
nonnegative in x,z. This is an all-index exact kernel theorem.

The unresolved inequality remains [s_(n-1,n-1)]r_k r_l r_m K>=0.
Kernel positivity alone does not sign it because r_i=s_(i)-s_(i,1) for i>=1.
The full r products, not a positive surrogate, remain attached to (1).

## 3. Full collected-atom obstruction and actual compensation

The independent Fraction lane expands the full rectangle/log series directly
at fixed A, then sets A=x+z. Separately it expands all Schur coefficients by
(2)-(3), retains S and every H occurrence, and contracts the full r product.
All 63 complete kernel splits and each entire derivative agree at
n=3;k,l,m=1,1,1, n=6;2,2,2, and n=8;3,3,3.

The proposed sufficient route that each fully collected H multiplier be
nonnegative FAILS. Its complete adverse atoms are compensated as follows:

| Complete field | Atom and slot | Adverse atom | S and other H atoms | Full F |
| --- | --- | --- | --- | --- |
| n6;222 | H1, z | -3/40 | 827/360 | 20/9 |
| n6;222 | H1, z^2 | -1/40 | 1001/240 | 199/48 |
| n8;333 | H1, z | -3/40 | 791/360 | 191/90 |
| n8;333 | H1, z^2 | -7/160 | 7051/1440 | 1747/360 |
| n8;333 | H3, x | -7/72 | 27/40+23/60 | 173/180 |
| n8;333 | H3, xz | -23/180 | 877/240+1301/720 | 16/3 |
| n8;333 | H3, x^2 | -7/144 | 259/240+9/80 | 823/720 |
| n8;333 | H3, x^2 z | -1/12 | 245/48+3/8 | 259/48 |

These are not cherry-picked unpaired occurrences: the full collected
multiplier, complete H polynomial and all same-slot partners were retained
before extraction. Every coefficient of the three COMPLETE tested F fields is
nonnegative; their constants are 5/6, 5/12 and 71/210 respectively. Finite
positivity does not establish the missing all-index joint payment.

For n3;111 the entire field has the instructive identity

    F=2c_(1,0)-3c_(0,0)
      =x^2+2xz+2x+(z/2)H1(z)+H2(z)/3.

The same complete kernel method can pay this smallest adjacent contribution,
but that success does not survive as separate H-atom positivity at larger indices.

An unrestricted multiplicative-closure shortcut is also false: replacing R by
r1^5 at n=4 gives the COMPLETE derivative constant -5/3. In the direct
expansion of (u+v-uv)^5, choosing zero, one or two copies of -uv contributes
40/3, -15 and 0 respectively; higher choices have no supported extraction.
This is a full five-factor auxiliary obstruction outside the triple family,
not an LR original. No candidate status attaches to it.

## 4. Earlier-mask diagnostic and physical limits

The complete two-active-single/no-pair fields were independently derived for
n=2,...,5, every r=0,...,n and epsilon=(1,1),(1,0), 36 fields in total.
All whole ordinary derivative fields are nonnegative, but 20 have adverse
rising-atom weights. The smallest includes n2,r2,D5,epsilon11,(l,i,j)=(1,1,1)
with weight -1/2, and epsilon10,(2,1,0) with weight -1/2. The complete
primitive, both single sectors, physical derivative -partial_e+partial_x+
partial_y, rising weights and their full ordinary expansions are frozen.
This is a second failure of a separate sufficient atom payment, with full
positive parent fields, not an unbounded sign proof.

The full three-factor problem now has a different positive kernel but still
requires joint payment AFTER its three signed factors. A successful proof
must restore each physical d_k(Ht)d_l(Gt)d_ell(delta t), BOTH distinct ell=0,1
occurrences, the physical derivative factor t, and both full prefix endpoints.
It would pay only the last chamber; the earlier multiple-mask chambers and
general L>=2 actual fixed bases are independent obligations. The A84 one-tail
theorem pays its own actual fixed base and restricted first/sole chamber only.

No new literal original, LR backend, candidate or additive coverage was used.
All fields, failures, omission controls and exact costs are at the A84
verification/unequal-diagnostics handoffs. Unbounded identities (1)-(3), the
bounded adverse-atom statements and their physical non-transfer limit are the
only selected claims of this document.
