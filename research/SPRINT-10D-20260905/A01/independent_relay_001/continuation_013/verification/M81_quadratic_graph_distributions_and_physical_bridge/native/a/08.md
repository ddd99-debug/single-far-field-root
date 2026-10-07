# Reproducibility and write boundaries

All execution used the already installed interpreter

    C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe

with -B. It may be executed outside the workspace as expressly authorized; no external files were inspected. No install, environment change, package fallback, Git action, B action, Goal action or native proof verifier occurred.

## Retained computations

Before freeze, from this workspace the lead ran:

    & 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' -B results/relay001/continuation_013_graph_trace/check_graph_mechanisms.py

V1 failed before writing a certificate; its exact source remains check_graph_mechanisms_v1.py and its logs are graph_checks.stdout.txt and graph_checks.stderr.txt. V2 produced GRAPH_CHECKS.json and graph_checks_v2.stdout.txt/stderr.txt, with 155 exact/interval assertions.

    & 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' -B results/relay001/continuation_013_graph_trace/check_paraboloid_integrals.py

This produced PARABOLOID_INTEGRALS.json and paraboloid_integrals.stdout.txt/stderr.txt. The source consumes the exact rational eigenvalue bracket and certified radial derivative in GRAPH_CHECKS.json. It uses 256-bit Acb integration with an explicit infinite-tail bound.

The scripts refuse to overwrite an output and accept --output with a fresh simple filename. After freeze do NOT use that option here: reproduce in a later authorized namespace while retaining the inputs and interpreter unchanged.

The helper's complete reproducibility and exact rank scope are in graph_helper/REPRODUCE.md. Its frozen output is included unchanged. It has no native verification authority.

## Artifact generation and preservation

prepare_packet.py assembles PROOF.md and blueprint.md from the complete constituent proofs and copies the original target statement exactly from the current input. It writes current-namespace source and read manifests and performs a path-confined read-only hash audit of all four frozen pass manifests and the bounded helper.

seal_packet.py is a one-time current-namespace seal. It excludes only its own top-level CHECKSUMS.sha256 and the two live runtime files logs/.../native.log and run_status.json. It includes current results, memory, owned logs, references, the immutable input and native contract/skills used, and the four earlier manifest files. No self hash or backward dependency cycle is introduced.

After sealing, seal_packet.py --check performs READ-ONLY verification of the new manifest, all four old manifests, the helper and the present staged provenance entries. It prints its report and writes nothing. Do not rerun the mutating preparation or sealing mode after freeze.

## Verification scope

The raw exact and interval programs provide reproducible computational evidence at their stated scopes. They are not native mathematical verifiers or an independent final audit. No full original proof has been assembled, and no blueprint_verified.md exists. The current input explicitly assigns fresh complete verification to the controller; that specific instruction overrides its copied historical generic verification paragraph.
