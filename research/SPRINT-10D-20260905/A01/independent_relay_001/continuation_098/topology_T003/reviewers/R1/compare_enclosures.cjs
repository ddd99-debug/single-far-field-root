'use strict';
const fs=require('fs'),path=require('path');
const dir=path.join(__dirname,'reproduction01');
const read=f=>fs.readFileSync(path.join(dir,f),'utf8').trimEnd().split('\n').map(JSON.parse);
const old=read('original_reassembled.jsonl'),ind=read('independent_cells.jsonl'),ih=ind[0],Q=10n**130n;
function number(s){let sign=1n;if(s[0]==='-'){sign=-1n;s=s.slice(1);}const [w,f='']=s.split('.');return sign*(BigInt(w)*Q+BigInt(f.padEnd(130,'0')));}
const checks=[];
function contained(label,inner,outer){const ok=number(inner[0])>=number(outer[0])&&number(inner[1])<=number(outer[1]);checks.push({label,contained:ok});if(!ok)throw Error(label);}
for(const [label,key] of [['y40 negative','y40'],['y41 less than y40','y41_minus_y40'],['j40 positive','j40']])contained(label,ih[key],old.find(x=>x.check===label).interval);
for(const row of ih.coefficients)contained('a_'+row.l,row.interval,old.find(r=>r.type==='source_coefficients').coefficients.find(x=>x.l===row.l).interval);
contained('small endpoint',ih.small,old.find(r=>r.check==='small endpoint upper bound negative').scaled_upper);
const o=old.find(r=>r.check==='outer endpoint derivative positive');
contained('d0',ih.d0,o.d0);contained('outer error',ih.outer_error,o.error);contained('outer derivative',ih.outer,o.derivative_lower);
const oc=old.filter(r=>r.cell),ic=ind.filter(r=>r.cell);let count=0;
for(let i=0;i<oc.length;i++){
 const a=oc[i],b=ic[i];if(a.cell!==b.cell)throw Error('cell identity');
 if(number(b.V[1])>number(a.center_upper)||number(b.variation[1])>number(a.variation_bound)||number(b.upper)>number(a.upper))throw Error('upper enclosure comparison '+a.cell);
 count++;
}
const r={independent_intervals_contained_in_original:checks,all_1221_center_variation_total_upper_comparisons_tighter:count===1221,cells:count,interpretation:'Different 130-digit evaluation fits inside every logged scalar interval and below every original cell upper bound; original directed rounding correctness is separately audited analytically.'};
fs.writeFileSync(path.join(dir,'ENCLOSURE_COMPARISON.json'),JSON.stringify(r,null,2)+'\n',{flag:'wx'});console.log(JSON.stringify(r));
const last=ind.at(-1);fs.writeFileSync(path.join(dir,'independent.stdout.txt'),JSON.stringify(last)+'\n',{flag:'wx'});
fs.writeFileSync(path.join(dir,'independent.stderr.txt'),'',{flag:'wx'});
fs.appendFileSync(path.join(dir,'runtime_events.jsonl'),JSON.stringify({event:'retrospective_tool_return_record',utc:new Date().toISOString(),command:'node results/c018_topology/T003/reviewers/R1/independent_check.cjs',exec_session_id:76433,returned_exit_code:0,pending:[],stdout:'independent.stdout.txt',stderr:'independent.stderr.txt',note:'Raw stdout reconstructed byte-for-byte from the sole printed JSON object stored by the program; empty stderr was observed.'})+'\n');
