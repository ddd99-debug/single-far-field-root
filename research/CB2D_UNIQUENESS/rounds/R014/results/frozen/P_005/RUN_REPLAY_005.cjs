"use strict";
// Executes only the already read, byte-identical local BigInt programs.
const fs=require("fs"),path=require("path"),cp=require("child_process"),crypto=require("crypto");
const root=path.resolve(__dirname,"../.."),packet=process.argv[2];
const names={C_003:["interval_certificate_003.cjs","interval_certificate_003.json"],
 C_004:["range_certificate_004.cjs","range_certificate_004.json"]};
if(!names[packet])throw Error("packet");
const dir=path.join(__dirname,"replay_005",packet),[script,out]=names[packet];
if(fs.existsSync(path.join(dir,out)))throw Error("fresh output required");
const started_utc=new Date().toISOString();
const r=cp.spawnSync(process.execPath,[path.join(dir,script)],{cwd:dir,encoding:"utf8",maxBuffer:8*1024*1024,windowsHide:true});
fs.writeFileSync(path.join(__dirname,`REPLAY_${packet}_LOG_005.txt`),(r.stdout||"")+(r.stderr||""),{flag:"wx"});
const hash=p=>crypto.createHash("sha256").update(fs.readFileSync(p)).digest("hex");
const report={packet,started_utc,ended_utc:new Date().toISOString(),command:[process.execPath,path.relative(root,path.join(dir,script))],
 exit_code:r.status,signal:r.signal,error:r.error?String(r.error):null,output:out,
 output_sha256:fs.existsSync(path.join(dir,out))?hash(path.join(dir,out)):null,
 expected_sha256:hash(path.join(root,"input/inbox",packet,out))};
report.output_byte_identical=report.output_sha256===report.expected_sha256;
if(fs.existsSync(path.join(dir,out))){
 const data=JSON.parse(fs.readFileSync(path.join(dir,out),"utf8"));
 report.checks=data.checks;report.dimensions=data.dimensions||data.dual&&{N:data.dual.N,L:data.dual.L,JMAX:data.dual.JMAX};
}
fs.writeFileSync(path.join(__dirname,`REPLAY_${packet}_RETURN_005.json`),JSON.stringify(report,null,2)+"\n",{flag:"wx"});
console.log(JSON.stringify(report,null,2));
if(r.status!==0||!report.output_byte_identical)process.exitCode=1;
