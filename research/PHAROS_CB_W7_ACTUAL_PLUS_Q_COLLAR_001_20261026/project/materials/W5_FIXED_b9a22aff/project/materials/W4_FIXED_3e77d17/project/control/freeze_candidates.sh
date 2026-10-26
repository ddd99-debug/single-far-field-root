#!/usr/bin/env bash
# Administrative local archive only: no model call, mathematical computation, or publication.
set -euo pipefail
cd /home/ddd/src/Pharos/runtime/projects/cb-w4-halving-20261024
w4_archive=archives/mathematics_001
test ! -e "$w4_archive/CANDIDATE_SHA256SUMS"
test "$(jq -r .state workers/max/.status.json)" = stopped
w4_report=$(printf '%s\n' worker_report/max/*.md | sort | tail -n 1)
test -f "$w4_report"
mkdir -p "$w4_archive/files" "$w4_archive/reports" "$w4_archive/inputs" "$w4_archive/context"
cp -a results/max "$w4_archive/files/"
cp "$w4_report" "$w4_archive/reports/"
cp -a materials/history "$w4_archive/inputs/"
cp -a literature "$w4_archive/"
cp PROBLEM.md INPUT_INDEX.md "$w4_archive/context/"
cp control/EVIDENCE_SCOPE.md control/MAIN_READING_LEDGER.md control/REVIEW_PREPARATION.md "$w4_archive/context/"
cp expert_guidance/GUIDANCE.md "$w4_archive/context/"
for w4_worker in max max2 max3 max4; do
  while IFS= read -r w4_file; do
    cmp "$w4_file" "$w4_archive/files/${w4_file#results/}"
  done < <(rg --files "results/$w4_worker" | LC_ALL=C sort)
done
while IFS= read -r w4_file; do
  sha256sum "$w4_file"
done < <(rg --files "$w4_archive/files" "$w4_archive/reports" "$w4_archive/inputs" "$w4_archive/literature" "$w4_archive/context" | LC_ALL=C sort) > "$w4_archive/CANDIDATE_SHA256SUMS"
sha256sum -c "$w4_archive/CANDIDATE_SHA256SUMS" > "$w4_archive/CANDIDATE_READBACK.txt"
jq -nc --arg stamp "$(date -u +%Y-%m-%dT%H:%M:%SZ)" --arg report "$w4_report" '{frozen_at_utc:$stamp,status:"AUTHOR/UNVERIFIED; review pending",main_reviewed_report:$report,copy_comparison:"all four worker result trees byte-identical to frozen copies",readback:"all CANDIDATE_SHA256SUMS entries verified",historical_native:"BLOCKED; not replayed",outward_publication:false}' > "$w4_archive/CANDIDATE_FREEZE.json"
cat "$w4_archive/CANDIDATE_FREEZE.json"
