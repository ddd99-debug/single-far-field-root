"use strict";
// Current-stage exact rational check and file-only binding. No APIs, models or services.
const fs=require("fs"),path=require("path"),crypto=require("crypto");
const root=process.cwd(),out=path.join(root,"results/R015_MAIN");
const expected="G:/CB2D-R001-20261016/research/CB2D_UNIQUENESS/rounds/R015/native/generation";
if(root.replace(/\\/g,"/").toLowerCase()!==expected.toLowerCase())throw Error("workspace mismatch");
if(Date.now()>=Date.parse("2026-10-21T01:14:23Z"))throw Error("hard end reached");
const at=new Date().toISOString(),digest=b=>crypto.createHash("sha256").update(b).digest("hex");
function file(p){const q=path.resolve(root,p);if(!q.toLowerCase().startsWith((root+path.sep).toLowerCase()))throw Error("outside cwd");const b=fs.readFileSync(q);return{path:p,bytes:b.length,sha256:digest(b)};}
const json=p=>JSON.parse(fs.readFileSync(path.resolve(root,p),"utf8"));
function put(n,x){fs.writeFileSync(path.join(out,n),JSON.stringify(x,null,2)+"\n",{flag:"wx"});}
const prior=json("results/R015_MAIN/CHECKSUMS_001.json");
const priorChecks=prior.files.map(e=>{const a=file(e.path);return{path:e.path,sha256:a.sha256,match:a.sha256===e.sha256&&a.bytes===e.bytes};});
if(priorChecks.some(e=>!e.match))throw Error("001 changed");
const oldProof=file("results/R015_MAIN/PERSONAL_DERIVATION_001.md");
if(oldProof.sha256!=="57907992daf728bd456ae01b4bd23ed2fe295ec747d7817d29c1f7e0bda59478")throw Error("own proof binding");
const manifests=[];
for(const role of ["P_001","C_001","R_001"]){
 const base="input/inbox/"+role+"/",m=json(base+"FROZEN_MANIFEST.json");
 const files=m.files.map(e=>{const a=file(base+e.path);return{...a,expected_sha256:e.sha256,expected_bytes:e.bytes,match:a.sha256===e.sha256&&a.bytes===e.bytes};});
 if(files.some(e=>!e.match))throw Error("inbox changed "+role);
 manifests.push({role,manifest:file(base+"FROZEN_MANIFEST.json"),frozen_at_utc:m.at_utc,files});
}
const reads=[];
function read(p,scope,use,extra={}){reads.push({...file(p),scope,dependency_use:use,...extra});}
[
 ["input/PROJECT_BINDING.json","Current supplied original-main/problem/activation binding; not a live Goal claim."],
 ["input/RUN_CLOCK.json","Original R015 deadline; no reset."],
 ["input/inbox/P_001/PERSONAL_DERIVATION_001.md","Full new strict matrices, off-root terms, atomic diagnostic and exact failed CGO inference. Only reflection-source algebra is carrying the new attempted join."],
 ["input/inbox/P_001/SCOPE_CLARIFICATION_001.md","General continuations first give sequences; no unproved incoming distribution growth."],
 ["input/inbox/P_001/RESULT_001.md","Claim/scope boundary only."],
 ["input/inbox/P_001/READ_LEDGER_001.json","Actual author dependency/reading boundary, not main inheritance of those reads."],
 ["input/inbox/P_001/FIRST_FREEZE_001.json","Real initial freeze metadata; not independent acceptance."],
 ["input/inbox/C_001/PERSONAL_CONSTRUCTION_001.md","Full exact geometry, original reflection covariance, PDE-error proof, nonlinear endpoint scope and shell failure. New band theorem uses geometry and actual covariance only."],
 ["input/inbox/C_001/RESULT_001.md","Distinguish endpoint bounds, discovery and lack of root."],
 ["input/inbox/C_001/EXECUTION_NOTES_001.md","Recorded execution and pre-audit/final implementation limits; not rerun by main."],
 ["input/inbox/C_001/READ_LEDGER_001.json","Author read scope only; no inheritance of unread external proofs."],
 ["input/inbox/C_001/INITIAL_FREEZE_001.json","Initial independent-draft freeze, distinct from final proof."],
 ["input/inbox/C_001/endpoint_certificate_output_001.json","Reported author original-response enclosure; read, not independently accepted. NOT a dependency of new exact exclusion."],
 ["input/inbox/C_001/endpoint_exact_decimal_input_001.json","Exact geometry coefficients and approximate representation input. Only geometry used in the rational check; coefficients not physical q."],
 ["input/inbox/R_001/TARGETED_CHALLENGE_001.md","Complete Schur, Cauchy, metric/body, forward norm and scope. New theorem does not use an uncomputed inverse constant."],
 ["input/inbox/R_001/FIRST_REPORT_001.md","Complete immutable earlier interface report; no self-acceptance of later R research."],
 ["input/inbox/R_001/RESULT_001.md","Current R author scope and proposed remaining source equation."],
 ["input/inbox/R_001/READ_LEDGER_001.json","Exact R reading limits; not new main reads of every historical source."],
 ["input/inbox/R_001/ALGEBRA_OUTPUT_001.json","Eight reported exact coefficient predicates only, not a PDE verification."],
 ["input/inbox/R_001/DELIVERY_CHECK_001.json","Delivery metadata and frozen first-report identity."],
 ["input/inbox/COORDINATOR_001/COORDINATOR_MIRROR_GUARD_001.md","Read scope only: initial-vertex angle guard does not rule out the whole reflection family."],
 ["input/inbox/COORDINATOR_001/COORDINATOR_FORWARD_ERROR_002.md","Full standard multiplier calculation; personally checked source/normal signs. No priority claim or imported external theorem."],
 ["input/inbox/COORDINATOR_001/COORDINATOR_GEOMETRY_GUARD_003.md","Full explicit global reach/gauge argument, reconstructed for whole-budget constants."]
].forEach(([p,u])=>read(p,"FULL_THIS_STAGE",u));
read("input/TASK.md","PARTIAL_THIS_STAGE_AND_PRIOR_FULL","Current classifications and stage/terminal boundaries.",{ranges_this_stage:[[147,166]],other_screening:"rg classification keywords",previous_full_ledger:"results/R015_MAIN/READ_LEDGER_001.json"});
const oldReads=json("results/R015_MAIN/READ_LEDGER_001.json");
for(const p of ["AGENTS.md","data/cb2d/CB2D-R001-20261016.md","data/cb2d/CB2D-R001-20261016.refs/R001_FULL_SOURCE.md","data/cb2d/CB2D-R001-20261016.refs/R014_C001.md"]){
 const prev=oldReads.sources.find(x=>x.path===p),a=file(p);
 if(!prev||prev.sha256!==a.sha256)throw Error("prior source changed "+p);
 read(p,"REUSE_PRIOR_READ_VERIFIED_HASH","Original conventions or complete forward existence/continuity clause only; no claim of a new whole-file reading.",{prior_scope:prev.scope,prior_ranges:prev.line_ranges||null,prior_ledger:"results/R015_MAIN/READ_LEDGER_001.json"});
}
read(oldProof.path,"REUSE_PRIOR_FULL_VERIFIED_HASH","Previous main translation decrease and orbit obstruction; not repeated or edited.");
for(const m of manifests)read(m.manifest.path,"MACHINE_PARSED_ALL_ENTRIES_VERIFIED","Frozen input identity only; bytes are not proof acceptance.");
put("READ_LEDGER_002.json",{
 stage:"R015_MAIN002",recorded_utc:at,problem_id:"cb2d/CB2D-R001-20261016",
 requested_model:"gpt-6-astra",requested_effort:"ultra",backend_weights:"UNKNOWN",
 reading_policy:"Complete proof bodies were read separately after the first oversized bundled display truncated. No absent lines are counted from that initial display. Actual per-file times before this timestamp are not invented.",
 reads,manifests,prior_001_preservation:priorChecks,
 not_read_or_claimed:["No current second-stage/live author drafts","No C endpoint code replay or independent numerical acceptance","No new full R001 arbitrary comparison-geometry read; radial weak comparison is reproved directly","No new external primary theorem imported","No API/memory/search persistence or whole verification"]
});
// Pure integer rational geometry calculation. No samples or physical fitting.
function rat(n,d=1n){return[BigInt(n),BigInt(d)];}
function add(a,b){return[a[0]*b[1]+b[0]*a[1],a[1]*b[1]];}
function sub(a,b){return add(a,[-b[0],b[1]]);}
function mul(a,b){return[a[0]*b[0],a[1]*b[1]];}
function div(a,b){if(!b[0])throw Error("zero");return[a[0]*b[1],a[1]*b[0]];}
function eq(a,b){return a[0]*b[1]===b[0]*a[1];}
function gt(a,b){return a[0]*b[1]>b[0]*a[1];}
const sq=a=>mul(a,a),base=rat(7,2),fixed=rat(7,20),budget=rat(7,10);
const m=sub(sub(base,fixed),budget),R=add(add(base,fixed),budget),width=sub(R,m);
const strictLower=sub(div(rat(9),sq(width)),div(rat(1),mul(rat(4),sq(m))));
const source=json("input/inbox/C_001/endpoint_exact_decimal_input_001.json");
function dec(s){const neg=s.startsWith("-");if(neg)s=s.slice(1);const[a,b=""]=s.split(".");return rat((neg?-1n:1n)*(BigInt(a)*10n**BigInt(b.length)+BigInt(b||"0")),10n**BigInt(b.length));}
const endpointBudget=source.states.find(x=>x.name==="endpoint").x_decimal.reduce((a,s)=>{const v=dec(s);return add(a,[v[0]<0n?-v[0]:v[0],v[1]]);},rat(0));
const checks={
 m_49_20:eq(m,rat(49,20)),R_91_20:eq(R,rat(91,20)),width_21_10:eq(width,rat(21,10)),
 lower_4800_2401:eq(strictLower,rat(4800,2401)),
 lower_above_1:gt(strictLower,rat(1)),
 gap_2399_2401:eq(sub(strictLower,rat(1)),rat(2399,2401)),
 endpoint_budget_exact_7_10:eq(endpointBudget,budget),
 fixed_asymmetry_positive:gt(fixed,rat(0))
};
if(Object.values(checks).some(x=>!x))throw Error("rational geometry mismatch");
put("RADIAL_BAND_CHECK_002.json",{
 utc:new Date().toISOString(),arithmetic:"BigInt exact rational operations only",checks,
 geometric_class:"r=7/2+(7/20)sin(3theta)+sum x_j phi_j; sum|x_j|<=7/10",
 source_geometry:file("input/inbox/C_001/endpoint_exact_decimal_input_001.json"),
 analytic_premise:"pi>3; radial Poincare and complete weak comparison proved in PERSONAL_CONFLUENCE_002.md",
 lower_bound:"c/k^2 > 4800/2401 > 1",coercivity_gap:"(c-k^2)/k^2 > 2399/2401",
 positive_whole_chart_residual_floor:"PROVED_QUALITATIVE_BY_AUTHOR; NUMERICAL_VALUE_UNKNOWN",
 status:"ARITHMETIC_CHECK_ONLY_NOT_INDEPENDENT_THEOREM_CERTIFICATION",
 no_actual_forward_recompute_claim:true
});
put("DEPENDENCY_GRAPH_002.json",{
 recorded_utc:at,status:"AUTHOR_RESEARCH",terminal_verdict:"CHECKPOINT",project_grade:"D_SCOPED_CONSTRUCTION_CLASS",
 nodes:[
 {id:"original",path:"data/cb2d/CB2D-R001-20261016.md",scope:"all original physical quantifiers preserved"},
 {id:"P",path:"input/inbox/P_001/PERSONAL_DERIVATION_001.md",scope:"source/mass join; not accepted general source exclusion"},
 {id:"C",path:"input/inbox/C_001/PERSONAL_CONSTRUCTION_001.md",scope:"exact radial chart and original reflection"},
 {id:"R",path:"input/inbox/R_001/TARGETED_CHALLENGE_001.md",scope:"full source/spectral boundary and local forward continuity"},
 {id:"source_join",path:"results/R015_MAIN/PERSONAL_CONFLUENCE_002.md",scope:"2.2; compatible matrix/mass equalities"},
 {id:"weak_cut",path:"results/R015_MAIN/PERSONAL_CONFLUENCE_002.md",scope:"4; full original-wall H1 cut and k^2 energy"},
 {id:"band",path:"results/R015_MAIN/PERSONAL_CONFLUENCE_002.md",scope:"4-5; radial negative term and exact coercivity"},
 {id:"arith",path:"results/R015_MAIN/RADIAL_BAND_CHECK_002.json",scope:"exact numbers only"},
 {id:"class_excluded",path:"results/R015_MAIN/PERSONAL_CONFLUENCE_002.md",scope:"5; entire present reflection budget"},
 {id:"compact_floor",path:"results/R015_MAIN/PERSONAL_CONFLUENCE_002.md",scope:"6; full nonlinear L2 qualitative floor"},
 {id:"offroot_debt",path:"results/R015_MAIN/PERSONAL_CONFLUENCE_002.md",scope:"7; full trace and body forcing"},
 {id:"decision",path:"results/R015_MAIN/RESULT_002.md",scope:"DROP current fixed-budget terminal construction; stage only"},
 {id:"terminal",status:"U/B/N and complete general N2/X2/X0/M NOT_ESTABLISHED"}
 ],
 edges:[["P","source_join"],["C","source_join"],["original","weak_cut"],["C","weak_cut"],["weak_cut","band"],["arith","band"],["band","class_excluded"],["class_excluded","compact_floor"],["R","compact_floor"],["class_excluded","decision"],["compact_floor","decision"],["offroot_debt","terminal"]],
 numerical_C_certificate_is_not_dependency_of_exclusion:true,
 first_unpaid_arrow:"Actual non-diagonal original-p continuation outside the excluded comparison band, with complete source/trace and cumulative geometry paid."
});
const files=fs.readdirSync(out).filter(n=>/_002\.(md|json|cjs)$/.test(n)&&n!=="CHECKSUMS_002.json").sort().map(n=>file("results/R015_MAIN/"+n));
put("CHECKSUMS_002.json",{created_utc:new Date().toISOString(),algorithm:"SHA256",self_excluded:true,files,prior_001_files_preserved:true});
console.log(JSON.stringify({utc:at,input_packet_files_checked:manifests.reduce((s,m)=>s+m.files.length,0),read_records:reads.length,prior_001_preserved:true,rational_checks:checks,outputs_bound:files.length,scope:"STAGE_CHECKPOINT_NOT_ROUND_STOP"}));
