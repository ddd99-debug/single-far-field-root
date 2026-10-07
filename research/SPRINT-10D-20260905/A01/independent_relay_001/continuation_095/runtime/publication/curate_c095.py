"""C095 exact additive source curation. No Git/network write or approval."""
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
import csv, hashlib, importlib.util, json, re, sys, zipfile

H = Path(__file__).resolve().parent
A = H.parents[1]
R = A.parent
REPO = R.parents[3]
native_plain = R / '.runtime/c018_native_lead_001/generation/staged_continuation/continuation_095'
S = Path('\\\\?\\' + str(native_plain).replace('/', '\\'))
P = S / 'phase089'
OUT = A / 'phase089'
BASE = '97593d915cfe8ff095c889f64cd5d113aa6d0c26'
CANDIDATE = 'b4967d7ef36138eab49376563c45348ac0b0be41'
SHA = lambda b: hashlib.sha256(b).hexdigest()
load = lambda f: json.loads(f.read_bytes().decode('utf-8-sig'))
now = lambda: datetime.now(timezone.utc).isoformat()

def need(ok, message):
    if not ok:
        raise RuntimeError(message)

def save(file, value):
    file.parent.mkdir(parents=True, exist_ok=True)
    with file.open('x', encoding='utf-8', newline='\n') as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2)
        stream.write('\n')

def write(file, text):
    file.parent.mkdir(parents=True, exist_ok=True)
    with file.open('x', encoding='utf-8', newline='\n') as stream:
        stream.write(text.rstrip() + '\n')

def copy(raw, dest):
    dest.parent.mkdir(parents=True, exist_ok=True)
    with dest.open('xb') as stream:
        stream.write(raw)

sys.path.insert(0, str(H))
from c095_contract import privacy_guard
class Adapter:
    need = staticmethod(need)

terminal = load(A/'runtime/native_execution_001/TERMINAL.json')
process = load(A/'runtime/ROOT_CLOSE_PROCESS_OBSERVATION.json')
boundary = load(S/'BOUNDARY.json')
status = load(P/'STAGE_STATUS.json')
need(terminal['session_uuid'] == boundary['native_session'] and terminal['ordinal'] == 1
     and terminal['exit_code'] == 0 and not terminal['auto_redispatch'], 'Native identity/exit')
need(datetime.fromisoformat(now()) < datetime.fromisoformat(boundary['hard_end_utc']), 'C095 time boundary')
need(not process['remaining_owned_processes'] and not process['original_uuid_matched_processes'], 'Owned process still active')
need(status['active_children'] == 0 and status['completed_child_roles'] == 4
     and status['fresh'] == {'dispatched':0,'completed':0,'pending':0}, 'Pending work or fresh')
need(all(row['state'] == 'completed' and row['model'] == 'gpt-6-astra'
         and row['reasoning_effort'] == 'ultra' for row in status['roles']), 'Role state/configuration')

expected_inputs = {
 'SUBMITTED_STATEMENT_REQ1.md': (3402,'1f75d9a389b32b2184de16ba1e7c84cca938ca51f04b5e5db164cf5f6e589a7d'),
 'SUBMITTED_PROOF_REQ1.md': (241988,'77ed711cf3013da6a46cd129a01d5152e0e030ff84996027ce35bbcc2e7f7e1f'),
 'ERRATA.md': (1499,'bc34be4d2cee95cd101802604f3303ac28a59a60ce450866fd920bba235dfd4a')}
for name,(size,digest) in expected_inputs.items():
    raw = (S/'input/frozen_candidate'/name).read_bytes()
    need(len(raw)==size and SHA(raw)==digest, 'Frozen candidate bytes: '+name)

native_manifest = (P/'CHECKSUMS.sha256').read_bytes()
manifest_rows = []
for line in native_manifest.decode().splitlines():
    digest, name = line.split('  ',1)
    f = P/name
    need(f.is_relative_to(P) and f.is_file() and SHA(f.read_bytes())==digest, 'Native manifest: '+name)
    manifest_rows.append({'path':name,'sha256':digest,'bytes':f.stat().st_size})
