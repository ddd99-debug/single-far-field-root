'use strict';
// Packaging only. No mathematical calculation, original-file writes or network.
const fs=require('fs'),p=require('path'),crypto=require('crypto');
const root=process.cwd(),stage=p.join(root,'results/c018_topology/T016'),out=p.join(stage,'packet001');
if(fs.existsSync(out))throw Error('immutable packet already exists');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const source=s=>p.join(root,s),bindings=[];
function write(rel,b){const q=p.join(out,rel);fs.mkdirSync(p.dirname(q),{recursive:true});fs.writeFileSync(q,b,{flag:'wx'});}
function copy(src,dst){const b=fs.readFileSync(source(src));write(dst,b);bindings.push({source:src,copy:dst,sha256:sha(b),bytes:b.length,kind:'byte_exact'});}
const S='results/c018_topology/T016/';
copy(S+'lead/PACKET_STATEMENT_DRAFT.md','STATEMENT.md');
copy(S+'lead/PACKET_PROOF_DRAFT.md','PROOF.md');
copy(S+'lead/COLLAR_LEMMA_FINAL.md','COLLAR_LEMMA.md');
const old='inputs/c111/C110/topology_T015/review_packet002/dependencies/';
for(const name of ['C095_central.tex','C095_analytic_foundations.tex','C095_infinite_inverse.tex','C095_certificate.tex','C095_seed_interval.py','C095_CERT.json','C105_B_SEED.md'])copy(old+name,'dependencies/'+name);
copy('inputs/c108/C105/PROOF.md','dependencies/C105_PROOF.md');
copy('inputs/c111/C110/topology_T015/review_packet002/math/CENTER_FRAME_MATH_REPAIR_007.md','dependencies/CENTER_FRAME_MATH_REPAIR_007.md');
for(const [src,dst,from,to] of [
 [S+'authors/A/trial_core_002.js','code/trial_core_002.js',"const CERTPATH=path.join(ROOT,'inputs/c111/C110/topology_T015/review_packet002/dependencies/C095_CERT.json');","const CERTPATH=path.join(__dirname,'C095_CERT.json');"],
 [S+'lead/derivative002/determinant_derivative_001.js','code/determinant_derivative_001.js',"require('../reproduction001/trial_core_002.js')","require('./trial_core_002.js')"]]){
 const original=fs.readFileSync(source(src)),t=original.toString('utf8');if(t.split(from).length!==2)throw Error('path replacement not unique');const changed=Buffer.from(t.replace(from,to));write(dst,changed);bindings.push({source:src,copy:dst,original_sha256:sha(original),sha256:sha(changed),bytes:changed.length,kind:'single_path_only_replacement',from,to});
}
copy(S+'authors/A/recurrence_trial_002.js','code/recurrence_trial_002.js');
copy(old+'C095_CERT.json','code/C095_CERT.json');
copy(S+'authors/A/RECURRENCE_TRIAL_002.json','outputs/RECURRENCE_TRIAL_002.txt');
copy(S+'lead/derivative002/DETERMINANT_DERIVATIVE_001.json','outputs/DETERMINANT_DERIVATIVE_001.txt');
write('SOURCE_BINDINGS.json',JSON.stringify(bindings,null,2)+'\n');
write('DEPENDENCIES.md',`# Exact carrying scope\n\nNo verdict is a premise. dependencies/C095_infinite_inverse.tex and C095_certificate.tex, with exact C095_seed_interval.py/CERT.json, supply seed definitions, all-degree radial/bidirectional tails, full bounded inverse and endpoint signs. C105_B_SEED sections2--5 derive fixed-Dstar normalization, whole V' tail and analytic seed resolvent. The new code and outputs prove the signed pairing and strict derivative. C095_central and analytic_foundations supply the complete local section's spaces and physical construction; C105_PROOF Parts I--V and IX supply actual common-parameter analyticity, physical recovery and factorization. We do not use its BM curve-selection section to obtain a new branch; the present simple-root theorem gives the graph. CENTER_FRAME_MATH_REPAIR_007 controls centering; no C109 erroneous centered x3-z row is imported. COLLAR_LEMMA proves the separate positive-width Gamma step.\n\nAll dependencies are supplied in full exact source bytes. Some old proof sources contain historical labels or discussion of old evidence: record exposure, and use only proof/data. No author audit, peer report or service verdict is included as a premise. No public full-paper corpus is in this packet. Its boundary is OLD SECTION and SECTION-generated residuals, not arbitrary shape control or original-p completion.\n`);
write('REPRODUCTION.md',`# Safe exact reproduction\n\nNever execute the frozen packet's code directory in place. Copy its four code/input files into a NEW empty directory under your own current-stage reproduction area. Bind the copied source SHA256 to SOURCE_BINDINGS.json. With the existing Node runtime run node recurrence_trial_002.js and node determinant_derivative_001.js in that NEW directory. The former writes beside its source; the latter uses wx and rejects overwrite. No installation, network, old inverse replay, scan or additional trial is necessary. Compare output JSON bytes with the byte-exact .txt aliases in outputs/. The original author/lead code and output remain unchanged outside this packet; SOURCE_BINDINGS records the two path-only substitutions. Mathematical outputs, not raw model logs, are aliased.\n\nExpected N-output SHA256 c339002d14754b02b2c878c070ed2180c48c1f3d0668b7e752822f8996025f7e; Fprime-output SHA256 1562013fedc701a8e212aa0338632767f0ef0b55cb03f2e92f50bce0acc9941d. Arithmetic validity, full tails and physical arguments must be read; reproducing bytes alone is not independent mathematical validation.\n`);
function files(d){return fs.readdirSync(d,{withFileTypes:true}).flatMap(x=>x.isDirectory()?files(p.join(d,x.name)):[p.join(d,x.name)]);}
const all=files(out).sort();write('CHECKSUMS.sha256',all.map(q=>sha(fs.readFileSync(q))+'  '+p.relative(out,q).split(p.sep).join('/')).join('\n')+'\n');
console.log(JSON.stringify({packet:out,files:all.length,statement_sha256:sha(fs.readFileSync(p.join(out,'STATEMENT.md'))),proof_sha256:sha(fs.readFileSync(p.join(out,'PROOF.md'))),checksums_sha256:sha(fs.readFileSync(p.join(out,'CHECKSUMS.sha256')))},null,2));
