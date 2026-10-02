import fs from 'node:fs';
const b='results/c018_topology/T004';
for(const n of ['RESUME.md','OPERATIONS_AND_ERRORS.md','ROLE_EXPOSURE.md'])fs.copyFileSync(b+'/'+n,b+'/evidence/PRE_REVIEW_'+n,fs.constants.COPYFILE_EXCL);
const r=JSON.parse(fs.readFileSync(b+'/ROLE_REGISTRY.json'));
for(const role of ['R1','R2']){
 const x=JSON.parse(fs.readFileSync(b+'/evidence/REVIEWER_'+role+'_REQUEST.json'));
 r.roles.push({role,name:x.response.nickname,context:x.response.agent_id,kind:'NONAUTHOR_BOUNDARY_REVIEWER',fork_context:false,status:'ACTIVE',task:'independent exact-packet researched-boundary audit',request:'evidence/REVIEWER_'+role+'_REQUEST.json',packet:'review_packet01/MANIFEST.json',packet_sha256:'168ceeb95bfcbba7eeaa38c0b1a4ff7bb5ba2833149ecb10ed81d93a8b679c9f'});
}
r.updated_utc=new Date().toISOString();r.reviewers_created=2;r.distinct_children_created=5;r.current_open_children=2;r.further_children_permitted=0;
fs.writeFileSync(b+'/ROLE_REGISTRY.json',JSON.stringify(r,null,2)+'\n');
fs.writeFileSync(b+'/RESUME.md',`# C099 / T004 independent boundary review

CHECKPOINT / NO_NEW_TERMINAL_BRIDGE. CB and SC remain UNRESOLVED. Same native lead and topology Goal: 01a0fb2c-a632-7ac3-bb69-45d6ec7d9611. Root alone owns Goal lifecycle, archive and supported pause/readback. No automatic C100.

Substantive bounded competition is complete. Three original authors actually returned and were closed before two fresh nonauthor reviewers were created. Exactly five distinct children total, all fork none, explicit gpt-6-astra/ultra, backend UNKNOWN. No new author branch is authorized. Read ROLE_REGISTRY.json for current review state and exact requests.

Immutable review_packet01 binds 152 files by MANIFEST SHA256 168ceeb95bfcbba7eeaa38c0b1a4ff7bb5ba2833149ecb10ed81d93a8b679c9f. It is a researched-boundary object, not a new theorem submission. Reviewers see no peer reports or verifier verdict. Old source and author scope labels are disclosed exposure, not premises. Preserve the packet and all original drafts unchanged.

A's actual finite nonspherical radial family has exact finite-box geometry, but every MFS field/residual remains uncertified. B's actual coupled real phase condition and conditional parallel-wall full-step reversal do not establish a range inverse or a positive-gap endpoint. C's concrete corrugated/deformed/axial bowls are already excluded by the full C033 contact-angle theorem; both rotational/character and optical-chord antecedents are credited. See REAL_PAIR_AND_FIELDS, SECOND_PHASE_MECHANISM, ATTEMPTS_AND_FAILURES and DEPENDENCY_SCOPE for equations and limitations.

First open arrow: complete actual second-phase correction by joint REAL controls with useful full-response and nonlinear costs, reaching a smooth distinct positive-gap endpoint. One next decision is recorded in RESULT; it does not authorize execution of another stage.

Native T004 memory was initialized before mathematics and links T003 and the same Goal. All 65 initial pins and 17 staged increment pins match. Initial PRE-N2 MISSING navigation was superseded by actual files, never a verdict. Protected old-file baseline is evidence/OLD_BOUNDARY_HASHES.json. Final byte rechecks and review responses remain to be saved.

Verifier NOT_SUBMITTED, zero actual calls; NOT_FORMALIZED. No service rejection or acceptance exists. No owned author request remains; two reviewer requests are active. Hidden upstream queues UNKNOWN. FINAL_READY is not yet written. Finish exact independent reports, necessary scoped correction gates, actual closure of reviewers, artifact/protected-boundary checks, then write only current T004/FINAL_READY.json. Root alone actually pauses the Goal.
`);
fs.appendFileSync(b+'/ROLE_EXPOSURE.md',`\n## Actual review transition\n\nAll three authors returned and were actually closed before R1 Kepler and R2 Franklin were created, each fork none with explicit Astra Ultra. Exact requests and native identifiers are in evidence/REVIEWER_R1_REQUEST.json and REVIEWER_R2_REQUEST.json. Both receive the same immutable boundary object and complete dependencies, no each-other material and no service verdict (none exists). The object necessarily contains author scope/error labels and historical source labels; reviewers must record actual exposure and reconstruct proofs rather than rely on those labels. The lead is history-aware and remains the synthesis author. No reviewer is used as a parallel whole-target lead. Exactly five child contexts exhaust the cap.\n`);
console.log(JSON.stringify({reviewers:r.roles.slice(-2),registry:r.updated_utc}));
