const fs=require('fs'),path=require('path'),crypto=require('crypto');
const root=process.cwd(),stage=path.resolve(root,'results/c018_topology/T011');
const rel=p=>path.relative(root,p).split(path.sep).join('/');
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
const read=p=>fs.readFileSync(path.resolve(stage,p));
const source=[];
function get(p){const b=read(p);source.push({path:rel(path.resolve(stage,p)),bytes:b.length,sha256:hash(b)});return b.toString('utf8').replace(/\r\n/g,'\n');}
for(const role of ['A','B','C']){
 const c=JSON.parse(read('execution_evidence/AUTHOR_'+role+'_CLOSE.json'));
 if(!c.response||!c.response.previous_status||!Object.hasOwn(c.response.previous_status,'completed'))throw Error('No actual completed close for '+role);
}
const out=path.resolve(stage,'packet01');
if(fs.existsSync(out))throw Error('Immutable packet already exists');
const edits=[];
function replaceOne(s,oldText,newText,label){if(!s.includes(oldText))throw Error('Missing edit anchor '+label);edits.push({label,old_text:oldText,new_text:newText});return s.replace(oldText,newText);}
let a=get('authors/A/PROOF.md');
a=replaceOne(a,'# Complete author proof: aligned Gaussian-web finite-width exclusion','# Part A: aligned Gaussian-web finite-width exclusion','A title');
a=replaceOne(a,'Status: AUTHOR_RESEARCH. All statements below are candidate author mathematics pending exact independent review. No verifier label is a premise. The original CB/SC target is not claimed solved.','The mathematical scope is the specified Gaussian family. The original full CB/SC problem is not asserted solved.','A remove operational evidence label');
a=replaceOne(a,'C096 Component2 P3 supplies the unchanged outgoing-sphere background, reconstructed in Lemmas 3--4; no historical acceptance is used.','The outgoing-sphere background is derived in Lemma3 and used in Lemma4; no C096 theorem or historical acceptance is a premise.','A final dependency scope clarification');
let b=get('authors/B/TORUS_PROOF.md');
b=replaceOne(b,'# B full actual-response test for a native connected torus pair','# Part B: full actual-response test for a native connected torus pair','B title');
b=replaceOne(b,'AUTHOR_RESEARCH, not independently reviewed or service-verified. Terminal contribution remains NO_NEW_TERMINAL_BRIDGE. The confocal derivation is preserved separately as prior calibration identified by the lead, not as a new result.','The mathematical scope is the specified torus pair. The confocal calibration is not part of this statement or proof.','B remove operational evidence label');
b=replaceOne(b,'It is proved in CALIBRATION_CONFOCAL_PROOF_001.md Section7 by exterior uniqueness and is not special to spheroids.','Indeed -w is outgoing, solves Helmholtz on the complete exterior and has the required trace -w, so exterior uniqueness proves this identity. It is not special to spheroids.','B remove unseen calibration pointer');
b=replaceOne(b,'This statement remains AUTHOR_RESEARCH pending independent reconstruction; no terminal result is claimed.','No general CB/SC statement or exact same-data construction is claimed.','B final scope without operational verdict');
const statement=get('lead/JOINT_STATEMENT_DRAFT.md');
const dep=get('lead/PACKET_DEPENDENCY_SCOPE_DRAFT.md').replace('The submitted mathematical object, if frozen, is exactly','The mathematical object is exactly');
const tp=path.resolve(root,'inputs/c106/C095_v003/manuscript/appendices/torus_operator.tex');
const tb=fs.readFileSync(tp);source.push({path:rel(tp),bytes:tb.length,sha256:hash(tb)});
if(hash(tb)!=='86aefcd4b15e4bae957fe0d438740f36c02562945307febfdb8135f6a7ec5565')throw Error('Torus source hash mismatch');
const full='# Complete proof and carrying source corpus\n\n'+dep+'\n\n# Frozen internal torus source\n\nOnly the four blocks specified above are used. The remaining source text is contextual.\n\n```tex\n'+tb.toString('utf8')+'\n```\n\n'+a+'\n\n'+b+'\n\n# Joint conclusion\n\n'+statement+'\n\n## Proof of the joint statement\n\nPart A Lemmas1--6 and its final scaling prove assertion A, including finite-body topology and the full far-field gap. Part B Sections1--6 prove assertion B, including the complete finite-R trace estimate and topology. Their scope restrictions are retained separately; neither proof depends on the other assertion or on a historical verdict.\n';
fs.mkdirSync(out);fs.mkdirSync(path.join(out,'dependencies'));
const written=[];
function put(name,bytes){const p=path.join(out,name);fs.writeFileSync(p,bytes,{flag:'wx'});const buf=fs.readFileSync(p);written.push({path:name,bytes:buf.length,sha256:hash(buf)});}
put('STATEMENT.md',statement);put('PROOF_A.md',a);put('PROOF_B.md',b);put('DEPENDENCY_SCOPE.md',dep);put('dependencies/torus_operator.tex',tb);put('FULL_PROOF.md',full);
put('REVIEW_INPUT.md','# Exact review object\n\nRead STATEMENT.md and FULL_PROOF.md completely. The latter includes both full proofs, exact scope and the full internal torus source. Independently reconstruct both claims and their complete physical, operator, topology and source obligations. No prior verdict is provided. No numerical certificate is used. Do not read author status files, historical/current reviews, service records or a peer report before freezing your first report. Bind every file by SHA256 in your report. Record any accidental exposure. A diagnosed gap requires lead-authored repair and a new immutable packet; do not write a carrying repair and accept it yourself.\n');
const binding={packet:'packet01',created_utc:new Date().toISOString(),problem_id:'c018_topology/T011',source,transformations:[{label:'text EOL normalization',description:'Author/draft markdown normalized CRLF to LF; frozen torus dependency remains byte-exact.'},...edits],files:written,scope:'Two precise fixed-plane physical exclusions, not original CB/SC completion; no P1/H1 claimed.',reviewer_verdicts_in_packet:false,service_verdicts_in_packet:false,public_full_corpus_in_packet:false};
put('BINDING.json',JSON.stringify(binding,null,2)+'\n');
put('CHECKSUMS.sha256',written.map(x=>x.sha256+'  '+x.path).join('\n')+'\n');
console.log(JSON.stringify({packet:rel(out),files:written,source_count:source.length},null,2));
