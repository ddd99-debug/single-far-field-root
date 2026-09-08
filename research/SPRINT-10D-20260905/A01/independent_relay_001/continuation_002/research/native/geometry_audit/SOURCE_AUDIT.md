# Source audit and execution provenance

RH_MODE = RETHLAS_ONLY. No source verdict is used as a mathematical premise.

The original and continuation002 packets were read in full. The supplied
M3 statement, complete proof, and actual JSON report were read. The report
says `correct`, with no critical errors or gaps, but is scoped to the M3
interface identities, hostile examples, and conditional support inclusion.
It does not verify the new line-exclusion/counting seed. The support
inclusion used here is proved again in Lemma 3.

The supplied Stefanov--Uhlmann note was read. Local small-normal-graph
uniqueness is prior art; no novelty claim is made here.

Native `search_arxiv_theorems` was called for local zero-Cauchy uniqueness
of Helmholtz on smooth patches. It returned arXiv 1009.5159 Theorem 4.1,
2211.06836 Theorem 4.6, 1107.0463 Theorem 11.2, and 1208.5511 Lemma 2.3.
Those results impose holomorphic, analytic-boundary, or additional
geometric settings and were not imported as substitutes for the required
smooth-boundary assertion. The direct constant-coefficient proof is
shorter and has the needed hypotheses.

Web fallback identified a primary institutional source:

- Mikko Salo (editor), *Unique continuation for elliptic equations*,
  Fall 2014, paper_id=JYU-Salo-2014-UCP, Theorem 3.9; arXiv id not
  applicable. Primary URL:
  <https://www.jyu.fi/en/file-download/download/public/11763>.
- The source assumes a bounded connected smooth domain, a bounded
  potential, an H2 solution of (-Delta+q)u=0, and zero value and normal
  derivative on a nonempty relatively open boundary subset. It concludes
  u=0. The preceding weak-continuation theorem and the entire
  zero-extension proof of Theorem 3.9 were read from the extracted local
  text, including the bounded-domain context.
- Here q=-k2 is constant and real. All boundary arguments are local,
  and the proof explicitly avoids placing an outgoing field in global
  H1 or H2. Lemma 1 independently proves the required local consequence
  using continuous zero extension and harmonic lifting.

Only mathematical literature was downloaded. No Python PDF package was
present, so the already installed Poppler executable was used; no runtime,
package, environment, or interpreter was installed or changed.

```powershell
Invoke-WebRequest -Uri 'https://www.jyu.fi/en/file-download/download/public/11763' -OutFile results/relay001/main/continuation_002/geometry_audit/sources/salo_unique_continuation_2014.pdf
& 'D:/texlive/2023/bin/windows/pdftotext.exe' -layout results/relay001/main/continuation_002/geometry_audit/sources/salo_unique_continuation_2014.pdf results/relay001/main/continuation_002/geometry_audit/sources/salo_unique_continuation_2014.txt
```

The source text was then read at the operator definitions, Theorem 1.4,
and the complete Section 3.3 argument ending with Theorem 3.9. The local
PDF and extracted text are included in the checksum manifest.
