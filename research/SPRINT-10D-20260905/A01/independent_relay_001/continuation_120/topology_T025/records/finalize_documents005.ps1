param([switch]$Adjudicated)
$ErrorActionPreference='Stop'
if(-not $Adjudicated){throw 'Lead must first read and adjudicate both complete packet005 reports'}
$base=Join-Path (Get-Location) 'results/c018_topology/T025'
$enc=[Text.UTF8Encoding]::new($false)
foreach($role in @('A','B','C','R1','R2')){
 $file=Join-Path $base ('prompt_lineage/close_'+$role+'_return.json')
 if(-not(Test-Path -LiteralPath $file)){throw ('Actual close return absent '+$role)}
 $ret=Get-Content -LiteralPath $file -Raw|ConvertFrom-Json
 if(-not $ret.previous_status.completed){throw ('Close not from completed state '+$role)}
}
foreach($role in @('R1','R2')){
 if(-not(Test-Path -LiteralPath (Join-Path $base ('reviews/'+$role+'/REPORT_PACKET005.md')))){throw 'Final exact report absent'}
}
function Write-New([string]$name,[string]$text){
 $p=Join-Path $base $name
 if(Test-Path -LiteralPath $p){throw ('immutable final destination exists '+$name)}
 [IO.File]::WriteAllText($p,$text+[Environment]::NewLine,$enc)
}
$binding='3e3247b3a9731deef8e2eec43ee03a1d09a36443db21f9a2992819c516660d5c'
if((Get-FileHash -LiteralPath (Join-Path $base 'review_packet005/BINDING.json')).Hash.ToLower() -ne $binding){throw 'Selected binding changed'}
Write-New 'RESULT.md' @'
本轮没有构造同一原始单位平面波下远场相同的两个不同合法材料，也没有得到受完整误差控制的近根。得到的几何唯一性结论限于同轴且轴线平行入射方向的长旋转椭球，允许中心、焦距和大小同时变化；另一个精确球形径向微扰族虽有满足一阶正通量矩阵的壳层场，完整高阶通量却排除其整个物理轴对称特征空间的匹配。后一结论给出具体相反符号机制，但其小几何邻域原已被旧的正问题连续性排除。CB、SC 均仍未解决。

Terminal verdict: CHECKPOINT. Same finite C120/T025; no automatic C121.

## Exact selected conclusions and actual geometry

| Object | Complete conclusion | Geometry/source and limitation |
|---|---|---|
| A | Equal complete complex farfields for the same unit plane force equal center, focal length and size | D(z,f,a): rho²/[f²(a²-1)]+(y3-z)²/[f²a²]<1, f>0,a>1, SAME fixed axis parallel d. Full focal L2 density and analytic essential support identify different focal segments; old confocal energy then identifies size. No spheres f=0, transverse-axis variant, common external material or arbitrary radial partner is added. |
| B | Exact actual nonspherical radial shell/eigenfield has M_A=M_B positive definite | Before common scale sqrt(lambda): r_A=a+sigma(epsilon)+epsilon mu; r_B=b+sigma(epsilon)+eta(epsilon)P3(mu). Actual full spectral projection, actual normals/area and entire eigenfields. These are shell fields, not a freely assigned q_B[p]. |
| C | A fixed finite higher plane-annihilator has negative flux on B's selected field for small positive epsilon | Excludes every nonzero scalar multiple of this selected normal from physical q_B[p]. Complete finite-jet remainder and Cauchy gluing are paid. |
| D | Two exact real forms have opposite signs on the COMPLETE physical axial eigenspace, so the same nested materials have unequal original-plane farfields | An even finite polynomial makes its differential operator real. Both fluxes factor exactly through Im(conjugate(A)B), including vanishing/epsilon-dependent phases. Full axial spectral gap and physical rotational symmetry are proved. Full 3D seed dimension eight is not confused with axial dimension two. This is not new geometric coverage beyond old continuity. |