need(len(manifest_rows)==700, 'Final native manifest entry count')

pdf_raw=(P/'manuscript/main.pdf').read_bytes()
zip_raw=(P/'C095_specialist_packet_v1.zip').read_bytes()
need(len(pdf_raw)==596895 and SHA(pdf_raw)=='6ad27ab3c21e6997ee481a1652713f13498971033ac32e48afd0250bd5536426','Final PDF binding')
need(len(zip_raw)==749895 and SHA(zip_raw)=='8b626c9388b5515f60a8777398a89b05bc40d8c1e34bd2a6d4ef75a1f819e7d7','Final ZIP binding')
packet=P/'expert_packet'
zip_checks=[]
with zipfile.ZipFile(P/'C095_specialist_packet_v1.zip') as z:
    need(z.testzip() is None and len(z.namelist())==49, 'ZIP CRC/count')
    prefix='C095_specialist_packet/'
    need(all(n.startswith(prefix) for n in z.namelist()),'ZIP unexpected directory prefix')
    need({n.removeprefix(prefix) for n in z.namelist()}=={f.relative_to(packet).as_posix() for f in packet.rglob('*') if f.is_file()},'ZIP inventory')
    for name in z.namelist():
        raw=z.read(name)
        need(raw==(packet/name.removeprefix(prefix)).read_bytes(),'ZIP payload mismatch: '+name)
        zip_checks.append({'path':name,'bytes':len(raw),'sha256':SHA(raw)})
for line in (packet/'CHECKSUMS.sha256').read_text().splitlines():
    digest,name=line.split('  ',1)
    need(SHA((packet/name).read_bytes())==digest, 'Packet manifest mismatch: '+name)
need(len((packet/'CHECKSUMS.sha256').read_text().splitlines())==48,'Packet checksum count')

# Core payloads are copied first; immutable old drafts identical to these are
# represented by exact aliases rather than republished duplicate bytes.
all_files=sorted([f for f in P.rglob('*') if f.is_file()],
                 key=lambda f:(f.relative_to(P).parts[0]=='review_freeze',f.relative_to(P).as_posix()))
included=[]; excluded=[]; prepared=[]; known={}; local_binary=[]
for f in all_files:
    name=f.relative_to(P).as_posix(); raw=f.read_bytes(); reason=None; alias=None
    low=name.lower(); parts=name.split('/')
    if f.suffix.lower() in {'.pdf','.zip','.png','.jpg','.jpeg','.gif','.webp','.bin','.jsonl','.toml','.ini','.env'}:
        reason='Binary, environment or transcript stays local; unchanged author-branch policy forbids binary archive.'
        if name in {'manuscript/main.pdf','C095_specialist_packet_v1.zip','expert_packet/manuscript/main.pdf'}:
            local_binary.append((name,raw))
    elif name.startswith('private_metadata/'):
        reason='Private metadata/native memory-tool receipts stay local, separate from mathematical evidence.'
    elif name.startswith(('build003/','reviews/R2/clean_build/','reviews/R2/v003_clean_build/')):
        reason='Duplicate compiler/reviewer build workspace stays local; exact source bindings, build logs and receipts are archived.'
    elif name.startswith('review_freeze/v001/') and f.name!='INCOMPLETE_COPY_ERROR.md':
        reason='Explicitly incomplete, never-reviewed v001 copy remains local; failure note and complete v002/v003 bindings retained.'
    elif f.name in {'BRIEF.md','COMMON_INPUT.md'}:
        reason='Operational role instructions are not proof dependencies; authorized user task and actual read/binding reports retained.'
    elif name in {'reviews/R2/rebuilt_pdf.txt','reviews/R2/rebuilt_pdf_converged.txt','reviews/R2/supplied_pdf.txt','reviews/R2/v003_rebuilt_pdf.txt','reviews/R2/v003_supplied_pdf.txt'}:
        reason='Duplicate extracted manuscript text stays local; complete equivalence comparisons and hashes retained.'
    elif name=='CHECKSUMS.sha256':
        alias='native_evidence/NATIVE_STAGE_CHECKSUMS.sha256'
    elif f.suffix.lower() in {'.aux','.toc','.out'}:
        reason='Generated reference artifacts stay local; final stability hashes and successful compiler logs retained.'
    elif len(raw)>1000000 or b'\x00' in raw:
        reason='Author-branch size/UTF-8 policy exclusion; original local bytes retained.'
    if not reason:
        try:raw.decode('utf-8')
        except UnicodeDecodeError:reason='Non-UTF8 original stays local under unchanged author-branch policy.'
    if not reason:
        privacy_guard(Adapter,f,raw)
        if name.startswith('review_freeze/') and SHA(raw) in known:
            reason='Exact immutable review-freeze duplicate; reconstruct byte-for-byte using the archive alias.'
            alias=known[SHA(raw)]
    if reason:
        excluded.append({'native_relative_path':name,'bytes':len(raw),'sha256':SHA(raw),'reason':reason,'byte_equal_archive_alias':alias})
        continue
    dest=alias or name
    prepared.append((raw,OUT/dest))
    known.setdefault(SHA(raw),dest)
    included.append({'native_relative_path':name,'archive_relative_path':'phase089/'+dest,'bytes':len(raw),'sha256':SHA(raw)})

