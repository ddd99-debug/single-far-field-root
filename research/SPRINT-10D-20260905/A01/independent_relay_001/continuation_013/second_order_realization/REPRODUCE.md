# Reproduction and freeze boundary

Use only the existing authorized interpreter:

    C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe

The calculations use installed python-flint Arb/Acb, Python standard-library
exact integers, and fmpq rationals. No installation is needed or authorized.
Use -B so executing a staged source cannot create old bytecode. Run from the
current generation workspace root. No command here invokes a native verifier.

## Read-only checks on the terminal packet

    python.exe -B results/relay001/continuation_013_second_order/freeze_artifacts.py --check
    python.exe -B results/relay001/continuation_013_second_order/check_preservation.py --check-only

Substitute the full allowed interpreter above. The second command reconstructs
both earlier manifests and the helper's frozen support. It never rewrites
their files, manifests or memory.

## Exact already-executed computations

The actual command arrays, exit codes and fresh stdout/stderr paths are in
REPLAY_REPORT.json and FINAL_ARITHMETIC_REVIEW.json. The latter uses the final
entrywise interval norm guard. All mathematical certificate fields match
the earlier runs. The preserved prior source is documented in FAILURES.md.

The first-order certificate replay executed the staged c006 source with
--output directed into this NEW namespace. Its full output JSON matches the
new first replay exactly; the full c006 tail proof, not that equality alone,
establishes the infinite first-order solution.

The side calculation executed certify_side_operator.py with
--output SIDE_OPERATOR_REPLAY.json. The 128 inverse-row enclosures match
SIDE_OPERATOR.json exactly. CORE_PROOF.md Section 4 proves the all-tail
Neumann-series bridge. exact_side_algebra.py checked the angular identity for
degrees 3 through 150 and 20 residual-difference identities over exact rationals.

The full-load calculation executed certify_second_order_load.py with distinct
prefixes FULL_LOAD_001, FULL_LOAD_REPLAY, FULL_LOAD_FINAL and
FULL_LOAD_FINAL_REPLAY. Each uses degree 448 and precision 4096 bits, retains
the finite full polynomial calculation, and adds the complete analytic tail
bound before inverting the degree-200 two-radius equation. FINAL is the
controlling version, with every finite solution interval checked separately.
The final raw stdout/stderr and exit zero are retained. Low determinants
0,2,...,7 and the l>=8 energy threshold are checked in this same certificate.

The original probes used (N,bits,max-mode)=(64,1536,80), (96,2048,100),
(224,4096,200), and (448,4096,400). Their output files record their exact
arguments. They form BOTH quadratic products and the incident radial term;
they do not include infinite tails until wrapped by the full-load certificate.

## Future independent recomputation

This namespace is terminal and frozen. Do not run writing scripts into it.
After a new namespace is authorized, copy the mathematical sources and staged
input dependencies there, preserve source hashes, redirect every output to
that new root, and run the final certificate source. The scripts intentionally
refuse reusing existing certificate names. A computational rerun is author-side
evidence; root should separately verify the ENTIRE normalized statement and
proof/support, not one extracted local lemma.

## Assembly and manifest

build_packet.py assembled PROOF.md from the complete retained first-order and
topology support, complete new resonance support, executable arithmetic sources
and their actual certificates, followed by CORE_PROOF.md. It appended the
verbatim original input portion to blueprint.md as its final target statement.
PACKET_ASSEMBLY.json binds the source hashes and confirms the exact original
statement copy. It does not claim that the original theorem was proved.

CHECKSUMS.sha256 hashes all new results, memory, reference files and owned
reproduction logs, plus the current authoritative input and native AGENTS.
It excludes itself and runtime-owned live native.log and run_status.json.
It includes earlier manifest files as read-only dependencies but never
rewrites them. FREEZE_METADATA.json contains no digest of CHECKSUMS, so the
manifest has no self-reference or hash cycle. No new memory append follows
the terminal freeze.
