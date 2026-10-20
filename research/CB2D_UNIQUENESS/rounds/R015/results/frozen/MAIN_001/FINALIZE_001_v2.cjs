"use strict";
// File-only binding and stage ledger. No memory, verifier, model, or control API.
const fs=require("fs"),path=require("path"),crypto=require("crypto");
const cwd=process.cwd(),out=path.resolve(cwd,"results/R015_MAIN");
const expected="G:/CB2D-R001-20261016/research/CB2D_UNIQUENESS/rounds/R015/native/generation";
if(cwd.replace(/\\/g,"/").toLowerCase()!==expected.toLowerCase())throw Error("cwd mismatch");
const now=new Date().toISOString(),end="2026-10-21T01:14:23Z";
if(Date.now()>=Date.parse(end))throw Error("R015 hard end reached");
function resolveLocal(p){const q=path.resolve(cwd,p);if(!q.toLowerCase().startsWith((cwd+path.sep).toLowerCase()))throw Error("outside workspace");return q;}
function meta(p){const b=fs.readFileSync(resolveLocal(p)),s=b.toString("utf8");return {path:p,bytes:b.length,sha256:crypto.createHash("sha256").update(b).digest("hex"),lines:s.split(/\r?\n/).length-(s.endsWith("\n")?1:0)};}
function write(name,x){const q=path.join(out,name);fs.writeFileSync(q,JSON.stringify(x,null,2)+"\n",{flag:"wx"});}
const ref="data/cb2d/CB2D-R001-20261016.refs/";
const index=JSON.parse(fs.readFileSync(resolveLocal("input/EXACT_INPUTS.json"),"utf8"));
const indexed=new Map(index.files.map(x=>[x.id,x]));
const reads=[];
function record(p,scope,use,ranges){const r={...meta(p),read_in_this_stage:true,scope,dependency_use:use};if(ranges)r.line_ranges=ranges;reads.push(r);return r;}
[
 ["AGENTS.md","Current repository/native policy, current R015 overriding fixed-file and bounded workflow."],
 ["input/USER_REQUEST.md","Current TERMINAL_DUAL_TRACK human authority."],
 ["input/TASK.md","Current stage target, original physics, U/B/N/P/D and stopping boundaries."],
 ["input/MATH_AND_ASSESSMENT.md","Proposed probes distinguished from accepted mathematics."],
 ["input/SOURCE_MAP.json","Source selection; an index is not endorsement."],
 ["input/PROJECT_BINDING.json","Original main/problem/activation and exact original problem hash."],
 ["input/RUN_CLOCK.json","Sole R015 clock; no reset."],
 ["input/MANIFEST.json","Three current task-file byte bindings; PREPARED_NOT_EXECUTED is historical manifest status."],
 ["data/cb2d/CB2D-R001-20261016.md","Full original mathematical quantifiers, boundary/radiation normalization and phases."],
 [".agents/skills/direct-proving/SKILL.md","Local direct-screening procedure, with current explicit API prohibitions overriding persistence steps."],
 [".agents/skills/construct-counterexamples/SKILL.md","Exact inference stress testing; no claim of an original equal-data counterexample."]
].forEach(([p,u])=>record(p,"FULL",u));
const selected=[
 ["R014_REPORT","FULL","Ended-round outcome and exact partial scope; not current control.",null],
 ["R014_REVIEW_SCOPE","FULL","Prior review exclusions, particularly MAIN005 author-only.",null],
 ["R014_PROOF_INVENTORY","FULL","Select carrying originals without importing labels as proof.",null],
 ["R014_CONTROL_STOP","FULL","Historical control/persistence boundary only, no current pause claim.",null],
 ["R001_FULL_SOURCE","FULL","Complete original source representation, signs, original incident term, integer Hankel/log terms and radiation conventions.",null],
 ["R014_C001","SECTIONS_FULL","Entire §§1-2: actual disk field, q, full graph/real controls and phase obstruction. Entire §9: actual local differentiability with outgoing DtN and all resonances. §3 heading/initial lines only are incidental, not a proof read.",[[1,220],[634,"EOF"]]],
 ["R014_C002","SECTION_FULL","Entire §4.1: defining integer J/Y series and exact Wronskian. No tiny-radius inverse bound imported at radii 1 or 2.",[[256,412]]],
 ["R014_R002","SECTION_FULL","Entire §4: actual off-root b-q=Lambda T, outgoing flux/source identity, adjoint and trace/far-field correction; reuse, not new exclusion.",[[407,594]]],
 ["R013_MAIN002","SECTION_FULL","Entire §9: physical closure of an actual second complete zero wall; annular source remains and p h forcing must not disappear. No new finite-fiber proof.",[[399,490]]]
];
const sourceBindings=[];
for(const [id,scope,use,ranges]of selected){
 const p=ref+id+".md",r=record(p,scope,use,ranges),e=indexed.get(id);
 if(!e)throw Error("missing source index "+id);
 const staged=fs.existsSync(resolveLocal(e.local))?meta(e.local):null;
 const ok=r.sha256===e.sha256&&r.bytes===e.bytes&&(!staged||(staged.sha256===e.sha256&&staged.bytes===e.bytes));
 sourceBindings.push({id,read_path:p,staged_path:e.local,repository_path:e.path,fixed_ref:e.ref,expected_sha256:e.sha256,expected_bytes:e.bytes,read_copy_sha256:r.sha256,staged_copy_sha256:staged?staged.sha256:null,original_staging_path_present:!!staged,path_relocation:staged?null:"Read reference_dir copy; original index local path absent in isolated workspace",match:ok});
 if(!ok)throw Error("source identity mismatch "+id);
}
record("input/EXACT_INPUTS.json","PARTIAL_TEXT_AND_MACHINE_INDEX","First 55 lines displayed; later attempted full display was tool-truncated and is NOT a complete human/model proof read. This script parses bindings. Filename/header rg searches elsewhere were index-only, not further proof reads.",[[1,55]]);
const taskManifest=JSON.parse(fs.readFileSync(resolveLocal("input/MANIFEST.json"),"utf8"));
const taskBindings=taskManifest.files.map(e=>{const a=meta("input/"+e.path),ok=a.sha256===e.sha256&&a.bytes===e.bytes;if(!ok)throw Error("task mismatch "+e.path);return {...a,expected_sha256:e.sha256,expected_bytes:e.bytes,match:ok};});
const original=reads.find(r=>r.path==="data/cb2d/CB2D-R001-20261016.md");
if(original.sha256!=="6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876")throw Error("original problem mismatch");
const own=["PERSONAL_DERIVATION_001.md","RESULT_001.md","STATE_DELTA_001.md","TRANSLATION_CERTIFICATE_001.cjs","TRANSLATION_CERTIFICATE_001.json","TRANSLATION_EXEC_RETURN_001.json","INEXACT_JOIN_001.cjs","INEXACT_JOIN_001.json","INEXACT_EXEC_RETURN_001.json"].map(n=>({...meta("results/R015_MAIN/"+n),scope:"CURRENT_AUTHOR_ARTIFACT",read_or_action:"Authored or actual execution evidence in this stage; proof/scripts subsequently reread. Not an independent review."}));
write("READ_LEDGER_001.json",{
 recorded_utc:now,round:"R015",stage:"MAIN001",
 original_main:"01a142a8-a0ec-7a13-bc4a-d08725f2f8cf",problem_id:"cb2d/CB2D-R001-20261016",
 activation:"CB2D-R015-20261020T191423Z-96ce6c64",hard_end:end,
 reading_time_policy:"Records actual reading during this stage before this finalization timestamp; no exact per-file historical time is invented.",
 scope_policy:"FULL means whole displayed file read; SECTION_FULL/SECTIONS_FULL means all specified bearing sections, not the rest of the file. Byte verification alone is not reading or proof acceptance.",
 sources:reads,current_author_artifacts:own,
 explicit_nonuses:["R014 MAIN005 inverse-phase/high-band proof not used or newly fully read","Current R015 P/C/R drafts not supplied/read","No full historical library reread","No external theorem retrieved/imported","No native persistence, memory/search retry, verifier, or formal proof"],
 source_bytes_checked:sourceBindings,task_bytes_checked:taskBindings
});
write("INPUT_BINDING_001.json",{checked_utc:now,status:"FILE_IDENTITY_CHECK_ONLY",taskBindings,sourceBindings,original_problem:original,not_a_mathematical_verdict:true});
write("DEPENDENCY_GRAPH_001.json",{
 recorded_utc:now,classification:"D / AUTHOR_RESEARCH",terminal_verdict:"CHECKPOINT",stage_not_round_completion:true,
 nodes:[
 {id:"target",path:"data/cb2d/CB2D-R001-20261016.md",status:"UNCHANGED_ORIGINAL"},
 {id:"source",path:ref+"R001_FULL_SOURCE.md",status:"READ_FULL"},
 {id:"actual_disk_and_shape",path:ref+"R014_C001.md",scope:"§§1-2,9",status:"AUTHOR_SOURCE_RECONSTRUCTED_WHERE_USED"},
 {id:"bessel_series",path:ref+"R014_C002.md",scope:"§4.1",status:"DEFINING_SERIES_USED; NEW_RADIUS_BOUNDS_PROVED"},
 {id:"off_root_flux",path:ref+"R014_R002.md",scope:"§4",status:"REUSE"},
 {id:"physical_closure",path:ref+"R013_MAIN002.md",scope:"§9",status:"CONDITIONAL_REUSE"},
 {id:"nonlinear_phase",path:"results/R015_MAIN/PERSONAL_DERIVATION_001.md",scope:"§2",status:"AUTHOR_D; NOT_INDEPENDENT_EXCLUSION"},
 {id:"finite_actual_translation",path:"results/R015_MAIN/PERSONAL_DERIVATION_001.md",scope:"§§3-4",status:"AUTHOR_D"},
 {id:"all_tail_certificate",path:"results/R015_MAIN/TRANSLATION_CERTIFICATE_001.json",status:"ACTUAL_EXACT_INTERVAL_EXECUTION; NOT_INDEPENDENTLY_REVIEWED"},
 {id:"inexact_step",path:"results/R015_MAIN/INEXACT_JOIN_001.json",status:"ACTUAL_EXACT_RATIONAL_EXECUTION"},
 {id:"orbit_floor",path:"results/R015_MAIN/PERSONAL_DERIVATION_001.md",scope:"§5",status:"AUTHOR_D; FIXED_SHAPES_ONLY"},
 {id:"next_nonrigid",path:"results/R015_MAIN/PERSONAL_DERIVATION_001.md",scope:"§6",status:"FORMULA_DERIVED; ACTUAL_NONCIRCULAR_RESPONSE_AND_COST_UNPAID"},
 {id:"terminal",status:"U/B/N/P_ABSENT; GENERAL_N2_X2_X0_M_ORIGINAL_OPEN"}
 ],
 edges:[
 ["target","source"],["source","nonlinear_phase"],["off_root_flux","nonlinear_phase"],
 ["actual_disk_and_shape","nonlinear_phase"],["physical_closure","nonlinear_phase"],
 ["actual_disk_and_shape","finite_actual_translation"],["bessel_series","all_tail_certificate"],
 ["finite_actual_translation","all_tail_certificate"],["all_tail_certificate","inexact_step"],
 ["nonlinear_phase","orbit_floor"],["all_tail_certificate","orbit_floor"],
 ["orbit_floor","next_nonrigid"],["actual_disk_and_shape","next_nonrigid"],
 ["next_nonrigid","terminal"]
 ],
 first_unpaid_arrow:"An actual nonrigid source change removing the rigid-motion intensity floor, with a continuable same-output-norm nonlinear estimate and positive geometry.",
 next_decision:"KEEP original far-field nonlinear map for cross-confluence; test the complete actual quadrupole intensity moment/noncircular response before any new expensive certification. No radius scan or 2/6 recertification."
});
const files=fs.readdirSync(out).filter(n=>fs.statSync(path.join(out,n)).isFile()&&n!=="CHECKSUMS_001.json").sort().map(n=>meta("results/R015_MAIN/"+n));
write("CHECKSUMS_001.json",{created_utc:new Date().toISOString(),algorithm:"SHA256",self_excluded:true,scope:"R015 MAIN001 files only; no old input/result changed",files});
console.log(JSON.stringify({recorded_utc:now,source_bindings_verified:sourceBindings.length,task_bindings_verified:taskBindings.length,read_ledger_records:reads.length,checksum_entries:files.length,status:"SAVED_STAGE_CHECKPOINT_FILES_ONLY"}));
