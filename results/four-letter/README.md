# A complete four-letter family at arbitrary rank

Current scope, 5 November 2026. For integers m>=3, s>0 and u>=s, retain the
literal lambda-outer original, including all displayed physical zero rows:

```text
lambda=(ms+6u,ms+5u,ms+4u,ms+3u,ms,(m-1)s,...,s),
mu=(ms+3u,ms+2u,ms+u,ms,(m-1)s,(m-2)s,...,0),
nu=((m-3)s+6u,s+3u,s+2u,s+u).
```

Its complete ordinary stretching polynomial has strictly positive coefficients
in degrees zero through its actual degree 3m+3, at physical rank m+4. The full tableau chart has saturated
lattice Z^(3m+3), every original capacity and all ballot-prefix families.
At s=0 the entire original is 1+ut: degree one for u>0 and a point for u=0.
The [all-height proof](proofs/A84-FOUR-LETTER-ALL-HEIGHT-v1.md) extends the earlier
[A82 stable-height proof](proofs/A82-FOUR-LETTER-HEIGHT-v1.md), whose bytes and
finite certificate keep their original identities.

<a id="paid-height-gains-and-actual-bases"></a>

## Height gains and actual bases

Every positive height increment has a complete gain with strictly positive
coefficients in degrees 1 through 3m+3 when u>=2s. The proof establishes
strictly positive coefficients for the actual base u=2s; reverse integral steps
terminate there. On u>=3s the inherited stable identity is

```text
C_m(S,U+V)-C_m(S,U)=V W_m(S), U>=3S, V>=0.
```

Here W_m has strictly positive coefficients through degree 3m+2. On stretching rays the gain is
vt W_m(st). The middle-band correction is retained below 3s; it is not continued
as the stable formula. Lower-band gains below 2s, raw index gains and arbitrary
four-letter originals remain open.

The new exact closure includes both independent constructions of all 32 chamber
fields at m=3,...,18 (23,792 full slots), the 61-slot G19 reserve, complete
same-coefficient G3 compensation, endpoints u=2s and u=3s, strict births,
forbidden continuation and final-slot/shape mutation controls. The
[all-index algebra](proofs/A84-ALGEBRA-AND-SCOPE-v1.md) supplies envelopes and
induction checks. It inherits the A82 positive J1 equality; it does not reprove
that equality by finite sampling.

## Connected first-tail originals

Increase the first tail width and the fourth content part together by delta,
with 0<=delta<=s. Explicitly replace the fifth outer part ms by ms+delta and
the fourth content part s+u by s+u+delta; all other displayed parts are retained.
The stable guard is u>=3s+2delta. Physical rank and actual degree remain m+4
and 3m+3. The [complete connected proof](proofs/A85-CONNECTED-COLLARS-v2.md)
retains all 208 signed shell occurrences, both threshold moments and the full
original-row map, including its failure below the stable endpoint.

| Scope | Complete statement |
| --- | --- |
| m=3,4, natural stable guard | All original coefficients are strictly positive; at one fixed height u>=3s+2delta1, the entire width gain from delta0 to delta1 has strictly positive coefficients in degrees 1 through 3m+3 |
| Every m>=3, stable region | Complete positive height gains |
| Every m>=3, u>=(20m^12+2)s | Complete positive original coefficients |
| Every m>=3, u>=K_m s, K_m=ceil(6000m^15 H_(3m+2)+5) | Complete width gains with zero constant and strictly positive coefficients in degrees 1 through 3m+3, with the full bounds in the proof |

The collars are sufficient analytic bounds. They do not close full positivity
at the natural stable boundary for m>=5 or all-order width gains outside the
collars. A zero width or height step has zero gain. At s=0 only delta=0 is
admitted, retaining the segment/point branches.

## First three width coefficients at the natural guard

For every m>=3, s>0, 0<=d0<d1<=s and one fixed u>=3s+2d1, let P_d denote the
connected original just displayed. Put eta=d1-d0 and h=u-3s-d0-d1, so h>=eta.
The [central low-three proof](proofs/A89-CENTRAL-LOW-THREE-v1.md) gives

```text
[t]   (P_d1-P_d0) >= (27187/39366) eta > 0,
[t^2] (P_d1-P_d0) >= 2s eta + (3/2) eta h > 0,
[t^3] (P_d1-P_d0) >= 4s^2 eta + 4s eta h > 0.
```

Its actual same-height d=0 parent is the paid detached original. The proof keeps
all 208 occurrences, 65 unbounded kernel maps, every finite bridge index and
all adverse/master terms. These three coefficient bounds do not assert
complete natural-boundary positivity at higher degrees or a whole physical c4
theorem. The lower returning region and whole rank seven remain open; for
unrestricted KTT positivity see [Current status](../../README.md#current-status).

## Portable reproduction and provenance

The current additions use Python 3.11+ and the standard library. The last
central-width command additionally requires installed SageMath for exact QQ,
polynomial and fraction-field algebra; it needs neither lrcalc nor Normaliz.
All 79 arithmetic JSON inputs are included and individually hash-bound. No
provider program or private proof text is a runtime dependency.

From the repository root, inspect the exact serial commands without running them:

```sh
python3 -B results/overlap-families/code/reproduce_current.py --select four-letter --output /path/to/fresh-family-replay --sage sage --list
```

Remove `--list` to run the selected reproduction. Use a fresh output directory;
the driver executes one child at a time and checks complete outputs and controls.
[Current reproduction details](REPRODUCING-CURRENT.md) identify inherited
premises, exact checks and costs. [Verification status](VERIFICATION.json)
records the successful final guarded fresh-export replay, with v1 and
inherited historical checks retained separately.
The source map preserves original hashes and every public transformation.
The original A82 code/data and proof are retained unchanged; its historical
symbolic command uses SymPy. Internal AI review, human expert review, novelty
assessment and formal certification remain separate.
