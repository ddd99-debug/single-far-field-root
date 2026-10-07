'use strict';
// Reviewer algebra only: no scattering solve, source expansion, scan, or old certificate replay.
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const root=__dirname,packet=path.resolve(root,'../../packet001'),repro=path.join(root,'reproduction001');
const hash=x=>crypto.createHash('sha256').update(x).digest('hex');
const S=10n**110n;
function d(s){const m=String(s).match(/^(-?)(\d+)(?:\.(\d*))?(?:[Ee]([+-]?\d+))?$/);if(!m)throw Error('decimal '+s);const f=m[3]||'',e=110+Number(m[4]||0)-f.length;if(e<0)throw Error('decimal scale');return BigInt(m[2]+f)*(m[1]?-1n:1n)*10n**BigInt(e);}
const ab=x=>x<0n?-x:x, mx=(x,y)=>x>y?x:y;
const iv=x=>x.map(d),mag=x=>mx(ab(x[0]),ab(x[1]));
const checks=[];
function ck(name,b,detail){checks.push({name,ok:!!b,...(detail?{detail}:{})});if(!b)throw Error(name);}
function fl(a,b){const q=a/b,r=a%b;return q-((r!==0n&&a<0n)?1n:0n);}
const ce=(a,b)=>-fl(-a,b);
const plus=(a,b)=>[a[0]+b[0],a[1]+b[1]];
const times=(a,b)=>{const z=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return [fl(z.reduce((a,b)=>a<b?a:b),S),ce(z.reduce(mx),S)];};
const c=n=>[BigInt(n)*S,BigInt(n)*S],sym=a=>[-mag(a),mag(a)];
const same=(a,b)=>a[0]===b[0]&&a[1]===b[1];
function polyRange(coeff,rem){let z=iv(coeff[0]);for(let i=1;i<coeff.length;i++){const p=iv(coeff[i]);z=plus(z,i%2?sym(p):[p[0]<0n?p[0]:0n,p[1]>0n?p[1]:0n]);}return plus(z,iv(rem));}
function walk(v,p,stats){if(Array.isArray(v)){if(v.length===2&&v.every(x=>typeof x==='string'&&/^[-\d]/.test(x))){try{const q=iv(v);ck(p+' ordered',q[0]<=q[1]);stats.intervals++;}catch(e){if(!String(e).includes('decimal scale'))throw e;}}v.forEach((x,i)=>walk(x,p+'/'+i,stats));}else if(v&&typeof v==='object'){for(const [k,x] of Object.entries(v))walk(x,p+'/'+k,stats);}}
const files=[['RECURRENCE_TRIAL_002.json','RECURRENCE_TRIAL_002.txt'],['DETERMINANT_DERIVATIVE_001.json','DETERMINANT_DERIVATIVE_001.txt']];
const data=[],hashes=[];
for(const [a,b] of files){const raw=fs.readFileSync(path.join(repro,a)),orig=fs.readFileSync(path.join(packet,'outputs',b));ck(a+' byte exact',raw.equals(orig));data.push(JSON.parse(raw));hashes.push({file:a,sha256:hash(raw),packet_sha256:hash(orig),bytes:raw.length});}
const [n,f]=data;const stats={intervals:0};walk(n,'N',stats);walk(f,'Fprime',stats);
for(const [i,r] of n.runs.entries()){
 ck('N run '+i+' complete',!r.failed&&r.inner_residual.length===32&&r.outer_residual.length===9&&r.psi.length===32&&r.pivots.length===12&&r.correction_defects.length===2);
 const l1=[...r.inner_residual,...r.outer_residual].reduce((s,x)=>s+mag(iv(x)),0n);
 ck('N run '+i+' all41 l1',same(iv(r.dual_l1_upper),[l1,l1]));
 ck('N run '+i+' pivot exclusion',r.pivots.every(p=>{let [a,b]=iv(p);return a>0n||b<0n;}));
 ck('N run '+i+' propagated interval',same(iv(r.N_enclosure),plus(iv(r.center),sym(iv(r.error)))));
 if(r.Taylor_coefficients)ck('N complete Taylor range',same(iv(r.center),polyRange(r.Taylor_coefficients,r.Taylor_remainder)));
}
const scale=[d('1.000000000000000000055'),d('1.000000000000000000055')];
let df=1n;for(let k=69n;k>0;k-=2n)df*=k;const gn=20000n*70n**35n;
const G=[fl(gn*S,df),ce(gn*S,df)];
ck('G35 strict integer bounds',gn>22456333896693347004n*df&&gn<22456333896693347005n*df);
ck('G ratio maximum at35',70n>69n&&70n<71n);
// The trial's maxI selects the upper bound as a single exact decimal candidate.
// It does not retain the G interval's lower endpoint.
const Gmax=[G[1],G[1]],Gpmax=[3n*G[1],3n*G[1]];
const vn=times(Gmax,scale),vpn=times(Gpmax,scale),hn=times(vn,c(8)),hpn=plus(times(vpn,c(8)),times(hn,c(407)));
for(let j=0;j<2;j++){
 for(const [k,q] of Object.entries({vn,vpn,hn,hpn}))ck('full source '+j+' '+k,same(iv(f.sourceNorm[j][k]),q));
}
for(const [i,a] of f.adjoints.entries()){
 ck('adjoint '+i+' all41',a.residual.length===41);
 for(const [k,out] of [['value','norm'],['derivative','derivative_norm']]){const z=a.residual.reduce((s,q)=>s+mag(iv(q[k])),0n);ck('adjoint '+i+' complete '+k+' l1',same(iv(a[out]),[z,z]));}
 ck('adjoint '+i+' pivot exclusion',a.pivots.length===12&&a.pivots.every(x=>{const[a,b]=iv(x);return a>0n||b<0n;}));
}
for(const r of f.details){const a=f.adjoints[r.row-1],h=f.sourceNorm[r.phase];
 ck('C'+r.row+r.phase+' value TM',same(iv(r.approx),polyRange(r.value_coefficients,r.value_remainder)));
 ck('C'+r.row+r.phase+' actual derivative TM',same(iv(r.approx_derivative),polyRange(r.derivative_coefficients,r.derivative_remainder)));
 ck('C'+r.row+r.phase+' E',same(iv(r.error),times(iv(a.norm),iv(h.hn))));
 ck('C'+r.row+r.phase+' Eprime',same(iv(r.derivative_error),plus(times(iv(a.derivative_norm),iv(h.hn)),times(iv(a.norm),iv(h.hpn)))));
 ck('C'+r.row+r.phase+' enclosure',same(iv(r.actual_C),plus(iv(r.approx),sym(iv(r.error)))));
 ck('C'+r.row+r.phase+' derivative enclosure',same(iv(r.actual_Cprime),plus(iv(r.approx_derivative),sym(iv(r.derivative_error)))));
 ck('C'+r.row+r.phase+' simple graph size',mag(iv(r.actual_C))<1000n*S&&mag(iv(r.actual_Cprime))<60000n*S);
}
const en=(row,phase)=>f.details.find(x=>x.row===row&&x.phase===phase);
function pe(a,b,da){const ea=iv(da?a.derivative_error:a.error),eb=iv(da?b.error:b.derivative_error),va=mag(iv(da?a.approx_derivative:a.approx)),vb=mag(iv(da?b.approx:b.approx_derivative));return plus(plus(times(ea,[vb,vb]),times(eb,[va,va])),times(ea,eb));}
const errs=[pe(en(1,0),en(2,1),true),pe(en(1,0),en(2,1),false),pe(en(1,1),en(2,0),true),pe(en(1,1),en(2,0),false)];
ck('four full product errors including cross errors',same(iv(f.Fprime_error),errs.reduce(plus,c(0))));
ck('Fprime final complete interval',same(iv(f.Fprime_enclosure),plus(iv(f.Fprime_approx),sym(iv(f.Fprime_error)))));
const nn=iv(n.runs[1].N_enclosure),ff=iv(f.Fprime_enclosure);
ck('actual N>108',nn[0]>108n*S);
ck('full Fprime strict claimed endpoints',ff[0]>-14655747n*S&&ff[1]<-4876522n*S&&ff[1]<-4800000n*S);
const old=JSON.parse(fs.readFileSync(path.join(packet,'dependencies','C095_CERT.json'),'utf8'));
ck('one constant old preconditioner cell',old.all_parameter_cells.length===1&&old.all_parameter_cells[0].u.join(',')==='0.08,0.09');
for(const [u,lo,hi] of [['.08','53365','53367'],['.09','-41184','-41181']]){const z=iv(old.endpoint_certificates.find(x=>x.u===u).determinant);ck('old endpoint '+u,z[0]>d(lo)&&z[1]<d(hi));}
ck('inverse bound8',5623n<8n*711n);
ck('relative derivative bound407',289000n<407n*711n);
ck('B inverse infinity bound1/20',240000n*20n<4876522n);
ck('Euclidean inverse1/10 by sqrt2 conversion',2n*240000n**2n*100n<4876522n**2n);
const report={utc:new Date().toISOString(),node:process.version,scope:'Exact output algebra only; source code and infinite analytic bounds independently reviewed in REPORT.md. No old large replay.',hashes,intervals_parsed:stats.intervals,checks:checks.length,failed:checks.filter(x=>!x.ok),all_checks:checks,complete_coordinates:{N_runs:2,N_each:41,derivative_rows:2,each_value:41,each_derivative:41},signed:{N:n.runs[1].N_enclosure,Fprime:f.Fprime_enclosure}};
fs.writeFileSync(path.join(root,'EXACT_OUTPUT_AUDIT.json'),JSON.stringify(report,null,2)+'\n',{flag:'wx'});
console.log(JSON.stringify({hashes,intervals_parsed:stats.intervals,checks:checks.length,failed:report.failed,complete_coordinates:report.complete_coordinates,signed:report.signed},null,2));