Every listed material is ball-like, with connected whole boundary and connected own exterior; the B/D pair has a strict positive gap and is distinct. The fixed original k,d are restored by x=Oy/k. Only scattered fields are outgoing. Complete walls, source coefficient one and all actual angular modes remain; no auxiliary homotopy source is used.

## Evidence and contribution

The selected exact object is review_packet005, BINDING SHA256 3e3247b3a9731deef8e2eec43ee03a1d09a36443db21f9a2992819c516660d5c. Two distinct independent nonauthors reconstructed its full A/B/C/D statements, proofs and carrying dependencies; their separately frozen reports and lead adjudication are bound in REVIEW_COVERAGE.md. They found no carrying gap within the stated standard PDE/spectral dependency level. This is independent informal audit, not service acceptance or formal verification.

Known permission denials were not retried. Current service requests: 0; NOT_SUBMITTED. Formalization: NOT_FORMALIZED. No accepted P1/P2/global D1 promotion is made. A is a scoped rigidity proof with a targeted changed-focal-support increment relative to inspected confocal predecessors. B-C-D supply a concrete mechanism test, not an expanded construction range. Full-corpus firstness and worldwide novelty remain UNKNOWN.

C048's all-m/common-external-component confocal theorem is not blanket-subsumed by A. C087 polynomial flux and complete Cauchy-jet identities are OLD/REUSE. C103/C104 seed arithmetic and ordinary spectral/forward facts retain exact old scopes; no inverse, degree, or old verdict is imported. C119's dynamic/F route remains frozen as a research decision, not disproved.

Finite cap interpolation, its Gram/source-growth follow-through, the optional transverse-translation corollary and the nonspheroidal pole tests are preserved AUTHOR_RESEARCH outside the reviewed A-D declaration. No small residual is called a nearroot.

## First open arrow and one next decision

First original-target open arrow: a known complete own-wall original-plane response still does not supply a second distinct, smoothly closed nonspheroidal REAL complex-zero wall with full Cauchy/outgoing compatibility and positive geometric margins.

One next decision: freeze automatic continuation of the present finite-source/prolate-generator and tested shell-family route at that full second-wall gap; any future expressly authorized discovery should address that static whole-wall problem without requiring a prevalidated inverse or nearroot. This turn does not launch or promise C121.

All three authors and both reviewers have returned and been normally closed with actual receipts. Owned service pending count is zero; hidden backend/global queues and legacy34478 remain UNKNOWN and untouched. Goal status is not attested by mathematical prose: the outer owner alone performs supported pause/readback and private archive.
'@
Write-New 'STATEMENT.md' @'
# Exact statement index — C120 scoped results

The authoritative frozen declarations are review_packet005/STATEMENT.md, STATEMENT_A.md, STATEMENT_C.md and STATEMENT_D.md. The wrapper includes the exact B existence statement. They must be read with the full fifteen-file dependency boundary in that packet.

A is same-axis incident-aligned prolate injectivity, including changed centers/foci. B is genuine shell first-sign compatibility. C is the selected-normal-line higher-flux exclusion. D is the complete physical axial-space signed obstruction on that same small family. None is the original general CB/SC theorem or an exact same-data pair. Terminal stage verdict CHECKPOINT; no service or formal acceptance is asserted.
'@
Write-New 'PROOF.md' @'
# Exact proof index

Complete proofs: review_packet005/PROOF_A.md, PROOF_B.md, PROOF_C.md, PROOF_D.md.
All carrying dependencies: DEFINITIONS_AND_INTERFACES_B.md, EXACT_SEED_B.md, ENDPOINT_DETAIL_A.md, DEPENDENCIES_AND_DELTA_A.md, DEPENDENCIES_C.md, DEPENDENCIES_D.md, DEPENDENCY_SCOPE.md and the exact statements in that SAME packet. BINDING.json fixes all fifteen mathematical files and source provenance.

No outline or reviewer report substitutes for these proofs. The two current independent reconstructions bind this entire object, including new C/D, separately from packets001–004. Their reports are evidence of reconstruction, not proof premises. No blueprint_verified or Lean artifact is claimed.

