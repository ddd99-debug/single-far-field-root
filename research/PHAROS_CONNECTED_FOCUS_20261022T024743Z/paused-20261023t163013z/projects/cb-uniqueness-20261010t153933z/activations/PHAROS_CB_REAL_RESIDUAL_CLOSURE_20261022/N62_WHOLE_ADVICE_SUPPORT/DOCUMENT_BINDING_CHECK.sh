#!/usr/bin/env bash
# Documentary byte checks only. No research code or service calls.
set -euo pipefail
n62_support_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
cd "$n62_support_dir/packet"
mkdir -p ../extracted_evidence
for n62_doc in S.md P.md RESULT.md COST_PARAMETER_LEDGER.md SOURCE_LEDGER.md SELF_AUDIT.md DEPENDENCY_GRAPH.mmd STATE_DELTA.json; do
  awk -v begin="<!-- BEGIN $n62_doc -->" -v end="<!-- END $n62_doc -->" '
    $0==begin {active=1; next}
    $0==end {active=0; next}
    active {if (have) print previous; previous=$0; have=1}
  ' GM_EVIDENCE.md > "../extracted_evidence/$n62_doc"
  cmp "$n62_doc" "../extracted_evidence/$n62_doc"
  printf 'WHOLE_EVIDENCE_COMPONENT_EXACT %s\n' "$n62_doc"
done
jq -j '.entry.evidence' NATIVE_GM_READBACK.json | cmp - GM_EVIDENCE.md
printf 'SAVED_NATIVE_GM_EVIDENCE_EXACT\n'
jq -j '.evidence' GM_REQUEST.json | cmp - GM_EVIDENCE.md
printf 'GM_REQUEST_EVIDENCE_EXACT\n'
for n62_id in 428d11a65fe08077 4137c40c3effdb9e ac6edaca56e3ddfa; do
  jq -r '.statement' "sources/$n62_id.native.json" | cmp - "sources/$n62_id.S.md"
  jq -r '.proof' "sources/$n62_id.native.json" | cmp - "sources/$n62_id.P.md"
  printf 'NATIVE_STRINGS_PLUS_ONE_LF_EXACT %s S P\n' "$n62_id"
done
cmp REPORT.md ../natural142251.md
printf 'NATURAL_REPORT_EXACT\n'
awk 'NR>=3 && NR<=165' REPORT.md | cmp - REPORT_BODY.md
printf 'REPORT_BODY_EXACT\n'
sha256sum --check CHECKSUMS.sha256
sha256sum --check FINAL_CHECKSUMS.sha256
n62_project_dir=$(cd "$n62_support_dir/../../.." && pwd)
diff -rq "$n62_project_dir/workers/stage11n/results/real_residual_closure_20261022/round62_base_cell" "$n62_support_dir/packet" > "$n62_support_dir/ORIGINAL_PACKET_DIFF.txt"
printf 'ORIGINAL_N62_TREE_EXACT\n'
for n62_prior in 58_preflight 59_mixed_transport 60_rim_cut; do
  for n62_field in S.md P.md RESULT.md; do
    cmp "$n62_project_dir/workers/stage11n/results/real_residual_closure_20261022/round${n62_prior}/${n62_field}" "sources/N${n62_prior%%_*}_${n62_field}"
  done
  printf 'PRESERVED_SOURCE_S_P_RESULT_EXACT N%s\n' "${n62_prior%%_*}"
done
cmp "$n62_project_dir/workers/stage11n/results/real_residual_closure_20261022/round60_rim_cut/historical_unfinished/S_BEFORE_RESUMPTION.md" sources/N60_historical_unfinished_S.md
printf 'N60_UNFINISHED_DRAFT_EXACT_UNREAD\n'
cmp "$n62_project_dir/worker_report/stage11n/20261023T142251Z.md" ../natural142251.md
printf 'ORIGINAL_NATURAL_REPORT_EXACT\n'
