'use strict';
const m=require('./joint_mfs'),fs=require('fs'),path=require('path'),crypto=require('crypto');
const obj=JSON.parse(fs.readFileSync(path.join(m.root,'logs/optimization_v1.json'))),hist=obj.result.history.filter(x=>x.z),end=obj.result.z;
let tv=Array(9).fill(0);for(let i=1;i<hist.length;i++)for(let j=0;j<9;j++)tv[j]+=Math.abs(hist[i].z[j]-hist[i-1].z[j]);
const innerC0Bound=2.05*tv[0]+6*(tv[1]+tv[2]+tv[3]),outerC0Bound=innerC0Bound+tv.slice(4).reduce((a,b)=>a+b,0);
let evidence={utc:m.stamp(),status:'UNCERTIFIED numerical data; exact box bounds justified separately',totalVariations:tv,innerC0PathBound:innerC0Bound,outerC0PathBound:outerC0Bound,euclideanBoxGapBound:2.3/Math.sqrt(1+29.7**2/(.825*3.125)),scaledPathLength:hist.reduce((s,r)=>s+(r.scaledStep||0),0),end,faceIndices:end.map((x,j)=>x===m.lower[j]||x===m.upper[j]?j:null).filter(x=>x!==null),frozenApproximateFields:[]};
for(let z of [m.start,end]){const cfg={ns:80,nc:200,nphi:192,nr:401,ncheck:1001,alpha:.75},sol=m.solve(z,cfg);evidence.frozenApproximateFields.push({z,cfg,sources:sol.sources,coefficients:Array.from(sol.c),diagRatio:sol.diagRatio,coefficientNorm:sol.coefficientNorm});}
fs.writeFileSync(path.join(m.root,'logs/frozen_fields_and_cost_v1.json'),JSON.stringify(evidence,null,2));
console.log(JSON.stringify({...evidence,frozenApproximateFields:'saved full source coordinates and complex coefficients'},null,2));
const base=path.resolve(m.root,'../../../../../..');
const reads=[
 ['data/c018_topology/T004.md','entire'],['data/c018_topology/T004.refs/USER_TASK.md','entire'],['BOUNDARY_C099.json','entire'],['INPUT_MANIFEST_C099.json','output partially truncated; source navigation only'],
 ['.agents/skills/direct-proving/SKILL.md','entire'],['.agents/skills/construct-counterexamples/SKILL.md','entire'],['.agents/skills/search-math-results/SKILL.md','entire'],
 ...['REAL_CONTROL_COMPATIBILITY.md','GEOMETRY_AND_EQUATIONS.md','ATTEMPTS_AND_FAILURES.md','STATEMENT.md','PROOF.md','CENTERED_SPHERE_SEED_TEST.md','DEPENDENCY_SCOPE.md'].map(n=>['inputs/c099/continuation_097/topology_T002/authors/A/round2/'+n,'entire; proof split in two reads after initial truncation']),
 ['inputs/c099/continuation_069/phase063/SUBMITTED_STATEMENT_REQ2.md','entire'],['inputs/c099/continuation_069/phase063/SUBMITTED_PROOF_REQ2.md','initial batched output truncated; only returned fragments read; not carrying'],
 ['inputs/c099/continuation_090/phase084/SUBMITTED_STATEMENT_REQ1.md','entire; not carrying'],
 ['INPUT_INCREMENT_C099_001_MATH004.json','entire'],['inputs/c099/research/MATH-004-OPEN18_2-CO1-FIRST-EXIT/MASTER_DERIVATION.md','entire'],['inputs/c099/research/MATH-004-OPEN18_2-CO1-FIRST-EXIT/PREN2_MEMBERSHIP_AUDIT.md','entire'],
 ['results/c018_topology/T004/lead/CURRENT_AND_RELATIVE_FLUX.md','entire'],
 ['results/c018_topology/T004/authors/A/downloads/1608.01035.txt','lines1-85,170-299, indexed occurrences; exact setup/BIE definitions and source representation'],
 ['results/c018_topology/T004/authors/A/downloads/Fairweather_Karageorghis_Martin_2003.txt','sections1 and3, conditioning cautions; selected line ranges40-135,410-559; one combined output truncated'],
 ['results/c018_topology/T004/authors/A/downloads/Spence_2014.txt','selected sections1.2,3.1,4.3 and proof5; output partly truncated; no estimate imported as a numerical certificate']
];
let lines=reads.map(([name,scope])=>{let f=path.join(base,name);if(!f.startsWith(base+path.sep))throw Error('workspace');let b=fs.readFileSync(f);return {logged_utc:m.stamp(),role:'A',path:name,bytes:b.length,sha256:crypto.createHash('sha256').update(b).digest('hex'),read_scope:scope,hash_note:'hash of complete file; does not mean unread portions were read'};});
fs.writeFileSync(path.join(m.root,'READ_LOG.jsonl'),lines.map(x=>JSON.stringify(x)).join('\n')+'\n');
