'use strict';
const fs=require('fs'),path=require('path'),cp=require('child_process');
const mode=process.argv[2];
if(!['plain','instrumented'].includes(mode))throw Error('expected plain or instrumented');
const dir=path.join(__dirname,'replay_C001'),script=mode==='plain'?'replay_certificate_002.js':'instrumented_certificate_002.js';
const stdout=fs.openSync(path.join(dir,mode+'_stdout_002.log'),'wx'),stderr=fs.openSync(path.join(dir,mode+'_stderr_002.log'),'wx');
const start=new Date(),t=process.hrtime.bigint();
const child=cp.spawn(process.execPath,[script,'16384'],{cwd:dir,stdio:['ignore',stdout,stderr],windowsHide:true});
child.on('error',err=>{console.error(err);process.exitCode=1;});
child.on('close',(code,signal)=>{
 fs.closeSync(stdout);fs.closeSync(stderr);
 const receipt={mode,script,args:['16384'],started_utc:start.toISOString(),finished_utc:new Date().toISOString(),elapsed_seconds:Number(process.hrtime.bigint()-t)/1e9,exit_code:code,signal,node:process.version,v8:process.versions.v8,stdout:mode+'_stdout_002.log',stderr:mode+'_stderr_002.log',scope:'local execution receipt only; not mathematical acceptance'};
 fs.writeFileSync(path.join(dir,mode+'_execution_receipt_002.json'),JSON.stringify(receipt,null,2),{flag:'wx'});console.log(JSON.stringify(receipt));process.exitCode=code===0?0:1;
});