# Only scope-bearing historical items are recopied; all others are immutable
# baseline objects with exact source aliases in the complete pinned input table.
c094_keep={'AUDIT_REPORT.md','PROOF_OBLIGATION_LEDGER.md','PARAMETER_DEPENDENCY.md',
 'J1364_EXPOSITION_SCOPE.md','EXPERT_READING_GUIDE.md','INDEPENDENCE_AND_INPUT_LOG.md',
 'DEPENDENCY_COVERAGE_TABLE.md','DEPENDENCY_GRAPH.mmd','FINAL_BINDING.json',
 'FINDING_REGISTER.json','ERRATA_AND_TOOL_HISTORY.md','REPRO.md'}
c094_review_names={'FIRST_REPORT.md','FIRST_REPORT_BINDING.json','POST_FIRST_COMPARISON.md',
 'POST_FIRST_CROSSCHECK.md','POST_FIRST_CROSSCHECK_BINDING.json','FINAL_CROSS_MODULE_SYNTHESIS.md',
 'FINAL_CROSS_MODULE_BINDING.json','INFINITE_TAIL_AND_HILBERT_AUDIT.md',
 'INDEPENDENT_DERIVATION.md','EXPOSURE_LOG.json','EXPOSURE_LOG.md','READ_EXPOSURE.json',
 'INDEPENDENT_ASSEMBLY_BINDING.json','INDEPENDENT_CERTIFICATE.json','independent_matrix_certificate.py',
 'ANALYTIC_RATIONAL_CHECKS.json','analytic_rational_checks.py','CERT.json','radial_replay.json'}
input_aliases=[]
for f in sorted((S/'input').rglob('*')):
    if not f.is_file():continue
    name=f.relative_to(S).as_posix(); raw=f.read_bytes(); after=name.removeprefix('input/c094_audit/')
    selected=(name.startswith(('input/frozen_candidate/','input/c093_evidence/')) or name=='input/ORIGINAL_PROBLEM.md'
              or name.startswith('input/c094_audit/') and (after in c094_keep or after.startswith('reviews/') and f.name in c094_review_names))
    row={'native_input_path':name,'bytes':len(raw),'sha256':SHA(raw),'copied':selected,
         'baseline_object':'candidate '+CANDIDATE if name.startswith('input/frozen_candidate/') else 'audit '+BASE if name.startswith('input/c094_audit/') else 'exact input binding'}
    input_aliases.append(row)
    if selected:
        privacy_guard(Adapter,f,raw)
        need(len(raw)<=1000000 and b'\x00' not in raw,'Historical policy scope')
        raw.decode('utf-8')
        prepared.append((raw,OUT/name))
        included.append({'native_relative_path':'../'+name,'archive_relative_path':'phase089/'+name,'bytes':len(raw),'sha256':SHA(raw)})

