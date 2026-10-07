# Reproducibility and exact computation boundaries

Use the existing installed interpreter only:

    C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe

All runs use -B, the existing python-flint 0.7.1 and standard library. No
installation or replacement runtime is required or authorized. Working
directory is the isolated generation workspace. Do not follow historical
absolute paths in staged audit sources or write old namespaces.

## Actual new calculations

- certify_homogeneous_family.py: 768-bit Arb/Acb from exact c006 root
  intervals; all p=0..125, both parity blocks, every inverse row; exact
  rational all-tail constants and low radial determinants. Output
  HOMOGENEOUS_FAMILY.json; fresh replay HOMOGENEOUS_FAMILY_REPLAY.json.
  The uniform infinite-p/degree proof is CORE_PROOF Sections 2-4.
- check_algebra_and_audit.py: 888 exact fmpq polynomial identities, five
  exact full commutator tests, all 22 audit hashes, all 699 finite scan
  entries and 599 recalculated ratios. Output ALGEBRA_AND_AUDIT.json and
  equal fresh replay. No historical finite engine was executed.
- replay_and_summarize.py: captured three actual commands and their raw
  stdout/stderr; reran both sources above and the staged c006 root/finite
  certificate with output directed ONLY to this new namespace. Compared
  all mathematical fields and all root certificate JSON. It parses EVERY
  inverse-row ball and supplies a strict integer bound for every row in
  COMPACT_INVERSE_CERTIFICATE.json. No row is sampled away.
- kernel_helper/check_algebra.py: 2144 exact Fraction/Gaussian-rational
  assertions. V2 corrects an initial reporting undercount by 100; both
  code/report versions and raw stdout are retained and helper-frozen.
- check_global_family.py: 384-bit Arb/Acb with 240 exact-rational bisections
  per radius, eta=-3,-1,0,1,3 and n=1,2. Every endpoint sign is strict;
  the root brackets enclose both exact zero boundary traces and give gap
  >pi. GLOBAL_FAMILY.json and logs/global_family stdout/stderr retain the
  real run. The all-real-eta proof is analytical in CORE_PROOF Section 5.

The mathematical computation logs are under
logs/relay001/continuation_013_central_range. REPLAY_REPORT.json records
the actual three replay commands, timestamps, exit codes and comparisons.
No native proof verifier was invoked by these scripts.

## Re-execution after freeze

The current and three preceding research namespaces are frozen. Do not
rerun a writing script against them. For a controller-authorized replay,
copy the entire self-contained workspace packet into a fresh verification
workspace, preserving relative input paths, or redirect a reviewed copy
of the sources to a new approved namespace. No package install is needed.
Each individual new source accepts --output with a fresh simple filename
and refuses an existing destination. The c006 script accepts an explicit
new output path. Root owns that fresh execution and any complete native
proof verification.

The one-shot replay_and_summarize.py and build_packet.py deliberately
refuse repeated output destinations. They record the actual current run
and assembly; they are not post-freeze overwrite commands.

## Read-only preservation and complete assembly

build_packet.py includes the complete retained normalized statement and
153216-byte proof, complete helper proof, controlling new source, every
finite inverse-row bound, replay data, and the complete new lead proof.
ASSEMBLY.json records every source length/hash and checks the exact full
original problem text in the final blueprint section.

preserve_and_freeze.py --preserve-only checks all entries of all THREE old
manifests plus the helper and 22-file audit freezes, with expected old
manifest SHA values fixed in source. It writes only the new preservation
report. Its one-shot default then freezes the new allowed roots, the
current input, AGENTS, applied local skills and old manifest bytes.
The manifest excludes itself and live native.log/run_status.json, so it
is noncyclic and does not attempt to freeze a running logger.

The following command is safe after freeze and performs ONLY read-only
checks, including every old manifest entry again:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' -B results/relay001/continuation_013_central_range/preserve_and_freeze.py --check
```

Finite enclosures, exact symbolic regressions and manifest checks have
distinct scopes. None is a native verification of the original problem.
The actual central infinite-tail question and original A/B remain open.
