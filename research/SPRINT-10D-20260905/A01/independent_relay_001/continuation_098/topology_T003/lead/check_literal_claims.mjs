import fs from 'node:fs';import crypto from 'node:crypto';
const root='results/c018_topology/T003',packet=root+'/submission01_equator';
const bytes=Buffer.concat([1,2].map(i=>fs.readFileSync(packet+`/certificates/equator_certificate_v3.part00${i}.txt`)));
const rows=bytes.toString('utf8').trim().split(/\r?\n/).map(JSON.parse),S=10n**100n;
function p(x){let sign=1n;if(x.startsWith('-')){sign=-1n;x=x.slice(1);}const [a,b]=x.split('.');if(b.length!==100)throw Error('unexpected precision');return sign*(BigInt(a)*S+BigInt(b));}
const row=name=>rows.find(r=>r.check===name), tests=[];
function check(name,condition){tests.push({name,pass:condition});if(!condition)throw Error(name);}
const y=row('y40 negative').interval,z=row('y41 less than y40').interval,j=row('j40 positive').interval;
check('literal y40 rational enclosure',p(y[0])>-51n*S/1000n&&p(y[1])<-50n*S/1000n);
check('literal y41-y40 rational enclosure',p(z[0])>-14n*S/1000n&&p(z[1])<-13n*S/1000n);
check('literal j40 rational enclosure',p(j[0])>22n*S/1000n&&p(j[1])<23n*S/1000n);
check('B(1/10)<-10^59',p(row('small endpoint upper bound negative').scaled_upper[1])<-(10n**59n)*S);
check('outer derivative lower >684/1000',p(row('outer endpoint derivative positive').derivative_lower[0])>684n*S/1000n);
const cells=rows.filter(r=>r.cell);check('all1221 cell upper bounds <-1/10000',cells.length===1221&&cells.every(r=>p(r.upper)<-S/10000n));
const proof=fs.readFileSync(packet+'/PROOF.md','utf8'),statement=fs.readFileSync(packet+'/STATEMENT.md','utf8');
for(const file of ['equator_certificate.cjs','check_coverage.cjs'])check('complete code inline: '+file,proof.includes(fs.readFileSync(packet+'/code/'+file,'utf8')));
check('literal external statement embedded in proof',proof.includes(statement));
const result={checked_utc:new Date().toISOString(),purpose:'literal numeric and input-completeness check only, no proof acceptance',certificate_sha256:crypto.createHash('sha256').update(bytes).digest('hex'),tests};
fs.writeFileSync(root+'/lead/replay01/LITERAL_CLAIM_CHECK.json',JSON.stringify(result,null,2)+'\n',{flag:'wx'});console.log(JSON.stringify(result,null,2));