for name in ['USER_ATTACHMENT.md','BOUNDARY.json','INPUT_BINDING.json','REMOTE_DELTA.json',
             'ROOT_BIBLIOGRAPHY_QA.md','ROOT_CERTIFICATE_SOURCE_BYTES_NOTE.md','ROOT_PDF_QA_DRAFT_001.md',
             'ROOT_PDF_QA_V003.md','ROOT_PUBLICATION_POLICY_NOTE.md']:
    raw=(S/name).read_bytes(); privacy_guard(Adapter,S/name,raw)
    prepared.append((raw,OUT/'native_evidence'/name))
    included.append({'native_relative_path':'../'+name,'archive_relative_path':'phase089/native_evidence/'+name,'bytes':len(raw),'sha256':SHA(raw)})

need(not OUT.exists(),'Do not overwrite any existing final stage')
OUT.mkdir()
for raw,dest in prepared:copy(raw,dest)
for name,raw in local_binary:copy(raw,OUT/name)
save(A/'ARCHIVE_CURATION.json',{'schema':'c095-source-curation-v1','observed_utc':now(),
 'candidate':CANDIDATE,'audit_baseline':BASE,'exact_copied':included,'local_only_or_alias':excluded,
 'native_manifest_sha256':SHA(native_manifest),'native_manifest_checked_files':len(manifest_rows),
 'native_manifest_no_mismatch':True,'extended_windows_paths_used':True,
 'initial_nonextended_path_probe':{'unreadable_entries':15,'cause':'Windows path length; all 700 verified using supported extended paths; no mathematical/source mismatch'},
 'historical_inputs':input_aliases,'historical_verdicts_not_reused_as_proof':True,
 'no_raw_native_logs_or_memory_or_account_or_third_party_fulltext':True,'binary_delivery_local_only':True})
save(A/'ROOT_FINAL_ZIP_READBACK.json',{'observed_utc':now(),'sha256':SHA(zip_raw),'bytes':len(zip_raw),
 'entries':49,'checksummed_payloads':48,'CRC':'PASS','all_entries_match_complete_packet_tree':True,
 'payloads':zip_checks,'packet_NOT_SENT':True,'local_only':True})
save(A/'GOAL_PAUSE_CONFIRMATION.json',{'observed_utc':'2026-10-01T20:28:02Z',
 'interface':'update_goal(status=paused), then get_goal','status':'paused',
 'goal_id':boundary['goal_id'],'actual_tool_updatedAt':1790886482,'resume_api_called':False,
 'goal_rebuilt':False,'goal_complete':False,'database_write':False})
save(A/'EXECUTION_TERMINAL.json',{'observed_utc':now(),'T0':boundary['T0'],'hard_end_utc':boundary['hard_end_utc'],
 'native':terminal,'owned_process_observation':process,'four_child_roles_completed_at':status['utc'],
 'pending_owned_work':0,'fresh_dispatched':0,'fresh_completed':0,'fresh_pending':0,
 'backend_queue':'UNKNOWN','native_exec_is_Goal_resume':False,'Goal_actual_status':'paused',
 'automatic_next_stage':False,'C096_started':False,'effective_backend_identity':'UNKNOWN'})
save(A/'ROOT_SCOPE_CHECK.json',{'observed_utc':now(),'candidate':CANDIDATE,'audit_baseline':BASE,
 'editorial_status':'COMPLETE_READY_FOR_SPECIALIST_EXAMINATION','original_canonical_status':'UNRESOLVED_UNCHANGED',
 'manuscript_edition':'v003','frozen_originals_changed':False,
 'R1_report_sha256':SHA((P/'reviews/REVISION_EQUIVALENCE.md').read_bytes()),
 'R2_report_sha256':SHA((P/'reviews/COMPLETENESS_AND_PACKAGE.md').read_bytes()),
 'new_fresh':0,'Lean':'NOT_FORMALIZED','M1_identified_by_new_reviews':False,'declared_M1':0,
 'source_map_rows':232,'formal_objects':60,'classification':{'E0':87,'E1':38,'M1':0},
 'canonical_write_performed':False,'external_contact':False,'public_release':False,
 'author_identity':'TO_BE_CONFIRMED','new_theorem_service_acceptance':False,'pending_owned_work':0})