Unclosed construction derivations remain in lead001–010, authors/A,B,C and ACTUAL_DERIVATION.md. In particular no complete nonspheroidal second wall is obtained from finite cap moments or a source-norm diagnostic.
'@
Write-New 'DEPENDENCY_SCOPE.md' @'
# Final carrying scope and exact provenance

Selected object: review_packet005, BINDING SHA256 3e3247b3a9731deef8e2eec43ee03a1d09a36443db21f9a2992819c516660d5c. Its full statement/proof/dependency corpus is self-contained at the declared standard fixed-smooth-domain elliptic/trace, compact spectral/analytic perturbation, ODE and elementary analytic/Fourier uniqueness level. No historical verdict or model agreement is a premise. No C095 real inverse, topology surgery, auxiliary SECTION or old winding is used.

A reuses the confocal separation/high-tail contradiction and adds complete own-response focal density, arbitrary-exponential summability, endpoint-safe projection, interior analyticity/full support and Fourier identification. Directed FULL predecessor reads include C048 argument efdccb1ca9bc6938dc7140c1c0c956a936cee9a1, C097 proof d8f1be2585dbfb473eaaccebdb572f655985c3f3 and C106 proof 875c39e01fc981675139f32d7f035aac80a9a53f. C048 has different all-m/common-external-component scope; no blanket strengthening is claimed.

B carries only the exact complete seed spectrum from C103/C104, fully reproduced, and actual spectral-family construction. The high tail is excluded analytically, not by finite computation. C/D reuse the complete polynomial-annihilator flux and jet interface explicitly present in C087 A2 HIGHER_ORDER_FOLLOWTHROUGH, OID b259829474be7b0af502987c3a1d8bb3e92e3cc5, read FULL. Their actual signed first variation, finite selector and real-form conflict on this family are derived in full. D supplies no new geometric neighborhood beyond ordinary continuity, as lead010 explains.

Whole C107 corpus firstness is unadjudicated; keyword/index hits are navigation only. Other historical proofs reported FULL by an author are not automatically lead FULL reads. The 1109-entry initial/final input comparison is BYTE_ONLY. Root proposals are author contributions, not independent review. Public paper corpora and private runtime streams are not included in these mathematical packets; no new public retrieval was used.

Original packets001–004, both original reports, all subsequent distinct reports, mistakes and runtime failures remain immutable. Packet002's unqualified axial-data sentence and other overbroad prose were corrected only in packet003 and carried unchanged thereafter. Later C/D do not inherit earlier review acceptance. Service NOT_SUBMITTED; NOT_FORMALIZED.
'@
Write-New 'RESUME.md' @'
# Safe C120/T025 resume record

Finite current work is complete at a researched boundary. Do not auto-start C121, reopen the old multicomponent context, or change Goal/Git/configuration. Same topology reference 01a0fb2c-a632-7ac3-bb69-45d6ec7d9611; no lifecycle action was made by this lead.

Read RESULT.md, review_packet005 full A-D corpus, REVIEW_COVERAGE.md and actual final role/request records. All three authors and both independent reviewers returned and closed. Known denied memory/search/fresh services remain uncalled; current service calls/pending zero. Hidden backend/global queue and legacy34478 UNKNOWN.

A gives scoped same-axis prolate injectivity; B constructs a genuine positive-first-matrix shell field; C and D then show its stronger physical incompatibility, with D covering the complete actual axial eigenspace. No new geometric coverage is claimed for D. No original-plane matching pair, nearroot or protected construction range exists from this work. CB and SC remain UNRESOLVED.

First remaining arrow: complete real nonspheroidal second zero wall for the same actual own-exterior original-plane field, including full Cauchy identification and legal positive gap. The one next decision is to freeze automatic continuation of the present generator/tested family; future explicit discovery may examine that whole-wall problem without assuming an already verified inverse.

