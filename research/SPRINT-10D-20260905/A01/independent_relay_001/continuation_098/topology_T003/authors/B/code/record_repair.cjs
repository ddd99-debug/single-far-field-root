// Record exact line edit scripts and hashes. No Git access.
'use strict';const fs=require('fs'),crypto=require('crypto');
const base='results/c018_topology/T003/authors/B/';
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
function info(p){let b=fs.readFileSync(base+p);return {path:p,bytes:b.length,sha256:hash(b)};}
function edits(pa,pb){const ab=fs.readFileSync(base+pa),bb=fs.readFileSync(base+pb),a=ab.toString('utf8').split('\n'),b=bb.toString('utf8').split('\n');
let dp=Array.from({length:a.length+1},()=>new Uint32Array(b.length+1));for(let i=a.length-1;i>=0;i--)for(let j=b.length-1;j>=0;j--)dp[i][j]=a[i]===b[j]?dp[i+1][j+1]+1:Math.max(dp[i+1][j],dp[i][j+1]);
let out=[],i=0,j=0;while(i<a.length||j<b.length){if(i<a.length&&j<b.length&&a[i]===b[j]){i++;j++;}else if(j<b.length&&(i===a.length||dp[i][j+1]>=dp[i+1][j]))out.push({op:'add',old_position:i+1,new_line:j+1,text:b[j++]});else out.push({op:'delete',old_line:i+1,new_position:j+1,text:a[i++]});}
return {before:info(pa),after:info(pb),line_edits:out};}
let result={event:'root whole-cell enclosure observation and author repair',utc:new Date().toISOString(),versions:[edits('evidence/equator_certificate_v1.cjs','evidence/equator_certificate_v2.cjs'),edits('evidence/equator_certificate_v2.cjs','code/equator_certificate.cjs'),edits('evidence/check_coverage_v2.cjs','code/check_coverage.cjs')],outputs:['raw/equator_certificate_v1.jsonl','raw/equator_certificate_v2.jsonl','raw/equator_certificate_v3.jsonl','raw/coverage_check_v2.json','raw/coverage_check_v3.json'].map(info),acceptance:'All versions author-side only. V3 was freshly executed; no earlier output inherits its corrected enclosure.'};
fs.writeFileSync(base+'evidence/REPAIR_DIFF.json',JSON.stringify(result,null,2)+'\n');console.log(JSON.stringify(result.versions.map(v=>({before:v.before,after:v.after,edits:v.line_edits.length}))));
