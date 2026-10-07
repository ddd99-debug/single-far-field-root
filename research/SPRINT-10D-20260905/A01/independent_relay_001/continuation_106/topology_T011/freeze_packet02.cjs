const fs=require('fs'),path=require('path'),crypto=require('crypto');
const root=process.cwd(),stage=path.resolve(root,'results/c018_topology/T011');
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
const read=p=>fs.readFileSync(path.resolve(stage,p));
const text=p=>read(p).toString('utf8');
const p1=path.join(stage,'packet01'),out=path.join(stage,'packet02');
if(fs.existsSync(out))throw Error('packet02 already exists');
const old=JSON.parse(text('packet01/BINDING.json'));
for(const f of old.files)if(hash(read('packet01/'+f.path))!==f.sha256)throw Error('packet01 changed: '+f.path);
for(const r of ['R1','R2'])if(!fs.existsSync(path.join(stage,'reviews',r,'FIRST_REPORT.md')))throw Error('First report absent');
const notePaths=['data/c018_topology/T011.refs/ROOT_RESEARCH_NOTE003.md','data/c018_topology/T011.refs/ROOT_RESEARCH_NOTE003_SCOPE_ADDENDUM.md'];
const expected=['f01e0857b66e6565c399ec69daf06b192789957e377b7c2954af56c5a9e4ae6b','1f8b2660252c8365c3f51456e6a944800bd68b6096d31f3133d7091ca34f4538'];
const sources=notePaths.map((p,i)=>{const b=fs.readFileSync(path.resolve(root,p));if(hash(b)!==expected[i])throw Error('note hash');return {path:p,bytes:b.length,sha256:hash(b)};});
const draftPath='lead/COINCIDENT_RIM_RECONSTRUCTION_001.md',draft=read(draftPath);
sources.push({path:'results/c018_topology/T011/'+draftPath,bytes:draft.length,sha256:hash(draft)});
const edits=[];
function rep(s,from,to,label){if(!s.includes(from))throw Error('Missing '+label);edits.push({label,old_text:from,new_text:to});return s.replace(from,to);}
let c=draft.toString('utf8').replace(/\r\n/g,'\n');
c=rep(c,'# Coincident-rim complete response test: lead reconstruction','# Part C: coincident-rim complete response test','C title');
const first=c.indexOf('\n\n'),next=c.indexOf('\n\n## Exact finite geometry');
edits.push({label:'C opening replaced',old_text:c.slice(first,next),new_text:'Complete proof for the finite family in assertion C. Parts A Lemmas1--5 are reused only after checking their hypotheses below.'});
c=c.slice(0,first)+'\n\nComplete proof for the finite family in assertion C. Parts A Lemmas1--5 are reused only after checking their hypotheses below.'+c.slice(next);
c=c.replaceAll('packet01 Part A','Part A');
c=rep(c,'It is additional current author work and must receive its own exact independent coverage before adoption; no packet01 report or later service return is inherited.','Its mathematical argument is the direct complete cap-spectrum and actual-fluid proof above; no historical assertion supplies the conclusion.','C final scope');
// Make the distribution-to-energy testing density explicit at the only new interface.
c=rep(c,'Testing the actual weak Helmholtz equation with psi(r)phi_n(omega), and using the complete angular weak eigenvalue equation, gives','The actual distributional equation on W extends continuously to every H1_0(W) test by density of smooth compact tests. Thus psi(r)phi_n(omega), for smooth compact radial psi, is an admissible test; it has zero angular boundary trace. Using the complete angular weak eigenvalue equation gives','C weak test density');
const cs=`## C. Coincident outer-rim radial web family

Fix finite b,h>0, H>h and c in (0,1). For 0<delta<1 put e_delta(omega)=exp(-((omega_3-c)/delta)^2) and define the COMPLETE radial materials by

    R_1,delta=b+H e_delta,
    R_2,delta=b+h+(H-h+delta)e_delta,
    D_j,delta={r omega:0<=r<R_j,delta(omega)}.

For the same original coefficient-one plane and the physical materials k^(-1)O D_j,delta, there exist delta_*>0 and epsilon_*>0, depending on these fixed data, such that

    ||f_1,delta^phys-f_2,delta^phys||_L2(S^2)>=epsilon_*
    for every 0<delta<min(1,delta_*).

Each finite member is analytic and ball-like, hence SC and CB, with connected whole material, whole boundary and whole exterior. The two materials are strictly nested, distinct and have a positive Euclidean wall separation for each fixed delta. All transition and bulge walls remain sound-soft. The gap need not remain positive in the limit.

The actual zero-extended fields converge strongly in H1 on a fixed enclosing ball and their complete far fields converge. Their energy-limit supports are the b and b+h balls with conical sheets ending at the SAME radius b+H. The proof retains all screen traces and derives the mismatch using the complete Dirichlet angular spectrum on a cone cap and the physical plane at infinity; no exposed screen tail beyond the smaller support is assumed. The screen limits are not proposed admissible endpoint materials.

`;
let statement=text('packet01/STATEMENT.md');
statement=rep(statement,'# Two complete fixed-plane tests for specified connected materials','# Three complete fixed-plane tests for specified connected materials','joint title');
statement=rep(statement,'## Scope',cs+'## Scope','add C statement');
statement=rep(statement,'the two named fixed-plane families','the three named fixed-plane families','family count');
statement=rep(statement,'Neither part constructs','None of these parts constructs','scope grammar');
let dep=text('packet01/DEPENDENCY_SCOPE.md');
dep=rep(dep,'the two statements in STATEMENT.md. Part A is the main radial-web test; Part B is the distinct complete torus countertest.','the three statements in STATEMENT.md. Part A is the exposed-tail radial-web test; Part B is the distinct complete torus countertest; Part C is the coincident-rim radial-web test.','dependency object');
dep+='\nPart C reuses only Part A Lemmas1--5 after verifying its new decreasing materials, exact limits, connected fluids, zero interior sheet traces, complete fluid tests and common outer collar. It supplies its own complete cap-spectrum proof: the compact positive Dirichlet resolvent on the smooth spherical cap, a complete real L2 eigenbasis with all multiplicities, the actual shell-sector H1_0 trace characterization, projected weak radial equations and high-eigenvalue energy elimination, actual cone-fluid continuation, and radial Gronwall decay. Standard bounded Lipschitz trace characterization, compact embedding and the compact self-adjoint spectral theorem apply on the fixed cap/sector. No numerical cap eigenvalue or assumed nonresonance is used. C101 is not a carrying dependency: its finite-inner-graph, small-t auxiliary scope is different. The staged root note003 and its exact scope addendum are author provenance; the proof stands on the argument included here. No worldwide novelty is asserted.\n';
const a=read('packet01/PROOF_A.md'),b=read('packet01/PROOF_B.md'),torus=read('packet01/dependencies/torus_operator.tex');
const full='# Complete proof and carrying source corpus\n\n'+dep+'\n\n# Frozen internal torus source\n\nOnly the four specified blocks are used; remaining source text is contextual.\n\n```tex\n'+torus.toString('utf8')+'\n```\n\n'+a.toString('utf8')+'\n\n'+b.toString('utf8')+'\n\n'+c+'\n\n# Joint conclusion\n\n'+statement+'\n\n## Proof of the joint statement\n\nPart A Lemmas1--6 and its scaling prove assertion A. Part B Sections1--6 prove assertion B. Part C explicitly checks the Part A energy framework on its changed finite geometry and proves the full cap-spectrum mismatch and finite-width gap, establishing assertion C. All stated topology and physical source obligations are proved in those parts. The three limited exclusions imply no claim about unrestricted CB/SC uniqueness or existence and no protected extension of C105.\n';
fs.mkdirSync(out);fs.mkdirSync(path.join(out,'dependencies'));
const files=[];
function put(name,data){fs.writeFileSync(path.join(out,name),data,{flag:'wx'});const x=fs.readFileSync(path.join(out,name));files.push({path:name,bytes:x.length,sha256:hash(x)});}
put('STATEMENT.md',statement);put('PROOF_A.md',a);put('PROOF_B.md',b);put('PROOF_C.md',c);put('DEPENDENCY_SCOPE.md',dep);put('dependencies/torus_operator.tex',torus);put('FULL_PROOF.md',full);
const diff={from_packet:'packet01',to_packet:'packet02',unchanged:['PROOF_A.md','PROOF_B.md','dependencies/torus_operator.tex'],changes:edits,added_assertion:cs,added_proof_source:sources,scope:'New assertion C only. Existing A/B carrying proof bytes unchanged. Joint statement, dependency explanation and assembled proof expanded. No acceptance inherited.'};
put('DIFF_AND_SCOPE.json',JSON.stringify(diff,null,2)+'\n');
put('REVIEW_INPUT.md','# Exact revised review object\n\nRead STATEMENT and FULL_PROOF completely. Parts A/B and the internal torus source are byte-unchanged from packet01; verify this equivalence. Independently reconstruct new Part C including every reused energy interface, all traces, edges, cap modes, ODE and physical source limits. Bind the whole revised object, not just the added pages. Preserve your first report and write a separate revised-object report. No peer/service report is supplied or permitted. Do not author and self-accept a carrying repair. No prior verdict is a premise. Source-provenance notes are author material only.\n');
put('BINDING.json',JSON.stringify({packet:'packet02',created_utc:new Date().toISOString(),problem_id:'c018_topology/T011',predecessor:{statement_sha256:hash(read('packet01/STATEMENT.md')),full_proof_sha256:hash(read('packet01/FULL_PROOF.md'))},sources,files,scope:'Three precise fixed-plane physical exclusions. General CB/SC unresolved; no P1/P2/H1. No reviewer or service verdict in this packet.',public_full_corpus_in_packet:false},null,2)+'\n');
put('CHECKSUMS.sha256',files.map(x=>x.sha256+'  '+x.path).join('\n')+'\n');
console.log(JSON.stringify({packet:'packet02',files},null,2));
