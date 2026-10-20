'use strict';
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const srcdir=path.resolve(__dirname,'../../input/inbox/C_004');
const source=fs.readFileSync(path.join(srcdir,'range_certificate_004.cjs'),'utf8');
const replacements=[
 ["const c=require('./interval_core_004.cjs');",
  "const INPUT=path.resolve(__dirname,'../../input/inbox/C_004');\nconst c=require(path.join(INPUT,'interval_core_004.cjs'));"],
 ["path.join(__dirname,'finite_block_004.json')","path.join(INPUT,'finite_block_004.json')"],
 ["path.join(__dirname,'parametrix_discovery_004.json')","path.join(INPUT,'parametrix_discovery_004.json')"],
 ["path.join(__dirname,name)","path.join(INPUT,name)"],
 ["fs.writeFileSync(path.join(__dirname,'range_certificate_004.json'),JSON.stringify(out,null,2)+'\\n');",
  "fs.writeFileSync(path.join(__dirname,'RANGE_CERTIFICATE_REPLAY_005.json'),JSON.stringify(out,null,2)+'\\n',{flag:'wx'});"]
];
let adapted=source;
for(const [a,b]of replacements){if(adapted.split(a).length!==2)throw Error('unexpected source occurrence');adapted=adapted.replace(a,b);}
let back=adapted;for(const [a,b]of [...replacements].reverse())back=back.replace(b,a);
if(back!==source)throw Error('nonreversible adaptation');
fs.writeFileSync(path.join(__dirname,'RANGE_CERTIFICATE_REPLAY_005.cjs'),adapted,{flag:'wx'});
const sha=s=>crypto.createHash('sha256').update(s).digest('hex');
const finite=JSON.parse(fs.readFileSync(path.join(srcdir,'finite_block_004.json')));
const trial=JSON.parse(fs.readFileSync(path.join(srcdir,'parametrix_discovery_004.json')));
if(finite.N!==400||finite.M!==480||finite.O!==580||finite.J!==680||
 finite.Fcut!==60||finite.Qcut!==40||trial.K!==160||
 finite.inverse.length!==400||finite.inverse.some(r=>r.length!==581))throw Error('wrong fixed matrix');
if(finite.inverse.some(r=>r.some(x=>typeof x!=='string'||!(/^-?\d+$/.test(x)))))throw Error('noninteger');
const obj={utc:new Date().toISOString(),original_sha256:sha(source),adapted_sha256:sha(adapted),
  replacements,reverse_exact:true,mathematical_edit:false,output_exclusive_create:true,
  exact_inputs:{matrix_rows:400,matrix_columns:581,entries:232400,laurent_coefficients:Object.keys(trial.b).length}};
fs.writeFileSync(path.join(__dirname,'RANGE_REPLAY_BINDING_005.json'),JSON.stringify(obj,null,2)+'\n',{flag:'wx'});
console.log(JSON.stringify(obj));
