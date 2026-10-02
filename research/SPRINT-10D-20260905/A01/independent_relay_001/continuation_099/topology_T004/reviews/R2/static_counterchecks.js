'use strict';
// Bounded arithmetic and saved-log inspection. No field solver or optimizer is run.
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const out=__dirname,packet=path.resolve(out,'../../review_packet01');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
function read(rel,extent){const b=fs.readFileSync(path.join(packet,rel));fs.appendFileSync(path.join(out,'read_events.jsonl'),JSON.stringify({path:rel,sha256:sha(b),bytes:b.length,extent,utc:new Date().toISOString()})+'\n');return b.toString('utf8');}
const raw=read('authors/A/logs/optimization_v1.json','Parsed all 25 result.history geometry rows; checked lexical z decimals without floating arithmetic; inspected saved metadata and endpoints'),data=JSON.parse(raw);
const textRows=[...raw.matchAll(/"z"\s*:\s*\[([^\]]+)\]/g)].map(m=>m[1].split(',').map(x=>x.trim()));
const roundtrip=textRows.flat().filter(s=>String(Number(s))!==s);
const rawHistory=raw.slice(raw.indexOf('"history"'),raw.indexOf('"final"',raw.indexOf('"history"')));
const rows=[...rawHistory.matchAll(/"z"\s*:\s*\[([^\]]+)\]/g)].map(m=>m[1].split(',').map(x=>x.trim()));
const scale=10n**24n;
function dec(s){if(!/^-?\d+(\.\d+)?$/.test(s))throw Error('decimal input');let sign=s[0]==='-'?-1n:1n; if(sign<0n)s=s.slice(1);let [i,f='']=s.split('.');return sign*(BigInt(i)*scale+BigInt(f.padEnd(24,'0')));}
const rr=rows.map(r=>r.map(dec)),tv=Array(9).fill(0n);
for(let j=0;j<9;j++)for(let i=1;i<rr.length;i++){let x=rr[i][j]-rr[i-1][j];tv[j]+=x<0n?-x:x;}
const inner=205n*tv[0]+600n*(tv[1]+tv[2]+tv[3]),outer=inner+100n*tv.slice(4).reduce((a,b)=>a+b,0n);
const lower=['3','.25','-.25','-.15','3.3','-.25','-.25','-.25','-.25'].map(s=>dec(s.replace(/^(-?)\./,'$10.'))),upper=['6','.65','.25','.15','4.5','.25','.25','.25','.25'].map(s=>dec(s.replace(/^(-?)\./,'$10.')));
const joint=JSON.parse(read('authors/A/logs/joint_second_phase_v1.json','Parsed diagnostic status, source configuration, q minimum, base/predicted statistics and all trial summary fields; arrays read by parser but not numerically validated'));
const flux=JSON.parse(read('authors/A/logs/flux_v1.json','Full small JSON numerical diagnostic; no certification'));
const c=JSON.parse(read('authors/C/axial_attack/run_004_n144.json','Parsed parameters, status, fit/holdout maxima, sampled far-field norms, rank and QR ratio; no solver rerun'));
const exact={node_count:rows.length,node_count_matches:rows.length===data.result.history.filter(x=>x.z).length,lexical_decimal_roundtrip_mismatches:roundtrip,all_nodes_in_box:rr.every(r=>r.every((x,j)=>x>=lower[j]&&x<=upper[j])),total_variation_numerators:tv.map(String),denominator:String(100n*scale),inner_numerator:String(inner),outer_numerator:String(outer),gap_cross_product_margin:String(43642500n*625n-9n*2830938000n),axial_quadratic_discriminant:String(960n**2n-4n*257n*896n),axial_minimal_polynomial_residual_Qsqrt2:{rational_numerator:String(480n**2n+2n*8n**2n-960n*480n+896n*257n),sqrt2_numerator:String(2n*480n*8n-960n*8n)},character_J6_twice_first_two_terms:{numerator:54,denominator:1290240,equals_3_over_71680:54n*71680n===3n*1290240n},field_certification:false};
const summary={exact,A_joint:{status:joint.status,cfg:joint.cfg,qminSampled:joint.qminSampled,base:joint.base,innerParameterDirection:joint.innerParameterDirection,unscaledOuterNormalMax:joint.unscaledOuterNormalMax,predictedFullJointResidual:joint.predictedFullJointResidual,trials:joint.trials.map(({actualResidual,...r})=>r)},A_flux:flux,C_axial:{status:c.status,parameters:c.parameters,holdout_boundary_max:c.holdout_boundary_max,fit_boundary_max:c.fit_boundary_max,sampled_farfield_difference_rms:c.sampled_farfield_difference_rms,qr_diagonal_ratio:c.qr_diagonal_ratio}};
fs.writeFileSync(path.join(out,'STATIC_COUNTERCHECKS.json'),JSON.stringify(summary,null,2)+'\n');console.log(JSON.stringify(summary,null,2));
