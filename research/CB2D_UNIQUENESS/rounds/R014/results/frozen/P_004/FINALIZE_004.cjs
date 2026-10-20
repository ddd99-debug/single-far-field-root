"use strict";
// Artifact binding only. No mathematical or whole-problem verifier.
const fs=require("fs"),path=require("path"),crypto=require("crypto");
const dir=__dirname,root=path.resolve(dir,"../..");
const sha=b=>crypto.createHash("sha256").update(b).digest("hex");
function inside(rel) {
  const p=path.resolve(root,rel);
  if(!p.toLowerCase().startsWith((root+path.sep).toLowerCase())) throw Error("outside cwd");
  return p;
}
function put(name,obj) {
  fs.writeFileSync(path.join(dir,name),JSON.stringify(obj,null,2)+"\n",{flag:"wx"});
}
const sources=[
 ["input/USER_REQUEST.md","FULL","Authority"],
 ["input/TASK.md","FULL","Task and status vocabulary"],
 ["input/MATHEMATICAL_TARGETS.md","FULL_AFTER_SEPARATE_REREAD","Unaccepted probe boundary"],
 ["input/SOURCE_MAP.json","FULL_AFTER_SEPARATE_REREAD","Locator"],
 ["input/PROJECT_BINDING.json","FULL","Same project identity"],
 ["input/RUN_CLOCK.json","FULL","Hard end"],
 ["data/cb2d/CB2D-R001-20261016.md","FULL","Original physical target"],
 ["input/inbox/MAIN_003/PERSONAL_CONFLUENCE_003.md","FULL_1_663","Target proof; complete nontruncated chunks"],
 ["input/inbox/MAIN_003/DEPENDENCIES_003.md","FULL","Dependency boundaries"],
 ["input/inbox/MAIN_003/EXACT_SOURCE_CURVATURE_003.cjs","FULL_1_70","Exact code"],
 ["input/inbox/MAIN_003/EXACT_SOURCE_CURVATURE_003.json","FULL","Exact output"],
 ["input/inbox/MAIN_003/EXACT_SOURCE_CURVATURE_TOOL_RETURN_003.json","FULL","Author run evidence"],
 ["input/inbox/MAIN_003/CHECKSUMS_003.sha256","FULL","Binding"],
 ["input/inbox/C_001/PERSONAL_CONSTRUCTION_001.md","PARTIAL_631_779_COMPLETE_SECTION_9","Actual shape differentiability"],
 ["data/cb2d/CB2D-R001-20261016.refs/R001_FULL_SOURCE.md","FULL","Normalization only"],
 ["data/cb2d/CB2D-R001-20261016.refs/R001_ERRATA.md","FULL","Dependency fit"],
 ["input/inbox/R_002/CROSS_CHALLENGE_002.md","PARTIAL_595_649_COMPLETE_SECTION_5_1","Current graph transport"],
 ["results/R014_P/RESULT_003.md","FULL","Prior status, not re-adjudication"],
 ["results/R014_P/STATE_DELTA_003.json","FULL","Prior scope"],
 ["results/R014_P/CHECKSUMS_001.sha256","FULL","Preservation"],
 ["results/R014_P/CHECKSUMS_002.sha256","FULL","Preservation"],
 ["results/R014_P/CHECKSUMS_003.sha256","FULL","Preservation"]
].map(([file,scope,use])=>{
 const b=fs.readFileSync(inside(file)),t=b.toString("utf8");
 return {file,sha256:sha(b),bytes:b.length,lines:t.split(/\r?\n/).length-(t.endsWith("\n")?1:0),actual_model_read_scope:scope,use};
});
if(sources.find(s=>s.file.endsWith("MAIN_003/PERSONAL_CONFLUENCE_003.md")).sha256!=="0b3ed383c7c935bfa4e1fc70eb305f4e2a6fbeb0614dd13e684201c38c873939") throw Error("source mismatch");
put("READ_METADATA_004.json",{created_utc:new Date().toISOString(),note:"Hashes/line counts do not upgrade partial reading. Scope records actual displayed mathematical reading.",sources,web:[
 {url:"https://dlmf.nist.gov/10.8",scope:"Returned page, carrying formulas 10.8.1-2"},
 {url:"https://dlmf.nist.gov/10.6",scope:"Partial section (i), formulas 10.6.1-3"},
 {url:"https://dlmf.nist.gov/10.17",scope:"Partial section (i), omega and leading H1 expansion"},
 {url:"https://dlmf.nist.gov/10.5",scope:"Returned page, carrying Wronskians 10.5.2-3"}
]});
const old=[];
for(const stage of ["001","002","003"]){
 const manifest=fs.readFileSync(path.join(dir,`CHECKSUMS_${stage}.sha256`),"utf8");
 for(const line of manifest.split(/\r?\n/).filter(Boolean)){
   const m=line.match(/^([0-9a-f]{64})\s+(.+)$/i);
   if(!m) throw Error("bad manifest line");
   const file=m[2].trim();
   if(file.includes("/")||file.includes("\\")) throw Error("unexpected old path");
   const actual=sha(fs.readFileSync(path.join(dir,file)));
   old.push({stage,file,expected:m[1].toLowerCase(),actual,pass:actual===m[1].toLowerCase()});
 }
}
if(old.length!==38||old.some(x=>!x.pass))throw Error("old artifacts changed");
const first=sha(fs.readFileSync(path.join(dir,"FIRST_REPORT_004.md")));
const addition=sha(fs.readFileSync(path.join(dir,"NEW_AUTHOR_WORK_004.md")));
if(first!=="9a25cafce21c764be0a0d48e975330a05070c21ff0656a2f4322756b3b6497fa")throw Error("first report changed");
if(addition!=="ede81f3bb81490e15ea5d36b2f64d7e3f722daa892cbc234357688ed3ff9a9c1")throw Error("new author freeze changed");
const arithmetic=JSON.parse(fs.readFileSync(path.join(dir,"ARITHMETIC_CHECK_004.json")));
if(Object.values(arithmetic.check).some(x=>x!==true))throw Error("arithmetic checks");
const replay=sha(fs.readFileSync(path.join(dir,"EXACT_SOURCE_CURVATURE_REPLAY_004.json")));
if(replay!=="905863a8fb70e77a6b3d916fcab4c836f7619e458676bc5704b6918692588406")throw Error("replay mismatch");
for(const file of fs.readdirSync(dir).filter(n=>n.endsWith("_004.json"))) JSON.parse(fs.readFileSync(path.join(dir,file)));
put("ARTIFACT_CHECKS_004.json",{checked_utc:new Date().toISOString(),kind:"FILE_AND_EXACT_ARITHMETIC_EVIDENCE_CHECK_NOT_PROOF_VERIFIER",old_file_count:old.length,old_preservation:old,first_report_sha256:first,new_author_sha256:addition,all_frozen_hashes_match:true,all_arithmetic_checks_pass:true,arithmetic_count:Object.keys(arithmetic.check).length,replay_byte_identical:true,all_existing_004_json_parses:true});
const freeze=new Date();
if(freeze>=new Date("2026-10-20T21:03:52Z"))throw Error("hard end reached");
put("FREEZE_004.json",{frozen_utc:freeze.toISOString(),hard_end_utc:"2026-10-20T21:03:52Z",within_hard_end:true,first_report_sha256:first,new_author_sha256:addition,verdict:"CHECKPOINT",independent_acceptance_of_new_author_work:false,round_terminated:false});
const files=fs.readdirSync(dir).filter(n=>/_004\.[^.]+$/.test(n)&&n!=="CHECKSUMS_004.sha256").sort();
const lines=files.map(file=>sha(fs.readFileSync(path.join(dir,file)))+"  "+file);
fs.writeFileSync(path.join(dir,"CHECKSUMS_004.sha256"),lines.join("\n")+"\n",{flag:"wx"});
for(const [i,file] of files.entries())if(!lines[i].startsWith(sha(fs.readFileSync(path.join(dir,file)))))throw Error("new hash mismatch");
console.log(JSON.stringify({freeze_utc:freeze.toISOString(),old_files_preserved:old.length,new_content_files:files.length,first_report_sha256:first,new_author_sha256:addition,manifest_sha256:sha(fs.readFileSync(path.join(dir,"CHECKSUMS_004.sha256"))),all_checks_pass:true}));
