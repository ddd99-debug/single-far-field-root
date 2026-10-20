"use strict";
// File integrity and checkpoint packaging, not a proof verifier.
// No child process, certificate execution, service or shared-state access.
const fs=require("fs"),path=require("path"),crypto=require("crypto");
const dir=__dirname,root=path.resolve(dir,"../..");
const sha=b=>crypto.createHash("sha256").update(b).digest("hex");
function checkedPath(base,relative){
 const p=path.resolve(base,relative);
 if(!p.toLowerCase().startsWith((base+path.sep).toLowerCase()))throw Error("outside allowed base");
 return p;
}
function put(name,obj){
 if(!/_005\.json$/.test(name))throw Error("not new 005");
 fs.writeFileSync(path.join(dir,name),JSON.stringify(obj,null,2)+"\n",{flag:"wx"});
}
const preservation=JSON.parse(fs.readFileSync(path.join(dir,"PRESERVATION_005.json")));
for(const p of preservation.old_preservation){
 if(sha(fs.readFileSync(checkedPath(dir,p.file)))!==p.expected)throw Error("old file changed");
}
for(const p of preservation.old_manifest_hashes){
 if(sha(fs.readFileSync(checkedPath(dir,p.file)))!==p.sha256)throw Error("old manifest changed");
}
const first=sha(fs.readFileSync(path.join(dir,"FIRST_REPORT_005.md")));
if(first!=="0cf36248a482cc0c2a4f1588e025d38e4538074be28922a29213db14ff99b08d")throw Error("first report changed");
const bindings=JSON.parse(fs.readFileSync(path.join(dir,"REPLAY_BINDING_005.json")));
const packets=[];
for(const packet of bindings.packets){
 const base=checkedPath(root,"input/inbox/"+packet.packet);
 const bytes=fs.readFileSync(path.join(base,"FROZEN_MANIFEST.json"));
 if(sha(bytes)!==packet.manifest_sha256)throw Error("input manifest changed");
 const manifest=JSON.parse(bytes);
 for(const record of manifest.files){
  const b=fs.readFileSync(checkedPath(base,record.path));
  if(b.length!==record.bytes||sha(b)!==record.sha256)throw Error("input packet changed");
 }
 packets.push({packet:packet.packet,manifest_sha256:sha(bytes),members_checked:manifest.files.length,all_unchanged:true});
}
for(const c of bindings.records){
 if(sha(fs.readFileSync(checkedPath(root,c.copy)))!==c.sha256)throw Error("copy changed");
}
const failed=[];
for(const packet of ["C_003","C_004"]){
 const r=JSON.parse(fs.readFileSync(path.join(dir,`REPLAY_${packet}_RETURN_005.json`)));
 if(r.exit_code!==null||!r.error.includes("EPERM")||r.output_sha256!==null)throw Error("failure record inconsistent");
 const output=checkedPath(dir,`replay_005/${packet}/${r.output}`);
 if(fs.existsSync(output))throw Error("new execution evidence requires a new checkpoint disposition");
 failed.push({packet,child_started:false,error:r.error,output_present:false,failed_record_preserved:true});
}
const state=JSON.parse(fs.readFileSync(path.join(dir,"STATE_DELTA_005.json")));
if(state.execution_boundary.direct_launch_attempted||state.findings.fresh_certificate_reproduction!=="INCOMPLETE")throw Error("execution status changed");
let jsonCount=0;
for(const name of fs.readdirSync(dir).filter(x=>/_005\.json$/.test(x))){
 JSON.parse(fs.readFileSync(path.join(dir,name)));jsonCount++;
}
const now=new Date();
if(now>=new Date("2026-10-20T21:03:52Z"))throw Error("hard end reached");
put("ARTIFACT_CHECKS_005.json",{
 checked_utc:now.toISOString(),
 kind:"FILE_INTEGRITY_AND_STATUS_CONSISTENCY_ONLY_NOT_PROOF_VERIFICATION",
 old_content_files_preserved:preservation.old_preservation.length,
 old_manifest_files_preserved:preservation.old_manifest_hashes.length,
 first_report_sha256:first,
 source_packets:packets,
 exact_copies_unchanged:bindings.records.length,
 existing_005_json_files_parsed:jsonCount,
 launch_failures:failed,
 integrity_and_status_checks_pass:true,
 fresh_certificate_execution_success:false,
 mathematical_verifier_run:false
});
put("FREEZE_005.json",{
 frozen_utc:now.toISOString(),
 hard_end_utc:"2026-10-20T21:03:52Z",
 activation_id:"CB2D-R014-20261020T150352Z-e3558c10",
 within_hard_end:true,
 verdict:"CHECKPOINT",
 first_report_sha256:first,
 fresh_certificate_replay:"INCOMPLETE_EPERM_BEFORE_EXECUTION",
 pending_launch_route_clarification:true,
 mathematical_or_code_repair_contributed:false,
 old_001_to_004_unchanged:true,
 new_author_work_004_independent_acceptance:false,
 round_terminated:false
});
function walk(base,prefix){
 const files=[];
 for(const e of fs.readdirSync(base,{withFileTypes:true})){
  const name=prefix+e.name;
  if(e.isDirectory())files.push(...walk(path.join(base,e.name),name+"/"));
  else if(e.isFile())files.push(name);
  else throw Error("unexpected file type");
 }
 return files;
}
const top=fs.readdirSync(dir).filter(n=>/_005\.[^.]+$/.test(n)&&n!=="CHECKSUMS_005.sha256");
const files=top.concat(walk(path.join(dir,"replay_005"),"replay_005/")).sort();
const hashes=files.map(file=>sha(fs.readFileSync(checkedPath(dir,file)))+"  "+file);
fs.writeFileSync(path.join(dir,"CHECKSUMS_005.sha256"),hashes.join("\n")+"\n",{flag:"wx"});
for(let i=0;i<files.length;i++)if(!hashes[i].startsWith(sha(fs.readFileSync(checkedPath(dir,files[i])))))throw Error("new content changed during packaging");
console.log(JSON.stringify({
 frozen_utc:now.toISOString(),
 old_content_files_preserved:preservation.old_preservation.length,
 old_manifests_preserved:preservation.old_manifest_hashes.length,
 new_content_files:files.length,
 first_report_unchanged:true,
 complete_input_packets_unchanged:true,
 launch_failures_preserved:2,
 fresh_certificate_execution_success:false,
 mathematical_verifier_run:false,
 manifest_sha256:sha(fs.readFileSync(path.join(dir,"CHECKSUMS_005.sha256")))
}));
