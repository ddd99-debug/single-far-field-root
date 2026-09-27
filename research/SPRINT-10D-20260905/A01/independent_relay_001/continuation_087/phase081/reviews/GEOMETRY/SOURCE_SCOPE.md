# Source and execution scope

## Authority read

- data/c018_original/C018_NATIVE_LEAD_001.md: exact original statement.
- phase_081/COMMON_INPUT.md: current role contract.
- staged_continuation/terminal_stage_20260927a/{BRIEF.md,BOUNDARY.json,USER_ATTACHMENT.md}: current compact stage.
- phase_081/ROOT_CONTROL.md was absent on the initial read; no premise imported from it.
- Local skills obtain-immediate-conclusions, search-math-results, construct-counterexamples.

No other current author draft or historical mathematical proof was read before this packet. Exposure is HISTORY_AWARE NEW_CONTEXT, not pristine blind.

## Primary source used

Peter McGrath, On the Smooth Jordan Brouwer Separation Theorem, American Mathematical Monthly 123 (2016), 292-295; DOI 10.4169/amer.math.monthly.123.3.292. Author-hosted source:

https://www2.math.upenn.edu/~pjmcgrat/research/jordan-brouwer.pdf

Downloaded to sources/McGrath_Jordan_Brouwer.pdf and extracted to the neighboring .txt file. The paper's complete proof was read. Its definition of hypersurface is local regular zero-set, and orientability means a global smooth unit normal. The statement assumes connected compact smooth orientable embedded hypersurface without boundary; it is not confined to a sphere. The original one-sided physical boundary supplies the normal, and the result is applied component by component. The source does not assert scattering uniqueness, common-zero completion, or arbitrary admissibility of selected envelopes.

The PDF's fourth page contains the start of an unrelated subsequent note; it supplies no premise here.

## Actual tooling

Native memory_init, memory_append and branch_update used the original unchanged problem_id. Native search_arxiv_theorems was called for common nodal geometry, separation topology, and distributional interface matching. Retrieved angle, toral, sphere-only, and time-domain layer-potential results were not imported. Saved search JSON contains exact tool returns for the latter two targeted queries; the initial nodal query's return is retained in the native tool conversation and summarized in native memory. Web fallback found the McGrath primary PDF; exact web return is saved.

Attempted PDF extraction with the permitted existing Python interpreter failed with ModuleNotFoundError: No module named 'pypdf'. Inspection of package availability showed pypdf/PyPDF2/fitz/pdfplumber/sympy unavailable. No installation or replacement interpreter was attempted. Existing D:/texlive/2023/bin/windows/pdftotext.exe extracted the paper successfully. This executed installed tooling but did not inspect installation contents. The web tool's separate PDF open returned 403; the earlier Invoke-WebRequest download succeeded and local extraction supplied the read source.

The algebra script needs Python's standard library only. Run from the generation workspace:

    & 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/c018_original/C018_NATIVE_LEAD_001/phase_081/reviews/GEOMETRY/exact_checks.py'

All task-authored files are confined to this assigned directory; shared native memory uses its authorized problem channels. No verifier request, independent acceptance, formalization or terminal result is claimed.
