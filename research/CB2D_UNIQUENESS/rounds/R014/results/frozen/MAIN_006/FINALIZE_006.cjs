"use strict";
// Provenance, read-scope recording and preservation checks; not a proof verifier.
const fs=require("fs"),path=require("path"),crypto=require("crypto");
const dir=__dirname,root=path.resolve(dir,"../..");
const sha=b=>crypto.createHash("sha256").update(b).digest("hex");
function local(rel){
 const p=path.resolve(root,rel);
 if(!p.toLowerCase().startsWith((root+path.sep).toLowerCase()))throw Error("outside workspace");
 return p;
}
const read=p=>fs.readFileSync(local(p));
const json=p=>JSON.parse(read(p));
function rec(p,scope,use){
 const b=read(p);return {path:p,sha256:sha(b),bytes:b.length,scope,use};
}
function writeNew(n,s){
 if(!/_006\.[^.]+$/.test(n))throw Error("not a new 006 name");
 fs.writeFileSync(path.join(dir,n),s,{flag:"wx"});
}
const now=new Date().toISOString(),binding=json("results/R014_MAIN/INPUT_BINDING_006.json");
if(Date.parse(now)>=Date.parse("2026-10-20T21:03:52Z"))throw Error("hard end reached");
for(const x of binding.old_own_files)if(sha(read(x.path))!==x.sha256)throw Error("old own bytes changed "+x.path);
for(const x of binding.manifestChecks)if(sha(read(x.path))!==x.sha256)throw Error("frozen packet changed "+x.path);
const records=[];
const full=[
 ["input/inbox/P_005/C003_C004_RECONSTRUCTION_005.md","Entire mathematical/code reconstruction, all analytic tails and exact-adjoint order; read in MAIN006 before compacted context."],
 ["input/inbox/P_005/FIRST_REPORT_005.md","Immutable first-report findings and then-pending execution."],
 ["input/inbox/P_005/REVIEW_SCOPE_005.md","Complete function spaces, numerical margins and acceptance exclusions."],
 ["input/inbox/P_005/REPLAY_FAILURE_005.md","Preserved EPERM failure and UNKNOWN cause; not a reported approval rejection."],
 ["input/inbox/P_005/REPLAY_C_003_RETURN_005.json","Actual failed wrapper record; child status null, no output hash."],
 ["input/inbox/P_005/REPLAY_C_004_RETURN_005.json","Actual failed wrapper record; child status null, no output hash."],
 ["input/inbox/P_005/FIRST_REPORT_FREEZE_005.json","Original freeze date, first-report hash and source bindings."],
 ["input/inbox/P_005/REPLAY_BINDING_005.json","All six exact program/data identities and dimensions; did not access its external absolute paths."],
 ["input/inbox/P_005/READ_LEDGER_005.md","Actual reviewer full/partial/data-reading limits."],
 ["input/inbox/P_005/RESULT_005.md","Original incomplete-execution verdict, preserved."],
 ["input/inbox/P_006/REPLAY_COMPLETION_006.md","Complete later execution and integration report, all limitations."],
 ["input/inbox/P_006/DIRECT_C003_TOOL_RECEIPT_006.json","Full invocation, actual return, all displayed exact bounds and 12 predicates."],
 ["input/inbox/P_006/DIRECT_C004_TOOL_RECEIPT_006.json","Full invocation, actual return, all exact bounds and 20 predicates."],
 ["input/inbox/P_006/CHECK_TOOL_RECEIPT_006.json","Actual comparison execution return, not a certificate rerun."],
 ["input/inbox/P_006/PRECHECK_TOOL_RECEIPT_006.json","Actual default-permission precheck, outputs absent and preservation count."],
 ["input/inbox/P_006/ARTIFACT_CHECKS_006.json","Complete reported preservation and execution status, separately checked locally."],
 ["input/inbox/P_006/CHECK_REPLAY_006.cjs","Complete comparison code; no execution of it in MAIN006."],
 ["input/inbox/P_006/READ_LEDGER_006.md","Later read/execution scope; no invented rereading."],
 ["input/inbox/P_006/RESULT_006.md","Final narrow replay outcome and branch exclusions."],
 ["input/inbox/P_006/FREEZE_006.json","Actual later freeze, no terminal-review upgrade."],
 ["input/inbox/P_006/STATE_DELTA_006.json","Execution, unchanged historical failure and scoped status."],
 ["results/R014_MAIN/PERSONAL_CONFLUENCE_005.md","Full reread: physical reduction, complete range proof join, endpoint projection, actual high-band calculation and scope."],
 ["input/TASK.md","Complete current physical/grading/stop contract reread."],
 ["input/PROJECT_BINDING.json","Same UUID/problem/activation identity; no new identity."],
 ["input/RUN_CLOCK.json","Unchanged actual T0 and hard end."]
];
for(const [p,u]of full)records.push(rec(p,"FULL_READ_MAIN006",u));
const prior=json("results/R014_MAIN/READ_LEDGER_005.json");
for(const p of [
 "input/inbox/C_003/PERSONAL_CONSTRUCTION_003.md",
 "input/inbox/C_004/PERSONAL_RANGE_ATTACK_004.md",
 "input/inbox/C_004/range_certificate_004.cjs",
 "input/inbox/C_004/interval_core_004.cjs",
 "input/inbox/P_004/NEW_AUTHOR_WORK_004.md",
 "input/inbox/P_004/MAIN003_RECONSTRUCTION_004.md",
 "results/R014_MAIN/PERSONAL_CONFLUENCE_003.md",
 "results/R014_MAIN/PERSONAL_CONFLUENCE_004.md",
 "AGENTS.md",
 "data/cb2d/CB2D-R001-20261016.md"
]){
 const old=prior.records.find(x=>x.path===p);
 const r=rec(p,"REUSE_PRIOR_READING_IDENTITY_CHECK","Earlier full proof or exact bearing reading retained; not a new full read. See READ_LEDGER_005 and its prior-scope pointers.");
 if(old){if(old.sha256!==r.sha256)throw Error("changed prior source "+p);r.prior_scope=old.scope;r.prior_use=old.use;}
 else r.prior_scope="Earlier same-session source/contract read; MAIN005 proof identifies use. No new full reading claimed.";
 records.push(r);
}
records.push(rec("results/R014_MAIN/READ_LEDGER_005.json","PARTIAL_TEXT_PLUS_FULL_MACHINE_PARSE","First 55 lines displayed; complete structured parse for reused identities, not a new read of all old proofs."));
for(const p of ["input/inbox/P_005/FROZEN_MANIFEST.json","input/inbox/P_006/FROZEN_MANIFEST.json"]){
 records.push(rec(p,"FULL_MACHINE_PARSE_AND_EXHAUSTIVE_HASH_CHECK","Opening metadata also displayed; all entries checked. Manifest listing is not proof reading."));
}
for(const c of ["C_003","C_004"]){
 const stem=c==="C_003"?"interval_certificate_003":"range_certificate_004";
 records.push(rec("input/inbox/P_006/replay_005/"+c+"/"+stem+".json",
  "FULL_BYTE_COMPARISON_AND_MACHINE_PARSE",
  "Compared every byte to frozen authored output; all checks/bounds compared to fully read receipt. No assertion that each C003 adjoint interval was visually read."));
}
const readDoc={recorded_utc:now,stage:"R014_MAIN006",records,
 note:"No newly read external theorem, no historical memory retry. Frozen source bodies reused only at unchanged bytes; receipts read only in this workspace."};
