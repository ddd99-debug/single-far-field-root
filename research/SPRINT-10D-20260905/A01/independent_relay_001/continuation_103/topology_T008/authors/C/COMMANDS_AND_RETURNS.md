# Execution evidence and known failures

All commands ran inside the authorized generation workspace. All produced files are inside author C's assigned directory; native memory writes used the actual memory_append/branch_update tools. No original source was edited.

## Exact mathematical check

Command: `python 'results/c018_topology/T008/authors/C/exact_checks.py'`.
Actual return: exit_code=1, output empty, chunk_id=15936d. The script is retained but not represented as successfully executed.

Command: `Get-Command python,python3,py,node -ErrorAction SilentlyContinue | Select-Object Name,Source,CommandType`.
Actual return: exit_code=1, chunk_id=1ed196; python.exe and python3.exe resolve to WindowsApps stubs, node.exe to the installed Node executable; no py entry. No installation or external filesystem search followed.

Command: `node 'results/c018_topology/T008/authors/C/exact_checks.mjs'`.
Actual return: exit_code=0, chunk_id=4f9f02, all_assertions_passed=true. Literal complete output and return are in exact_checks.json and EXACT_RUN_RECEIPT.json. The computation used BigInt rational polynomial identities only. One successful six-degree algebra run; no repeat was needed after it passed.

## Read/download failures

A combined read used the mistaken path `inputs/c103/C095_v003/reproduction_001/radial_replay.json`, returning exit 1 with `Cannot find path ... because it does not exist` (chunk426287). The corrected actual path is under `reproducibility/reproduction_001/`; its complete contents were then read, never executed.

The earlier downloaded `downloads/Brouwer_Degree_and_applications.pdf` was an anti-bot HTML response, not a PDF. The attempted pdftotext extraction failed with illegal-character/xref errors. The literal downloaded response is retained; no mathematical result relies on it. This line records the observed failure, not a fabricated complete raw stderr. The original tool stream retains the initial return; a second failed extraction was not run merely to recreate a log.

Successful public topology downloads/extractions: arXiv:2105.11890 and TMNA9(1997)179--200, stored in downloads/. Relevant statements and surrounding arguments were read; the compact separation proof actually used is supplied in full in CONTINUUM_PASSAGE.md. The former cites its continuation proposition rather than proving it, and no unseen proof was imported.

## Requests and counts

Descendant/model helper requests: 0. Reviewer requests: 0. Verification-service requests: 0. Lean/formalization requests: 0. Goal/Git/GitHub/archive/service/account/DB/install/model-test actions: 0. Floating scattering/MFS/collocation/optimization/scan/numerical-continuation requests: 0. Old certificate executions: 0. Pending requests at author return: 0.

Generic native theorem retrieval occurred in four bounded queries (initial shape background, topology continuation, radial resonance background, parity spectral compactness); it was retrieval, not a new author context. The two retained full native search returns are SEARCH_TOPOLOGY_RAW.json and SEARCH_REFLECTION_RAW.json. Other unsuccessful background searches are described in the memory/events record and source scope; no result from them is used as an unseen theorem premise. Shell/tool history is not claimed to have been completely duplicated into this concise ledger.

evidence_manifest.mjs only hashes explicitly listed already-exposed source paths and this assigned output directory, comparing staged hashes with the manifest. It performs no mathematical search or computation. Evidence-generation output is separately saved.

## Final web accounting and retained-return limits

Three actual web search requests are identifiable in the retained working record, separately from the four native theorem queries: (1) generic topology continuation background, (2) generic Bessel/scattering background, and (3) the Dirichlet domain/symmetry/multiplicity query. The third request is fully visible in the current uncompacted tool history and contained one search_query item. The earlier two are recorded in the working summary, but their exact original request/return envelopes were not saved locally. Thus THREE is the identified actual count; an independently certified exhaustive precompaction web-request total is NOT AVAILABLE from the retained raw receipts. This ledger does not silently equate a search topic with a guaranteed complete raw-call audit. No search was replayed to manufacture accounting evidence. Downloads and local PDF extractions are separate from web search requests.

The two raw native search files are literal returned objects; the other two native background returns are not duplicated in full here. The failed Smets extraction stderr was not preserved verbatim in a local file. The successful exact-algebra return is preserved completely. The later all-real-z closure used no new web/native search, executable mathematics, model/helper/review or verification request; it is a direct reconstruction of the newly supplied root author input. These limitations concern evidence retention, not permission to inherit a verdict.