write(A/'RESULT.md',f'''# C095: private manuscript and explicit erratum

**Completed for specialist examination; editorial checkpoint only.** The fixed mathematical candidate is `{CANDIDATE}` and the fixed independent-audit baseline is `{BASE}`. Original canonical status stays **UNRESOLVED**. No new mathematical service acceptance, formalization, external expert assessment, public release or terminal promotion occurred.

The false literal whole-product claim at frozen line1364 is explicitly corrected. Operator derivatives are bounded separately; the complete Leibniz bound includes every input derivative. The actual same-width map is A_tau^(r+1/4) to A_tau^(r-3/4), with downstream r=0,4 and the fixed twelve-derivative neighbourhood. The minimal full proof changes only that sentence and its domain conversion after original1369. The common-scaling countertest, exact diff and downstream table are provided.

Two new nonauthor contexts reconstructed revision equivalence and completeness. They found two E1 scope omissions (the interior modulus interval and actual outer-X1/terminal-tau scope), corrected by the original editor and independently rechecked. Other closed findings concern guide locators, old-evidence disclosure, three-pass clean build and one final LF in the literal certificate fence. The final classification has87 E0 and38 E1 records; no M1 or new carrying gap was identified within their actual coverage. This is a scoped informal editorial review, not external peer review or a new fresh verdict. Immutable first reports and failures are retained.

## Delivered objects

- [Minimal corrected proof](phase089/revision/CORRECTED_PROOF_MINIMAL.md), [exact diff](phase089/revision/MINIMAL_CORRECTION.diff), [erratum](phase089/revision/ERRATUM_1364.md).
- [English LaTeX manuscript](phase089/manuscript/main.tex), twelve inputs with complete appendices; anonymous **Draft for specialist review**. All original hypotheses, complete complex far field, same unit plane wave, infinite tails, finite parameter order, real torus response, simultaneous degree root and own-exterior physical endpoint remain in the written proof.
- Actual local PDF: phase089/manuscript/main.pdf,47 pages,596895 bytes, SHA256 `{SHA(pdf_raw)}`. Final clean three-pass build succeeded; five cosmetic underfull paragraphs, no final overfull/undefined/rerun warning. Root checked all47 rendered pages; R2 independently rebuilt and compared complete text. Separate builds need not have identical PDF binary metadata.
- Actual local offline ZIP: phase089/C095_specialist_packet_v1.zip,749895 bytes,49 entries, SHA256 `{SHA(zip_raw)}`. Both independent R2 and root verified all entries, CRC and48 payload checksums. Complete proof appendices, original code, exact output, English/Chinese guides and two reviews are offline. NOT_SENT/NOT_PUBLIC.
- [Equivalence report](phase089/reviews/REVISION_EQUIVALENCE.md) and [completeness report](phase089/reviews/COMPLETENESS_AND_PACKAGE.md), with exact input/final bindings, first reports and final ZIP supplement. Neither reviewer authored a carrying repair. Historical C093 acceptance/C094 reconstruction are disclosed with their byte/exposure limits and do not become proof premises.

Seed-interval and radial programs were actually replayed by the lead and independently by R2; delivered outputs agree byte-for-byte. The9249-byte literal fence and9248-byte historical export differ by a disclosed final LF. The portable seed script changes only output-path compatibility. Other C094 independent/floating diagnostics are NOT_RERUN. Finite certificate replay does not substitute for infinite-tail and nonlinear proof. Fresh0; Lean NOT_FORMALIZED; no scattering optimization.

## Archive and preservation

The unchanged author-branch policy excludes raw PDF/ZIP/images. Those binaries are delivered locally with exact hashes; the authorized private Git archive contains only eligible UTF-8 source, proof, maps, reviews, code, outputs and build evidence. No encoding workaround, policy modification, C064 payload, old-evidence rewrite or branch/index reset occurs. Archive/readback is performed separately after this exact source readiness record; this file does not predict an unobserved commit or CI result. See ARCHIVE_GUIDE.md and ARCHIVE_CURATION.json.

Original native UUID `{boundary['native_session']}` finished normally at `{terminal['finished_utc']}`, exit0. Four independent child contexts completed. Owned-process observation `{process['observed_utc']}` found no remaining owned or same-UUID process. Requested mathematical roles stayed Astra Ultra; hidden backend identity/queue remain UNKNOWN. Same Goal is actually paused through its supported interface; no resume was fabricated and no C096 started.

**One next decision:** retain this exact private v003 packet for the user's choice of specialist examination after authorship/responsibility are supplied. Authorship, affiliation and contact remain TO_BE_CONFIRMED. Nothing has been sent. C095 adds a readable and independently checked manuscript, not new endpoint mathematics or global-first recognition.
''')
write(A/'RESUME.md',f'''# C095 saved recovery point

Candidate `{CANDIDATE}`; audit `{BASE}`; native UUID `{boundary['native_session']}`; original Goal `{boundary['goal_id']}` retained. One native execution exited0 normally; all four children completed; fresh0; actual Goal paused. Original canonical UNRESOLVED, all old evidence unchanged. No automaticC096.

Start with RESULT.md, phase089/revision/ERRATUM_1364.md, the v003 manuscript, both exact new reviews and ARCHIVE_GUIDE.md. The49-entry specialist ZIP/PDF are local deliverables and are not uploaded under the unchanged author-branch policy. Complete source and eligible evidence are privately archived after exact root approval and immutable remote readback, recorded in runtime/publication. Preserve local/remote divergence and original index; do not reset, merge, upgrade, install or send anything.

This stage permitted E0/E1 only. Two scope omissions and packaging/build/LF issues were closed by original writers and independently rechecked. No new carrying gap/M1 was found within this scoped review. These checks do not inherit old fresh or external assessment. Next requires a new user instruction; manuscript is anonymous, responsibility TO_BE_CONFIRMED.
''')
write(A/'PAUSE_HANDOFF.md',f'''# C095 actual pause handoff

Same Goal confirmed paused by update_goal/status readback, not a simulated resume. Native execution1 exited0 at `{terminal['finished_utc']}`. All4 children completed in exposed registry; no pending owned task or fresh. Last owned-process observation `{process['observed_utc']}` found none. Hidden backend queues UNKNOWN; no post-disconnection monitoring is promised.

Mature v003 source/minimal erratum, real47-page PDF and49-entry offline ZIP, complete certificate replays and two new nonauthor reports are saved. C095 is an editorial checkpoint; original UNRESOLVED/canonical unchanged. No C096, public release or external contact. Source-archive publication receipts are separate actual observations in runtime/publication; do not infer publication from this prepublication handoff.

Recovery entry: RESUME.md and ARCHIVE_GUIDE.md. Preserve fixed candidate/audit, C064, local fork/index and all frozen evidence. Sole next decision is user-selected specialist examination with supplied responsibility metadata.
''')
write(A/'ROUTE_SELF_REVIEW.md','''# C095 route self-review

This was a bounded manuscript task, not another construction/optimization stage. Full proof reorganizing, explicit P1364 correction, parameter/tail preservation, interval replays and independent equivalence/completeness were completed. R1/R2 first findings remain; two mathematical-scope E1 omissions were restored from existing proof by the original editor, not repaired with a new theorem. Tool preparation/copy/newline/compile-detection errors remain separate from mathematics.

The first remaining decision is outside this editorial authorization: specialist mathematical assessment and human responsibility for the anonymous candidate. Old internal acceptance and new editorial checks are not that assessment. No theorem has been promoted, no originality assertion was made, and no new carrying proof was invented to fill a supposed gap. One next decision: retain exact v003 packet for user-selected specialist examination. Do not auto-startC096.
''')
write(A/'ARCHIVE_GUIDE.md','''# C095 exact source archive and local binary delivery

All copied mathematical files are byte-identical to the native final stage. ARCHIVE_CURATION.json gives every included file, every local-only omission, immutable old-draft alias and pinned historical input. Original candidate/proof and actual historical return are in phase089/input; scope-bearing C094 reports are recopied exactly. Other historical inputs remain at audit commit97593d915cfe8ff095c889f64cd5d113aa6d0c26 with their exact hashes in the native input binding; their conclusions are not newC095 results.

Native-stage checksums cover the entire larger local corpus, including binaries and duplicate build/frozen workspaces. They are preserved under phase089/native_evidence/NATIVE_STAGE_CHECKSUMS.sha256 and were actually verified using Windows extended paths (700/700 match). They are NOT the curated remote manifest. Root's checksums/manifest and exact publication allowlist cover only the new source archive. Old first-review/final bindings refer to their actual native frozen paths; omitted duplicates are reconstructible using byte-equal aliases, not edited in place.

Local PDF and ZIP are at phase089/manuscript/main.pdf and phase089/C095_specialist_packet_v1.zip. Their complete hashes are in RESULT and ROOT_FINAL_ZIP_READBACK.json. The final expert_packet directory is complete locally; its PDF is excluded only from Git. Portable package has no host paths, secrets, private logs/account settings or third-party paper fulltext. This source archive separately preserves private technical execution receipts and error history; it is not the expert distribution payload.

To read independently, use the local offline ZIP, whose12 LaTeX source inputs and47-page PDF carry the full proof. To rebuild from Git, compile phase089/manuscript/main.tex using an existing TeX system; follow expert_packet/BUILD.md for three passes. Bibliography is bibliography.tex. Reproduce the delivered seed/radial certificates in a copied isolated directory following reproducibility/README.md, without modifying old outputs. Rendering/compiler success and finite certificate output are not mathematical acceptance.

No original branch/index reset, canonical modification, C064 publication, PR merge, public release or mail was authorized. Private publish/readback/CI actual receipts remain in runtime/publication. Authorship and responsibility TO_BE_CONFIRMED. No automatic next stage.
''')
save(A/'STATE_DELTA.json',{'stage':'C095','editorial':'complete scoped informal review','Goal':'paused',
 'original_canonical':'UNRESOLVED_UNCHANGED','canonical_write':False,'new_fresh':0,
 'formalization':'NOT_FORMALIZED','external_contact':False,'public_release':False,
 'preserved_candidate':CANDIDATE,'preserved_audit':BASE,'auto_next':False})