writeNew("READ_LEDGER_006.json",JSON.stringify(readDoc,null,2)+"\n");
writeNew("READ_LEDGER_006.md","# MAIN006 actual read and dependency ledger\n\nRecorded "+now+".\n\n"+
 "FULL means complete text actually read in this stage. REUSE is an unchanged earlier reading, not a new one. Machine input comparisons do not imply mathematical reading.\n\n"+
 records.map(r=>"* `"+r.path+"`\n  * SHA256 `"+r.sha256+"`; "+r.bytes+" bytes; **"+r.scope+"**.\n  * "+r.use+(r.prior_scope?" Prior ledger scope: "+r.prior_scope+".":"")).join("\n\n")+
 "\n\nThe exact C003/C004 proof, P005 first report and MAIN005 bindings are also in INPUT_BINDING_006.json. The 006 disposition does not retroactively alter MAIN005's P005-pending statement. No memory persistence or whole verification is claimed.\n");
const state={
 recorded_utc:now,stage:"CB2D-R014/MAIN006",verdict:"CHECKPOINT",
 main:"01a142a8-a0ec-7a13-bc4a-d08725f2f8cf",problem:"cb2d/CB2D-R001-20261016",
 activation_id:"CB2D-R014-20261020T150352Z-e3558c10",
 hard_end_utc:"2026-10-20T21:03:52Z",mode:"TERMINAL_DUAL_TRACK",
 requested_model:"gpt-6-astra",requested_effort:"ultra",backend_weights:"UNKNOWN",RH_MODE:"RETHLAS_ONLY",
 change:"Fixed-seed actual real-linear nonrange now adopted within scope after P005 reconstruction and actual later P006 execution.",
 evidence_level:"AUDIT_FINDING_ONLY_WITH_EXACT_INTEGER_INTERVAL_EVIDENCE",
 participating_nonauthor:"P, same role across 005 and 006; not two fresh reviewers",
 p005_first_report_preserved:true,p005_failure_cause:"UNKNOWN",
 delivered_p006:{direct_runs:2,exit_codes:[0,0],checks:[12,20],unchanged_sources:true,outputs_byte_identical:true},
 no_identified_carrying_defect:true,new_mathematical_repair:false,
 main005_new_proofs:"AUTHOR_WORK_NOT_COVERED_BY_P005",
 p004_new_full_function_proof:"LATER_AUTHOR_WORK_UNCHANGED",
 r004_added_endpoint_audit:"LATER_AUTHOR_WORK_UNCHANGED",
 clarification:"X_m=C^{m+2} is an analysis/completion space. Original legal endpoints and trigonometric test directions remain C-infinity.",
 scoped_relation:"E(q2 h)-q6 g=T implies 2272<norm(h_even)<1488, impossible for real L2 controls at 2/k,6/k.",
 exact_adjoint:"L* v=0; <v,f><-24.5; phase-range distance >=39200/1693",
 root_conditional_author_relation:"At an actual nonlinear root <v,Psi>=-<v,f>>24.5; no incompatible upper bound supplied.",
 first_open_arrow:"Prove a legal quantitative upper bound |<v,Psi>|<24.5 on the relevant actual nonlinear endpoint family, with complete domain/current-wall/source costs.",
 decision:"DROP_THIS_EXACT_NEWTON_LAUNCH_AND_UNSUPPORTED_EXTENSION; RECOMMEND_BOUNDED_MATHEMATICAL_FREEZE",
 mathematical_reason:"Complete actual linear nonrange and paid failure of generic finite-smoothness phase-norm migration; no supplied new original-source input closes the scalar nonlinear bridge.",
 status:{U:"UNPROVED",B:"NOT_CONSTRUCTED",N:"NOT_ESTABLISHED",P:"NO_NEW_COMPLETE_BRANCH_OR_CONFIGURATION_EXCLUSION",
 D:"SCOPED_LINEAR_THEOREM_RECONSTRUCTED_AND_REPRODUCED",N2:"UNPROVED",X2:"UNPROVED",X0:"UNPROVED",M:"UNPROVED",CB2D:"UNPROVED"},
 new_equal_data_configuration_classes_excluded:0,second_equal_data_material_constructed:false,
 original_source_and_geometry_quantifiers_preserved:true,all_old_scopes_unchanged:true,
 no_claims:{RETHLAS_VERIFIED:true,HORIZON_LEAN_VERIFIED:true,two_fresh_terminal_review:true,native_memory_success:true,publication:true,goal_pause:true,process_stop:true},
 actual_new_certificate_runs_in_MAIN006:0,old_own_files_preserved:binding.old_own_files.length,frozen_entries_verified:binding.manifest_entries
};
writeNew("STATE_DELTA_006.json",JSON.stringify(state,null,2)+"\n");
writeNew("DEPENDENCY_GRAPH_006.mmd",`flowchart TD
 A["Original fixed unit plane and actual disks 2/k,6/k"] --> B["Full real Newton equation E(q2 h)-q6 g=T"]
 B --> C["Necessary real even phase equation L h_e=f"]
 D["C003 full actual source dual and two tails"] --> G["2272 < norm h_e"]
 C --> G
 E["C004 full low/high/cross-column/commutator/source proof"] --> H["norm h_e < 1.86 norm f < 1488"]
 C --> H
 G --> I["D: fixed-seed linear nonrange"]
 H --> I
 P["P005 complete participating-nonauthor reconstruction"] -. scoped support .-> D
 P -. scoped support .-> E
 Q["P006 later ordinary-exec exact output matches"] -. arithmetic evidence .-> D
 Q -. arithmetic evidence .-> E
 E --> V["Exact L2 adjoint v"]
 D --> V
 V --> W["MAIN005 author: actual root requires pairing above 24.5"]
 M["MAIN005 author high-band source calculation"] --> X["No generic finite-smoothness C2 phase-norm migration"]
 W --> Z["UNPAID: compatible scalar nonlinear upper bound"]
 X --> Z
 Z -. no established implication .-> U["Original U/B not established"]
`);
const artifact={
 checked_utc:now,kind:"PRESERVATION_AND_DELIVERED_EVIDENCE_CHECK_NOT_PROOF_VERIFIER",
 all_prior_own_files_unchanged:true,prior_own_count:binding.old_own_files.length,
 frozen_entries_unchanged:binding.manifest_entries,full_read_records:full.length,
 read_records_total:records.length,delivered_p006_runs:2,predicates_true:32,
 p005_failures_preserved:true,main005_proof_sha256:sha(read("results/R014_MAIN/PERSONAL_CONFLUENCE_005.md")),
 new_certificate_execution:false,all_work_within_original_deadline:true
};
writeNew("ARTIFACT_CHECKS_006.json",JSON.stringify(artifact,null,2)+"\n");
const names=fs.readdirSync(dir).filter(n=>/_006\.[^.]+$/.test(n)&&n!=="CHECKSUMS_006.sha256").sort();
writeNew("CHECKSUMS_006.sha256",names.map(n=>sha(fs.readFileSync(path.join(dir,n)))+"  "+n).join("\n")+"\n");
console.log(JSON.stringify({recorded_utc:now,read_records:records.length,
 old_own_preserved:binding.old_own_files.length,frozen_entries_preserved:binding.manifest_entries,
 new_artifacts_bound:names.length,
 disposition_sha256:sha(fs.readFileSync(path.join(dir,"FINAL_MATHEMATICAL_DISPOSITION_006.md"))),
 verdict:"CHECKPOINT",grade:"D",control_actions_performed:false}));
