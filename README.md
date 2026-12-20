# Permanents of block permanents in orders two and four

[Peiwei Wu](https://orcid.org/0009-0008-3096-1669) and [Qian Peng](https://orcid.org/0009-0009-2486-2485)  
Correspondence to [Qian Peng](mailto:qianpeng@student.unimelb.edu.au)  
[Manuscript](main.pdf) · [LaTeX source](main.tex) · [Finite verification](verify/verify_all.py)  
[Zenodo archive · 10.5281/zenodo.25241513](https://doi.org/10.5281/zenodo.25241513) · [GitHub repository](https://github.com/zxcipo753/block-permanent-dominance-orders-two-four) · [Citation metadata](CITATION.cff)

## The inequality

Partition a complex Hermitian positive semidefinite matrix $A$ into $b$ block rows and columns, with blocks $A_{ij}$ of common order $a$. Write $B_{ij}=\operatorname{per} A_{ij}$ and take $|B|$ entry by entry. For $a\in\{2,4\}$, Theorem 1.1 gives

$$
\operatorname{per} A \;\ge\; \operatorname{per}|B|
\;\ge\; \operatorname{per} B \;\ge\; 0.
$$

The absolute value is taken after summing the terms of each inner permanent. The result holds for every $b\ge 1$ and every Gram dimension $d\ge 1$, including singular matrices and arbitrary correlations within a block. For order two, if all diagonal entries are positive, equality of the full permanent with either outer permanent holds exactly when all off-diagonal blocks vanish. A zero diagonal entry makes all three permanents zero.

Combined with the [earlier packet inequalities](https://doi.org/10.5281/zenodo.25216992) and, under its stated hypotheses, the [subgroup reduction](https://doi.org/10.5281/zenodo.25216165), Theorem 1.1 gives the consequence for Marcus’s signed equal-block inequality and Lieb’s permanental dominance inequality stated in Corollary 1.2. The proof of Theorem 1.1 is independent of both earlier results.

## Reading the proof

| Source | Role |
| --- | --- |
| [main.tex](main.tex) | Statements, prior results, consequences for subgroups, scope of computation and references |
| [sec_framework.tex](sec_framework.tex) | Gaussian inner products, exchanges, minimality and the permutation law |
| [sec_a4_quartic.tex](sec_a4_quartic.tex) | A uniform deletion bound on restrictions of a hypothetical shortest failure, a common threshold and a finite cover of the remaining edge domain |
| [sec_a2_quadratic.tex](sec_a2_quadratic.tex) | Path compression, restoration by matchings, a common covariance for every remaining integral and equality |

Build from the directory containing `main.tex` with [Tectonic](https://tectonic-typesetting.github.io/). A first build may need access to the TeX bundle.

```sh
tectonic -X compile main.tex
```

## Full verification

Use Python 3.8 or newer, a POSIX shell, and a C++17 compiler with threads, signed 128-bit integers and the signed-integer-overflow sanitizer. The floating-point estimates assume IEEE 754 binary64 with round-to-nearest (ties to even), gradual underflow and correctly rounded basic operations and square root. The drivers disable fast math, reassociation and floating-point contraction. They compile into temporary directories and require no third-party Python packages or network access.

```sh
THREADS=8 python3 -I -B -W error verify/verify_all.py
```

The wrapper runs [the quartic driver](verify/a4/verify.py) and then [the quadratic driver](verify/a2/verify.sh). It stops on the first failure. Success ends with `PASS both block orders, all finite checks` and exit status zero. Set `CXX` to a compiler executable if needed. The quartic subdivision accepts `THREADS` from 1 to 32 and defaults to the smaller of 14 and the available CPU count.

* **Order four.** The driver regenerates the integer bounds from [the price table](verify/a4/mixed_price.dat), checks auxiliary estimates and traverses the complete compact cover. The [quartic transcript](verify/a4/VERIFIED.log) records 138,227,104 nodes and 69,113,848 leaves for 592 motion pairs, each starting with 400 ordered shape pairs. The maximum depth was 51. Every label was resolved.
* **Order two.** The driver checks the split divisor, path estimates and logarithmic supports. The row and edge checks use 447 active profiles and a separate passive price table. The [quadratic transcript](verify/a2/VERIFIED.log) records 679,813 Gaussian row boxes and 1,800,585 residual edge boxes. In the upper row range the driver encloses all five components of each of the 605,645 accepted Gauss–Legendre tangents a second time with directed intervals. The Laguerre check is auxiliary.

The programs certify the finite inequalities specified in the paper. The arguments for arbitrary dimension and length, the matching and entropy reductions, and the equality proof are analytic. Tests on individual permutation laws check identities on those examples only. The numerical margins in the transcript refer to different scaled inequalities and give no uniform gap between permanents.

### Which files prove each scalar bound?

Section 5 of the manuscript gives the same map. An embedded input is a polynomial, interval or constant defined in the named file. Integer checks round divisions outward where needed. Rational checks include rigorous series remainders. The binary64 checks use the rounding assumptions above and the separate `outward.hpp` in each tree. Floating-point proposals only select trials or subdivisions.

#### Order four

All paths below start in [verify/a4](verify/a4/).

| Assertion | Checker | Inputs | Arithmetic |
| --- | --- | --- | --- |
| Deletion estimate (3.3) | [verify_deletion.py](verify/a4/verify_deletion.py) | Embedded angular and summation bounds | Rational log bounds |
| Frame (3.15), spectral charge (3.18), angular factor (3.25) | [verify_projection.py](verify/a4/verify_projection.py) | Embedded polynomials | Rational Bernstein subdivision |
| Retained Gaussian field, §3.7 | [verify_field.py](verify/a4/verify_field.py) | Embedded Hessian, curvature and series bounds | Rational |
| Self-exposure, field origin, center costs and three limits (3.30) | [verify_tail.py](verify/a4/verify_tail.py) | Embedded constants and `verify_upper.py` | Integer log bounds and rational intervals |
| 35 knots, 20 shape bins and 321 polygon nodes | [verify_prices.py](verify/a4/verify_prices.py) | [mixed_price.dat](verify/a4/mixed_price.dat), `verify_upper.py` | Integer ticks, rational bounds and integer square roots |
| Compact comparison (3.29) and all shape labels | [verify_compact.py](verify/a4/verify_compact.py), [compact.cpp](verify/a4/compact.cpp) | Regenerated tables, `compact.hpp`, `planes.hpp` | Outward binary64 balls and affine bounds, integer coverage counts |
| Division regression | [test_division.cpp](verify/a4/test_division.cpp) | [outward.hpp](verify/a4/outward.hpp), exact powers of two | Binary64 with dyadic comparison bounds |
| Auxiliary transport and cut tests | `verify_upper.py`, `verify_cut.py` | Embedded thresholds and margins | Directed integer bounds |

The compact driver runs the division regression before traversal. For the balls $2^{-1040}\pm0$ and $2^{-498}\pm2^{-538}$, the rounded product of the midpoint quotient and the denominator radius vanishes. The test checks the returned radius and both endpoints against dyadic bounds on the exact range. It also checks negative denominators, the strict gap test and nonfinite outputs.

#### Order two

Paths below start in [verify/a2/core](verify/a2/core/), apart from the [driver](verify/a2/verify.py) in its parent directory. The driver matches the 56 supports used in the final comparison to their source lists. The 58-entry auxiliary list is used for path compression.

| Assertion | Checker | Inputs | Arithmetic |
| --- | --- | --- | --- |
| Split divisor (4.1)–(4.2) | [checks/sibling_exchange/exchange.cpp](verify/a2/core/checks/sibling_exchange/exchange.cpp) | Embedded determinants and parameter ranges | Integer dyadic intervals at scale $2^{40}$ |
| Algebra, variance minorant, frame, secants and quadrature moments | Driver, [cert/algebra.py](verify/a2/core/cert/algebra.py) | Embedded polynomials and `bridge/profiles.dat` | Integer and rational |
| Row entropy and predecessor bounds | `cert/entropy.py`, `checks/new_a2/verify_information.py` | Embedded inequalities and sample laws | Rational and integer log bounds |
| Compressed rows and endpoints (4.26)–(4.27) | `cert/path_rows.py`, [cert/promote.cpp](verify/a2/core/cert/promote.cpp) | [cert/promote.inc](verify/a2/core/cert/promote.inc), large-slope list and log routine in `verify_transport.py` | Directed integers, including bilinear interpolation |
| High and low path charges, §4.6 | `cert/traffic.py`, `path_price.cpp` | `cert/path_rows.py`, `cert/medium.py`, embedded cut bounds | Directed integers |
| 44 large slopes and 12 additional logarithmic supports (4.42) | [checks/new_a2/verify_transport.py](verify/a2/core/checks/new_a2/verify_transport.py), [cert/medium.py](verify/a2/core/cert/medium.py) | Internal support lists matched to [cert/lower.inc](verify/a2/core/cert/lower.inc) | Integer bounds and rational intervals |
| Active profiles and Gaussian rows (4.71) | `bridge/profiles.hpp`, `bridge/small.cpp`, [bridge/site.cpp](verify/a2/core/bridge/site.cpp) | [bridge/profiles.dat](verify/a2/core/bridge/profiles.dat), `bridge/pilot.hpp`, `bridge/quad.hpp` | Integer partition checks, outward binary64, second directed enclosure of each accepted quadrature tangent |
| Two active ends (4.77) | [bridge/active.cpp](verify/a2/core/bridge/active.cpp) | `bridge/profiles.dat`, `bridge/dual.hpp` | Outward binary64 |
| One active end (4.78), either orientation | [bridge/mixed.cpp](verify/a2/core/bridge/mixed.cpp) | `bridge/profiles.dat`, `profile.hpp`, `cert/lower.inc`, `bridge/mixed_dual.hpp` | Outward binary64 |
| Two passive ends (4.55) and passive rows with zero residual | [bridge/passive.cpp](verify/a2/core/bridge/passive.cpp) | `profile.hpp`, `cert/lower.inc`, `contact.hpp` | Outward binary64 |
| Boundary samples, map and cofactor examples | `cert/arithmetic.py`, `cert/mapcheck.py`, `cert/residual.py` | `cert/numeric.cpp` and embedded test families | Rational and integer cross-checks, including binary64 samples |

### File integrity

The [SHA-256 manifest](verify/SHA256SUMS) covers the wrapper, both verification trees and both transcripts. Its SHA-256 digest is `0ffb9775a0945cf3fa42f075f731a3406b168477bd327a570c695ad7c7e629ce`. To identify the exact files accompanying this manuscript, compare the first command's output to the digest here and in Section 5, then check every listed file.

```sh
shasum -a 256 verify/SHA256SUMS
(cd verify && shasum -a 256 -c SHA256SUMS)
```

### Lean 4 formalization (`BlockPermOrdersTwoFourLean_M62_4K.tar.gz`)

Version `1.2.0` adds the quadruple-kernel-verified Lean 4 (`v4.35.0`, Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`) formalization (`430` reachable `.lean` files, `115,303` lines, `2,945` public theorems, `0 sorry`, `0 admit`, `0` custom axioms, `0 native_decide`, standard axioms `[propext, Classical.choice, Quot.sound]` only; native `rfl` specification gates in `SpecGate.lean` and `BridgeSpecGate.lean`; `lake build --wfail`, `leanchecker`, `leanchecker-paranoid`, and `nanoda_bin` all passing on `958` exported target constants).

Unconditionally proved in Lean 4 are `Theorem11 ↔ highRankQuadratic ∧ highRankQuartic` (`frame_reduction`), `Theorem11 → Corollary12` (`corollary_of_main`, retaining explicit interfaces for the two cited companion reductions), all non-compact Section 3 analytic proofs, the Section 4 small-contact active–active regime `v > 2.5` (`active_edge_small_contact`), and `16` standalone Section 4 analytic bridge theorems across `9` modules (verified in the 4-kernel export closure, not yet wired end-to-end into `highRankQuadratic`). Theorem 1.1 is assembled conditionally (`Theorem11_of_covers_and_glue`) modulo `QuarticCompactCover` (externally backed by `verify/a4/compact.cpp`), `QuadraticFiniteCovers` (externally backed by the 7 `verify/a2/` covers), and the residual non-finite `QuadraticMat2Glue` interface (which does not assume `ActiveEdgeInequality`, `MixedEdgeInequality`, or `PassiveEdgeInequality`). See Section 5 of `main.pdf` and `sources_sha256_m62.txt` for exact scope and checksums.
