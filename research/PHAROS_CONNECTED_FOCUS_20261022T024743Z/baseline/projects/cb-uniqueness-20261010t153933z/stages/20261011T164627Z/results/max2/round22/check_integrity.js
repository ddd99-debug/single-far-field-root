// Filesystem integrity only; no mathematical computation.
const fs=require('fs');
const crypto=require('crypto');
const path=require('path');
const project='/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z';
const base=__dirname;
const read=p=>fs.readFileSync(p);
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
const proof=read(path.join(base,'OFF_SOLUTION_RESIDUAL.md'));
const gm=JSON.parse(read(path.join(base,'GM_WHOLE_READBACK.json')));
const report=read(path.join(base,'ROUND_REPORT.md'));
const reportPath=path.join(project,'worker_report/max2/20261011T201713Z.md');
const checks={
 manuscript_matches_published_evidence:proof.toString('utf8')===gm.entry.evidence,
 manuscript_matches_reported_hash:hash(proof)==='eaaedf85aca79b173b9e3ea228dd4ec71bdf1ad26004a6895edea0fb389e3893',
 report_copies_equal:report.equals(read(reportPath)),
 task_matches_authorization:read(path.join(base,'AUTHORIZATION_TASK.md')).equals(read(path.join(project,'workers/max2/TASK.md')))
};
const sourcePairs=[
 ['SOURCE_MAIN11.md','math-main/MAIN_11_COEFFICIENTWISE_LARGE_ORIGIN_LIMIT.md'],
 ['SOURCE_MAIN15.md','math-main/MAIN_15_OFF_SOLUTION_LOG_RESIDUAL.md'],
 ['SOURCE_MAIN16.md','math-main/MAIN_16_ARCSINH_ROW_NORMAL_FORM.md'],
 ['SOURCE_OPS_ARCSINH.md','control/OPS_HEARTBEAT_1951_SIGNED_PREPROCESSING.md']
];
const sourceChecks=Object.fromEntries(sourcePairs.map(([copy,source])=>[copy,
 read(path.join(base,copy)).equals(read(path.join(project,'stages/20261011T164627Z',source)))]));
const names=fs.readdirSync(base).filter(n=>/\.(md|json|js)$/.test(n)&&n!=='FINAL_INTEGRITY.json').sort();
const entries=names.map(n=>({name:n,sha256:hash(read(path.join(base,n))),bytes:read(path.join(base,n)).length}));
const manifest=entries.map(e=>e.sha256+'  '+e.name).join('\n')+'\n';
fs.writeFileSync(path.join(base,'ARTIFACT_SHA256SUMS.txt'),manifest);
const checksPassed=entries.every(e=>hash(read(path.join(base,e.name)))===e.sha256);
const out={
 checked_utc:new Date().toISOString(),
 checks,all_core_checks_pass:Object.values(checks).every(Boolean),
 source_snapshots_match_live:sourceChecks,
 artifact_files:entries.length,artifact_hashes_passed:checksPassed?entries.length:null,
 manifest_sha256:hash(Buffer.from(manifest)),
 manuscript_sha256:hash(proof),manuscript_bytes:proof.length,
 report_sha256:hash(report),report_bytes:report.length,
 new_fact_ids:[],fact_submit_calls:0,helpers:0,math_compute_calls:0,
 owned_verifier_in_flight:false,automatic_next_round:false,
 note:'This file and the manifest are excluded from their own manifest. All checks are file I/O and hashing, not mathematical verification.'
};
fs.writeFileSync(path.join(base,'FINAL_INTEGRITY.json'),JSON.stringify(out,null,2)+'\n');
process.stdout.write(JSON.stringify(out,null,2)+'\n');
if(!out.all_core_checks_pass||!checksPassed)process.exitCode=1;

