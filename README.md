# Permanents of block permanents in orders two and four

[Peiwei Wu](https://orcid.org/0009-0008-3096-1669) and [Qian Peng](https://orcid.org/0009-0009-2486-2485)  
Correspondence to [Qian Peng](mailto:qianpeng@student.unimelb.edu.au)  
[Manuscript](main.pdf) · [LaTeX source](main.tex) · [Finite verification](verify/verify_all.py)

## The inequality

Partition a complex Hermitian positive semidefinite matrix $A$ into $b$ block rows and columns, with blocks $A_{ij}$ of common order $a$. Write $B_{ij}=\operatorname{per} A_{ij}$ and take $|B|$ entry by entry. For $a\in\{2,4\}$, Theorem 1.1 gives

$$
\operatorname{per} A \;\ge\; \operatorname{per}|B|
\;\ge\; \operatorname{per} B \;\ge\; 0.
$$

The absolute value is taken after summing the terms of each inner permanent. The result holds for every $b\ge 1$ and every Gram dimension $d\ge 1$, including singular matrices and arbitrary correlations within a block. For order two, if all diagonal entries are positive, equality of the full permanent with either outer permanent holds exactly when all off-diagonal blocks vanish. A zero diagonal entry makes all three permanents zero.

Combined with the [earlier packet inequalities](https://doi.org/10.5281/zenodo.25216992) and, under its stated hypotheses, the [subgroup reduction](https://doi.org/10.5281/zenodo.25216165), Theorem 1.1 removes two of the remaining small-order block obstacles to Marcus’s and Lieb’s permanental inequalities (see Corollary 1.2 in the manuscript for the exact subgroup consequence). Neither external reduction is needed to prove Theorem 1.1.

## Reading the proof

| Source | Role |
| --- | --- |
| [main.tex](main.tex) | Statements, prior results, consequences for subgroups, scope of computation and references |
| [sec_framework.tex](sec_framework.tex) | Gaussian inner products, exchanges, minimality and the permutation law |
| [sec_a4_quartic.tex](sec_a4_quartic.tex) | Bounds on all deletion ratios, a common threshold, and a finite cover of the remaining edge domain |
| [sec_a2_quadratic.tex](sec_a2_quadratic.tex) | Path compression, restoration by matchings, a common covariance for every remaining integral and equality |

Build from the directory containing `main.tex` with [Tectonic](https://tectonic-typesetting.github.io/). A first build may need access to the TeX bundle.

```sh
tectonic main.tex
```

## Full verification

Use Python 3.8 or newer, a POSIX shell, and a C++17 compiler with threads, signed 128-bit integers and the signed-integer-overflow sanitizer. The floating-point estimates assume IEEE 754 binary64 with round-to-nearest, gradual underflow and correctly rounded basic operations and square root. The drivers disable fast math and floating-point contraction. They compile into temporary directories and require no third-party Python packages or network access.

```sh
python3 verify/verify_all.py
```

The wrapper runs [the quartic driver](verify/a4/verify.py) and then [the quadratic driver](verify/a2/verify.sh). It stops on the first failure. Success ends with `PASS both block orders, all finite checks` and exit status zero. Set `CXX` to a compiler executable if needed. The quartic subdivision accepts `THREADS` from 1 to 32 and defaults to the smaller of 14 and the available CPU count.

* **Order four.** The driver regenerates the integer bounds from [the price table](verify/a4/mixed_price.dat), checks auxiliary estimates and traverses the complete compact cover. The reported run visited 138,227,104 nodes and 69,113,848 leaves for 592 motion pairs, each starting with 400 ordered shape pairs. The maximum depth was 51. Every label was resolved.
* **Order two.** The driver checks the split divisor, path estimates, logarithmic supports, Gaussian rows and all three types of residual edges. The default run recomputes accepted quadrature tangents with directed intervals. The [quadratic transcript](verify/a2/VERIFIED.log) includes the numerical boundary tests and the classification of the terminal boxes. The positive integration rule uses five-point Gauss–Legendre quadrature. The Laguerre check is auxiliary.

The programs certify the finite inequalities specified in the paper. The arguments for arbitrary dimension and length, the matching and entropy reductions, and the equality proof are analytic. Tests on individual permutation laws check identities on those examples only. The numerical margins in the transcript refer to different scaled inequalities and give no uniform gap between permanents.

The [SHA-256 manifest](verify/SHA256SUMS) covers the wrapper, both verification trees and the quadratic transcript. To check it on a system with `shasum` installed, run

```sh
(cd verify && shasum -a 256 -c SHA256SUMS)
```
