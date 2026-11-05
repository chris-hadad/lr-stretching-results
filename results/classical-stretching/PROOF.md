# Exact all-stretch certificates and model independence

The raw weights and both coordinate systems are stated in the [README](README.md). Internally `anc/witnesses.py` doubles every epsilon coordinate, including roots and rho, to preserve spin half-weights with integer data.

## Vector-partition model

For C3 the positive roots are ei±ej (i<j) and 2ei, with rho=(3,2,1); for B3 they are ei±ej and ei, with rho=(5/2,3/2,1/2). Steinberg's formula is

```math
e(n)=\sum_{w,v\in W}\det(w)\det(v)\,
K\bigl(w(n\lambda+\rho)+v(n\mu+\rho)-(n\nu+2\rho)\bigr).
```

Here K(b) counts all nonnegative integral combinations of the nine positive roots equal to b. Convert epsilon coordinates to simple-root coordinates by (b1,b1+b2,(b1+b2+b3)/2) in C3 and (b1,b1+b2,b1+b2+b3) in B3. The code uses every signed permutation, combines equal terms, and drops a term only after proving its three nonnegative-coordinate inequalities admit no integer n≥0. Each remaining term is the complete count of x≥0 integral with Mx=na+b. Doubling both sides of an equation retains the lattice; no division or residue is discarded.

The regenerated [C3 model](anc/c3-model.log) produces the retained [symbolic output](anc/c3-symbolic.log). For n≥7 it is

```math
1-\frac38n-\frac58n^2+
\left(\frac94+\frac32n\right)\left\lfloor\frac n2\right\rfloor.
```

Its finite values for n=0,...,6 are 1,0,3,1,6,3,10. Substitution n=2m or n=2m+1 gives the two claimed quadratic constituents, and the finite exceptions agree. Distinct parity polynomials on infinite progressions rule out period one, proving exact degree two and minimum quasiperiod two.

The [B3 model](anc/b3-model.log) produces [zero on odd n and 1+floor(n/4) on even n](anc/b3-symbolic.log), with the even tail beginning at n=12 and every smaller value checked. On n=0 mod 4 the constituent is 1+n/4; on n=2 mod 4 it is 1/2+n/4. These cannot be a single polynomial on all even n, so a period of two is impossible. The representation has period four, and a minimum quasiperiod divides a valid period, hence the minimum is four.

`check_symbolic.py` parses a deliberately restricted arithmetic/domain grammar and refuses unsupported syntax. Its syntax tree proves each expression's polynomial degree and the denominators governing floor periods. For each tail residue, equality on degree+1 exact values is therefore a polynomial-identity proof; every finite exception is checked separately. The output does not assume the disputed universal period theorem. The counting certificate relies on Steinberg's formula and barvinok's exact parametric counting implementation; this is not a proof-assistant kernel certificate.

## Independent character model

Freudenthal's recurrence computes the multiplicity mλ(β) from larger weights:

```math
(\|\lambda+\rho\|^2-\|\beta+\rho\|^2)m_\lambda(\beta)
=2\sum_{\alpha>0}\sum_{k\ge1}(\beta+k\alpha,\alpha)m_\lambda(\beta+k\alpha).
```

Weyl invariance reduces to dominant weights. For the rectangular highest weights used here the Weyl-orbit convex hull is a coordinate cube, giving finite support. Dominant-root-order and root-lattice tests retain the correct parity. The exact Weyl character identity then gives

```math
C^\nu_{\lambda\mu}=\sum_{w\in W}\det(w)
 m_\lambda\bigl(w(\nu+\rho)-(\mu+\rho)\bigr).
```

This second implementation shares the raw weights and root definitions, but no stored counts, partition-function table, affine model or barvinok output. It independently reconstructs every value at n=0,...,16. The C3 values are 1,0,3,1,6,3,10,6,15,10,21,15,28,21,36,28,45.

## Which assertions fail

The published [De Loera–McAllister article](https://www.maths.tcd.ie/EMIS/journals/EM/expmath/volumes/15/15.1/DeLoera.pdf) states the period bound as Proposition 1.2 and the odd/even coefficient assertion as Conjecture 4.7. [ArXiv v1](https://arxiv.org/pdf/math/0501446) instead gives arbitrary modulus in the conjecture and does not contain that period proposition. The C3 negative constant refutes either coefficient formulation. The B3 example concerns the period proposition alone.

[Mulmuley, GCT VI](https://arxiv.org/pdf/0704.0229v4), Definitions 1.2.2/1.2.4 and Hypotheses 1.2.3/1.2.5, asks for coefficient positivity and strict saturation of the original constituents. The odd C3 constituent is nonzero but vanishes at n=1, refuting these type-C hypotheses. This does not refute a theorem conditional on them, a residue-index formulation, or type-A KTT positivity. No general corrected period theorem is asserted.