# Source readiness pins everything except a later operational publication receipt.
roots=['RESULT.md','RESUME.md','PAUSE_HANDOFF.md','ROUTE_SELF_REVIEW.md','ARCHIVE_GUIDE.md',
       'ROOT_SCOPE_CHECK.json','EXECUTION_TERMINAL.json','GOAL_PAUSE_CONFIRMATION.json',
       'ROOT_FINAL_ZIP_READBACK.json','ARCHIVE_CURATION.json','STATE_DELTA.json']
save(H/'FINAL_SCOPE_READY.json',{'schema':'c095-final-scope-ready-v1','baseline':BASE,'candidate':CANDIDATE,
 'stage':'continuation_095','observed_utc':now(),'root_documents':{n:SHA((A/n).read_bytes()) for n in roots},
 'native_manifest_sha256':SHA(native_manifest),'final_pdf_sha256':SHA(pdf_raw),'final_zip_sha256':SHA(zip_raw),
 'R1_sha256':SHA((P/'reviews/REVISION_EQUIVALENCE.md').read_bytes()),
 'R2_sha256':SHA((P/'reviews/COMPLETENESS_AND_PACKAGE.md').read_bytes()),
 'native_exit':0,'pending_owned_children':0,'actual_fresh_calls':0,'original_canonical_promotion':False,
 'root_source_curated':True,'root_approval_not_yet_created':True})

