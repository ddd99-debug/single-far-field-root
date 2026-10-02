import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';

const root=process.cwd();
const base='results/c018_topology/T002';
const parts=[
  'lead/E_PROOF.md',
  'authors/A/PROOF.md',
  'authors/B/PROOF.md',
  'authors/B/EXPLICIT_PAIR.md',
  'authors/C/PROOF.md',
  'lead/FULL_SPHERE_MATCHING.md'
];
function safe(p){const q=path.resolve(root,p);if(!q.startsWith(root+path.sep))throw Error('outside workspace');return q;}
function read(p){return fs.readFileSync(safe(p),'utf8').replace(/^\uFEFF/,'');}
function sha(b){return crypto.createHash('sha256').update(b).digest('hex');}
const statement=read(base+'/STATEMENT.md');
let proof='# Complete C097 scoped proof: E/A/B/C/M\n\n';
proof+='This is the complete proof of the scoped statement supplied with this request. It is not a proof of the original full CB/SC targets. Original author-status language below records draft provenance; mathematical acceptance is attached only later to this exact assembled byte binding. All original drafts remain preserved. No verdict is a premise.\n\n';
const componentBindings=[];
for(const p of parts){const text=read(base+'/'+p);proof+='\n---\n\n# Component: '+p+'\n\n'+text+'\n';const bytes=fs.readFileSync(safe(base+'/'+p));componentBindings.push({path:base+'/'+p,bytes:bytes.length,sha256:sha(bytes)});}
proof+='\n---\n\n# Final scoped theorem E/A/B/C/M\n\n## statement\n\n'+statement+'\n\n## proof\n\n';
proof+='The first component proves E with both signed physical fluid segments and the complete reused smooth-wall lemma. Author A Sections1–5 prove the exact confocal incoming-tail exclusion and quantitative residual bound; Sections6–7 prove the finite nonlinear real-control estimate and topology safety. Author B proves the full finite-cyclic-sector exclusion, retains both actual Cauchy datasets and all eigenspaces, and supplies the explicit large nonaxisymmetric SC geometry. Author C proves the one-sided harmonic-jet crossing-angle restriction and checks the complete nonnested sphere–ellipsoid geometry. The final interface component proves M by full energy Cauchy relations and actual affine plane-loaded gluing. For a distinct pair in any stated excluded class, a root of M would glue actual same-data fields, contradicting the corresponding E/A/B/C theorem. Thus the full system is empty, including all resonances and angular orders. Every quantitative and topological assertion is established in those components. Neither the standard response formula by itself nor E alone is the primary finite-stage contribution. This proves precisely the entire scoped statement and leaves the original unrestricted CB and SC targets unresolved.\n';
const out=base+'/evidence/submission01';
fs.mkdirSync(safe(out),{recursive:true});
if(fs.existsSync(safe(out+'/BINDING.json')))throw Error('existing freeze: preserve it, use a new submission directory for repair');
fs.writeFileSync(safe(base+'/PROOF.md'),proof,'utf8');
fs.writeFileSync(safe(base+'/blueprint.md'),proof,'utf8');
fs.writeFileSync(safe(out+'/STATEMENT.md'),statement,'utf8');
fs.writeFileSync(safe(out+'/PROOF.md'),proof,'utf8');
const binding={created_utc:new Date().toISOString(),scope:'Complete scoped E/A/B/C/M; full original CB/SC unresolved',statement:{bytes:Buffer.byteLength(statement),sha256:sha(statement)},proof:{bytes:Buffer.byteLength(proof),sha256:sha(proof)},components:componentBindings,review_status:'NOT_SUBMITTED at freeze',verification_status:'NOT_SUBMITTED at freeze',verification_timeout_seconds:3600,timeout_source:'mcp/server.py verify_proof_service default3600; registered MCP wrapper passes statement/proof unchanged'};
fs.writeFileSync(safe(out+'/BINDING.json'),JSON.stringify(binding,null,2)+'\n');
fs.writeFileSync(safe(out+'/REQUEST.json'),JSON.stringify({statement,proof},null,2)+'\n');
process.stdout.write(JSON.stringify(binding,null,2));
