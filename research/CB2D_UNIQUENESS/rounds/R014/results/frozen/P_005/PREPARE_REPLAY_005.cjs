"use strict";
const fs=require("fs"),path=require("path"),crypto=require("crypto");
const own=__dirname,root=path.resolve(own,"../.."),base=path.join(own,"replay_005");
const hash=b=>crypto.createHash("sha256").update(b).digest("hex");
const records=[],packets=[];
const want={C_003:["interval_certificate_003.cjs","dual_exact_003.json"],
 C_004:["range_certificate_004.cjs","interval_core_004.cjs","finite_block_004.json","parametrix_discovery_004.json"]};
if(fs.existsSync(base))throw Error("Replay path already exists");
fs.mkdirSync(base);
for(const [packet,files] of Object.entries(want)){
 const from=path.join(root,"input/inbox",packet),to=path.join(base,packet);
 fs.mkdirSync(to);
 const mb=fs.readFileSync(path.join(from,"FROZEN_MANIFEST.json")),manifest=JSON.parse(mb);
 const absent=[],changed=[];
 for(const entry of manifest.files){
  if(entry.path.includes("/")||entry.path.includes("\\"))throw Error("Unexpected manifest path");
  const p=path.join(from,entry.path);
  if(!fs.existsSync(p)){absent.push(entry.path);continue;}
  const b=fs.readFileSync(p);
  if(hash(b)!==entry.sha256||b.length!==entry.bytes)changed.push(entry.path);
 }
 if(changed.length)throw Error("Delivered packet changed: "+changed);
 packets.push({packet,manifest_sha256:hash(mb),missing_manifest_members:absent,changed_delivered_members:changed});
 for(const file of files){
  const b=fs.readFileSync(path.join(from,file)),entry=manifest.files.find(e=>e.path===file);
  if(!entry||hash(b)!==entry.sha256)throw Error("Unbound input "+file);
  fs.copyFileSync(path.join(from,file),path.join(to,file),fs.constants.COPYFILE_EXCL);
  records.push({source:path.relative(root,path.join(from,file)).replaceAll("\\","/"),
    copy:path.relative(root,path.join(to,file)).replaceAll("\\","/"),sha256:hash(b),bytes:b.length,
    identical:fs.readFileSync(path.join(to,file)).equals(b),path_adaptation:"NONE; __dirname relocates unchanged source safely"});
 }
}
function strings(values){
 if(values.some(x=>typeof x!=="string"||!/^[-]?\d+$/.test(x)||BigInt(x).toString()!==x))throw Error("not canonical exact integer strings");
 return {count:values.length,all_canonical_integer_strings:true};
}
const w=JSON.parse(fs.readFileSync(path.join(base,"C_003/dual_exact_003.json")));
const f=JSON.parse(fs.readFileSync(path.join(base,"C_004/finite_block_004.json")));
const b=JSON.parse(fs.readFileSync(path.join(base,"C_004/parametrix_discovery_004.json")));
if(w.denominator!=="10000000000"||w.numerators.length!==92)throw Error("w signature");
if(f.N!==400||f.M!==480||f.O!==580||f.J!==680||f.Fcut!==60||f.Qcut!==40||
 f.denominator!=="100000000000000"||f.inverse.length!==400||f.inverse.some(row=>row.length!==581))throw Error("finite signature");
if(b.K!==160||b.Fcut!==60||b.Qcut!==40||b.bDenominator!=="10000000000000000"||Object.keys(b.b).length!==321)throw Error("b signature");
for(let j=-160;j<=160;j++)if(!(String(j) in b.b))throw Error("Laurent index missing");
const input_audit={dual:strings(w.numerators),matrix:strings(f.inverse.flat()),laurent:strings(Object.values(b.b)),
 dimensions:{rows:400,columns:581,low_identity_rows:400,operator_output_max:580,operator_input_max:680,source_cutoffs:[60,40],Laurent_half_width:160},
 exact_denominators:{dual:w.denominator,matrix:f.denominator,laurent:b.bDenominator}};
const report={created_utc:new Date().toISOString(),kind:"BYTE_IDENTICAL_ISOLATED_REPLAY_INPUT_BINDING",packets,records,input_audit,author_outputs_copied_to_replay:false,source_code_or_inputs_modified:false};
fs.writeFileSync(path.join(own,"REPLAY_BINDING_005.json"),JSON.stringify(report,null,2)+"\n",{flag:"wx"});
console.log(JSON.stringify(report,null,2));
