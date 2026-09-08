# Independent verification result

Terminal verdict: **PROVED** (the scoped finite-representation theorem).
Verification JSON verdict: **correct**.

Run: 20260908T175938Z_014e66aaa827. RH_MODE: AUDIT_RH.
History visibility: the supplied complete theorem/proof and accompanying artifacts, plus independently inspected primary literature. No earlier verifier verdict is a premise. All mathematical helper roles used gpt-6-astra with ultra reasoning.

## Theorem and hypotheses

Fix the given real \(k>0\), real unit \(d\), and \(z=d\cdot x\). Let the finitely many centers \(a_j\in\mathbb C^3\) be distinct. On a connected real open \(\Omega\) containing every sufficiently large real \(x\), assume specified nonzero complex-valued real analytic branches
\[
r_j^2=(x-a_j)\cdot(x-a_j),\qquad
r_j(R\theta)=R-\theta\cdot a_j+O(R^{-1})
\]
uniformly for real unit \(\theta\), with the complex bilinear dot product.

For each fixed finite own-center Laurent expression
\(A_j\in\mathbb C[x-a_j,r_j,r_j^{-1}]\), evaluated on that branch and satisfying \(A_j=O(|x|^{-1})\) uniformly at infinity, the field
\[
U=e^{ikz}+\sum_j A_j e^{ikr_j}
\]
has no nonempty embedded real \(C^1\) two-dimensional zero patch in \(\Omega\).

In particular this applies to every finite collection of point jets
\(\partial_x^\alpha(e^{ikr_j}/r_j)\) with arbitrary complex coefficients and incident coefficient exactly one. It excludes a whole nonempty compact smooth zero boundary in the branch domain.

## Findings and first unsupported line

The full fourteen-section proof was checked in its written order. No mathematical critical error or gap was found. The first unproved or false line is **none within the stated theorem**. No proof repair is required.

The detailed deduction-by-deduction record is in [sequential_audit.md](sequential_audit.md). Source-pending entries in that chronological record are resolved by [source/reference_check.json](source/reference_check.json); computation-pending entries are resolved by [computation/REPRODUCTION.md](computation/REPRODUCTION.md).

| Sections | Verified implication |
|---|---|
| 1–3 | Exact domain and scope; all-order derivative recurrence; Laurent membership; uniform far-field decay; Helmholtz equation; actual Sommerfeld condition; conjugate-root and real-root determinations. |
| 4 | Minimum vanishing order turns a \(C^1\) zero patch into an analytic subpatch; a nonzero algebraic analytic function vanishing on a surface supplies a nonzero real polynomial and hence a Nash subpatch. |
| 5 | A finite choice of line direction preserves algebraicity, nonzero coefficients, and nonconstant phase differences. The common compact curve and minimal-relation logarithmic-derivative argument prove algebraic-exponential independence. |
| 6–7 | A nonreal center cannot share the incident phase on a real surface. A real center gives a unique unbounded paraboloid. Only its own Laurent amplitude is continued along that paraboloid, yielding a contradiction with decay. |
| 8 | Analytic chart reduction, common nonzero restricted amplitudes, empty and cancelled source configurations, and the single-real-completed-center case. |
| 9–10 | Exact conjugation-completed phase equations and direct amplitude membership in each slice field. Both closed-active and missing-conjugate eliminations yield a nonzero polynomial on every fixed slice. |
| 11 | The transcendence-degree tower, exact shifted-series Ax SF application, and both countability synchronizations on common intervals yield one constant rational radius relation over the chart. |
| 12 | The explicit null-cone construction isolates a smooth branch point for each distinct complex center; a connecting path, local meridian, and reversed path flip exactly that root. No nontrivial ambient constant-coefficient radius identity is possible. |
| 13–14 | The synchronized relation is nonzero algebraically in the ambient domain, so its zero surface has a Nash subpatch, contradicting Sections 5–7. Computational and physical-scope boundaries are preserved. |

In Section 5, differential coefficients can be divided by the nonzero meromorphic differential \(dt\) when applying minimality over the common meromorphic function field. In Section 7, any unbounded sequence on the full paraboloid eventually lies in the far exterior contained in \(\Omega\), where the continued own-center expression agrees with the stipulated positive branch and its decay applies. These are valid routine details of the written arguments, not missing hypotheses.

## Dependencies and source verification

The sole externally cited non-elementary transcendence result is Ax's one-variable formal SF: rationally independent zero-constant series \(f_1,\dots,f_m\in t\mathbb C[[t]]\) satisfy
\[
\operatorname{trdeg}_{\mathbb C}
\mathbb C(f_1,\dots,f_m,e^{f_1},\dots,e^{f_m})\ge m+1.
\]
The citation is James Ax, *Transcendence and differential algebraic geometry*, ICM Nice 1970, volume 1, pp. 483–485, SF on printed p. 483. The original defines its field dimension notation as transcendence degree and states that SF follows from the next theorem. [Original IMU proceedings](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM1970.1/ICM1970.1.ocr.pdf).

