"use strict";
// Local immutable-packet/provenance comparison only. No certificate or model is run.
const fs=require("fs"),path=require("path"),crypto=require("crypto"),util=require("util");
const root=path.resolve(__dirname,"../..");
const sha=b=>crypto.createHash("sha256").update(b).digest("hex");
function local(rel){
 const p=path.resolve(root,rel);
 if(!p.toLowerCase().startsWith((root+path.sep).toLowerCase()))throw Error("outside workspace");
 return p;
}
function read(rel){return fs.readFileSync(local(rel));}
function json(rel){return JSON.parse(read(rel));}
function record(rel){const b=read(rel);return {path:rel,bytes:b.length,sha256:sha(b)};}
const manifestChecks=[];
for(const packet of ["P_005","P_006"]){
 const base="input/inbox/"+packet+"/",m=json(base+"FROZEN_MANIFEST.json");
 for(const f of m.files){
  const actual=record(base+f.path);
  if(actual.sha256!==f.sha256||actual.bytes!==f.bytes)throw Error("manifest mismatch "+actual.path);
  manifestChecks.push({...actual,packet,match:true});
 }
}
const p5=json("input/inbox/P_005/FROZEN_MANIFEST.json");
const unchangedP005=p5.files.map(f=>{
 const a=read("input/inbox/P_005/"+f.path),b=read("input/inbox/P_006/"+f.path);
 if(!a.equals(b))throw Error("P005 changed in P006: "+f.path);
 return {path:f.path,sha256:sha(a),unchanged:true};
});
const executions=[];
for(const [c,n,expected] of [
 ["C_003",12,"ed73877a0a1b8bd67c389b38bc4c5b27dec36bb1fcfc5d9e481cad0d028cb8de"],
 ["C_004",20,"3aaffbf8eb56202f681d845b19a9da56fbf977c58bb53b505ad56dab1fa0f105"]
]){
 const stem=c==="C_003"?"interval_certificate_003":"range_certificate_004";
 const rr="input/inbox/P_006/DIRECT_"+c.replace("_","")+"_TOOL_RECEIPT_006.json";
 const r=json(rr),out="input/inbox/P_006/replay_005/"+c+"/"+stem+".json";
 const o=json(out),original=read("input/inbox/"+c+"/"+stem+".json");
 if(r.result.exit_code!==0||r.invocation.sandbox_permissions!=="use_default")throw Error("execution mismatch");
 if(sha(read(out))!==expected||!read(out).equals(original))throw Error("complete output mismatch");
 if(Object.keys(o.checks).length!==n||Object.values(o.checks).some(x=>x!==true))throw Error("predicate mismatch");
 const displayed=JSON.parse(r.result.output.slice(r.result.output.indexOf("{")));
 if(!util.isDeepStrictEqual(displayed.bounds,o.bounds)||!util.isDeepStrictEqual(displayed.checks,o.checks))throw Error("receipt/output mismatch");
 const raw="input/inbox/P_006/DIRECT_"+c.replace("_","")+"_STDOUT_STDERR_006.txt";
 if(!read(raw).equals(Buffer.from(r.result.output)))throw Error("raw output mismatch");
 executions.push({receipt:record(rr),output:record(out),chunk:r.result.chunk_id,
  exit_code:r.result.exit_code,wall_time_seconds:r.result.wall_time_seconds,
  predicates:n,all_true:true,complete_bytes_equal_author:true,
  scope:"Delivered P006 execution, not a new MAIN006 replay"});
}
const expected=[
 ["results/R014_MAIN/PERSONAL_CONFLUENCE_005.md","0127fd08ad9976c30f7086b7c015be5c027ca83e52e79b1e2c18be47bf5b642d"],
 ["input/inbox/C_003/PERSONAL_CONSTRUCTION_003.md","3d436ba910c1114545bb7ac20cc9999f77252df887ae67449bb33b73fcffc5a4"],
 ["input/inbox/C_004/PERSONAL_RANGE_ATTACK_004.md","e5267c87585907aa04d14b435c9843525537be979c9e0876f677801264899cec"],
 ["input/inbox/P_005/FIRST_REPORT_005.md","0cf36248a482cc0c2a4f1588e025d38e4538074be28922a29213db14ff99b08d"]
].map(([p,s])=>{const a=record(p);if(a.sha256!==s)throw Error("proof binding mismatch");return a;});
const oldOwn=fs.readdirSync(__dirname).filter(n=>!n.includes("_006")).filter(n=>fs.statSync(path.join(__dirname,n)).isFile()).map(n=>record("results/R014_MAIN/"+n));
const output={checked_utc:new Date().toISOString(),
 kind:"IMMUTABLE_PACKET_AND_DELIVERED_RECEIPT_COMPARISON_NOT_MATHEMATICAL_VERIFIER",
 manifest_entries:manifestChecks.length,manifestChecks,unchangedP005,executions,
 frozen_proof_bindings:expected,old_own_files:oldOwn,
 p005_wrapper_failures_preserved:true,p005_failure_cause:"UNKNOWN",
 new_certificate_runs_in_MAIN006:0};
fs.writeFileSync(path.join(__dirname,"INPUT_BINDING_006.json"),JSON.stringify(output,null,2)+"\n",{flag:"wx"});
console.log(JSON.stringify({checked_utc:output.checked_utc,manifest_entries:manifestChecks.length,
 p005_entries_preserved:unchangedP005.length,delivered_runs:executions.map(x=>({chunk:x.chunk,predicates:x.predicates,exit_code:x.exit_code})),
 old_own_files:oldOwn.length,proof_bindings_match:true}));