Packet001 was not dispatched. Packet002 has first reviews and explicit literal corrections; packet003 binds the A/B repair; packet004 adds selected-line C; packet005 adds complete physical axial D. Preserve all versions. Do not transfer these reports to the unreviewed Gram-cost application, optional transverse-axis corollary or general CB/SC conclusion.
'@
Write-New 'PAUSE.md' @'
# Mathematical safe handoff — not a Goal status assertion

Current finite C120/T025 is safely saved. Actual normal-close returns exist for authors A/B/C and independent reviewers R1/R2. Owned model work has returned; owned service requests were never issued. No in-flight proof/certificate was killed. Legacy34478 and hidden/global queues remain UNKNOWN and untouched.

The mathematical lead made no Goal/Git/GitHub/canonical/configuration/account/service actions and does not attest current control-plane Goal status. Root alone performs supported pause/get readback on the same topology Goal and one private additive archive. FINAL_READY.json records safe_to_pause only after final integrity; it is not a fabricated pause result.

Local CHECKSUMS covers current-stage local artifacts. Necessary mathematical JSON/JSONL outputs have exact text aliases with source hashes; raw private model streams/public corpora are not added. All earlier stage files and 1109 frozen input bindings remain unchanged. No automatic C121 or background monitor is requested.
'@
Write-New 'DEPENDENCY_GRAPH.mmd' @'
flowchart TD
  F[Fixed original unit-plane exterior problem] --> A0[Complete prolate separation and fixed-body DtN]
  A0 --> A1[All-order focal density and endpoint projection]
  A1 --> A2[Analytic full support and Fourier identification]
  A2 --> A3[Old confocal high-mode contradiction]
  A3 --> TA[Scoped coaxial prolate injectivity A]
  S[Complete round seed: full 8, axial 2] --> B0[Actual mass-energy spectral projection and IFT]
  B0 --> B1[Exact nonspherical shell and real basis]
  B1 --> B2[Actual positive first matrix B]
  O[Old polynomial outgoing flux and complete jets] --> C0[Actual signed first intensity m]
  B1 --> C0
  B2 --> C0
  C0 --> C1[Fixed finite polynomial and exact finite-order remainder]
  C1 --> TC[Selected normal-line exclusion C]
  C0 --> D0[Even polynomial and real differential operator]
  D0 --> D1[Opposed exact phase-product forms]
  B1 --> D2[Complete axial complementary spectral gap]
  D1 --> TD[Same-family actual original-plane pair exclusion D]
  D2 --> TD
  F --> TD
  OLD[Old seed nonmatching plus forward continuity] --> LIMIT[D adds mechanism, no new geometric coverage]
  TD --> LIMIT
  TA --> GAP[General nonspheroidal complete second wall remains open]
  LIMIT --> GAP
  GAP --> CBSC[CB and SC unresolved]
