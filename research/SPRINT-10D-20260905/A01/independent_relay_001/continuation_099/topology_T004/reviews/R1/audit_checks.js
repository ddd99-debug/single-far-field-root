'use strict';
// Independent finite arithmetic/readback only. No MFS solver is loaded or run.
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const root=__dirname,packet=path.resolve(root,'../../review_packet01');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
function read(p,selection){let b=fs.readFileSync(path.join(packet,p));fs.appendFileSync(path.join(root,'read_events.jsonl'),JSON.stringify({utc:new Date().toISOString(),path:p,sha256:sha(b),bytes:b.length,mode:'structured JSON audit',selection})+'\n');return {raw:b.toString('utf8'),data:JSON.parse(b)};}
const opt=read('authors/A/logs/optimization_v1.json','all history geometry rows and numeric-token roundtrip; solver values not certified');
const geom=read('authors/A/logs/exact_geometry_cost_v1.json','all exact geometry fields');
const joint=read('authors/A/logs/joint_second_phase_v1.json','configuration, scalar summaries, all trial geometry summaries; independent norm of stored actualResidual arrays');
const flux=read('authors/A/logs/flux_v1.json','complete numerical diagnostic record only');
const zTokens=[...opt.raw.matchAll(/"z"\s*:\s*\[([^\]]*)\]/g)].map(m=>m[1].split(',').map(s=>s.trim()));
const canonical=zTokens.every(r=>r.every(s=>String(Number(s))===s));
const rows=opt.data.result.history.filter(r=>r.z).map(r=>r.z);
const low=['3','.25','-.25','-.15','3.3','-.25','-.25','-.25','-.25'],high=['6','.65','.25','.15','4.5','.25','.25','.25','.25'];
const S=10n**24n;
function decimal(s){s=String(s);const neg=s[0]==='-';if(neg)s=s.slice(1);let [a,b='']=s.split('.');return (neg?-1n:1n)*(BigInt(a||'0')*S+BigInt(b.padEnd(24,'0')));}
const tv=rows[0].map(()=>0n);for(let i=1;i<rows.length;i++)rows[i].forEach((x,j)=>{const d=decimal(x)-decimal(rows[i-1][j]);tv[j]+=d<0n?-d:d;});
const inner=205n*tv[0]+600n*(tv[1]+tv[2]+tv[3]);const outer=inner+100n*tv.slice(4).reduce((a,b)=>a+b,0n);
const integerMargin=43642500n*625n-9n*2830938000n;
function stats(a){let s=0,m=0;for(let i=0;i<a.length;i+=2){const x=a[i]*a[i]+a[i+1]*a[i+1];s+=x;m=Math.max(m,x);}return {rms:Math.sqrt(s/(a.length/2)),max:Math.sqrt(m)};}
const qmin=Math.min(...joint.data.q.filter((_,i)=>i%2===0).map((x,i)=>Math.hypot(x,joint.data.q[2*i+1])));
const out={kind:'INDEPENDENT_ARITHMETIC_AND_UNCERTIFIED_DIAGNOSTIC_READBACK',manifest_sha256:'168ceeb95bfcbba7eeaa38c0b1a4ff7bb5ba2833149ecb10ed81d93a8b679c9f',
 geometry:{node_count:rows.length,all_z_tokens_canonical:canonical,all_nodes_in_box:rows.every(r=>r.every((x,j)=>decimal(low[j])<=decimal(x)&&decimal(x)<=decimal(high[j]))),first:rows[0],last:rows.at(-1),last_box_face_indices:rows.at(-1).flatMap((x,j)=>decimal(x)===decimal(low[j])||decimal(x)===decimal(high[j])?[j]:[]),inner_numerator:String(inner),outer_numerator:String(outer),denominator:String(100n*S),matches_author:inner.toString()===geom.data.innerPathCostNumerator&&outer.toString()===geom.data.outerPathCostNumerator,gap_cross_multiplication_positive_margin:String(integerMargin)},
 joint:{status:joint.data.status,cfg:joint.data.cfg,qmin_independent:qmin,qmin_recorded:joint.data.qminSampled,base:joint.data.base,direction:joint.data.innerParameterDirection,outerMax:joint.data.unscaledOuterNormalMax,predicted:joint.data.predictedFullJointResidual,trials:joint.data.trials.map(({actualResidual,...r})=>({...r,independent_stored_array_norm:actualResidual?stats(actualResidual):null}))},
 optical_diagnostic_uncertified:flux.data,
 contact_arithmetic:{beta_polynomial:['257','-960','896'],discriminant:960n*960n-4n*257n*896n,discriminant_between_squares:[22*22,23*23]},
 countertests:{smooth_division:'q=x^2+y^2, e=x: Im(conj(q)e)=0 and e(0)=0; e/q has no continuous extension',damping:'for fixed 0<tau<1 the conditional signed gap is (1-tau)*delta-tau*H*delta^2/2+O(delta^3)>0 for small delta',hidden_fluid:'at base r=R,t=0 both material inequalities hold strictly; hidden-facing opponent walls do not bound the filled-envelope comparison domain in own fluid'}};
const text=JSON.stringify(out,(_,x)=>typeof x==='bigint'?String(x):x,2)+'\n';fs.writeFileSync(path.join(root,'ARITHMETIC_CHECKS.json'),text);console.log(text);
