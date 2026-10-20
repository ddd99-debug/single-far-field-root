"use strict";
// Compare actual direct-run receipts and full outputs. No certificate is rerun.
const fs=require("fs"),path=require("path"),crypto=require("crypto"),util=require("util");
const dir=__dirname,root=path.resolve(dir,"../..");
const sha=b=>crypto.createHash("sha256").update(b).digest("hex");
function inside(base,rel){
 const p=path.resolve(base,rel);
 if(!p.toLowerCase().startsWith((base+path.sep).toLowerCase()))throw Error("outside allowed base");
 return p;
}
function writeNew(name,text){
 if(!/_006\.[^.]+$/.test(name))throw Error("not a new 006 artifact");
 fs.writeFileSync(path.join(dir,name),text,{flag:"wx"});
}
const pre=JSON.parse(fs.readFileSync(path.join(dir,"PRECHECK_006.json")));
if(!pre.both_target_outputs_absent||pre.prior_content_count!==86)throw Error("precondition mismatch");
const configs=[
 {packet:"C_003",receipt:"DIRECT_C003_TOOL_RECEIPT_006.json",out:"interval_certificate_003.json",checks:12,
 expected:"ed73877a0a1b8bd67c389b38bc4c5b27dec36bb1fcfc5d9e481cad0d028cb8de",
 raw:"DIRECT_C003_STDOUT_STDERR_006.txt"},
 {packet:"C_004",receipt:"DIRECT_C004_TOOL_RECEIPT_006.json",out:"range_certificate_004.json",checks:20,
 expected:"3aaffbf8eb56202f681d845b19a9da56fbf977c58bb53b505ad56dab1fa0f105",
 raw:"DIRECT_C004_STDOUT_STDERR_006.txt"}
];
const runs=configs.map(c=>{
 const receiptBytes=fs.readFileSync(path.join(dir,c.receipt)),receipt=JSON.parse(receiptBytes);
 const result=receipt.result;
 if(result.exit_code!==0||result.session_id!==undefined)throw Error("direct process not completed successfully");
 if(receipt.invocation.sandbox_permissions!=="use_default")throw Error("unexpected permission profile");
 const expectedDirectory=inside(dir,"replay_005/"+c.packet);
 if(path.resolve(receipt.invocation.workdir).toLowerCase()!==expectedDirectory.toLowerCase())throw Error("wrong working directory");
 const current=fs.readFileSync(path.join(expectedDirectory,c.out));
 const author=fs.readFileSync(inside(root,"input/inbox/"+c.packet+"/"+c.out));
 if(sha(current)!==c.expected||sha(author)!==c.expected||!current.equals(author))throw Error("output mismatch");
 const output=JSON.parse(current),authorOutput=JSON.parse(author);
 if(Object.keys(output.checks).length!==c.checks||Object.values(output.checks).some(x=>x!==true))throw Error("predicate failure");
 if(!util.isDeepStrictEqual(output.checks,authorOutput.checks))throw Error("predicate set differs from author");
 const jsonStart=result.output.indexOf("{");
 if(jsonStart<0)throw Error("no returned JSON");
 const stdoutObject=JSON.parse(result.output.slice(jsonStart));
 if(!util.isDeepStrictEqual(stdoutObject.checks,output.checks)||!util.isDeepStrictEqual(stdoutObject.bounds,output.bounds))throw Error("tool receipt differs from output file");
 if(c.packet==="C_004"&&!util.isDeepStrictEqual(stdoutObject,output))throw Error("C004 stdout JSON mismatch");
 writeNew(c.raw,result.output);
 return {
  packet:c.packet,receipt:c.receipt,receipt_sha256:sha(receiptBytes),
  direct_tool_chunk_id:result.chunk_id,exit_code:result.exit_code,
  wall_time_seconds:result.wall_time_seconds,
  command:receipt.invocation.cmd,working_directory:receipt.invocation.workdir,
  sandbox_permissions:receipt.invocation.sandbox_permissions,
  output:"results/R014_P/replay_005/"+c.packet+"/"+c.out,
  output_bytes:current.length,output_sha256:sha(current),expected_sha256:c.expected,
  byte_identical_to_frozen_author:true,
  predicate_count:c.checks,all_predicates_true:true,predicates:output.checks,
  stdout_json_predicates_and_bounds_match_file:true,
  receipt_streams:"Combined process output as returned by the ordinary exec tool",
  raw_output_file:c.raw,raw_output_sha256:sha(Buffer.from(result.output,"utf8"))
 };
});
const binding=JSON.parse(fs.readFileSync(path.join(dir,"REPLAY_BINDING_005.json")));
for(const c of binding.records){
 if(sha(fs.readFileSync(inside(root,c.copy)))!==c.sha256||
    sha(fs.readFileSync(inside(root,c.source)))!==c.sha256)throw Error("bound input changed after execution");
}
const old=pre.preserved_old_manifest_entries.map(p=>{
 const actual=sha(fs.readFileSync(inside(dir,p.file)));
 const mh=sha(fs.readFileSync(path.join(dir,"CHECKSUMS_"+p.stage+".sha256")));
 if(actual!==p.sha256||mh!==p.manifest_sha256)throw Error("old content or manifest changed");
 return {stage:p.stage,file:p.file,sha256:actual,unchanged:true};
});
const first=sha(fs.readFileSync(path.join(dir,"FIRST_REPORT_005.md")));
if(first!=="0cf36248a482cc0c2a4f1588e025d38e4538074be28922a29213db14ff99b08d")throw Error("first-report boundary changed");
const result={
 checked_utc:new Date().toISOString(),
 kind:"DIRECT_EXECUTION_OUTPUT_AND_PRESERVATION_CHECK_NOT_MATHEMATICAL_VERIFIER",
 direct_runs:runs,total_predicates:32,all_predicates_true:true,
 both_full_outputs_byte_identical_to_frozen_author:true,
 all_six_exact_inputs_unchanged_after_execution:true,
 prior_manifest_entries_preserved:old.length,old_preservation:old,
 first_report_005_sha256:first,
 wrapper_failure_cause:"UNKNOWN",
 earlier_wrapper_failures_preserved:true,
 automatic_approval_rejection_in_public_records:false,
 direct_tool_permission_barrier_observed:false,
 certificate_execution_attempts_in_006:2,
 certificate_retries_in_006:0,
 remaining_execution_limitation:false,
 full_analytic_review_dependency:"C003_C004_RECONSTRUCTION_005.md and REVIEW_SCOPE_005.md, unchanged",
 mathematical_repair_contributed:false,
 whole_problem_verifier_run:false
};
writeNew("REPLAY_CHECK_006.json",JSON.stringify(result,null,2)+"\n");
console.log(JSON.stringify({
 checked_utc:result.checked_utc,output_hashes:runs.map(r=>({packet:r.packet,sha256:r.output_sha256,checks:r.predicate_count})),
 all_predicates_true:true,byte_identical:true,old_entries_preserved:old.length,remaining_execution_limitation:false
}));