'@
$roles=Get-Content -LiteralPath (Join-Path $base 'ROLE_REGISTRY.initial.json') -Raw|ConvertFrom-Json
foreach($r in $roles.roles){$r.status='COMPLETED_AND_CLOSE_RETURNED'}
$roles.observed_utc=[DateTime]::UtcNow.ToString('o')
$roles|Add-Member -NotePropertyName lifecycle_scope -NotePropertyValue 'Actual current owned roles only; all final close receipts saved' -Force
Write-New 'ROLE_REGISTRY.json' ($roles|ConvertTo-Json -Depth 12)
$requests=@()
foreach($f in (Get-ChildItem -LiteralPath (Join-Path $base 'prompt_lineage') -File | Where-Object {$_.Name -match '([._])args\.json$'} | Sort-Object Name)){
 $retName=$f.Name -replace '([._])args\.json$','$1return.json'
 $retPath=Join-Path $f.DirectoryName $retName
 if(-not(Test-Path -LiteralPath $retPath)){throw ('request return missing '+$f.Name)}
 $kind=if($f.Name.StartsWith('spawn_')){'spawn_agent'}elseif($f.Name.StartsWith('close_')){'close_agent'}elseif($f.Name.StartsWith('wait')){'wait_agent'}else{'send_input'}
 $requests+=[ordered]@{kind=$kind;args=('prompt_lineage/'+$f.Name);args_sha256=(Get-FileHash -LiteralPath $f.FullName).Hash.ToLower();return=('prompt_lineage/'+$retName);return_sha256=(Get-FileHash -LiteralPath $retPath).Hash.ToLower();actual_return_saved=$true}
}
Write-New 'REQUEST_RECORD.json' ([ordered]@{utc=[DateTime]::UtcNow.ToString('o');native_requests=$requests;count=$requests.Count;spawn_count=@($requests|Where-Object kind -eq 'spawn_agent').Count;service_issued=0;service_returned=0;service_pending=0;owned_roles_pending=0;known_denied_tools_retried=$false;legacy34478='UNKNOWN_UNTOUCHED';global_backend_queue='UNKNOWN';source_path_clarification='Resolved by actual workspace records/ROOT_SCOPE_AND_REVIEW008.md, no mathematical dependency pending';wrapper_errors='records/ADDITIONAL_TOOL_ERRORS.md and POST_PACKET004_PROGRESS.md; no nested call on syntax failure'}|ConvertTo-Json -Depth 12)
Write-New 'STATE_DELTA.json' ([ordered]@{problem_id='c018_topology/T025';stage='C120';terminal_verdict='CHECKPOINT';same_native_goal='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611';new_goal_or_lead=$false;CB='UNRESOLVED';SC='UNRESOLVED';P2='NOT_ACHIEVED';P1='NOT_ACHIEVED';scoped_rigidity='A and D complete scoped proofs with independent informal audit; no service promotion';actual_matching_state_increment=0;protected_construction_range_increment=0;D_new_geometric_coverage=$false;first_open_arrow='Complete distinct nonspheroidal real second zero wall for same actual original-plane field';next_decision='Freeze automatic present generator/tested-family continuation; future explicit discovery only on full static second-wall problem';packet='review_packet005';packet_binding_sha256=$binding;service='NOT_SUBMITTED';service_calls=0;formalization='NOT_FORMALIZED';authors=3;reviewers=2;all_owned_closed=$true;Goal_actions=0;Git_actions=0;known_denial_retries=0;backend='UNKNOWN';legacy34478='UNKNOWN_UNTOUCHED';automatic_C121=$false;canonical_promotion=$false}|ConvertTo-Json -Depth 10)
Write-New 'TASK_TO_RESULT.md' @'
# Visible task to exact result map

| Role/task | Actual result and boundary | Exact evidence |
|---|---|---|
| A construction | Full one-prolate-wall line density; analytic focal support identifies changed center/focus; arbitrary second wall unclosed | authors/A/001-007, lead005-006; packet005 A |
| B static rigidity | Full physical M necessity; exact spectral shell countertest with positive M; no free assignment to q_B[p] | authors/B/001-007; packet005 B |
| C physics/prior/analytic step | Complete two-wall source range, cap/source-growth limits, endpoint-safe logarithmic projection; targeted old-scope corrections | authors/C/000-010; endpoint detail in packet005; Gram application outside review |
| Lead/root same-object follow-through | Exact higher negative flux, then even real operator and complete axial-space sign conflict; no new geometry coverage | root007/009 author inputs; lead007-010; packet005 C/D |
| R1 and R2 independent review | Separate first reports, A/B repair addenda, new C reports and new D reports; no peer/verifier exposure | reviews/R1 and reviews/R2 with exact bindings; no new reviewer context |
| Service/formalization | No request made; known refusals respected | REQUEST_RECORD; NOT_SUBMITTED, NOT_FORMALIZED |

Visible prompts are saved before dispatch in prompt_lineage with actual returns afterward. Revisions use the same three author/two reviewer contexts; all authors closed before first reviewers. No hidden thought, private runtime stream or credential is exported. The root's archive/lifecycle role is separate from every mathematical role.
'@
[ordered]@{final_documents_written=$true;packet=$binding;request_count=$requests.Count;all_roles_closed=$true}|ConvertTo-Json

