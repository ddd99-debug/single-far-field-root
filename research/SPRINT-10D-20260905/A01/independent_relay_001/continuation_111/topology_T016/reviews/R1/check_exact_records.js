'use strict';
// Independent record arithmetic only. No scattering solve, parameter scan,
// imported executable, old certificate replay, or modification of packet.
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const R=__dirname,P=path.resolve(R,'../../packet001'),D=path.join(R,'reproduction001');
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
const json=p=>JSON.parse(fs.readFileSync(p,'utf8'));
const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b];}return a;};
function q(n,d=1n){if(d<0n){n=-n;d=-d;}const g=gcd(n,d);return[n/g,d/g];}
function dec(s){let [v,e='0']=String(s).toLowerCase().split('e'),neg=v[0]==='-';if(neg)v=v.slice(1);let [a,b='']=v.split('.');let n=BigInt(a+b)*(neg?-1n:1n),p=BigInt(e)-BigInt(b.length);return p>=0n?q(n*10n**p):q(n,10n**(-p));}
const add=(a,b)=>q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>q(a[0]*b[0],a[1]*b[1]);
const cmp=(a,b)=>{const d=a[0]*b[1]-b[0]*a[1];return d<0n?-1:d>0n?1:0;};
const abs=a=>a[0]<0n?neg(a):a,max=(a,b)=>cmp(a,b)>0?a:b,min=(a,b)=>cmp(a,b)<0?a:b;
const I=x=>x.map(dec),iadd=(a,b)=>[add(a[0],b[0]),add(a[1],b[1])],isub=(a,b)=>[sub(a[0],b[1]),sub(a[1],b[0])];
function imul(a,b){const p=[mul(a[0],b[0]),mul(a[0],b[1]),mul(a[1],b[0]),mul(a[1],b[1])];return[p.reduce(min),p.reduce(max)];}
const mag=a=>max(abs(a[0]),abs(a[1])),contains=(outer,inner)=>cmp(outer[0],inner[0])<=0&&cmp(outer[1],inner[1])>=0;
const checks=[];function check(name,ok,details){checks.push({name,ok,...(details?{details}:{})});if(!ok)throw Error(name);}
const bindings=json(path.join(P,'SOURCE_BINDINGS.json'));
for(const b of bindings){const bytes=fs.readFileSync(path.join(P,b.copy));check('binding '+b.copy,hash(bytes)===b.sha256&&bytes.length===b.bytes);if(b.original_sha256){const s=bytes.toString('utf8');check('unique path replacement '+b.copy,s.split(b.to).length===2);check('reverse original hash '+b.copy,hash(Buffer.from(s.replace(b.to,b.from)))===b.original_sha256);}}
for(const n of ['trial_core_002.js','recurrence_trial_002.js','determinant_derivative_001.js','C095_CERT.json'])check('copied source '+n,fs.readFileSync(path.join(P,'code',n)).equals(fs.readFileSync(path.join(D,n))));
for(const n of ['RECURRENCE_TRIAL_002','DETERMINANT_DERIVATIVE_001'])check('byte-exact output '+n,fs.readFileSync(path.join(P,'outputs',n+'.txt')).equals(fs.readFileSync(path.join(D,n+'.json'))));
const N=json(path.join(P,'outputs/RECURRENCE_TRIAL_002.txt')),F=json(path.join(P,'outputs/DETERMINANT_DERIVATIVE_001.txt')),C=json(path.join(P,'dependencies/C095_CERT.json'));
let intervalCount=0;
function visit(x){if(Array.isArray(x)){if(x.length===2&&x.every(y=>typeof y==='string'&&/^[-+]?\d/.test(y))){const y=I(x);check('ordered interval '+(++intervalCount),cmp(y[0],y[1])<=0);}else x.forEach(visit);}else if(x&&typeof x==='object')Object.values(x).forEach(visit);}
visit(N);visit(F);visit(C);
const df=n=>{let a=1n;for(let k=n;k>0n;k-=2n)a*=k;return a;},g35=q(20000n*70n**35n,df(69n));
check('G35 integer bounds',cmp(g35,dec('22456333896693347004'))>0&&cmp(g35,dec('22456333896693347005'))<0);
check('K derivative resolvent bound 407',cmp(q(289000n,711n),dec('407'))<0);
check('complete inverse bound 8',cmp(q(5623n,711n),dec('8'))<0);
for(let k=0;k<N.runs.length;k++){
 const r=N.runs[k],res=r.inner_residual.concat(r.outer_residual);
 check('N run '+k+' support41',r.inner_residual.length===32&&r.outer_residual.length===9);
 const norm=res.map(x=>mag(I(x))).reduce(add,q(0n));check('N run '+k+' exact l1',cmp(norm,I(r.dual_l1_upper)[0])===0&&cmp(norm,I(r.dual_l1_upper)[1])===0);
 check('N run '+k+' center plus defect',contains(I(r.N_enclosure),iadd(I(r.center),[neg(I(r.error)[1]),I(r.error)[1]])));
 check('N run '+k+' pivots exclude0',r.pivots.length===12&&r.pivots.every(x=>cmp(I(x)[0],q(0n))>0||cmp(I(x)[1],q(0n))<0));
 check('N run '+k+' N>108',cmp(I(r.N_enclosure)[0],dec('108'))>0);
}
for(let r=0;r<2;r++){
 const a=F.adjoints[r];check('F row '+r+' support41',a.residual.length===41);
 for(const [key,nkey] of [['value','norm'],['derivative','derivative_norm']]){const n=a.residual.map(x=>mag(I(x[key]))).reduce(add,q(0n));check('F row '+r+' exact '+nkey,cmp(n,I(a[nkey])[0])===0&&cmp(n,I(a[nkey])[1])===0);}
 check('F row '+r+' pivots exclude0',a.pivots.length===12&&a.pivots.every(x=>cmp(I(x)[0],q(0n))>0||cmp(I(x)[1],q(0n))<0));
}
for(let ph=0;ph<2;ph++){
 const s=F.sourceNorm[ph];check('V tail '+ph,cmp(I(s.vn)[1],g35)>0);check('Vprime tail '+ph,cmp(I(s.vpn)[1],mul(dec('3'),g35))>0);
 check('h norm '+ph,contains(I(s.hn),imul(I(s.vn),I(['8','8']))));
 check('hprime norm '+ph,contains(I(s.hpn),iadd(imul(I(s.vpn),I(['8','8'])),imul(I(s.hn),I(['407','407'])))));
}
for(const d of F.details){const a=F.adjoints[d.row-1],s=F.sourceNorm[d.phase];
 check('E '+d.row+','+d.phase,contains(I(d.error),imul(I(a.norm),I(s.hn))));
 check('Eprime '+d.row+','+d.phase,contains(I(d.derivative_error),iadd(imul(I(a.derivative_norm),I(s.hn)),imul(I(a.norm),I(s.hpn)))));
 check('actual C '+d.row+','+d.phase,contains(I(d.actual_C),iadd(I(d.approx),[neg(I(d.error)[1]),I(d.error)[1]])));
 check('actual Cprime '+d.row+','+d.phase,contains(I(d.actual_Cprime),iadd(I(d.approx_derivative),[neg(I(d.derivative_error)[1]),I(d.derivative_error)[1]])));
 check('entry bounds '+d.row+','+d.phase,cmp(mag(I(d.actual_C)),dec('1000'))<0&&cmp(mag(I(d.actual_Cprime)),dec('60000'))<0);
}
function pe(i,j,first){const a=F.details[i],b=F.details[j],ea=I(first?a.derivative_error:a.error)[1],eb=I(first?b.error:b.derivative_error)[1],va=mag(I(first?a.approx_derivative:a.approx)),vb=mag(I(first?b.approx:b.approx_derivative));return add(add(mul(ea,vb),mul(eb,va)),mul(ea,eb));}
const perr=[pe(0,3,true),pe(0,3,false),pe(1,2,true),pe(1,2,false)].reduce(add,q(0n));
check('all4 product errors upper',cmp(I(F.Fprime_error)[1],perr)>=0);
check('full derivative enclosure',contains(I(F.Fprime_enclosure),iadd(I(F.Fprime_approx),[neg(I(F.Fprime_error)[1]),I(F.Fprime_error)[1]])));
check('Fprime lower',cmp(I(F.Fprime_enclosure)[0],dec('-14655747'))>0);
check('Fprime upper',cmp(I(F.Fprime_enclosure)[1],dec('-4876522'))<0);
for(const c of C.endpoint_certificates){const a=c.compatibility_matrix.map(r=>r.map(I)),det=isub(imul(a[0][0],a[1][1]),imul(a[0][1],a[1][0]));check('old full determinant algebra '+c.u,contains(I(c.determinant),det));if(c.u==='.08')check('left endpoint',cmp(I(c.determinant)[0],dec('53365'))>0);if(c.u==='.09')check('right endpoint',cmp(I(c.determinant)[1],dec('-41181'))<0);}
const files=fs.readdirSync(D).filter(n=>/\.(js|json)$/.test(n)).map(n=>({path:'reproduction001/'+n,sha256:hash(fs.readFileSync(path.join(D,n)))}));
fs.writeFileSync(path.join(R,'EXACT_RECORD_CHECKS.json'),JSON.stringify({scope:'Only exact algebra on supplied/reproduced records; no fresh old solve or physical theorem inferred from hash equality.',checks,intervalCount,reproduction:files},null,2)+'\n',{flag:'wx'});
console.log(JSON.stringify({checks:checks.length,intervalCount,all_passed:checks.every(x=>x.ok),reproduction:files},null,2));
