# Verification result

Terminal verdict: **AUDIT_FAILED**

Run: `20260913T065543Z_ece0793abc32`  
RH_MODE: `AUDIT_RH`  
Model policy: `gpt-6-astra / ultra` for the verifier and both mathematical helpers.  
Allowed history: the supplied statement and complete markdown proof, and the required verification skills. No historical verdict is a premise.

The JSON verdict is `wrong`. There is one distinct critical error and no remaining substantiated gap. This is an audit of the exact submitted statement; the original scattering problem is not adjudicated.

## Statement and hypotheses

The target fixes the original (k>0,d), the full coefficient-one plane, the explicit l0/l3 auxiliary base and exact infinite-system compatibility matrix. It asks for a uniform (202<C_{00}<242) bound on (u\in[2/25,9/100]), two compact connected exact-zero parameter sets spanning every (0\le a_0<b_0\le\epsilon), rectangle degrees -1, and their actual physical and normalized-source properties. The actual nonlinear map is checked through the complete C/source/N/R/J/K carrying proofs rather than assumed from an earlier verdict.

## First false line

O §3 asserts that the whole normalized image of (K_+) has (\operatorname{Im}z<0), and that of (K_-) has (\operatorname{Im}z>0). For the expressly allowed (a_0=0), each continuum meets (t=0), where (z=t e^{-i\chi}/(1-t)=0). Both strict containments are therefore false for the full compact images.

The positive-t portions do have the claimed strict signs. Repair O §3 and the final theorem by making this restriction explicit, or describe the full images in the respective closed half-planes with boundary points only at (z=0). The original parameter records remain disjoint because their phase sectors are disjoint; forgetting phase at zero need not preserve that separation.

## Evidence and proof checks

The root reconstructed the early base and actual-source arguments, finite compatibility correction, the topological lemma and degree application. A separate mathematical reviewer checked N/R/J/K in textual order. Its detailed deductions are in [analytic_audit.md](analytic_audit.md). Earlier scope-limit sentences were treated as limits of their earlier arguments, not as nonexistence assumptions.

An independent transcription and replay of the supplied certificate, using only the installed interpreter and standard library, established the full inverse upper bound (7.8982070205\ldots<8). It reproduced the entire-parameter enclosure
`202.197605141773382611... <= C_00(u) <= 241.823151360772838469...`,
all three endpoint determinants and the five finite nonresonance intervals. The finite support remains N200; the degree12 parameter polynomial is tested through degree14 residual coefficients, all finite rows n=0,...,203, and the proved infinite forcing tail. No finite section replaces the full equation. Source, exact approximate vectors, all row bounds and raw execution logs are under [certificate_audit/](certificate_audit/).

The two rectangle degrees equal -1: the cuts are nonzero from (C_{00}>202), the opposite endpoint determinant signs give total annulus degree -2, and the (\chi\mapsto\chi+\pi), (H\mapsto-H) symmetry gives equal block degrees. Uniform boundary nonvanishing preserves them for small t. The supplied polyhedral/Hausdorff proof provides the compact exact continua. No simple root or continuous zero selection is required.

All eight external reference groups were queried through the required arXiv theorem search first, followed by primary-text web verification. No reference mismatch was detected. The author-uploaded full Mawhin paper resolved publisher PDF transport failures; those failures were not treated as mathematical evidence. See [reference_checks.json](reference_checks.json).

## Scope and first open original arrow

No canonical state, claim ledger, Git branch, runtime, other workspace or Goal status was changed. No original coefficient-one-plane counterpair, uniqueness theorem, global properness or endpoint sequence is certified.

The first open original physical arrow remains: construct actual coefficient-free distinct whole-wall pairs approaching (t=1) with the stated uniform meridian holomorphic width, derivative bounds and positive physical difference-quotient lower bound.

## Reproducibility

Run `certificate_audit/reproduce.py`, then `certificate_audit/endpoints.py`, using
`C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe`.
These reproduce the included certificate data without installing anything. Read the analytic audit and the memory statement/reference records in the proof's own structural order. The endpoint contradiction follows exactly from (t=0\Rightarrow z=0); no numerical test is needed.

The definitive machine-readable output is [verification.json](verification.json). Checksums cover completed audit artifacts and explicitly exclude the live native `log.md`.
