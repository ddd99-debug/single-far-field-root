// Artifact checks only. This is not a mathematical verifier.
'use strict';
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const root=__dirname,prior=path.dirname(root),read=p=>fs.readFileSync(p,'utf8').replace(/^\uFEFF/,'');
const sha=p=>crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex');
const checks=[];
function record(name,ok,detail){checks.push({name,ok,detail});if(!ok)process.exitCode=1;}
const old=read(path.join(prior,'CHECKSUMS.sha256')).trim().split(/\r?\n/);
let priorGood=0,priorBad=[];
for(const line of old){const m=line.match(/^([a-fA-F0-9]{64})\s+(.+)$/);if(!m)throw Error('bad old checksum line');let p=path.join(prior,m[2].trim());if(sha(p)===m[1].toLowerCase())priorGood++;else priorBad.push(m[2]);}
record('immutable_first_packet',priorBad.length===0,{matched:priorGood,mismatches:priorBad});
const pinned={
 'evidence/dependencies/C033.md':'afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c',
 'evidence/dependencies/C096_STATEMENT.md':'e6e22f3a570cfc983cb152254141d750e07fba5ae60b0130f9f996ea2735e2ea',
 'evidence/dependencies/C096_PROOF.md':'b79891465333682491bf56095e0af4477662ca0910bdcb6339e94e0da28fb319',
 'evidence/provenance/C077_STATEMENT_ONLY.md':'aad9beabf27ead4970c09d7a32d59e93a2687cbb972e1538c7831df32de7ac20'};
for(const[p,h]of Object.entries(pinned))record('pinned_bytes:'+p,sha(path.join(root,p))===h,{sha256:sha(path.join(root,p))});
for(const p of ['edge_identity_general.json','edge_closed_form.json']){
 const rows=JSON.parse(read(path.join(root,'evidence',p))).checks;
 record('exact_identity_output:'+p,rows.length===13&&rows.every((r,j)=>r.N===2+4*j&&r.identity_verified&&r.difference==='0'),{N:rows.map(r=>r.N)});
}
const g=JSON.parse(read(path.join(root,'evidence/general_edge_compatibility.json')));
record('general_cartesian_output',g.exact&&['b','v','L','s','t','u'].every(v=>g.variables.includes(v))&&g.results.map(r=>r.leading_degree).join(',')==='2,6,10',{variables:g.variables});
const gi=JSON.parse(read(path.join(root,'evidence/general_edge_compatibility_initial.json')));
record('derivative_engine_fix_same_first_residual',JSON.stringify(g.results)===JSON.stringify(gi.results),{note:'Extended derivative chain and header fixed; no change to the first-resonance mathematical output.'});
const moments=JSON.parse(read(path.join(root,'evidence/geometry_moments_shifted.json')));
const keys=['second_yz','volume_times_centered_x_minus_plus','volume_times_centered_x_minus_minus'];
record('exact_moment_output',moments.tau_interval.join(',')==='1/40,1/20'&&keys.every(k=>moments.moments[k].interval.strict_positive),{interval:moments.tau_interval,positive:keys});
const before=read(path.join(root,'evidence/edge_compatibility_general_initial.js')).split(/\r?\n/),after=read(path.join(root,'edge_compatibility_general.js')).split(/\r?\n/);
const changes=[];for(let i=0;i<Math.max(before.length,after.length);i++)if(before[i]!==after[i])changes.push({line:i+1,before:before[i]??null,after:after[i]??null});
const diff={before_sha256:sha(path.join(root,'evidence/edge_compatibility_general_initial.js')),after_sha256:sha(path.join(root,'edge_compatibility_general.js')),changes};
if(process.argv.includes('--record-diff'))fs.writeFileSync(path.join(root,'evidence/DERIVATIVE_ENGINE_DIFF.json'),JSON.stringify(diff,null,2)+'\n');
console.log(JSON.stringify({scope:'Artifact and byte-consistency checks, not mathematical verification',node:process.version,passed:checks.every(c=>c.ok),checks},null,2));

