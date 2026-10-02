import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';

const root=process.cwd();
const base=path.join(root,'results/c018_topology/T002');
const author=path.join(base,'authors/C/round2');
const out=path.join(base,'evidence/submission01_shifted');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const read=p=>fs.readFileSync(p,'utf8');
if(!fs.existsSync(path.join(author,'REPORT.md'))) throw Error('Final author report is missing');
const freeze=['FREEZE_BINDING.json','BINDING.json'].map(p=>path.join(author,p)).find(p=>fs.existsSync(p));
if(!freeze) throw Error('Final author byte binding is missing');
if(fs.existsSync(out)) throw Error('Refusing to overwrite an existing submission freeze');

const statement=`# Submitted scoped theorem: all-scale reflected-curvature obstruction

Fix k>0 and d in S^2. The incident field is the unchanged coefficient-one plane p(x)=exp(i*k*d.x). Choose an orthonormal frame e1,e2,e3 with e3=d and e1 perpendicular to d. Let R be reflection negating the e1 coordinate. For any finite a>0, real tau in[1/40,1/20], and real eta in C-infinity(S^2) with support in {|omega1|>=1/4} and ||eta||_infinity<=1/10, define

    F_plus/minus(omega)=1 +/- omega1+omega1^2/2
        -(2/5)*omega1^2*(1-omega1^2)+tau*omega1^2*omega2*omega3,
    rho_plus=a*(F_plus+eta),
    rho_minus=a*(F_minus+eta composed with R),
    D_plus/minus={r*omega:omega in S^2, 0<=r<rho_plus/minus(omega)}.

The radial notation includes the origin. Let U_j=p+s_j be the actual Helmholtz solution on the whole own exterior G_j=R^3 minus closure(D_j), zero on every actual material wall, with s_j alone outgoing and s_j(r theta)=exp(ikr)f_j(theta)/(4pi r)+O(r^-2).

Then f_plus is not equal to f_minus. This holds at every scale k*a>0, for every allowed smooth control eta, with no derivative-size restriction on eta, no simple-eigenvalue or nonresonance assumption, and no angular truncation.

Both materials are finite, smooth and one-sided, path connected and simply connected, with connected full boundaries and own exteriors: they satisfy SC and CB. They are nonnested, have no common relatively open wall, and meet only on x1=0, x2^2+x3^2=a^2, at constant normal angle pi/2. Their entire common fluid is connected. The points a*e1 and -a*e1 are opposite non-diagonal witnesses. When eta=0, each body has no continuous rotation axis.

Equivalently, on the whole fluid sphere Sigma={|x|=3a}, let C_j be the complete interior Helmholtz Cauchy relation of H^1 fields in B_(3a) minus closure(D_j), with zero trace on every material wall. The relation includes all zero-outer-trace Dirichlet modes. Let Lambda_out be the complete outgoing exterior-sphere DtN and b_p=(partial_r-Lambda_out)p. There is no common trace g with realizing fields such that (g,Lambda_out*g+b_p) belongs to both C_plus and C_minus. The full affine same-data matching set is empty, including at every interior resonance.

This is a scoped family obstruction. It does not prove general CB/SC uniqueness and does not construct an equal-data pair. Historical E, common-wall propagation, and constant-rational-angle conclusions are not resubmitted as new claims.
`;

const c033Path=path.join(root,'inputs/continuation_076/phase070/dependencies/C033.md');
const c033Bytes=fs.readFileSync(c033Path);
if(sha(c033Bytes)!=='afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c') throw Error('C033 pin mismatch');
const c033=c033Bytes.toString('utf8');
const start=c033.indexOf('We use the following elementary PDE facts');
const end=c033.indexOf('## Lemma A:');
if(start<0||end<start) throw Error('C033 lemma extraction markers missing');
const boundary=c033.slice(start,end);
const authored=read(path.join(author,'PROOF.md'));
const mainStart=authored.indexOf('# Final scoped theorem');
if(mainStart<0) throw Error('Final theorem boundary missing');
const lemmas=authored.slice(0,mainStart);
const files=['STATEMENT.md','PROOF.md','JET_COMPATIBILITY.md','CLOSED_FORM_IDENTITY.md','ORIGINAL_PLANE_MATCHING.md','DEPENDENCY_SCOPE.md','REPORT.md',
 'edge_compatibility.js','edge_compatibility_general.js','edge_identity_general.js','edge_closed_form.js','geometry_moments_shifted.js',
 'evidence/general_edge_compatibility.json','evidence/edge_identity_general.json','evidence/edge_closed_form.json','evidence/geometry_moments_shifted.json'];
