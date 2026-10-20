"use strict";
// Final file-integrity binding only. Does not execute certificates or verify proofs.
const fs=require("fs"),path=require("path"),crypto=require("crypto");
const dir=__dirname,root=path.resolve(dir,"../..");
const sha=b=>crypto.createHash("sha256").update(b).digest("hex");
function inside(base,rel){
 const p=path.resolve(base,rel);
 if(!p.toLowerCase().startsWith((base+path.sep).toLowerCase()))throw Error("outside allowed base");
 return p;
}
function put(name,obj){
 if(!/_006\.json$/.test(name))throw Error("not a new 006 artifact");
 fs.writeFileSync(path.join(dir,name),JSON.stringify(obj,null,2)+"\n",{flag:"wx"});
}
const pre=JSON.parse(fs.readFileSync(path.join(dir,"PRECHECK_006.json")));
const check=JSON.parse(fs.readFileSync(path.join(dir,"REPLAY_CHECK_006.json")));
const state=JSON.parse(fs.readFileSync(path.join(dir,"STATE_DELTA_006.json")));
if(check.total_predicates!==32||!check.all_predicates_true||check.remaining_execution_limitation)throw Error("replay not complete");
if(!state.bounded_stage_complete||state.mathematical_repair_contributed||state.round_terminated)throw Error("scope mismatch");
for(const p of pre.preserved_old_manifest_entries){
 if(sha(fs.readFileSync(inside(dir,p.file)))!==p.sha256)throw Error("old content changed");
 if(sha(fs.readFileSync(path.join(dir,"CHECKSUMS_"+p.stage+".sha256")))!==p.manifest_sha256)throw Error("old manifest changed");
}
const outputRecords=check.direct_runs.map(r=>{
 const output=fs.readFileSync(inside(root,r.output));
 if(sha(output)!==r.output_sha256)throw Error("new output changed");
 if(sha(fs.readFileSync(path.join(dir,r.receipt)))!==r.receipt_sha256)throw Error("direct receipt changed");
 if(sha(fs.readFileSync(path.join(dir,r.raw_output_file)))!==r.raw_output_sha256)throw Error("raw tool output changed");
 return {path:path.relative(dir,inside(root,r.output)).replaceAll("\\","/"),sha256:r.output_sha256,bytes:output.length};
});
const sources=[
 ["input/inbox/C_003/PERSONAL_CONSTRUCTION_003.md","3d436ba910c1114545bb7ac20cc9999f77252df887ae67449bb33b73fcffc5a4"],
 ["input/inbox/C_004/PERSONAL_RANGE_ATTACK_004.md","e5267c87585907aa04d14b435c9843525537be979c9e0876f677801264899cec"]
].map(([p,h])=>{
 const actual=sha(fs.readFileSync(inside(root,p)));
 if(actual!==h)throw Error("carrying proof changed");
 return {path:p,sha256:actual,unchanged:true};
});
const reviewNames=["C003_C004_RECONSTRUCTION_005.md","REVIEW_SCOPE_005.md","READ_LEDGER_005.md","READ_METADATA_005.json","FIRST_REPORT_005.md"];
const reviews=reviewNames.map(file=>({file,sha256:sha(fs.readFileSync(path.join(dir,file))),unchanged:true}));
let jsonCount=0;
for(const file of fs.readdirSync(dir).filter(x=>/_006\.json$/.test(x))){
 JSON.parse(fs.readFileSync(path.join(dir,file)));jsonCount++;
}
const now=new Date();
if(now>=new Date("2026-10-20T21:03:52Z"))throw Error("hard end reached");
put("ARTIFACT_CHECKS_006.json",{
 checked_utc:now.toISOString(),
 kind:"FILE_INTEGRITY_AND_EXECUTION_EVIDENCE_CHECK_NOT_PROOF_VERIFIER",
 all_checks_pass:true,
 prior_manifest_listed_content_entries_preserved:pre.preserved_old_manifest_entries.length,
 prior_manifests_preserved:5,
 direct_runs:2,direct_predicates:32,all_predicates_true:true,
 complete_outputs_byte_identical_to_frozen_author:true,
 output_records:outputRecords,carrying_proofs:sources,unchanged_P005_review:reviews,
 existing_006_json_files_parsed:jsonCount,
 earlier_wrapper_failure_cause:"UNKNOWN",
 earlier_failures_preserved:true,
 remaining_execution_limitation:false,
 mathematical_repair_contributed:false,
 whole_problem_verifier_run:false
});
put("FREEZE_006.json",{
 frozen_utc:now.toISOString(),
 activation_id:"CB2D-R014-20261020T150352Z-e3558c10",
 hard_end_utc:"2026-10-20T21:03:52Z",
 within_hard_end:true,
 verdict:"CHECKPOINT",
 bounded_stage_complete:true,
 mathematical_review:"P005 complete scope retained unchanged",
 fresh_execution:"COMPLETE_TWO_DIRECT_RUNS_32_PREDICATES_EXACT_OUTPUT_HASH_MATCHES",
 first_report_005_sha256:check.first_report_005_sha256,
 mathematical_repair_contributed:false,
 terminal_two_fresh_gate:false,
 main_adjudication_required:true,
 round_terminated:false
});
const files=fs.readdirSync(dir)
 .filter(n=>/_006\.[^.]+$/.test(n)&&n!=="CHECKSUMS_006.sha256")
 .concat(outputRecords.map(r=>r.path)).sort();
const lines=files.map(file=>sha(fs.readFileSync(inside(dir,file)))+"  "+file);
fs.writeFileSync(path.join(dir,"CHECKSUMS_006.sha256"),lines.join("\n")+"\n",{flag:"wx"});
for(let i=0;i<files.length;i++)if(!lines[i].startsWith(sha(fs.readFileSync(inside(dir,files[i])))))throw Error("new artifact changed");
console.log(JSON.stringify({
 frozen_utc:now.toISOString(),bounded_stage_complete:true,
 old_content_entries_preserved:pre.preserved_old_manifest_entries.length,
 old_manifests_preserved:5,new_content_files:files.length,
 direct_runs:2,predicates_true:32,outputs_byte_identical:true,
 manifest_sha256:sha(fs.readFileSync(path.join(dir,"CHECKSUMS_006.sha256"))),
 remaining_execution_limitation:false,round_terminated:false
}));
