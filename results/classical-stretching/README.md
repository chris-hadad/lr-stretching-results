# Stretching counterexamples in types C3 and B3

These are tensor-product multiplicities for classical Lie algebras, **not type-A LR polynomials**. They do not refute the ordinary-coefficient KTT conjecture.

With Bourbaki fundamental weights, the type-C3 inputs are λ=3ω3, μ=ω1+3ω3, ν=2ω1+2ω2+ω3. In orthonormal epsilon coordinates they are [3,3,3], [4,3,3], [5,3,1]. Their stretched multiplicity is

```math
e(n)=\begin{cases}(n^2+6n+8)/8,&n\text{ even},\\(n^2-1)/8,&n\text{ odd}.
\end{cases}
```

The odd constant is −1/8. This contradicts [De Loera–McAllister, published Conjecture 4.7, p. 17](https://www.maths.tcd.ie/EMIS/journals/EM/expmath/volumes/15/15.1/DeLoera.pdf). The constituent is expressed in the **original stretch variable n**. In residue index m, e(2m+1)=m(m+1)/2 has nonnegative coefficients; that formulation is not refuted.

The independent type-B3 inputs are λ=ω3=[1/2,1/2,1/2] and μ=ν=ω1+ω2=[2,1,0]. Here e(n)=0 for odd n and 1+floor(n/4) for even n. Its minimum quasiperiod is four, contradicting the same article's published Proposition 1.2. Its constituents have nonnegative coefficients, so this is a distinct period obstruction.

## Reproduce from the raw weights

```sh
python3 -B results/classical-stretching/reproduce.py
```

Python 3.11 and its standard library suffice for independent Freudenthal/Weyl character reconstruction through n=16 and exact checking of the retained all-n symbolic certificates. To regenerate the symbolic certificates as well, use an installed barvinok `iscc`:

```sh
ISCC=/path/to/iscc python3 -B results/classical-stretching/reproduce.py --full
```

The generator builds the full Steinberg signed sum over 48² Weyl pairs from the raw weights and nine positive roots. Its parametric integer-point model is materially different from the character recursion. The exact symbolic expressions establish degree and period bounds, including all finite exceptions. They are not extrapolated fits. [The proof](PROOF.md) and [ancillary notes](anc/README.log) state the software and classical-formula premises.

The installed symbolic engine used for the current reconstruction is barvinok/iscc 0.41.8. Unknown output grammar or nonempty error output is refused even if the engine exits zero. No network request or installation is performed by these commands.

These are computer-assisted proofs under their explicit classical/software premises, with AI review distinct from Lean or external human review. The original examples came from a Claude-assisted workflow; the present independent reconstruction and exposition used GPT-6 Astra under Chris Hadad's direction. Bounded literature searches found no matching prior refutation; incomplete Scholar/MathSciNet coverage prevents a worldwide novelty claim.
