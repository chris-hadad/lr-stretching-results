# A negative LR stretching numerator

For the **outer** partition λ=(4,4,3,3,2,2,1,1) and inner partitions μ=(3,3,2,2,1,1), ν=(2,2,2,1,1), the complete stretching polynomial is

```math
P(t)=\binom{t+4}{4}\frac{t^2+5t+30}{30},\qquad
\sum_{t\ge0}P(t)z^t=\frac{1-z+z^2}{(1-z)^7}.
```

Every ordinary coefficient of P is positive. The numerator has a negative coefficient, so this is a counterexample to the **KTT numerator conjecture**, separate from the ordinary-coefficient KTT conjecture. The latter remains open. No global minimum-rank claim is made.

The [proof and exact degree certificate](PROOF.md) give dimension six and six lattice points at stretch one. The [raw certificate](anc/rank8-dimension-certificate.json) and two independently written models make the entire polynomial reproducible:

```sh
python3 -B results/numerator-counterexample/reproduce.py
```

Python 3.11 or later and the standard library suffice. The command regenerates all 84 hive inequalities and their saturated affine chart, checks the degree certificate, counts LR tableaux and hive points from the raw partitions at t=0,...,12, and reconstructs the exact coefficients. Values 0,...,6 determine the polynomial under the proved degree bound; values 7,...,12 are unused checks. The two counters share only the raw partitions. The retained historical checker has a narrower scope documented in [ancillary notes](anc/README.log).

The numerator itself was already published in matrix semi-invariant theory: see [Makam, Section 6](https://arxiv.org/pdf/1510.08420) and [Domokos–Drensky](https://arxiv.org/pdf/1101.3178). The review manuscript explains its LR identification. A bounded search found no earlier explicit LR/KTT refutation, but Google Scholar/MathSciNet coverage is incomplete and worldwide novelty is not asserted.

The older [corrected census statement](anc/census-statement.log) is reported context only. Its ranks and bounds apply to reduced forms, it distinguishes G1 from full-numerator coverage, and its large spools are outside this minimal package. No large census was repeated for this update, and no census is a premise of the witness.

This is an exact computer-assisted certificate and hand argument, with independent AI review recorded separately. It is not a Lean proof or an assertion of external human review. The rank-twelve predecessor was recorded in the project's Astra002 session; the smaller example and initial hand certificate came from the Claude-assisted workflow. The present raw-input reconstruction and exposition were prepared with GPT-6 Astra under Chris Hadad's direction.