The required arXiv theorem search ran first. Its related analytic Ax result was not substituted for the exact cited statement. Built-in web search followed. The built-in PDF opener failed, but direct download of the official source with the permitted installed Python succeeded.

The downloaded volume has 47,490,685 bytes and SHA-256
`c74d061380b8527c93234e23d493339614558983a60ae362a3d01711d2f2c20a`.
It is identical to the explicitly cited archived primary-source volume. The archived three-page source PDF has SHA-256
`ff8c3abb1e4e416677f409b9aa7cb5b783c01047253a4b10b7b5b6f38141d2b3`.
Only the cited literature PDFs were read from that archive; no old proof or verifier verdict was read.

Printed p. 483 was independently rendered from the full volume and visually inspected. The sign is **\(\ge\)**; OCR alone misleadingly renders it as \(>\). This resolved source-reading issue does not affect the cited formula. The same series, constant field, rational independence, and inequality are used on each fixed slice after subtracting \(h_j(0)\). No genericity or Jacobian assumption is imported.

Other dependencies are the standard analytic identity and implicit/inverse function theorems, basic polynomial/field algebra, and the compact nonsingular curve model of a one-variable finite algebraic function-field extension. The proof supplies the substantive regularization, phase geometry, synchronization, and monodromy arguments.

## Independent reviews and computation

The root reviewed every section itself. Separate bounded reviews reconstructed Sections 9–11 and Sections 4–7/12; their detailed derivations are in [independent/phase_ax_audit.md](independent/phase_ax_audit.md) and [independent/geometry_monodromy_audit.md](independent/geometry_monodromy_audit.md). Their agreement is not used as mathematical evidence in place of the arguments.

Both supplied programs were extracted byte-for-byte from the preserved input. They were run with
`C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe`.
Assertions were enabled. Each program exited 0 with empty stderr, and every exact-arithmetic assertion passed.

| Program | Source SHA-256 | Actual output bytes |
|---|---|---:|
| check_complex_algebra.py | 506b3b4d18ebbb46cd3862ab83e96b66ee85206d7c19be46334ca5a99f4122a8 | 700 |
| check_complex_green_amplitudes.py | 477db16638ca3ca4f411a7ac8014d0750dd4fbfff29af8511f6ab0b7001edbcd | 635 |

**Nonmathematical artifact finding:** the quoted expected blocks have 702 and 637 bytes. In each case the expected bytes equal the actual output plus exactly one terminal CRLF. All substantive bytes match. The reproduction driver exited 1 solely for that strict comparison; neither certificate failed. The first comparison helper's explanatory note incorrectly attributed a difference to line-ending conventions. Its original version is preserved, and comparison_details_v2.json explicitly corrects it: both actual and expected use CRLF.

The algebra tests cover the stated formulas and phase checks for \(M=2,\dots,8\). The derivative tests cover the first/second derivatives, Laplacian, and 35 multiindices through total order four. They do not establish all-order or all-\(M\) validity, which the checked manuscript arguments establish, and they do not replace Ax or any analytic/geometric step.

## Scope limitations

This conclusion retains arbitrary finite real/complex centers, all finite jet orders, the precise connected outgoing branch domain, the full \(C^1\) surface conclusion, and the broader explicit own-center Laurent class. The domain need not be semialgebraic. No physical field is continued through an obstacle or branch cut. Only a proposed algebraic radius identity is continued in the complex complement for monodromy, and only a real center's own explicit amplitude is continued on its paraboloid.

The auxiliary class does not require Helmholtz. For the jets, Helmholtz and outgoing radiation were proved directly. Infinite expansions, continuous source densities, arbitrary physical scattered fields, and unrestricted inverse-obstacle uniqueness remain outside the result. This is an independent mathematical proof audit, not a Lean build or proof-assistant certificate. No canonical claim, branch, publication, or Goal state was modified.

## Reproduction

1. Verify the frozen prompt hash: `3afcfb31f87437e4a91933acf0cd3cc8151d826cd45bd2565fe10779651a3e61`.
2. Read sequential_audit.md and source/reference_check.json alongside the supplied proof. The exact dependency structure is in DEPENDENCY_GRAPH.mmd.
3. Use the already installed Poppler tools on source/ICM1970.1.ocr.pdf: `pdftotext -f 521 -l 523 -layout` extracts the three printed article pages; `pdftoppm -f 521 -l 521 -singlefile -png` renders SF. Compare the inequality visually.
4. Follow computation/REPRODUCTION.md to rerun the two unedited programs in a fresh directory with the permitted interpreter, preserving existing evidence. Read each certificate exit code separately from the strict-output comparison driver.
5. CHECKSUMS.sha256 covers the delivered fixed artifacts, including source code and raw logs. The actively written runtime log.md and the manifest itself are intentionally excluded. Memory-channel snapshots are included in audit_memory.

All new audit outputs are inside the current isolated verification workspace.

