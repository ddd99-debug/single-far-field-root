# Primary full-text reading record — 2026-09-09

This is a reading record for the nested physical attack, not a claim that published multi-incidence monotonicity solves the one-plane-wave problem. No downloaded article text or PDF is included in this public directory. Exact original bytes and the extracted text are retained locally under:

`independent_relay_001/.runtime/literature/continuation005/nested_physical_attack/`.

The JSON alongside this record gives their absolute local paths, source URLs, page counts, and separate PDF/text SHA256 hashes. All six files were moved with before/after byte-hash checks. The medium paper's temporary filename was corrected to its actual authors, Griesmaier and Harrach.

## 1. Albicker and Griesmaier

*Monotonicity in inverse obstacle scattering on unbounded domains*. KIT preprint 2020/6; journal version: Inverse Problems 36 (2020), 085014, DOI 10.1088/1361-6420/ab98a3.

[Author-institution primary full text](https://publikationen.bibliothek.kit.edu/1000117730/100668100).

Read in the downloaded 29-page PDF:

| PDF pages, one-based | Printed pages | Items checked |
|---|---|---|
| 7 | 5 | Theorem 3.2, full sound-soft factorization; Remark 3.3 |
| 14–15 | 12–13 | Finite Loewner order definition/equivalence; Theorem 5.3 and proof |
| 16–17 | 14–15 | Theorem 5.5, all hypotheses, and proof |

Scope retained: an operator on $L^2(S^{d-1})$, quadratic forms outside an unknown finite-dimensional exceptional space, and Herglotz probing operators. The mixed result explicitly assumes interior nonresonance. The proof package does not replace these hypotheses by a single Dirac incident direction.

## 2. Griesmaier and Harrach

*Monotonicity in inverse medium scattering on unbounded domains*. SIAM Journal on Applied Mathematics 78(5) (2018), 2533–2557, DOI 10.1137/18M1171679.

[Author primary full text](https://www.math.uni-frankfurt.de/~harrach/publications/farfield_monotonicity.pdf).

Read in the downloaded 25-page PDF:

| PDF pages, one-based | Printed pages | Items checked |
|---|---|---|
| 1–2 | 2533–2534 | Penetrable, real, nonabsorbing medium setting |
| 5–6 | 2537–2538 | Lemma 3.1; Theorem 3.2; Corollary 3.4 |
| 10–11 | 2542–2543 | Lemma 3.9 and proof; deduction of Theorem 3.2 |

Scope retained: the comparison is of a unitary-transformed far-field difference for media, on $V^\perp\subset L^2$. The finite exceptional space is produced explicitly in the proof; its removal is not justified by approximating a Dirac mass.

## 3. Galkowski, Marchand, Wang, and Zworski

*The Scattering Phase: Seen at Last*. SIAM Journal on Applied Mathematics 84(1) (2024), 246–261, DOI 10.1137/23M1547147.

[Author-institution primary full text](https://discovery.ucl.ac.uk/10181263/7/Galkowski_23m1547147.pdf).

Read in the downloaded 16-page PDF:

| PDF pages, one-based | Printed pages | Items checked |
|---|---|---|
| 1–2 | 246–247 | Definition of the continuous scattering phase; monotonicity discussion |
| 5–6 | 250–251 | Sections 1.2 and 1.3: trapping and frequency derivative; separate mention of obstacle monotonicity |

The proof package distinguishes a frequency derivative from an obstacle-size derivative. Its full-turn countertest is calculated directly for actual three-dimensional balls.

## 4. Exact special-function identities

The following NIST DLMF sections were opened directly and used to check formulas, rather than relying on search summaries:

- [10.19](https://dlmf.nist.gov/10.19): fixed-argument large-order Bessel and Hankel asymptotics.
- [10.47](https://dlmf.nist.gov/10.47): spherical definitions.
- [10.49](https://dlmf.nist.gov/10.49): exact finite Hankel sum and the elementary degree-zero/degree-one formulas.
- [10.50](https://dlmf.nist.gov/10.50): spherical Wronskian.

The geometric series bounds, shell constructions, implicit-function estimates, distribution coefficient contradiction, and collar proof of the imaginary Poisson regularity in the candidate are derived in the candidate itself.