for(const f of files) if(!fs.existsSync(path.join(author,f))) throw Error('Missing author artifact '+f);
fs.mkdirSync(out,{recursive:true});
fs.mkdirSync(path.join(out,'author_sources'),{recursive:true});
for(const f of files){const dest=path.join(out,'author_sources',f);fs.mkdirSync(path.dirname(dest),{recursive:true});fs.copyFileSync(path.join(author,f),dest);}
fs.copyFileSync(freeze,path.join(out,'AUTHOR_FREEZE_BINDING.json'));
fs.copyFileSync(c033Path,path.join(out,'C033_COMPLETE_SOURCE.md'));
const codeFiles=['edge_compatibility.js','edge_compatibility_general.js','edge_identity_general.js','edge_closed_form.js','geometry_moments_shifted.js'];
const outputFiles=['evidence/general_edge_compatibility.json','evidence/edge_identity_general.json','evidence/edge_closed_form.json','evidence/geometry_moments_shifted.json'];
let proof=`# Complete proof of the submitted reflected-curvature obstruction

This object proves exactly the accompanying scoped statement. General CB and SC remain unresolved. No old verdict, author consensus, finite physical mode truncation, or formalization is a premise. The exact source, algorithm and outputs needed for the algebraic certificates are included below.

# Dependency D0: complete smooth-wall finite-order lemma

Source paper_id=local:C033/phase070, theorem_id=Lemma1, arXiv id=not applicable. The complete source SHA256 is afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c. The following source extract includes the exact finite-order statement and full signed-frequency proof, plus its elementary PDE context. C033's global exposed-contact theorem is not the submitted claim.

${boundary}

# Geometric and physical lemmas for the new family

${lemmas}

# Complete generalized jet derivation and algebraic degree certificate

${read(path.join(author,'JET_COMPATIBILITY.md'))}

${read(path.join(author,'CLOSED_FORM_IDENTITY.md'))}

# Full original-plane relation, gluing, and resonance bookkeeping

${read(path.join(author,'ORIGINAL_PLANE_MATCHING.md'))}

# Exact computation source and raw outputs

The following scripts use only built-in Node facilities and exact BigInt rational arithmetic. The original edge_compatibility.js is included because the moment program imports its arithmetic class; its separate unshifted diagnostic is not an additional submitted theorem. The general Cartesian and harmonic recurrences are different, but share the displayed arithmetic engine. Their exact finite checks become an arbitrary-order certificate only together with the proved polynomial degree bound. Moment bounds are coefficientwise rational interval bounds.
`;
for(const f of codeFiles) proof+=`\n## Source: ${f}\n\n\x60\x60\x60javascript\n${read(path.join(author,f))}\n\x60\x60\x60\n`;
for(const f of outputFiles) proof+=`\n## Raw exact output: ${f}\n\n\x60\x60\x60json\n${read(path.join(author,f))}\n\x60\x60\x60\n`;
proof+=`\n# Main submitted scoped theorem\n\n## statement\n\n${statement}\n\n## proof\n\nLemma R1 establishes the actual positive finite materials, their SC/CB topology, witnesses, contact circle, common fluid and the eta=0 moment assertion. If their actual complete farfields agreed, Lemma R2 and dependency D0 would give a nonzero smooth periodic leading amplitude A at some finite N=2 mod4. Lemma R3 and the complete generalized jet derivation force its exact differential equation. Lemma R4 gives a strictly positive periodic energy for every such N and every lambda=(ka)^2>0, a contradiction. This proves unequal complete actual farfields for the entire allowed controlled family. The full Cauchy-relation construction and gluing proof above are equivalent to equal actual data without discarding interior kernels; therefore the affine matching set is empty even at resonance. No broader target resolution follows.\n`;

fs.writeFileSync(path.join(out,'STATEMENT.md'),statement);
fs.writeFileSync(path.join(out,'PROOF.md'),proof);
fs.writeFileSync(path.join(out,'REQUEST.json'),JSON.stringify({statement,proof},null,2)+'\n');
fs.writeFileSync(path.join(base,'STATEMENT.md'),statement);
fs.writeFileSync(path.join(base,'PROOF.md'),proof);
fs.writeFileSync(path.join(base,'blueprint.md'),proof);
const bind={stage:'C097 / topology_T002',scope:'shifted reflected-curvature family and complete matching emptiness',frozen_at_utc:new Date().toISOString(),review_status:'NOT_SUBMITTED',verifier_status:'NOT_SUBMITTED',CB:'UNRESOLVED',SC:'UNRESOLVED',files:[]};
const walk=dir=>{for(const e of fs.readdirSync(dir,{withFileTypes:true})){const p=path.join(dir,e.name);if(e.isDirectory())walk(p);else {const b=fs.readFileSync(p);bind.files.push({path:path.relative(out,p).replaceAll('\\','/'),bytes:b.length,sha256:sha(b)});}}};
walk(out);
fs.writeFileSync(path.join(out,'BINDING.json'),JSON.stringify(bind,null,2)+'\n');
fs.writeFileSync(path.join(out,'CHECKSUMS.sha256'),bind.files.map(x=>`${x.sha256}  ${x.path}`).join('\n')+'\n');
console.log(JSON.stringify({freeze:path.relative(root,out),statement_bytes:Buffer.byteLength(statement),proof_bytes:Buffer.byteLength(proof),statement_sha256:sha(statement),proof_sha256:sha(proof),request_sha256:sha(fs.readFileSync(path.join(out,'REQUEST.json'))),bound_files:bind.files.length},null,2));
