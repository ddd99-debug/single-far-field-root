const fs=require('fs'),path=require('path'),crypto=require('crypto');
const root=__dirname;
const read=p=>fs.readFileSync(path.join(root,p),'utf8').replace(/^\uFEFF/,'');
const lines=read('certificate_scan01.jsonl').trim().split(/\r?\n/).map(JSON.parse);
const cfg=lines.shift(),sum=lines.pop();
if(lines.length!==699||cfg.start!==100||cfg.stop!==799||sum.failed.length||!sum.finished)throw Error('scan incomplete');
for(let k=0;k<699;k++){const r=lines[k];if(r.j!==k+100||!r.axes.every(x=>x.ok))throw Error('coverage failure');}
const collar=read('outer_collar_certificate01.json').trim().split(/\r?\n/).map(JSON.parse);
if(!collar[1].every(x=>x.ok))throw Error('collar not passed');
const points=read('inner_point_certificate02.jsonl').trim().split(/\r?\n/).map(JSON.parse);
if(points.length!==3||points.slice(1).some(p=>!p.axes.every(x=>x.nonzero&&x.phase_negative)))throw Error('point certificates incomplete');
fs.writeFileSync(path.join(root,'OUTPUT_CHECK.json'),JSON.stringify({checked_at_utc:new Date().toISOString(),scan_cells:699,passed_per_axis:sum.count,exact_coverage:'[5,799/20] plus nonzero quotient on[799/20,40]',field_exclusion:'[5,40)',point_radii:['1','1/2'],all_owned_computations_finished:true,verification_limit:'output integrity check only; independent mathematical/code audit not performed'},null,2)+'\n');
const hash=p=>{const b=fs.readFileSync(path.join(root,p));return {path:p,bytes:b.length,sha256:crypto.createHash('sha256').update(b).digest('hex')};};
const names=['CERTIFICATE_STATEMENT.md','DERIVATIONS.md','RESULT.md','REPORT.md','ENDPOINT_ATTACK.md','interval.cjs','axis_certificate.cjs','certificate_scan.cjs','outer_collar_certificate.cjs','certificate_scan01.jsonl','outer_collar_certificate01.json','inner_point_certificate.cjs','inner_point_certificate02.jsonl','radiation_difference.cjs','radiation_difference01.jsonl'];
fs.writeFileSync(path.join(root,'BINDING.json'),JSON.stringify({bound_at_utc:new Date().toISOString(),identity:'AUTHOR_A source-specific result; no inherited or independent acceptance',object:'actual K40 axes, finite interval[5,40); full seed not decided',files:names.map(hash)},null,2)+'\n');
function walk(d,p=''){return fs.readdirSync(d,{withFileTypes:true}).flatMap(e=>e.isDirectory()?walk(path.join(d,e.name),p+e.name+'/'):[p+e.name]);}
const files=walk(root).filter(p=>p!=='CHECKSUMS.sha256').sort();
fs.writeFileSync(path.join(root,'CHECKSUMS.sha256'),files.map(p=>hash(p).sha256+'  '+p).join('\n')+'\n');
console.log(JSON.stringify({files_hashed:files.length,coverage_checked:true,binding:'BINDING.json',checksums:'CHECKSUMS.sha256'}));
