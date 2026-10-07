# Reproduction and immutable-source scope

Use the existing interpreter C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe. No package installation is needed; all calculations use the standard library.

After this phase is frozen, first copy the needed scripts and inputs to a NEW allowed output directory. Do not run writers in the frozen phase. check.py tests exact polynomial ranks and integrals at n2..40; the arbitrary-order proof is in P, independently of the test. jet.py and jet2.py test the stated finite orders of the actual exceptional Kelvin potential; jet2 uses a formal K indeterminate. repro.py captured actual exit0, stdout and stderr in check.log, jet.log and jet2.log. These are author diagnostics and not global physical certificates.

p.py and p2.py materialized the exact standalone submitted strings with write_bytes. Their carrying B proof was extracted deterministically from the named frozen phase009/N section; dep.json records exact hashes and headings. S/P/req1 and S2/P2/req2 remain unchanged after submission. Native verify_proof_service calls used the existing independently configured service. resp1/resp2 preserve the actual full MCP objects; BIND compares parsed content text with structuredContent and matches the exact statement to the corresponding request. No unexposed raw HTTP byte-stream binding is claimed.

CDLZ.pdf was downloaded from https://arxiv.org/pdf/1909.10174 and extracted with the already installed pdftotext; dl.json records the actual download and exit0. No library/runtime was downloaded or changed. Primary files already frozen in phase009 were only read.

bind.py verifies submitted strings, response representations, B source and73 frozen phase013 inventory entries. CHECKSUMS.sha256 covers the new phase014 files except itself. Paths in older manifests are provenance, not authority to inspect another workspace. All operations stayed inside the generation workspace, apart from executing the explicitly permitted installed tools and fetching public mathematical literature.
