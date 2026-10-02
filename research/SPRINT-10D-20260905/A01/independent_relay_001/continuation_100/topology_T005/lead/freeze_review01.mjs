import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
const root='results/c018_topology/T005', out=root+'/review_packet01';
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
if(fs.existsSync(out))throw new Error('Preserve existing review packet; choose a new version');
fs.mkdirSync(out,{recursive:true});
const bindings=[];
function copy(src,dst,scope='mathematics'){
 const b=fs.readFileSync(src), target=out+'/'+dst;
 fs.mkdirSync(path.dirname(target),{recursive:true});fs.writeFileSync(target,b,{flag:'wx'});
 bindings.push({source:src,path:dst,bytes:b.length,sha256:sha(b),scope});
}
for(const n of ['STATEMENT.md','PROOF.md','GLOBAL_RETURN_OR_OBSTRUCTION.md','REUSE_MAP.md'])copy(root+'/'+n,n);
for(const n of ['TRANSLATION_EXIT_DRAFT01.md','CENTERED_TRANSITION_DRAFT01.md','FULL_RANGE_AFTER_CENTERING_DRAFT01.md','CENTERED_RANGE_ADDENDUM01.md'])copy(root+'/lead/'+n,'lead/'+n);
const authorFiles={
 A:['GLOBAL_RETURN_OR_OBSTRUCTION.md','REUSE_MAP.md','EARLY_PLANE_ACTIVATION_AND_ENDPOINT_RANGE.md','CENTERING_ACTUAL_RANGE_CHECK.md','SOURCE_CENTER_COST_CHECK.md','TRANSLATION_GAUGE_CHECK.md','PROVENANCE_AND_SCOPE_002.md','FINAL_SCOPE_ADDENDUM03.md','EXACT_CHECKS.ps1','EXACT_CHECKS_PS.stdout.txt','COMPUTATION_ACCOUNT.md','EXECUTION_FAILURE_001.md'],
 B:['STATEMENT.md','PROOF.md','CYLINDRICAL_ESCAPE_TEST.md','BENT_NECK_RESONANT_LOAD_ATTACK.md','PROVENANCE_AND_SCOPE_CORRECTION_01.md','DEPENDENCY_SCOPE.md','COMPUTATION_ACCOUNT.md','evidence/exact_checks.ps1','evidence/exact_checks_powershell_output.txt'],
 C:['NODAL_UNIQUENESS_ATTACK.md','INCOMING_AND_ALTERNATIVE.md','ENDPOINT_UNIQUENESS_SCOPE.md','RADIATING_ADJOINT_PAIRING.md','RADIATING_MOMENT_COUNTERTEST_ADDENDUM.md','TRANSLATION_GAUGE_CHECK.md','SCOPE_CORRECTION_001.md','SCOPE_CORRECTION_002_CENTERED_RANGE.md','exact_checks.ps1','exact_control_moments.ps1','EXACT_CHECK_OUTPUT_001.json','EXACT_CONTROL_MOMENTS_OUTPUT_001.json','EXACT_CHECK_FAILURE_001.json','COMPUTATION_ACCOUNT.md']
};
for(const [role,names] of Object.entries(authorFiles))for(const n of names)copy(root+'/authors/'+role+'/'+n,'authors/'+role+'/'+n);
const old='inputs/c100/continuation_095/phase089/manuscript';
for(const n of ['sections/central.tex','appendices/infinite_inverse.tex','appendices/analytic_foundations.tex','sections/physical_realization.tex','appendices/compact_return.tex','sections/parameter_order.tex','appendices/editorial_scope.tex','appendices/certificate.tex'])copy(old+'/'+n,'dependencies/C095/'+n,'frozen private source; local scope only; no old verdict premise');
copy('results/c018_topology/T004/authors/B/PROOF.md','dependencies/C099_B_PROOF.md','old diagnostic provenance and full adjoint proof');
copy('results/c018_topology/T004/authors/B/SOURCE_ANNIHILATOR_AND_OUTER_ESCAPE.md','dependencies/C099_B_SOURCE_ANNIHILATOR.md','old diagnostic provenance');
for(const n of ['FINAL_CLARIFICATIONS.md','FINAL_SCOPE_AND_PROVENANCE_NOTE.md'])copy('inputs/c100/continuation_099/topology_T004/'+n,'dependencies/C099_'+n,'old wording/provenance qualification, not acceptance');
copy('inputs/c100/continuation_069/phase063/SUBMITTED_PROOF_REQ2.md','dependencies/C069_PROOF_REQ2.md','full fixed-exterior foundation available on demand; no verdict premise');
for(const [src,dst] of [['inputs/c099/continuation_088/phase082/tasks/R3/RADIAL_OPTICAL_COMPATIBILITY.md','C088_RADIAL_OPTICAL_COMPATIBILITY.md'],['inputs/c099/continuation_088/phase082/ROOT_HIGH_MULTIPLICITY_SEED_TEST.md','C088_ROOT_HIGH_MULTIPLICITY_SEED_TEST.md']])copy(src,'dependencies/'+dst,'historical scope comparison; new mixed-seed proof is supplied');
for(const [src,dst] of [['authors/A/EXACT_CHECKS_PS.stdout.txt','A_exact_output.txt'],['authors/B/evidence/exact_checks_powershell_output.txt','B_exact_output.txt'],['authors/C/EXACT_CHECK_OUTPUT_001.json','C_exact_output.json.txt'],['authors/C/EXACT_CONTROL_MOMENTS_OUTPUT_001.json','C_exact_moments_output.json.txt']])copy(root+'/'+src,'math_logs/'+dst,'byte-exact mathematical-output alias; no private model stream');
const note=`# Frozen boundary audit packet 01\n\nThis is the complete scoped research object for two independent NONAUTHOR boundary audits. It is not a proposed original-target proof or a verifier submission. Start with STATEMENT.md, GLOBAL_RETURN_OR_OBSTRUCTION.md and PROOF.md; reconstruct every claimed interface and its limits from the complete included supporting derivations. Read corrections with their preserved earlier drafts. The main source is the actual coefficient-one plane; every intermediate auxiliary source is labeled.\n\nNo author RESULT, other review or verifier verdict is provided. Some exact historical dependencies disclose their prior scope/provenance labels; record that unavoidable exposure, never use them as mathematical premises. C095's finite certificate specification is available but was not replayed; the new diagnostics do not use its old determinant verdict as a premise.\n\nDo not modify this packet. If reproducing any code, copy byte-identical source to a new directory under your OWN review directory and run only that copy. Save exact output and source hash. Four tiny PowerShell algebra scripts are included. Their output does not prove all-mode tails, physical fields or topology. Inspect each assertion rather than relying on PASS. In B's script the seed-ratio line is only a tautological integer equality; verify the displayed rational ratio directly in the proof. C's first script prints some derivation annotations without testing them; its account discloses this.\n\nmath_logs contains byte-exact text aliases of mathematical outputs, bound to original paths/hashes by BINDINGS.json. No original public PDF/extraction or raw private native stream is included. Public full papers/extractions stay LOCAL_ONLY outside this packet.\n\nNo further research branch, model, child, service, Goal, Git, installation or configuration action is authorized. The audit should identify actual errors, unsupported implications, exact old/new scope and the first open arrow. It must not promote the boundary to a terminal theorem.\n`;
fs.writeFileSync(out+'/README.md',note,{flag:'wx'});
bindings.push({source:'stage-authored freeze instruction',path:'README.md',bytes:Buffer.byteLength(note),sha256:sha(Buffer.from(note)),scope:'reproduction and audit contract'});
const bindingText=JSON.stringify({created_utc:new Date().toISOString(),packet:'review_packet01',type:'RESEARCHED_BOUNDARY_NOT_SERVICE_SUBMISSION',files:bindings},null,2)+'\n';
fs.writeFileSync(out+'/BINDINGS.json',bindingText,{flag:'wx'});
const checks=bindings.map(f=>`${f.sha256}  ${f.path}`).concat(`${sha(Buffer.from(bindingText))}  BINDINGS.json`).sort().join('\n')+'\n';
fs.writeFileSync(out+'/CHECKSUMS.sha256',checks,{flag:'wx'});
const result={created_utc:new Date().toISOString(),packet:out,payload_files:bindings.length+1,checksum_sha256:sha(Buffer.from(checks)),statement_sha256:sha(fs.readFileSync(out+'/STATEMENT.md')),derivation_sha256:sha(fs.readFileSync(out+'/GLOBAL_RETURN_OR_OBSTRUCTION.md')),bindings_sha256:sha(Buffer.from(bindingText)),public_full_sources_included:0};
fs.writeFileSync(root+'/evidence/REVIEW_PACKET01_FREEZE.json',JSON.stringify(result,null,2)+'\n',{flag:'wx'});
console.log(JSON.stringify(result));
