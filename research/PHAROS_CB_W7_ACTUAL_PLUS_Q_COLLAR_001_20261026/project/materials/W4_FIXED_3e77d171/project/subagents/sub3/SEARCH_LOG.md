# helper3 search and version record

2026-10-24 UTC. Bounded scope: target-dependent approximation/control prices, source conditions, spectral filters, and actual-source correlation for the fixed W4 operator. All source uses are literature/advice, not verified facts.

## Shared search and theorem search

- `gm_search(project="cb-w4-halving-20261024", query="quantitative Runge target dependent source condition control price", limit=6)` returned `Error executing tool gm_search`. This is an infrastructure/tool result, not evidence of absent prior work.
- Default-project `gm_search(query="Runge control price", limit=4)` returned no hits. No global-memory write was made.
- `search_arxiv_theorems`: “Quantitative Runge approximation for elliptic equations with approximation cost polynomial in the error when the target solution extends to a larger domain.” Five results were weak/unrelated (quadrature/PML, Green-function compression, FEM estimates).
- `search_arxiv_theorems`: “Quantitative Runge Approximation and Inverse Problems Ruland Salo Theorem”. Four results were unrelated (difference systems, Sturm–Liouville, hyperbolic metrics). These were not service errors; the relevance was poor, so web search and exact primary papers were used.

## Web queries actually issued

| Query | Useful outcome / limitation |
|---|---|
| `"quantitative Runge" Helmholtz polynomial cost target extension` | Seed plus acoustic Helmholtz extension, 2101.04089; later explicit geometry paper 2607.23699 |
| `"Runge approximation" "source condition"` | No directly applicable fixed-operator price theorem identified |
| `"Herglotz" "approximation" "cost" singular values` | Mostly irrelevant uses of Herglotz; no usable real balanced control result |
| `site:arxiv.org Helmholtz active control minimum norm Tikhonov Onofrei source` | 1504.04900; 2006.09149 (near-field synthesis/directional far-field control) as an unread adjacent lead |
| `site:arxiv.org spectral regularization source conditions singular values lecture Clason` | 2001.00617 |
| `"Quantitative Runge Approximation and Inverse Problems" corrigendum` | Publisher record and JYX accepted manuscript; no separate corrigendum located |
| `"Runge Approximation and Stability Improvement" correction` | Published citation and author listings; no correction located |
| `"Sensitivity analysis for active control of the Helmholtz equation" correction corrigendum` | Author-hosted published PDF located; no separate corrigendum located |
| `"Regularization of Inverse Problems" "Clason" errata` | Author publication pages/current arXiv; no separate erratum located |
| `"Runge" "correlated" "right-hand" Helmholtz` | No new direct match identified |
| `"2607.23699" correction` | Current v1 record; no correction located |
| `site:arxiv.org "Runge" "target-dependent"` | Returned batch had no relevant new result |
| `site:arxiv.org "Helmholtz" "source condition" "control"` | Returned batch had no new theorem beyond the already found active-control lead |
| `site:arxiv.org Herglotz approximation norm density singular values source location` | Returned batch largely unrelated; no applicable estimate identified |
| `site:arxiv.org "Runge approximation" "spectral" "control cost"` | Returned batch largely unrelated; not evidence of nonexistence |
| `site.aimsciences.org "ipi.2021049"` and `"10.3934/ipi.2021049" "251"` | Follow-up publisher metadata check confirms 2022, 16(1), 251–281, revised May 2021; journal full text not compared |

Only primary papers and primary version records support the notes. Search snippets and secondary summaries were leads, not mathematical evidence. “Not located” means this finite search found none, not that no result exists.

## Exact version and download checks

| Paper | Current arXiv record checked | Other exact version checked | Local PDF |
|---|---|---|---|
| Rüland–Salo | [1708.06307v1](https://arxiv.org/abs/1708.06307), 2017-08-21; only v1 | [JYX accepted final draft](https://jyx.jyu.fi/bitstreams/e7af4f66-973f-4af2-a855-31b7a2e8efe2/download), published IMRN 2019, DOI 10.1093/imrn/rnx301 | `1708.06307v1.pdf`, `1708.06307.accepted.pdf` |
| García-Ferrero–Rüland–Zatoń | [2101.04089v1](https://arxiv.org/abs/2101.04089), 2021-01-11; only v1 | Journal DOI open failed; [publisher metadata](https://www.aimsciences.org/article/doi/10.3934/ipi.2021049?viewType=HTML) subsequently found, revision May 2021. Journal text not claimed compared | `2101.04089v1.pdf` |
| Clason | [2001.00617v2](https://arxiv.org/abs/2001.00617), 2021-02-08; replaces v1 2020-01-02 | No newer version located | `2001.00617v2.pdf` |
| Hubenthal–Onofrei | [1504.04900v1](https://arxiv.org/abs/1504.04900), 2015-04-19; only v1 | [Published ANM 106 (2016) PDF](https://www.math.uh.edu/~onofrei/Hubenthal-2016.pdf), revised 2016-03-12, accepted 2016-03-17; relevant assumptions still present | `1504.04900v1.pdf`, `1504.04900.published.pdf` |
| Chen–Cheng–Li | [2607.23699v1](https://arxiv.org/abs/2607.23699), 2026-07-26; only v1 | No later version located | `2607.23699v1.pdf` |

All PDFs are under `literature/papers/` with a same-basename `.txt`, produced once with `pdftotext -layout`. Download/extraction commands checked file absence first. No mathematical computation occurred. Current abstract/history HTML was saved as `<id>.version.html`. Exact hashes and reading cursors are in READING.md.

Useful unconsumed lead: [2006.09149](https://arxiv.org/abs/2006.09149), active near-field synthesis with directional far-field constraints. Abstract/search result only; not downloaded or relied on. Its finite directional observations and active complex inputs do not establish the present complete physical control interface.
