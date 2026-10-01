# Root layout observation — bound draft, not final editorial acceptance

Observed in C095 at 2026-10-01 19:45 UTC. The actual two-pass build 20261001T194356Z exited zero on both passes and bound all twelve current TeX source files, unchanged during the build. PDF SHA-256: ba7309c63d45cd8e62793fd6927b8401518e0ba02c5e87e367905b731c4ff759.

Root independently copied the bound PDF, extracted all 47 pages and rendered every page with the existing Poppler installation. All pages have text; no text characters leave the media box; no extracted `??` references were found. The final build log has no overfull boxes, undefined references or rerun-label warning. Five underfull paragraph warnings remain, with no apparent clipped text or damaged layout.

Visual scope: all 47 pages viewed in four contact sheets; pages 25 and 46 additionally rendered and viewed at 144 DPI. The cover, continued contents, parameter table, displayed formulas, appendix transitions, erratum formulas and bibliography appear readable. This is layout QA, not a new mathematical verification or a substitute for R1/R2. It binds only the above draft PDF/source receipt. Any later source change requires a newly successful bound build and final layout check.

The current PDF is a real compilation, not a renamed file or a Markdown dump. Raw PDF and offline ZIP remain LOCAL_ONLY under the unchanged author-branch binary policy; the source archive may contain the exact build receipt, source hashes and binary hashes.

The full local QA data and render files are retained outside the candidate packet. Do not copy machine paths or the render PNGs into the expert packet.