initial=load(A/'runtime/REMOTE_SNAPSHOT_PRIVATE.json')
local=load(A/'runtime/INITIAL_GIT_OBSERVATION.json')
initial['index_path']=local['index_path'];initial['local_index_sha256']=local['index_sha256']
save(H/'SNAPSHOT.json',initial)
copy((A/'runtime/INITIAL_LOCAL_STATUS.z').read_bytes(),H/'LOCAL_STATUS.z')
write(H/'PR_TITLE.txt',initial['pr']['title'])
write(H/'PR_ADDITION_TEMPLATE.md','<!-- A01-C095-T -->\nC095: #89; UNRESOLVED.')
write(H/'ISSUE_COMMENT_TEMPLATE.md',f'''<!-- A01-C095-T -->
C095/phase089 private manuscript checkpoint, commit `{{{{HEAD}}}}`, sole parent `{BASE}`. Fixed mathematical candidate `{CANDIDATE}` and all old states remain unchanged.

Delivered explicit P1364 minimal correction and diff, a reorganized anonymous47-page English proof manuscript with complete appendices, source/parameter/conditional-heading maps, offline specialist packet, and two new nonauthor revision-equivalence/completeness reports. Literal r>0 whole-product low-Sobolev assertion is corrected to separate operator derivatives plus the full Leibniz input derivatives and actual same-width analytic domain; only downstreamr=0,4. Original editor closed two E1 scope omissions identified by new reviewers. Final125 change records:87E0,38E1,0M1; no new carrying gap found in their actual informal coverage. First findings and tool errors remain preserved. New bytes do not inherit C093 fresh or C094 audit labels.

Actual clean three-pass PDF build succeeded;47 pages,596895B, SHA256 `{SHA(pdf_raw)}`. Complete offline ZIP749895B/49entries, SHA256 `{SHA(zip_raw)}`; R2 and root CRC/all-file readback passed. **Raw PDF/ZIP remain local under unchanged author-branch policy**, with exact hashes/build records in Git; no binary encoding workaround. Portable payload includes complete source, proof appendix, certificates, EN/ZH guides and both reports. Not sent/not public; responsibility metadata TO_BE_CONFIRMED.

Seed-interval and radial certificates actually replayed by lead and independentlyR2 with exact outputs. Literal9249B/export9248B final-LF difference and portable path-only change disclosed. Other historical diagnostics NOT_RERUN. New fresh0; NOT_FORMALIZED; no scatter optimization, external peer review, novelty claim or terminal promotion.

[Result](https://github.com/ddd99-debug/single-far-field-root/blob/{{{{HEAD}}}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_095/RESULT.md); [complete source](https://github.com/ddd99-debug/single-far-field-root/blob/{{{{HEAD}}}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_095/phase089/manuscript/main.tex); [R1](https://github.com/ddd99-debug/single-far-field-root/blob/{{{{HEAD}}}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_095/phase089/reviews/REVISION_EQUIVALENCE.md); [R2](https://github.com/ddd99-debug/single-far-field-root/blob/{{{{HEAD}}}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_095/phase089/reviews/COMPLETENESS_AND_PACKAGE.md).

One original-UUID execution finished normallyexit0; all4 child roles completed. Goal actuallypaused, hiddenbackendqueuesUNKNOWN. One next decision: user-selected specialist examination of the exact privatev003 packet after responsibility information is supplied. OriginalcanonicalUNRESOLVED; noC096, C064 payload, fork/index rewrite, old-evidence change, canonical write, publicrelease, contact orPR91merge. Per-file immutable HTTPS source-archive readback and repositorypolicyCI are recorded separately after publication; neither is mathematical acceptance.
''')
print(json.dumps({'included_exact_files':len(included),'local_only_or_alias':len(excluded),
 'historical_inputs_total':len(input_aliases),'selected_historical_inputs':sum(x['copied'] for x in input_aliases),
 'native_manifest_verified':700,'ZIP_verified':49,'Goal':'paused','native_exit':0,
 'root_approval_created':False,'Git_or_API_writes':False},indent=2))
