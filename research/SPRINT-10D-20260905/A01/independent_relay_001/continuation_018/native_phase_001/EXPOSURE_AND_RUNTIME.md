# Exposure and runtime record

RH_MODE=RETHLAS_ONLY. Contract A_INDEPENDENT_RELAY_V1_20260908.
Model requirement: gpt-6-astra / ultra for lead, reused support and verifier; effective backend identity UNVERIFIED. The support was explicitly requested with that model/effort pair. The native verifier's provider-internal identity was not independently established.

## Actual exposure order

1. The user supplied AGENTS.md instructions in the prompt. The first filesystem tool read the exact original problem and two workspace skills (obtain-immediate-conclusions and search-math-results). It also discovered native tool signatures.
2. Actual native memory_init was called before mathematical reasoning. In the same subsequent tool invocation, AFTER memory_init returned, the on-disk AGENTS.md was read and reference/comparison filenames were sought. Those searches did not expose reference contents.
3. The lead wrote INITIAL_JUDGMENT.md and persisted its complete contents with actual memory_append.
4. Only after that save, the lead read the three reference markdown files, then B/RESUME.md and the two supplied B audit documents in full.
5. Other local skills, downloaded public primary sources and the bounded support reports were read during subsequent work. No other historical narrative or outside-workspace file was inspected.

Correction: INITIAL_JUDGMENT.md's coarse exposure sentence places the on-disk AGENTS.md read before memory_init. The precise actual tool order was memory_init first, then that on-disk read. This record corrects that sentence without editing the preserved initial artifact. The important mathematical/exposure boundaries are intact: native memory preceded mathematical reasoning, and the initial mathematical judgment was saved before references and all staged comparison content. This is FRESH_CONTEXT_POST_REVEAL_REASSESSMENT, not pristine blind work.

The support read only the original input, workspace AGENTS/skills and its explicit task packet initially. It did not read the staged comparison or root notes. Later messages disclosed the lead's scoped derivation and supplied the exact phase-repair coefficients for its second bounded audit.

## Actual tooling

Used the preinstalled Python at the explicitly authorized path, Python standard library and its existing requests package, installed Poppler executables, native memory/search/verification tools, web retrieval of public primary mathematical sources, and workspace file operations.

Observed missing packages: sympy, numpy and scipy. The initial import of sympy failed with ModuleNotFoundError; inventory confirmed all three absent. They were not installed or replaced. All executed research scripts use standard-library arithmetic. No environment or service settings were changed.

The native verify_proof_service definition inside this workspace uses timeout_seconds=3600 by default. That actual native service was invoked at its configured http://127.0.0.1:8092/verify endpoint for the complete scoped statement only. Its actual request and response are retained, including the service's correct verdict and empty error/gap arrays. No fabricated response, proxy model reviewer, incomplete-original submission or final whole-problem verification is claimed.

No quota or runtime failure caused the checkpoint. The stopping reason is the researched physical-realization gap recorded in RESULT.md after executing multiple attacks and repairs. The original remains unresolved.

