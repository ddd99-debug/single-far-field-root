"use strict";
// Provenance and preservation only; does not execute either certificate.
const fs=require("fs"),path=require("path"),crypto=require("crypto");
const dir=__dirname,root=path.resolve(dir,"../..");
const sha=b=>crypto.createHash("sha256").update(b).digest("hex");
function inside(rel){
  const p=path.resolve(root,rel);
  if(!p.toLowerCase().startsWith((root+path.sep).toLowerCase()))throw Error("outside cwd");
  return p;
}
function put(name,obj){
  if(!/_005\.json$/.test(name))throw Error("not new 005");
  fs.writeFileSync(path.join(dir,name),JSON.stringify(obj,null,2)+"\n",{flag:"wx"});
}
const entries=[
 ["input/RUN_CLOCK.json","FULL","Same activation and unchanged hard end"],
 ["input/PROJECT_BINDING.json","FULL","Same native main/problem identity"],
 ["input/TASK.md","FULL_IN_P005_AND_PREVIOUSLY","Physical target and grading"],
 ["input/inbox/C_003/PERSONAL_CONSTRUCTION_003.md","FULL_1_716","Actual-right-side dual proof"],
 ["input/inbox/C_004/PERSONAL_RANGE_ATTACK_004.md","FULL_1_784","Complete operator proof; section 7.1 reread"],
 ["input/inbox/C_003/FROZEN_MANIFEST.json","FULL","Source provenance"],
 ["input/inbox/C_004/FROZEN_MANIFEST.json","FULL","Source provenance"],
 ["input/inbox/C_003/interval_certificate_003.cjs","FULL","Carrying interval code"],
 ["input/inbox/C_003/dual_exact_003.json","FULL_92_INTEGERS","Exact dual"],
 ["input/inbox/C_003/interval_certificate_003.json","PARTIAL_MODEL_FULL_MACHINE_PARSE","All named bounds and checks displayed; 161 coefficient intervals not individually visually read"],
 ["input/inbox/C_004/interval_core_004.cjs","FULL","Carrying interval core"],
 ["input/inbox/C_004/range_certificate_004.cjs","FULL","Complete range arithmetic"],
 ["input/inbox/C_004/finite_block_004.json","EXHAUSTIVE_MACHINE_PARSE_NOT_SCALAR_BY_SCALAR_MODEL_READING","232400 exact integers, dimensions and denominator"],
 ["input/inbox/C_004/parametrix_discovery_004.json","FULL_MACHINE_PARSE_EXHAUSTIVE_EXACT_COEFFICIENT_AUDIT","321 exact Laurent integers; floating auxiliary fields not bounds"],
 ["input/inbox/C_004/range_certificate_004.json","FULL","All enclosing bounds, finite product sums, checks"],
 ["input/inbox/C_004/finite_block_004.cjs","FULL","Noncarrying discovery provenance"],
 ["input/inbox/C_004/parametrix_discovery_004.cjs","FULL","Noncarrying discovery provenance"],
 ["input/inbox/C_004/operator_004.cjs","FULL","Noncarrying floating operator"],
 ["input/inbox/C_004/artifact_audit_004.cjs","FULL","Provenance only"],
 ["input/inbox/C_004/coarse_comparison_004.json","FULL","Preserved failed sufficient bound"],
 ["input/inbox/C_001/PERSONAL_CONSTRUCTION_001.md","REUSED_PRIOR_FULL_SECTION_9_LINES_631_779","Actual shape differentiability, not reread in P005"],
 ["data/cb2d/CB2D-R001-20261016.md","REUSED_PRIOR_FULL_READING","Original complete target"],
 ["data/cb2d/CB2D-R001-20261016.refs/R001_FULL_SOURCE.md","REUSED_PRIOR_FULL_READING","Normalization only"],
 ["data/cb2d/CB2D-R001-20261016.refs/R001_ERRATA.md","REUSED_PRIOR_FULL_READING","Dependency scope"],
 ["results/R014_P/RESULT_004.md","FULL","Prior status only, not re-adjudication"],
 ["results/R014_P/FINALIZE_004.cjs","FULL","Preservation-record format only"]
];
const sources=entries.map(([file,scope,use])=>{
  const b=fs.readFileSync(inside(file)),s=b.toString("utf8");
  return {file,sha256:sha(b),bytes:b.length,lines:s.split(/\r?\n/).length-(s.endsWith("\n")?1:0),actual_read_scope:scope,use};
});
const expected={
 "input/inbox/C_003/PERSONAL_CONSTRUCTION_003.md":"3d436ba910c1114545bb7ac20cc9999f77252df887ae67449bb33b73fcffc5a4",
 "input/inbox/C_004/PERSONAL_RANGE_ATTACK_004.md":"e5267c87585907aa04d14b435c9843525537be979c9e0876f677801264899cec",
 "input/inbox/C_001/PERSONAL_CONSTRUCTION_001.md":"d000d1b71b036c2209a6a8acaafc826dd04ed9d85946391c09559788e950bf09"
};
for(const [p,h]of Object.entries(expected))if(sources.find(s=>s.file===p).sha256!==h)throw Error("source changed: "+p);
const old=[],manifests=[];
for(const stage of ["001","002","003","004"]){
  const name=`CHECKSUMS_${stage}.sha256`,bytes=fs.readFileSync(path.join(dir,name));
  manifests.push({file:name,sha256:sha(bytes)});
  for(const line of bytes.toString("utf8").split(/\r?\n/).filter(Boolean)){
    const m=line.match(/^([0-9a-f]{64})\s+(.+)$/i);
    if(!m)throw Error("malformed old manifest");
    const file=m[2].trim();
    if(file.includes("/")||file.includes("\\"))throw Error("unexpected old relative path");
    const actual=sha(fs.readFileSync(path.join(dir,file)));
    old.push({stage,file,expected:m[1].toLowerCase(),actual,pass:actual===m[1].toLowerCase()});
  }
}
if(old.length!==58||old.some(x=>!x.pass))throw Error("old artifacts changed");
if(manifests.find(x=>x.file==="CHECKSUMS_004.sha256").sha256!=="7bec5d82af0d83a8766ced0af7dc15cae2c91eed380aac7237322ce246fa7dba")throw Error("004 manifest changed");
const first=sha(fs.readFileSync(path.join(dir,"FIRST_REPORT_005.md")));
if(first!=="0cf36248a482cc0c2a4f1588e025d38e4538074be28922a29213db14ff99b08d")throw Error("first report changed");
const bindings=JSON.parse(fs.readFileSync(path.join(dir,"REPLAY_BINDING_005.json"),"utf8"));
// Recheck every explicitly copied input, without executing code or reading any service.
const copies=bindings.records.map(c=>{
  const actual=sha(fs.readFileSync(inside(c.copy))),source=sha(fs.readFileSync(inside(c.source)));
  if(actual!==c.sha256||source!==c.sha256)throw Error("copied input changed: "+c.copy);
  return {file:c.copy,sha256:actual,source_sha256:source,unchanged:true};
});
const now=new Date().toISOString();
put("READ_METADATA_005.json",{created_utc:now,note:"Hashing is not mathematical reading. Prior reading and exhaustive machine parsing are explicitly distinguished.",sources,prior_web_reading_only:[
 {url:"https://dlmf.nist.gov/10.8",scope:"Prior P reading: complete integer J/Y series"},
 {url:"https://dlmf.nist.gov/10.6",scope:"Prior P reading: recurrence identities"},
 {url:"https://dlmf.nist.gov/10.17",scope:"Prior P reading: outgoing normalization"},
 {url:"https://dlmf.nist.gov/10.5",scope:"Prior P reading: Wronskians"}
],new_external_search:false});
put("PRESERVATION_005.json",{checked_utc:now,kind:"FILE_INTEGRITY_ONLY_NOT_PROOF_VERIFICATION",old_file_count:old.length,old_manifest_hashes:manifests,old_preservation:old,first_report_sha256:first,copied_inputs:copies,all_checks_pass:true,certificates_executed_by_this_program:false});
console.log(JSON.stringify({created_utc:now,old_files_preserved:old.length,source_records:sources.length,copied_inputs:copies.length,first_report_unchanged:true,certificates_executed:false}));
