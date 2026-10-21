"""Run-local nonmodel archive. No Git/index writes; remote writes require publish --write.



Reuses the authenticated channel and exact nonrecursive tree verification of



runtime/publish_preflight_002.py. Run snapshot, prepare, then publish, then readback.



"""



from pathlib import Path, PurePosixPath



from datetime import datetime, timezone



import argparse, base64, hashlib, importlib.util, json, os, re, sys



import urllib.request, urllib.error, urllib.parse



import time, ssl, http.client



def longpath(p):



    value=str(Path(p).absolute())



    return Path('\\\\?\\'+value) if os.name=='nt' and not value.startswith('\\\\?\\') else Path(value)



PUB = longpath(Path(__file__).resolve().parent)



RUN = PUB.parent



B = RUN



RELAY = RUN.parents[2]



REPO = RELAY.parents[3]



BASE = 'e2acc899f115ab08c6be19909db4627e27656183'



BRANCH = 'author/rethlas-c157-actual-trace-certificate-20261021'



REPOSITORY = 'ddd99-debug/single-far-field-root'



PREFIX = RUN.relative_to(REPO).as_posix() + '/publication/archives/'



PYTHON = 'C:/Users/dell/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'



DENIED = re.compile(r'(^|[/_ .-])(transcripts?|sessions?|reasoning|analysis|private|secrets?|credentials?|raw)([/_ .-]|$)', re.I)



SECRET = re.compile(rb'(?:github_pat_|gh[pousr]_)[A-Za-z0-9_]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY-----')



HIDDEN_KEY = re.compile(rb'"(?:developerInstructions|systemInstructions|chain_of_thought|reasoning_content|encrypted_content|access_token|refresh_token|password)"\s*:', re.I)



OP = None



CHANNEL = None



WRITE = False



def need(ok, message):



    if not ok: raise ValueError(message)



def now(): return datetime.now(timezone.utc).isoformat()



def sha(b): return hashlib.sha256(b).hexdigest()



def blob(b): return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()



def enc(v): return (json.dumps(v, ensure_ascii=False, indent=2)+'\n').encode('utf-8')



def load(p): return json.loads(Path(p).read_bytes().decode('utf-8-sig'))



def save(p, v):

    p=Path(p);p.parent.mkdir(parents=True,exist_ok=True);t=p.with_suffix(p.suffix+'.tmp');t.write_bytes(enc(v));os.replace(t,p)



def fingerprint(b): return {'bytes':len(b), 'sha256':sha(b), 'git_blob_sha1':blob(b)}



def relsafe(s):



    p=PurePosixPath(s)



    need(not p.is_absolute() and '\\' not in s and ':' not in s and all(x not in ('..','.') for x in p.parts), 'Unsafe relative path')



    return s



def public_bytes(b):



    need(not SECRET.search(b), 'Credential pattern excluded')



    need(not HIDDEN_KEY.search(b), 'Private instruction/reasoning/credential field excluded')



    if CHANNEL and CHANNEL.CREDENTIAL:



        need(CHANNEL.CREDENTIAL.encode() not in b, 'Active credential excluded')



    b.decode('utf-8-sig')



def stable(p):



    need(p.is_file() and not p.is_symlink(), 'Not a regular source file')



    a=p.stat(); b=p.read_bytes(); c=p.stat(); b2=p.read_bytes(); d=p.stat()



    need((a.st_size,a.st_mtime_ns)==(c.st_size,c.st_mtime_ns)==(d.st_size,d.st_mtime_ns) and b==b2, 'CHANGING_FILE_SKIPPED')



    need(len(b)<=15_000_000, 'File exceeds archive text limit')



    return b



def channel():



    global CHANNEL



    if CHANNEL is None:



        spec=importlib.util.spec_from_file_location('existing_private_channel',RELAY/'.runtime/c064_publication_001/publish_c064.py')



        CHANNEL=importlib.util.module_from_spec(spec); spec.loader.exec_module(CHANNEL)



        CHANNEL.OP=OP; CHANNEL.WRITE=False



        # The existing GET-only channel obtains the credential in memory. Never printed/exported.



        pr,_=CHANNEL.api('pulls/91')



        need(pr['head']['repo']['private'] is True and pr['head']['repo']['full_name']==REPOSITORY, 'Wrong/nonprivate repository')



    return CHANNEL



def api(path, body=None, method=None, missing=False, raw=False):



    p=channel(); method=method or ('GET' if body is None else 'POST')



    if method!='GET':



        need(WRITE, 'Remote mutation disabled')



        need((method=='POST' and path in ('git/blobs','git/trees','git/commits','git/refs')) or



             (method=='PATCH' and path=='git/refs/heads/'+BRANCH and body.get('force') is False), 'Forbidden write endpoint')



        if path=='git/refs': need(body.get('ref')=='refs/heads/'+BRANCH, 'Wrong publication branch')



    request=urllib.request.Request('https://api.github.com/repos/'+REPOSITORY+'/'+path,



        data=None if body is None else enc(body), method=method,



        headers={'Authorization':'Bearer '+p.CREDENTIAL, 'Accept':'application/vnd.github.raw+json' if raw else 'application/vnd.github+json',



                 'Content-Type':'application/json','X-GitHub-Api-Version':'2022-11-28'})



    attempts=3 if method=='GET' else 1



    for attempt in range(1,attempts+1):



        started=now(); data=b''; status=None



        try:



            with urllib.request.urlopen(request,timeout=60) as response: data=response.read(); status=response.status



        except urllib.error.HTTPError as exc:



            status=exc.code



            if missing and status==404: return None



            # No retries for permissions, rate limits, server HTTP responses, or writes.



            raise ValueError('HTTP '+str(status)+' at '+path+'; no automatic retry') from None



        except (urllib.error.URLError, TimeoutError, ConnectionError, ssl.SSLError, http.client.IncompleteRead) as exc:



            if method!='GET' or attempt>=attempts: raise



            delay=2*attempt



            with (OP/'GET_TRANSPORT_RETRY.jsonl').open('a',encoding='utf-8') as f:



                f.write(json.dumps({'at':now(),'method':method,'path':path,'failed_attempt':attempt,'max_attempts':attempts,'error_type':type(exc).__name__,'transport_error':str(exc),'backoff_seconds':delay,'permission_or_HTTP_error_retried':False,'authorization_not_saved':True})+'\n')



            time.sleep(delay)



        else:



            break



        finally:



            with (OP/'HTTP_LOG.jsonl').open('a',encoding='utf-8') as f:



                f.write(json.dumps({'at':started,'method':method,'path':path,'attempt':attempt,'status':status,'response_bytes':len(data),'response_sha256':sha(data),'authorization_not_saved':True})+'\n')



    return data if raw else json.loads(data)



class Trees:



    def __init__(self): self.cache={}



    def children(self, t):



        if t not in self.cache:



            v=api('git/trees/'+t); need(not v.get('truncated'), 'Truncated nonrecursive tree')



            self.cache[t]={x['path']:x for x in v['tree']}



        return self.cache[t]



    def lookup(self,t,path):



        parts=path.strip('/').split('/')



        for i,name in enumerate(parts):



            e=self.children(t).get(name)



            if e is None: return None



            if i==len(parts)-1:return e



            need(e['type']=='tree','Nontree path ancestor');t=e['sha']



    def additions(self,a,b,prefix=''):



        aa=self.children(a) if a else {};bb=self.children(b);out=[]



        need(set(aa)<=set(bb),'Deletion in archive tree')



        for name,v in bb.items():



            old=aa.get(name);path=prefix+name



            if old and all(old[k]==v[k] for k in ('sha','type','mode')):continue



            if v['type']=='tree':



                need(old is None or old['type']=='tree','Changed existing blob')



                out+=self.additions(None if old is None else old['sha'],v['sha'],path+'/')



            else:



                need(old is None,'Changed existing blob')



                out.append({'path':path,'mode':v['mode'],'type':v['type'],'sha':v['sha']})



        return out



def guard():



    p=channel();pr=api('pulls/91')



    need(pr['head']['repo']['private'] is True,'Repository privacy changed')



    idx=REPO/'.git/index'



    return {'head':p.git('rev-parse','HEAD').decode().strip(),'branch':p.git('branch','--show-current').decode().strip(),



        'index':sha(idx.read_bytes()),'policy':sha((REPO/p.POLICY).read_bytes()),'pr_head':pr['head']['sha'],



        'pr_guard_sha256':sha(enc(p.pr_guard(pr)))}



def exclusions(trees,tree):



    p=channel();need(sha(p.EXCLUSIONS.read_bytes())==p.EXCLUSIONS_SHA,'Frozen exclusions changed')



    need(trees.lookup(tree,p.PREFIX+'/continuation_064') is None,'C064 present')



    rows=p.load(p.EXCLUSIONS)['files']



    for row in rows:



        b=(RELAY/row['path']).read_bytes()



        need(len(b)==row['bytes'] and sha(b)==row['sha256'],'Frozen excluded original changed')



        need(trees.lookup(tree,p.PREFIX+'/'+row['path']) is None,'Excluded private file present')



    return len(rows)



def allowed_math(relative):



    s=relative.as_posix();name=relative.name

    if s in {'goal_completion_001/TERMINAL_RECEIPT_001_REMOTE_READBACK.json', 'goal_completion_001/COMPLETION_CLIENT_EXIT.json', 'goal_completion_001/MATHEMATICS_002_REMOTE_READBACK.json', 'AUTHOR_FREEZE_READY_005.json', 'goal_completion_001/GOAL_COMPLETION_ACTUAL_RETURN.json', 'goal_completion_001/GOAL_COMPLETION_FAILURE.json', 'RESEARCH_TERMINAL_STATE_026.json', 'goal_completion_001/OWNED_ARCHIVER_STATE.json', 'goal_completion_001/COMPLETION_PRECONDITION_AUDIT.json', 'goal_completion_001/GOAL_BEFORE_READBACK.json', 'goal_completion_001/GOAL_COMPLETION_REQUEST.json', 'CHECKSUMS_PRE_FINAL_LOG_001.sha256', 'AUTHOR_STEER_021_ACTUAL_RETURN.json', 'goal_completion_001/FINAL_NATIVE_THREAD_STATE.json', 'goal_completion_001/PROTECTED_GOALS_READONLY.json', 'NATIVE_READONLY_STATE_022.json', 'goal_completion_001/FINAL_QUOTA_STATE.json', 'goal_completion_001/GOAL_COMPLETION_READBACK.json', 'SERIAL_COMPUTATION_EXIT_005.json', 'goal_completion_001/ACTUAL_FINAL_STATE.json'}:
        return True


    # Exact public C157 proof/review/input transports, inspected before addition.
    # public_bytes(), secret scans and all branch/protected-path guards still apply.
    if s in {'binary_evidence_001/exploration_n1600_a0.75.npz.base64.json', 'accepted_math_001/native_actual/results/independent_constants.json', 'binary_evidence_001/exploration_n1600_a0.65.npz.base64.json', 'binary_evidence_001/frequency_augmented_J5_005.npz.base64.json', 'accepted_math_001/native_actual/runner/ACTUAL_RETURN.json', 'accepted_math_001/REPRODUCTION.md', 'review_packet_001/ACTUAL_NATIVE_ARGV.json', 'review_packet_001/NATIVE_RUNTIME_IDENTITY.json', 'binary_evidence_001/BINARY_COPY_MAP.json', 'accepted_math_001/native_actual/stdout/check_lebesgue_elementary_003.py.log.md', 'accepted_math_001/native_actual/mathematical_memory/reference_checks.jsonl', 'accepted_math_001/native_actual/results/STATE_DELTA.json', 'accepted_math_001/native_actual/results/point_stripe_replay.jsonl', 'binary_evidence_001/exploration_n2500_a0.75.npz.base64.json', 'accepted_math_001/native_actual/results/SEQUENTIAL_REVIEW.md', 'binary_evidence_001/exploration_n900_a0.65.npz.base64.json', 'accepted_math_001/native_actual/native_implementation/api_server.py', 'accepted_math_001/ACCEPTANCE.json', 'accepted_math_001/FIXED_MATHEMATICS_LINKS.json', 'accepted_math_001/native_actual/mathematical_memory/events.jsonl', 'accepted_math_001/native_actual/results/independent_subbox.json', 'accepted_math_001/native_actual/runner/ACTUAL_REQUEST.json', 'accepted_math_001/NATIVE_EVIDENCE_MAP.json', 'accepted_math_001/OBJECT_INDEX.json', 'accepted_math_001/native_actual/review_code/point_and_stripe_c157.py', 'accepted_math_001/native_actual/results/DEPENDENCY_GRAPH.mmd', 'accepted_math_001/native_actual/stdout/check_frequency_analytic_001.py.log.md', 'accepted_math_001/native_actual/results/replay_events.jsonl', 'review_packet_001/FILE_MANIFEST.json', 'accepted_math_001/native_actual/stdout/audit_frequency_surface_001.py.log.md', 'accepted_math_001/native_actual/native_implementation/mcp_server.py', 'review_packet_001/ACTUAL_SUBMITTED_NATIVE_PROMPT.md', 'review_packet_001/SUBMITTED_STATEMENT.md', 'accepted_math_001/native_actual/mathematical_memory/failed_checks.jsonl', 'binary_evidence_001/frequency_augmented_J3_003.npz.base64.json', 'accepted_math_001/native_actual/results/independent_assembly.json', 'accepted_math_001/native_actual/review_code/replay_c157.py', 'review_packet_001/ACTUAL_VERIFICATION.json', 'accepted_math_001/native_actual/mathematical_memory/meta.json', 'binary_evidence_001/frequency_augmented_J3_004.npz.base64.json', 'review_packet_001/ACTUAL_REQUEST_METADATA.json', 'accepted_math_001/native_actual/review_code/finalize_c157.py', 'accepted_math_001/native_actual/mathematical_memory/verification_reports.jsonl', 'accepted_math_001/native_actual/runner/STARTED.json', 'accepted_math_001/native_actual/review_code/independent_constants_c157.py', 'accepted_math_001/native_actual/stdout/check_lebesgue24_001.py.log.md', 'review_packet_001/REQUEST.json', 'accepted_math_001/native_actual/results/verification.json', 'accepted_math_001/RESULT.md', 'accepted_math_001/native_actual/review_code/record_checks_c157.py', 'review_packet_001/ACTUAL_FINAL_NATIVE_CAPABILITY.json', 'accepted_math_001/native_actual/review_code/review_c157.py', 'review_packet_001/SUBMITTED_PROOF.md', 'accepted_math_001/native_actual/mathematical_memory/statement_checks.jsonl', 'accepted_math_001/native_actual/results/manifest_check.json', 'accepted_math_001/native_actual/results/reference_review.json', 'accepted_math_001/native_actual/stdout/audit_frequency_point_003.py.log.md', 'accepted_math_001/native_actual/results/RESULT.md', 'review_packet_001/ACTUAL_FINAL_NATIVE_CAPABILITY_PROBE_EXIT.json', 'review_packet_001/NATIVE_RETURN_BINDING.json', 'review_packet_001/SUBMISSION_BINDING.json', 'binary_evidence_001/frequency_chebyshev_J3_002.npz.base64.json', 'binary_evidence_001/exploration_n400_a0.65.npz.base64.json', 'binary_evidence_001/frequency_polynomial_J3_001.npz.base64.json', 'accepted_math_001/native_actual/results/CHECKSUMS.sha256', 'accepted_math_001/native_actual/runner/EXITING.json', 'accepted_math_001/native_actual/stdout/audit_ieee_002.py.log.md', 'accepted_math_001/native_actual/REPRODUCED_POINT_NODES_BASE64.json'}:
        return True


    if name in ('AUTHOR_CHECKSUMS.sha256','PRE_FOLLOWTHROUGH.sha256','FROZEN_ASSEMBLY.json','INPUT_HASH_AUDIT.json','arxiv_search_attempts.json','report_payload.json','ACTUAL_FINAL_NATIVE_CAPABILITY.json',

                'ACTUAL_NATIVE_ARGV.json','c154_acceptance.json','c154_native.json',

                'c154_response.json','READING_LEDGER_001.json','READING_LEDGER_002.json',

                'freeze_001.stdout.txt','input_audit.stdout.txt','rotation_rationals.stdout.txt'):

        return True

    if s.startswith('packet_001/native_memory/') and name in (

        'big_decisions.jsonl','branch_states.jsonl','counterexamples.jsonl','failed_paths.jsonl',

        'immediate_conclusions.jsonl','meta.json','proof_steps.jsonl','subgoals.jsonl',

        'toy_examples.jsonl','verification_reports.jsonl','events.jsonl'):

        return True

    if re.match(r'review_[0-9]{3}/native_report/',s) and re.fullmatch(r'(statement_checks_[A-Za-z0-9_]+|independent_exact_checks|reference_checks|reference_search_attempts)\.json',name):

        return True

    if name in ('ROTATION_RATIONAL_CERTIFICATE.json', 'EXTERNAL_SOURCE_IDENTITIES.json',

                'COORDINATOR_RECONSTRUCTION.json','DISPLAY_CONSTANTS.json','PROOF_DIFF.patch','INPUT_CHECKSUMS.json','validation.json','report_summary.txt'):

        return True

    # Current C157 continuous arithmetic and numerical raw evidence (all UTF-8).

    # These names contain no session transcript, model hidden reasoning or keys.

    if re.fullmatch(r'(FINITE_[A-Z0-9_]+|SURFACE_[A-Z0-9_]+|IEEE_[A-Z0-9_]+|LEBESGUE_[A-Z0-9_]+|FREQUENCY_[A-Z0-9_]+|ANCHOR_[A-Z0-9_]+|PERMISSION_REFUSAL_[0-9]+|OLD_RANGE_COMPARISON_[0-9]+|POINT_FAILURE_[0-9]+)\.json',name):

        return True

    if re.fullmatch(r'(SURFACE_[A-Z0-9_]+|FREQUENCY_[A-Z0-9_]+)\.jsonl',name):

        return True

    if re.fullmatch(r'exploration_n[0-9]+_a[0-9]+\.[0-9]+\.json',name):

        return True

    if name=='PROCESSPOOL_FAILURE_003.txt' or name.endswith('.npz.base64.txt'):

        return True



    if re.fullmatch(r'AUTHOR_SERIAL_PIPELINE_RUN_[0-9]+\.jsonl',name):
        return True
    if re.fullmatch(r'AUTHOR_(PIPELINE|PACKAGE)_FAILURE_[0-9]+\.txt',name):
        return True
    if name in ('C157_GOAL_CONTINUATION_RELEASE.json','SERIAL_COMPUTATION_LAUNCH_003.json',
                'SERIAL_RELEASE_PREFLIGHT_003.json','MANIFEST_REFRESH_PREFLIGHT_004.json'):
        return True
    # Additional exact C157 carrying checks and complete-box result.
    if name in ('LEBESGUE24_001.json','WEIGHTED_KERNEL_CHECK_003.json',
                'CHEBYSHEV_CONTOUR_CONSTANTS_001.json','FULL_BOX_POINT_DOMAIN_CHECK_007.json',
                'PHYSICAL_POINT_KERNEL_CHECK_006.json','RESUME_ONGOING.json'):
        return True
    if re.fullmatch(r'FULL_BOX_CERTIFICATE_[0-9]+\.json',name):
        return True

    # C157 exact new artifacts; no private transcript or reasoning export.

    if name in ('RESEARCH_FREEZE.json','EXECUTION_RECORD.json','MEMORY_SNAPSHOT.json',

                'AUTHOR_INPUT_NORMALIZATION.json','AUTHOR_FREEZE.json',

                'FINAL_ARTIFACT_BINDINGS.json','MATHEMATICAL_CHECKPOINT.json',

                'PROMPT_RESULT_MAP.json','FINAL_SCOPE.json',

                'COMMAND_APPROVAL_SCOPE_CORRECTION.json',

                'FINAL_RECEIPT_BINDING.json'):

        return True

    if name in ('FREEZE.json','exact_checks.json','exact_checks.stdout.txt','geometry_probe.json',

                'FROZEN_MANIFEST.json','FROZEN_PACKET_BINDING.json','ACTUAL_PROMPT_BINDING.json',

                'NATIVE_RETURN_BINDING.json','NATIVE_VERIFICATION.json','WIRE_BODY_BINDING.json',

                'OWNED_PROCESS_FINISHED.json','NATIVE_PROCESS_STATE.json','REPRODUCTION.json'):

        return True

    if name in ('MEMORY_INITIALIZATION_BLOCK.json','MEMORY_ROUTE_MISMATCH.json',

                'FREEZE_BINDINGS.json','ASSEMBLY_CHECKS.json','NATIVE_SUBMISSION_STATUS.json',

                'FROZEN_VALIDATION.json','FINAL_BYTE_CHECK.json','CALL_STATUS.json',

                'EXECUTION_SCOPE_CORRECTION.json','EXECUTION_ROLE_AUDIT.json',

                'NATIVE_READY_FIELDS.json','PRIMARY_PAGE_READ.json','PDF_EXTRACTION_LOG.json'):

        return True

    if s.startswith('author003/memory_snapshot/') and name in (

        'meta.json','big_decisions.jsonl','branch_states.jsonl','counterexamples.jsonl',

        'failed_paths.jsonl','immediate_conclusions.jsonl','proof_steps.jsonl',

        'subgoals.jsonl','toy_examples.jsonl','verification_reports.jsonl','events.jsonl'):

        return True

    if re.match(r'review_[0-9]{3}/native_report/',s) and name in (

        'verification.json','meta.json','statement_checks.jsonl','reference_checks.jsonl',

        'verification_reports.jsonl','failed_checks.jsonl','events.jsonl'):

        return True

    if name in ('FINAL_VALIDATION.json','CLOSEOUT_RECEIPT.json','VALIDATION_LOG.txt'):

        return True

    if name in ('PACKET_SHA256.json','DEPENDENCY_SRC_003.txt','DEPENDENCY_SRC_004.txt'):return True

    if name in ('PROTECTED_REFERENCE_READS.json','DESIGN_SYMBOLIC_CHECK.json','SOURCE_VERIFICATION.json','MATH_START.json','VALIDATION.json'):return True

    if name in ('BALANCED_RESIDUAL_VIETA_RAW_LOG.txt','FINAL_BYTE_AUDIT_RAW_LOG.txt'):return True



    if name in ('FINAL_BYTE_AUDIT.json','FREEZE_003_TOOL_LOG.json','COORDINATOR_FINAL_STATE.json','FINAL_PROCESS_STATE.json','FINAL_OPERATIONAL_RECEIPT.json','ACTUAL_FINAL_STATE.json'):return True



    if s == 'review_001/dependency_bodies/provenance_only_04_SRC_080':

        return True

    if name in ('0004_high_frequency_conditional.json',

                '0005_joint_physical_finiteness.json',

                '0006_actual_trace_derivatives.json',

                '0007_actual_operator_test.json',

                '0001_signed_energy_curve.json',

                '0002_unitary_kernel_invariance.json',

                '0003_final_mechanism_synthesis.json',

                '0001_final_checkpoint.json',

                '0001_current_plans.json'):

        return True



    # Additional C157 execution audit: public dispatch/model metadata only.

    if s.startswith('review_001/EXECUTION_ROLE_AUDIT/') and name in (

        'ROLE_CAP_DEVIATION.json', 'ROLE_METADATA.json',

        'ACTUAL_SUPPLEMENTAL_DISPATCH.json',

    ):

        return True



    # Exact public activation records only; no transcript/log wildcard.



    exact_public={



      'COORDINATOR_DISPATCH_RECORD_001.json',



      'review_001/DISPATCH_FAILURE_001.json',



      'MEMORY_TOOL_RECEIPT_001.json',



      'SEARCH_TOOL_RECEIPT_001.json',



      'ARCHIVER_IDENTITY_007.json',



      'computation/EXACT_IDENTITY_CHECK.json',



      'computation/LATER_GLANCING_028_EXACT_V2.json',



      'computation/LATER_GLANCING_028_EXECUTION_ERROR_001.txt',



      'logs/DOWNLOAD_REFUSAL_001.json',



      'logs/SIX_HOUR_SAVE_FAILURE_001.json',



      'ops_continuation_005/ACTUAL_PROMPT.txt',



      'ops_controller_race_005/ACTUAL_ATTEMPTED_COMMAND_076.json',



      'ops_controller_race_005/CONTROLLER_ERROR.json',



      'ops_controller_race_005/PROCESS_EXIT.json',



      'ops_controller_race_005/SCOPE.json',



      'ops_final_006/AUTHOR_READONLY_STATUS.json',



      'ops_final_006/OLD_GOAL_READONLY.json',



      'ops_final_006/PROCESS_EXIT.json',



      'ops_final_006/PROCESS_START.json',



      'ops_final_006/QUOTA_READONLY.json',



      'ops_final_006/STOP_EVIDENCE.json',



      'ops_final_006/WATCHDOG_ACTUAL_CLOSED.json',



      'ops_final_006/WATCHDOG_CLOSE.json',



      'ops_final_006/FINAL_ARCHIVE_DONE.json',



      'ops_final_006/DEADLINE_ARCHIVER_CLOSED.json',



      'ops_final_006/NONMODEL_TERMINAL_LIVENESS.json',



      'FOCUSED_LOOP_CHECKPOINT_035.json',



      'MEMBERSHIP_CHECKPOINT_034.json'}



    if s in exact_public or re.fullmatch(r'PACKET_[0-9]{3}_CHECKSUMS\.sha256',s) or re.fullmatch(r'review_[0-9]{3}/ACTUAL_FINAL_STATE\.json',s):return True



    if 'review_sources' in relative.parts or name=='INLINE_REVIEW_PACKET_001.md':return False



    if name.startswith('TOOL_REFUSALS') or name in ('INFLIGHT_STATE.json','HORIZON_STATE.json','ACTUAL_INCREMENT.json','PREFLIGHT_NATIVE_STATE.json','COLLISION_RESOLUTION.json','ENVIRONMENT_STATUS.json','VERIFIER_HEALTH.json','REMOTE_MATCHING_REFS.json'):return True



    if name in ('AUTHOR_GEOMETRY_OUTPUT.json','HELPER_ALGEBRA_RAW_OUTPUT.json','HELPER_ALGEBRA_RERUN.json','ALGEBRA_RAW_OUTPUT.json','CHECKSUMS_pre_request.sha256','events.jsonl') or re.fullmatch(r'axis_diagonal_event_[0-9]{3}\.json',name):return True

    if name in ('normal_four_source_check_001.json','source_binding_normalization_002.json','whole_wall_axis_scan_001.json','whole_wall_axis_scan_001.raw.jsonl','DIAGNOSTIC_ONLY.json','EXACT_OUTPUT.json'):return True

    if name in ('focused_repair_delivery_003_check.json','PRESERVATION_CHECK.json','REJECTION_002.json'):return True

    if name in ('REVIEW_READY','exact_checks_output.json','READ_SCOPE.json','SOURCE_BYTE_AUDIT.json','INPUT_BYTE_AUDIT.json','PRE_SUBMISSION_BYTE_CHECK.json','PRE_SUBMISSION_BYTE_CHECK_FAILURE_001.json','SYMMETRIC_ENDPOINT_CERTIFICATE_001.json','ALIGNED_CURVATURE_CERTIFICATE_002.json','BALANCED_RESIDUAL_VIETA_CHECK.json','CYCLE_AND_BRANCH_LEDGER.json','CHECKPOINT_VALIDATION.txt','CLOSEOUT_FREEZE.json','FROZEN_BYTES_AUDIT.json'):return True

    if DENIED.search(s) or name.endswith('_ARGS.json'):return False



    if re.fullmatch(r'(geometry_checks|theta_diagnostic|helper_algebra_rerun)_[0-9]{3}\.json',name) or name.startswith('PRELAUNCH_TOOL_ERROR_'):return True

    if name in ('ALGEBRA_RAW_OUTPUT.json','INPUT_HASHES.json','RUN_METADATA.json','geometry_checks_001.json','theta_diagnostic_001.json','source_binding_check.json'):return True



    if name in ('ALGEBRA_CHECK.json','FINAL_AUTHOR_CHECK.json','FREEZE_CHECK.json','LINEAGE.json','NATIVE_CALL_STARTED.json','OWNED_PROCESS_FINISHED.json','NATIVE_TOOL_ERROR.json','EXTENSION_GATE.json','SUPPLEMENTAL_PROVISION.json','EFFECTIVE_INPUT_REFS.json','DELIVERY_CHECKSUMS.sha256'):return True



    if s in ('pharos/ACCEPTED_PROOF_AND_RECEIPT_LINKS.json', 'repo/CONTROL_LIST.json', 'repo/RECENT_DEFAULT_COMMITS.json', 'repo/RELATED_REFS.json'):return True



    if relative.suffix.lower() in ('.md','.tex'):return True



    if name in ('ACTUAL_MAIN_PROMPT.txt','CHECKSUMS.sha256'):return True



    if name in ('TOOL_RECEIPTS.jsonl','RESEARCH_LOG.jsonl','ENVIRONMENT_STATUS.json','EXACT_SYMBOLIC_CHECK.json','EXACT_RECURRENCE_LOG.json'):return True



    if relative.suffix.lower() in ('.mmd','.lean','.log','.py','.ps1','.cjs','.js'):return True



    if relative.suffix.lower()=='.json':



        return bool(re.search(r'(DECISION|DEPENDENC|MANIFEST|READBACK|SOURCE|MAP|INDEX|BINDING|FACT_IDENTIT|CAPACITY|MODEL|ROSTER|REGISTRY|ROLE_RECORD|CONTRACT|QUOTA_GATE|PUBLIC|ACCEPTANCE|VERIFICATION|VERDICT|STATE_DELTA|REVIEW|REQUEST|RESPONSE)', name) or



                    ('prompt_lineage' in relative.parts and name.endswith('_RETURN.json')))



    return False



def snapshot(label, stopped):



    dest=PUB/'snapshots'/label;need(not dest.exists(),'Immutable snapshot label already exists');dest.mkdir(parents=True)



    payload=dest/'payload';payload.mkdir()



    contract=load(RUN/'RUN_CONTRACT.json');binding={'input':str(RUN/'inputs')}



    roots={'math':longpath(contract['output']),'input':longpath(binding['input']),'coordinator':RUN/'coordinator'}



    # C157 public author proof artifacts, not native sessions or private transcripts.

    author_memory=RUN/'native/generation/memory/c157'

    for section in ('proof_steps','failed_paths','counterexamples','subgoals','events','branch_states'):

        if (author_memory/section).is_dir():

            roots['author_math_memory/'+section]=author_memory/section



    if (RUN/'helper_001').is_dir():roots['helper_001']=RUN/'helper_001'



    previous=load(PUB/'LAST_PUBLICATION.json') if (PUB/'LAST_PUBLICATION.json').exists() else {'files':{}}



    items={}; skipped=[];prefix=PREFIX+label+'/'



    # Reuse exact historical proof blobs already supplied to this native review.



    # prepare() independently verifies each fixed commit/path/blob before publication.



    external_reuse={}

    srcmap=RUN/'inputs/SOURCE_BINDINGS.json'

    if srcmap.exists():

        bb=load(srcmap)

        for entry in bb.get('objects',bb.get('sources',bb.get('files',[]))):

            external_reuse[entry['sha256']]={'bytes':entry['bytes'],'sha256':entry['sha256'],'git_blob_sha1':entry.get('git_blob_sha1',entry.get('git_blob_sha')),'remote_commit':entry.get('commit',entry.get('ref',entry.get('immutable_commit'))),'remote_path':entry.get('path',entry.get('repository_path'))}



    for binding in sorted((RUN/'native/generation/results/c157').glob('review_[0-9][0-9][0-9]/DEPENDENCY_BINDINGS.json')):



        data=load(binding)



        for entry in data.get('sources',[]):



            origin=entry.get('original_binding')



            if not origin:continue



            p=binding.parent/entry['packet_path']



            raw=stable(p);fp=fingerprint(raw)



            need(fp['bytes']==entry.get('actual_bytes',entry.get('bytes'))==origin['bytes'] and fp['sha256']==entry.get('actual_sha256',entry.get('sha256'))==origin['sha256'],'Historical dependency bytes changed')



            external_reuse[fp['sha256']]={**fp,'remote_commit':origin['ref'],'remote_path':origin['path']}



    def add(logical,p=None,b=None):



        try:



            raw=stable(p) if b is None else b;public_bytes(raw)



            row={'logical_path':logical,**fingerprint(raw),'source':str(p) if p else 'nonmodel_template'}



            old=previous['files'].get(logical)



            if old is None or not all(old.get(k)==row[k] for k in ('bytes','sha256','git_blob_sha1')):



                old=next((v for v in previous['files'].values() if all(v.get(k)==row[k] for k in ('bytes','sha256','git_blob_sha1'))), None)



            if old is None:



                old=external_reuse.get(row['sha256'])



            if old and all(old.get(k)==row[k] for k in ('bytes','sha256','git_blob_sha1')):



                row.update({'reused':True,'remote_commit':old['remote_commit'],'remote_path':old['remote_path']})



            else:



                row.update({'reused':False,'remote_path':prefix+'files/'+logical})



                out=payload/'files'/logical;out.parent.mkdir(parents=True,exist_ok=True);out.write_bytes(raw)



            items[logical]=row



        except (OSError,UnicodeError,ValueError) as exc:



            skipped.append({'logical_path':logical,'reason':str(exc),'included':False})



    for group,root in roots.items():



        need(root.is_dir(),'Missing native '+group+' root')



        for p in sorted(root.rglob('*')):



            if not p.is_file():continue



            r=p.relative_to(root)



            if p.name in ('petkov_stoyanov_book47.extracted.txt','NATIVE_SEARCH_RAW.json'):

                skipped.append({'logical_path':group+'/'+r.as_posix(),'reason':'External source full text or retrieval output not needed for proof archive; exact source identity retained','included':False})

                continue

            if allowed_math(r) or (group=='input' and p.suffix.lower() in ('.md','.json','.sha256','.py','.txt')):add(group+'/'+r.as_posix(),p)



            else:skipped.append({'logical_path':group+'/'+r.as_posix(),'reason':'OUTSIDE_PUBLIC_ARTIFACT_ALLOWLIST','included':False})



    for name in ('INPUT_REGISTRATION.json','START_AUTHORIZATION.md','INPUT_IDENTITY_CHECK.json','RUN_CONTRACT.json','RUN_REGISTRATION.json','ACTUAL_MAIN_PROMPT.txt','PREFLIGHT.md','USER_REQUEST_EXACT.md','USER_REQUEST_BINDING.json','RUN_CLOCK.json','INPUT_BINDING_001.json','SOURCE_BINDINGS_001.json','SOURCE_BINDINGS_002.json','SOURCE_BINDINGS_003.json','INPUT_BINDING.json','SOURCE_BINDINGS.json'):



        p=RUN/name



        if p.exists():add('run/'+name,p)



    for p in sorted((RUN/'runtime/commands').glob('*.json')):



        add('actual_dispatch/'+p.name,p)



    for p in sorted(RUN.glob('ACTUAL_HELPER_PROMPT_*.txt')):add('actual_dispatch/'+p.name,p)

    for p in sorted(RUN.glob('ACTUAL_REPAIR_PROMPT_*.txt')):add('actual_dispatch/'+p.name,p)

    for p in sorted(RUN.glob('ACTUAL_CONTINUATION_[0-9][0-9][0-9]_PROMPT.md')):add('actual_dispatch/'+p.name,p)

    for p in sorted((RUN/'native/generation/data/c157.refs').glob('COORDINATOR_*.md')):

        add('coordinator_author_research/'+p.name,p)

    for name in ('VERIFIER_IMPORT_FAILURE_001.json','SOURCE_BINDING_RECHECK.json','SOURCE_BINDING_RECHECK_EXECUTION.json','DESIGN_IDENTITY_RERUN.json','DESIGN_IDENTITY_RERUN_BINDING.json'):

        p=RUN/'runtime'/name

        if p.exists():add('runtime/'+name,p)



    for name in (

        'UNEXECUTED_LEGACY_ADAPTERS.json', 'UNEXECUTED_TEMPLATE_AUDIT_002.json',

        'CLOCK_LABEL_CLARIFICATION.json', 'QUOTA_OBSERVATION_003.json',

        'COORDINATOR_FINAL_MATH_AUDIT.json', 'TERMINAL_ROLE_RECONCILIATION.json',

    ):

        p=RUN/'runtime'/name

        if p.exists():add('runtime/'+name,p)

    for name in (

        'prepare_closeout_003.py', 'finish_c157_controls_003.py',

        'audit_native_roles_001.py',

    ):

        p=RUN/'runtime'/name

        if p.exists():add('runtime_code/'+name,p)



    for name in ('T0_BINDING.json','BOOTSTRAP_RECONCILIATION.json','BOOTSTRAP_FAILURE_RECORD.json','CHECKSUM_VERIFICATION.json','INPUT_READBACK.json','SOURCE_RESTORE.json','AUTHOR_CONTROLLER_LAUNCH.json','AUTHOR_CONTROLLER_LAUNCH_002.json','OWNED_CONTROLS_LAUNCH.json','PRELAUNCH_TOOL_ERROR_001.json','OLD_GOAL_BEFORE_READONLY.json','OLD_GOAL_FINAL_READONLY.json','FINAL_PROCESS_STATE.json','FINAL_MATH_BINDING_AUDIT.json','FINAL_OPERATIONAL_RECEIPT.json','WATCHDOG_CLOSE.json','HORIZON_DOCTOR_STATUS.json'):



        p=RUN/'runtime'/name



        if p.exists():add('runtime/'+name,p)



    for p in sorted((RUN/'native/generation/data/c157.refs').glob('COORDINATOR_*')):



        add('coordinator_author_research/'+p.name,p)



    for name in ('START_RECEIPT.json','PREFLIGHT_REPAIR.json','APP_RECENT_CONFLICT_CHECK.json','BOOTSTRAP_FAILURE_001.json','STACK_IDENTITY.json','HORIZON_DOCTOR.txt','ROLE_REGISTRY.json','ACTUAL_INCREMENT.json','REMOTE_COLLISION_CHECK.json','BOOTSTRAP_FAILURE_001.json','COLLISION_RESOLUTION.json','ENVIRONMENT_STATUS.json','VERIFIER_HEALTH.json','SOURCE_FETCH_TRANSPORT_RECORD.json','PREFLIGHT_NATIVE_STATE.json','TOOL_START_RECORD.json'):



        p=RUN/'runtime'/name



        if p.exists():add('runtime/'+name,p)



    p=RUN/'runtime/exact_recurrence_check_001.py'



    if p.exists():add('coordinator_author_research/exact_recurrence_check_001.py',p)



    for name in ('ARCHIVER_IDENTITY.json','ARCHIVER_IDENTITY_002.json','ARCHIVER_IDENTITY_003.json','ARCHIVER_IDENTITY_004.json','ARCHIVER_IDENTITY_005.json','ARCHIVER_IDENTITY_006.json','ARCHIVER_IDENTITY_007.json','ARCHIVER_IDENTITY_008.json','TASK_RECEIVED.txt'):



        p=PUB/name



        if p.exists():add('archiver/'+name,p)



    safe_controller=('ACTUAL_THREAD_START_PUBLIC.json','START_RETURNS.jsonl','TURN_EVENTS.jsonl','MAIN_LAST_RETURN.json','PROCESS_START.json','PROCESS_EXIT.json','OLD_GOAL_BEFORE_METADATA.json','OLD_GOAL_AFTER_METADATA.json','CURRENT_THREAD_FINAL_METADATA.json','READONLY_FINAL_BINDING.json','READONLY_HELPER_START.json','READONLY_HELPER_PROCESS_EXIT.json','OLD_THREAD_METADATA.json','LATEST_QUOTA.json','QUOTA_LEDGER.jsonl','STOP_EVIDENCE.json','INTERRUPT_RETURN.json','SERVER_REQUESTS.jsonl','RPC_REQUESTS_SAFE.jsonl')



    for name in safe_controller:



        p=RUN/'runtime/controller'/name



        if p.exists():add('controller/'+name,p)



    # Additive same-activation recovery evidence; never overwrite first interruption.



    controllers=[RUN/'runtime/controller']+sorted((RUN/'runtime').glob('controller_recovery_[0-9][0-9][0-9]'))



    active_controller='controller'



    for directory in controllers[1:]:



        if (directory/'ACTUAL_THREAD_RESUME_PUBLIC.json').exists():



            active_controller=directory.name



        for name in safe_controller+('ACTUAL_THREAD_RESUME_PUBLIC.json','RECOVERY_BINDING.json','METER_CONFIRMATIONS.jsonl','CONTROLLER_ERROR.json','LIVE_STATUS.json','OWNED_LIVENESS.jsonl'):



            p=directory/name



            if p.exists():add(directory.name+'/'+name,p)



        for p in sorted(directory.glob('STEER_*.json')):



            add(directory.name+'/'+p.name,p)



    for name in ('AUTHOR_READONLY_STATUS.json','QUOTA_READONLY.json','OLD_GOAL_READONLY.json','PROCESS_START.json','PROCESS_EXIT.json'):



        p=RUN/'runtime/controller_recovery_probe'/name



        if p.exists():add('recovery_readonly/'+name,p)



    for name in ('prepare_native_001.py','launch_owned_001.py','deadline_archive_001.py','native_controller_002.py','prepare_recovery_002.py','native_recovery_probe_002.py','prepare_review_006.py','prepare_archive_revision_005.py'):



        p=RUN/'runtime'/name



        if p.exists():add('runtime_code/'+name,p)



    p=RUN/'ACTUAL_RECOVERY_PROMPT_002.txt'



    if p.exists():add('actual_dispatch/ACTUAL_RECOVERY_PROMPT_002.txt',p)



    for directory in sorted((RUN/'runtime').glob('controller_recovery_probe*')):



        if not directory.is_dir():continue



        for name in ('AUTHOR_READONLY_STATUS.json','QUOTA_READONLY.json','OLD_GOAL_READONLY.json','PROCESS_START.json','PROCESS_EXIT.json'):



            p=directory/name



            if p.exists():add('recovery_readonly/'+directory.name+'/'+name,p)



    for name in ('native_controller_003.py','native_controller_004.py','prepare_recovery_003.py','prepare_recovery_004.py','native_recovery_probe_003.py','prepare_probe_003.py','read_process_liveness_004.py','PROCESS_LIVENESS_READONLY_004.json','prepare_bind_review_006.py','bind_review_006.py','prepare_archive_revision_006.py'):



        p=RUN/'runtime'/name



        if p.exists():add('runtime_code/'+name,p)



    for p in sorted(RUN.glob('ACTUAL_RECOVERY_PROMPT_*.txt')):



        add('actual_dispatch/'+p.name,p)



    for p in sorted(RUN.glob('ACTUAL_CONTINUATION_PROMPT_*.txt')):



        add('actual_dispatch/'+p.name,p)



    for p in sorted(RUN.glob('ACTUAL_AUTHOR_CONTINUATION_*.txt')):

        add('actual_dispatch/'+p.name,p)

    for directory in [RUN/'runtime/controller']+sorted((RUN/'runtime').glob('controller[0-9][0-9][0-9]')):

        if not directory.is_dir():continue

        if (directory/'ACTUAL_THREAD_RESUME_PUBLIC.json').exists():active_controller=directory.name

        names=safe_controller+('ACTUAL_THREAD_RESUME_PUBLIC.json','CONTROLLER_ERROR.json','LIVE_STATUS.json','EFFECTIVE_CAPABILITY_GATE.json','ELICITATION_RESPONSES.jsonl','APPROVAL_RESPONSES.jsonl')

        for name in names:

            p=directory/name

            if p.exists():add(directory.name+'/'+name,p)

        for pattern in ('APPROVAL_*.json','APPROVAL_RESPONSE_*.json','ELICITATION_*.json','STEER_*.json','UNDELIVERED_*.json','RPC_ERROR_*.json'):

            for p in sorted(directory.glob(pattern)):add(directory.name+'/'+p.name,p)

    for pattern in ('RECOVERY_*.json','APPROVAL_DISPOSITION_*.json','COORDINATOR_SOURCE_STAGE_*.json','EXTERNAL_SOURCE_RECOVERY.json','PREPARE_BINDING.json','ROOT_INPUT_READING.json','PREVIOUS_ACTIVATION_READONLY.json','REMOTE_C157_SUCCESSOR_CHECK.json','NONMODEL_CAPACITY_OBSERVATION_*.json','OWNED_COMPUTATION_*'):

        for p in sorted((RUN/'runtime').glob(pattern)):

            if p.is_file():add('runtime/'+p.name,p)

    for p in sorted((RUN/'runtime/producer_sources').glob('*.py')):

        add('runtime_code/producer_sources/'+p.name,p)

    for name in ('FINAL_BUILDER_CAPABILITY_GATE.json','EXACT_BUILDER_BINDING.json','FINAL_BUILDER_CAPABILITY_GATE_PROBE_EXIT.json','NATIVE_IMPLEMENTATION_BINDING.json','native_cli_bridge.py','codex_controlled.cmd','probe_final_builder.py'):

        p=RUN/'runtime/verifier_gate'/name

        if p.exists():add('native_capability/'+name,p)

    for name in ('SOURCE_IDENTITY.json',):

        p=RUN/'native/generation/data/c157.refs/external'/name

        if p.exists():add('external_source_identity/'+name,p)

    p=PUB/'ARCHIVER_C157_EXTENSION_001.json'

    if p.exists():add('archiver/'+p.name,p)



    for name in ('native_controller_001.py','native_controller_002.py','native_controller_003.py','native_controller_004.py','goal_resource_guard_003.py'):
        p=RUN/'runtime'/name
        if p.exists():add('runtime_code/'+name,p)
    for p in sorted(PUB.glob('ARCHIVER_C157_EXTENSION_*.json')):
        add('archiver/'+p.name,p)

    # This Goal belongs only to C157. Its objective is the user's scoped task,
    # not an old/private Goal or hidden model instruction.
    for p in sorted((RUN/'runtime/goal_amendment').glob('*')):
        if p.is_file() and p.suffix in ('.json','.py','.md','.sha256'):
            add('goal_amendment/'+p.name,p)
    for directory in sorted((RUN/'runtime').glob('controller[0-9][0-9][0-9]')):
        for pattern in ('C157_GOAL_*.json','GOAL_READ_*.json','GOAL_SET_*.json','CONTINUATION_STEER_*.json'):
            for p in sorted(directory.glob(pattern)):
                add(directory.name+'/'+p.name,p)
    for name in ('READY.json','HEARTBEAT.json','RESOURCE_STOP_RESULT.json','CLOSED.json'):
        p=RUN/'runtime/resource_guard003'/name
        if p.exists():add('resource_guard003/'+name,p)
    for name in ('WATCHDOG_CLOSE.json','RESOURCE_GUARD_CLOSE.json'):
        p=RUN/'runtime'/name
        if p.exists():add('runtime/'+name,p)
    add('archiver/'+Path(__file__).name,Path(__file__))



    for name in ('READY.json','HEARTBEAT.json','HARD_STOP_RESULT.json','CLOSED.json'):



        p=RUN/'runtime/watchdog'/name



        if p.exists():add('hard_stop/'+name,p)



    p=RUN/'runtime/watchdog_stderr.txt'

    if p.exists():add('hard_stop/WATCHDOG_CLOSE_STDERR.txt',p)

    for name in ('verify_final_freeze_001.py','finish_c157_controls_001.py','finish_c157_controls_002.py'):

        p=RUN/'runtime'/name

        if p.exists():add('runtime_code/'+name,p)



    for name in ('hard_stop_watchdog.py','deadline_archive_001.py','prepare_native_001.py','launch_owned_001.py','prepare_controller_001.py','native_controller_001.py','native_controller_002.py','native_review_owned.py','check_frozen_packet_001.py','check_frozen_packet_002.py','prepare_review_003.py','bind_native_review_002.py','bind_native_review_003.py','bind_native_review_004.py','bind_native_review_005.py','bind_native_review_006.py','bind_native_review_007.py','finalize_c157_closeout_001.py','prepare_review_002.py','prepare_review_001.py','prepare_archive_revision_002.py','prepare_archive_revision_003.py','bind_native_review_001.py','accept_main_and_gate_extension_001.py','prepare_extension_review_001.py','bind_extension_review_001.py','read_final_native_state_001.py','finalize_math_001.py','prepare_archive_revision_004.py'):



        p=RUN/'runtime'/name



        if p.exists():add('runtime_code/'+name,p)



    for p in sorted((RUN/'runtime/controller').glob('STEER_*.json')):



        add('controller/'+p.name,p)



    for name in ('OLD_GOAL_READONLY.json','AUTHOR_READONLY_STATUS.json','PROCESS_START.json','PROCESS_EXIT.json','PROCESS_REMAINS.json','READONLY_FAILURE.json'):

        p=RUN/'runtime/final_readonly'/name

        if p.exists():add('final_readonly/'+name,p)



    for name in ('BOOTSTRAP_FAILURES.json','resource_stop_relay_001.py','prepare_archive_revision_002.py'):



        p=RUN/'runtime'/name



        if p.exists():add('runtime_code/'+name,p)



    for folder in ('resource_stop_relay','deadline_archive'):



        for name in ('READY.json','CLOSED.json','TRIGGERED.json','FAILURE.json'):



            p=RUN/'runtime'/folder/name



            if p.exists():add('nonmodel_stop/'+folder+'/'+name,p)



    # Full Goal objectives are never exported. Only selected metadata and hashes.



    for name in ('ORIGINAL_GOAL_BEFORE.json','ACTUAL_GOAL_ACTIVE_RETURN.json','GOAL_PAUSE_RETURN.json'):



        p=RUN/'runtime/controller'/name



        if p.exists():



            try:



                raw=stable(p);v=json.loads(raw);g=v.get('goal',{})



                safe={k:g[k] for k in ('id','status','createdAt','updatedAt','tokensUsed','elapsedSeconds') if k in g}



                safe.update({'source_sha256':sha(raw),'objective_sha256':sha(g.get('objective','').encode()),'full_objective_exported':False})



                add('controller/'+name.replace('.json','_METADATA.json'),b=enc(safe))



            except (OSError,ValueError) as exc:skipped.append({'logical_path':'controller/'+name,'reason':str(exc),'included':False})



    # C157-specific supported-client repair, capability and exact prompt evidence.

    for name in ('AUTHOR_RESTART_PROMPT_002.txt','AUTHOR_ROUTE_RESUME_003.txt'):

        p=RUN/name

        if p.exists():add('actual_dispatch/'+name,p)

    for directory in (RUN/'runtime/controller_resumed',RUN/'runtime/controller_routed'):

        if not directory.is_dir():continue

        if (directory/'ACTUAL_THREAD_START_PUBLIC.json').exists():active_controller=directory.name

        for name in safe_controller+('LIVE_STATUS.json','EFFECTIVE_CAPABILITY_GATE.json','ELICITATION_RESPONSES.jsonl','CONTROLLER_ERROR.json'):

            p=directory/name

            if p.exists():add(directory.name+'/'+name,p)

        for p in sorted(directory.glob('ELICITATION_*.json')):

            add(directory.name+'/'+p.name,p)

        for p in sorted(directory.glob('STEER_*.json')):

            add(directory.name+'/'+p.name,p)

    for name in ('EFFECTIVE_CAPABILITY_GATE.json',):

        p=RUN/'runtime/controller'/name

        if p.exists():add('controller/'+name,p)

    for name in (

        'INPUT_BYTE_BINDINGS.json','BOOTSTRAP_CORRECTION.json','DISPATCH_CAPABILITY_DESIGN.json',

        'CLIENT_PROTOCOL_CORRECTION_001.json','MEMORY_ROUTE_REPAIR_002.json','STATUS_TRANSITION_001.json',

        'AUTHOR_CONTROLLER_RESUME_001.json','AUTHOR_CONTROLLER_ROUTE_LAUNCH.json',

        'PRIMARY_SOURCE_RECOVERY_002.json','PRIMARY_PAGE_READ.json','PUBLICATION_ADAPTER_BINDING.json',

        'C157_LOCAL_PROCESS_CHECK.json','STACK_OBSERVATION_RECORD.json','FINAL_ROLE_AUDIT.json',

        'INPUT_SOURCE_LINEAGE.json','MODEL_ROLE_SCOPE.json','FINAL_PROCESS_READBACK.json',

        'RUN_CONTRACT_PRE_ACCURACY_003.json','RUN_CONTRACT_ACCURACY_CORRECTION_003.json',

        'STACK_HEALTH_SCOPE_CORRECTION_004.json','STACK_SAFE_SUMMARY.json',

        'PRE_REVIEW_QUOTA_GATE.json','NATIVE_REVIEW_LAUNCH_001.json','FINAL_QUOTA_GATE.json'

    ):

        p=RUN/'runtime'/name

        if p.exists():add('runtime/'+name,p)

    gate=RUN/'runtime/verifier_gate'

    for name in ('EFFECTIVE_NATIVE_CAPABILITY_GATE.json','NATIVE_IMPLEMENTATION_BINDING.json','PREFLIGHT_EXIT.json','codex_controlled.cmd','OPTION_PRECEDENCE_READONLY.json','OPTION_PRECEDENCE_EXIT.json'):

        p=gate/name

        if p.exists():add('native_capability/'+name,p)

    for name in ('native_controller_003.py','native_controller_004.py','native_review_owned_001.py','source_recovery_001.py',

                 'finish_c157_controls_003.py','finalize_c157_math_001.py','bind_c157_native_001.py','bind_c157_native_002.py'):

        p=RUN/'runtime'/name

        if p.exists():add('runtime_code/'+name,p)

    for p in sorted((RUN/'runtime/producer_sources').glob('*')):

        if p.is_file():add('runtime_code/producer_sources/'+p.name,p)



    for name in ('FINAL_BUILDER_CAPABILITY_GATE.json','FINAL_BUILDER_CAPABILITY_GATE_PROBE_EXIT.json',

                 'EXACT_BUILDER_BINDING.json','REVIEW_CAPABILITY_BINDING.json',

                 'ACTUAL_FINAL_NATIVE_CAPABILITY.json','ACTUAL_FINAL_NATIVE_CAPABILITY_PROBE_EXIT.json',

                 'ACTUAL_NATIVE_ARGV.json','native_cli_bridge.py'):

        p=RUN/'runtime/verifier_gate'/name

        if p.exists():add('native_capability/'+name,p)

    for name in ('BOOTSTRAP_FAILURES.json','INPUT_RESTORE_FAILURES.json','STACK_SAFE_SUMMARY.json',

                 'AUTHOR_FINAL_READBACK.json','NATIVE_REVIEW_LAUNCH_001.json',

                 'NONMODEL_CONTROL_FINAL_READBACK.json','FINAL_INPUT_AND_BINDING_AUDIT.json','REVIEW_PREPARATION_FAILURE_001.json'):

        p=RUN/'runtime'/name

        if p.exists():add('runtime/'+name,p)

    for name in ('PUBLIC_MESSAGES.jsonl','ELICITATION_RESPONSES.jsonl'):

        p=RUN/'runtime/controller'/name

        if p.exists():add('controller/'+name,p)



    for name in ('NATIVE_REVIEW_LAUNCH_002.json','VERIFIER_IMPORT_FAILURE_001.json',

                 'FINAL_NATIVE_STATE.json','NATIVE_CALL_FINAL_BINDING.json',

                 'AUTHOR_FINAL_READBACK.json','PRODUCER_SOURCES_BINDING.json'):

        p=RUN/'runtime'/name

        if p.exists():add('runtime/'+name,p)

    for name in ('native_review_stderr.txt','native_review_stderr_002.txt'):

        p=RUN/'runtime'/name

        if p.exists():add('execution_errors/'+name,p)

    for name in ('proof_steps.jsonl','failed_paths.jsonl','counterexamples.jsonl',

                 'branch_states.jsonl','big_decisions.jsonl','events.jsonl'):

        p=RUN/'native/generation/memory/c157'/name

        if p.exists():add('author_math_memory/'+name,p)



    # Exact C157 terminal metadata and run-local shutdown code.

    for name in ('RUN_CONTRACT_BEFORE_MATH_FREEZE.json',

                 'CLOSEOUT_SOURCE_BINDING.json','CLOSEOUT_LOCAL_FAILURE.json',

                 'MATH_FINALIZER_FAILURE_001.json'):

        p=RUN/'runtime'/name

        if p.exists():add('runtime/'+name,p)

    for name in ('read_final_native_state_001.py',):

        p=RUN/'runtime'/name

        if p.exists():add('runtime_code/'+name,p)

    for name in ('FINAL_ARCHIVE_DONE.json',):

        p=PUB/name

        if p.exists():add('publication_receipts/'+name,p)



    # C157 actual scoped approvals and exact local producer evidence.

    for name in ('SCOPED_APPROVAL_12_AUTHORITY.json','SCOPED_APPROVAL_18_AUTHORITY.json',

                 'CLOSEOUT_PREPARATION_BINDING.json','PREVIOUS_MODEL_PROCESS_READBACK_002.json','FINAL_AUDIT_FAILURE_001.json'):

        p=RUN/'runtime'/name

        if p.exists():add('runtime/'+name,p)

    for name in ('native_review_stderr_001.txt',):

        p=RUN/'runtime'/name

        if p.exists():add('execution_errors/'+name,p)

    for name in ('FINAL_MATH_BINDING_AUDIT.json','OPERATIONAL_SCOPE_CLARIFICATION.json',

                 'LATE_DESCENDANT_CENSUS_FAILURE.json'):

        p=RUN/'runtime'/name

        if p.exists():add('runtime/'+name,p)

    for p in sorted((RUN/'runtime/commands').glob('*.json')):

        if p.is_file():add('actual_dispatch/commands/'+p.name,p)



    # Preserve the preceding exact readback only in a later snapshot/commit.



    if (PUB/'LAST_PUBLICATION.json').exists():



        last=previous.get('readback_file')



        if last and Path(last).is_file():add('prior_receipts/'+previous['head']+'_REMOTE_READBACK.json',Path(last))



    need(not stopped or active_controller+'/STOP_EVIDENCE.json' in items or 'hard_stop/HARD_STOP_RESULT.json' in items,'Stop snapshot requires current-controller or watchdog stop evidence')



    def frozen_json(logical):



        row=items.get(logical)



        if row is None:return {}



        if row['reused']:



            # Source is double-read again, then bound to the selected snapshot hash.



            raw=stable(Path(row['source']));need(sha(raw)==row['sha256'],'Source changed after selection')



        else:raw=(payload/'files'/logical).read_bytes()



        return json.loads(raw)



    quota=frozen_json(active_controller+'/LATEST_QUOTA.json')



    stop=frozen_json(active_controller+'/STOP_EVIDENCE.json')



    if not stop and stopped:stop=frozen_json('hard_stop/HARD_STOP_RESULT.json')



    # Earlier interrupted turns remain evidence, not the current activation's stop state.



    decision=frozen_json('math/DECISION.json');proofs=[k for k in items if k.startswith('math/') and 'proof' in Path(k).name.lower()]



    reported={k:v for k,v in decision.items() if k in ('mathematical_status','N_status','X_status','CB_status','SC_status','result_level','status')}



    delivery={'generated_at':now(),'generator':'NONMODEL_TEMPLATE','run_id':contract['run_id'],'archive_kind':'STOP' if stopped else 'INCREMENTAL',



        'mathematical_status':'OPEN' if not proofs else 'SEE_SAVED_DECISION_AND_PROOFS_NOT_REASSESSED',



        'saved_decision_reported_fields':reported,'proof_artifacts':proofs,'mathematical_status_sources':[k for k in items if k.startswith('math/') and Path(k).name in ('DECISION.json','FINAL_RESULT.md','ACCEPTANCE.json','FINAL_SCOPE_DELTA.md','RESULT.md','CLAIMS_AND_GAPS.md','CASE_COVERAGE.md','LIVE_MATH_CHECKPOINT.md')],



        'no_complete_proof_inferred_from_acceptance_or_control_stop':True,'W0':contract['weekly_remaining_before'],'last_quota':quota,'quota_epoch':contract['week_resets_at'],



        'threshold_observed':False,'no_quota_consumption_target':True,



        'active_controller':active_controller,'stop_evidence':stop if stopped else {'status':'NOT_OBSERVED'},'provider_cancellation':stop.get('provider_cancellation','UNKNOWN'),



        'all_processes_closed':'UNKNOWN','shared_account_attribution':'UNKNOWN','model_summary_requested':False,



        'roles_created_cumulative':'SEE_SAVED_ROLE_REGISTRY','active_roles_peak':'UNKNOWN','model_requests_overlap_peak':'UNKNOWN',



        'provider_internal_requests_peak':'UNKNOWN','snapshot_not_atomic':True,'changing_or_unapproved_files_skipped':len(skipped),



        'no_next_epoch_or_automation_created':True,'archive_does_not_complete_mathematical_goal':True}



    add('delivery/DECISION.json',b=enc(delivery))



    status=delivery['mathematical_status']



    report='# Saved research delivery\n\nGenerated without a model at '+delivery['generated_at']+'.\n\nMathematical status: '+status+'. N/X/CB/SC remain OPEN absent a saved complete proof and its precise review binding. The saved reports below are authoritative for their stated scope; this archive does not evaluate or upgrade them.\n\n'



    report+='Saved decision fields (copied, not newly adjudicated):\n\n```json\n'+json.dumps(reported,ensure_ascii=False,indent=2)+'\n```\n\n'



    report+='- RUN_ID: '+contract['run_id']+'; W0: '+str(contract['weekly_remaining_before'])+'; last W: '+str(quota.get('remaining_percent','UNKNOWN'))+'; quota epoch: '+str(contract['week_resets_at'])+'.\n'



    report+='- No quota-consumption target; the old consume-to-1-percent policy is inapplicable. Precision: '+str(quota.get('precision','UNKNOWN'))+'.\n'



    report+='- Provider cancellation: '+str(delivery['provider_cancellation'])+'; all processes closed: UNKNOWN; shared attribution: UNKNOWN.\n'



    report+='- Snapshot is per-file stable, not atomic across files. See SNAPSHOT_REPORT.json for omitted or changing files. Stop/acceptance is not mathematical completion.\n\n'



    report+='Saved mathematical reports: '+', '.join('`'+k+'`' for k in delivery['mathematical_status_sources'])+'. Full logical-to-commit/path/hash bindings are in MANIFEST.json.\n'



    add('delivery/RESULT.md',b=report.encode())



    lines=['# C157 complete fixed-object index','','Every entry binds the saved bytes. Reused objects link to their already verified immutable commits. Newly added objects use paths relative to this index in this immutable snapshot. Publication does not upgrade mathematical status.','']



    for logical,row in sorted(items.items()):



        url=('https://github.com/'+REPOSITORY+'/blob/'+row['remote_commit']+'/'+row['remote_path']) if row['reused'] else '../../files/'+logical



        lines += ['- ['+logical+']('+url+') — '+str(row['bytes'])+' bytes; SHA-256 `'+row['sha256']+'`; '+('reused immutable original' if row['reused'] else 'new exact bytes')+'.']



    add('delivery/OBJECT_INDEX.md',b=('\n'.join(lines)+'\n').encode())



    snapshot_report={'at':now(),'not_atomic':True,'stable_read_method':'stat/read/stat/read/stat equality','skipped':skipped,



        'explicitly_excluded':['ACTUAL_RESUME_RETURN.json','VISIBLE_MAIN_MESSAGES.jsonl','raw sessions/transcripts/private reasoning','full Goal objectives','unrelated logs'],



        'source_roots':{k:str(v) for k,v in roots.items()},'publication_mode':'append-only exact additions','no_model_calls':True}



    save(payload/'SNAPSHOT_REPORT.json',snapshot_report)



    manifest={'schema':'rh-nonmodel-archive-v1','created_at':now(),'run_id':contract['run_id'],'mathematical_baseline':BASE,'branch':BRANCH,'prefix':prefix,



        'files':list(items.values()),'self_hash_excluded':True,'snapshot_report':fingerprint((payload/'SNAPSHOT_REPORT.json').read_bytes()),



        'remote_readback_in_successor_only':True,'archive_kind':delivery['archive_kind']}



    save(payload/'MANIFEST.json',manifest)



    inventory=[]



    for p in sorted(payload.rglob('*')):



        if p.is_file():inventory.append({'path':p.relative_to(payload).as_posix(),'remote_path':prefix+p.relative_to(payload).as_posix(),**fingerprint(p.read_bytes())})



    save(dest/'SNAPSHOT.json',{'label':label,'prefix':prefix,'files':inventory,'manifest_sha256':sha((payload/'MANIFEST.json').read_bytes()),'archive_helper_sha256':sha(Path(__file__).read_bytes()),'stopped':stopped})



    return {'snapshot':str(dest),'payload_files':len(inventory),'logical_files':len(items),'reused':sum(x['reused'] for x in items.values()),'skipped':len(skipped),'remote_mutations':0}



def validate_local(dest):



    snap=load(dest/'SNAPSHOT.json');need(snap['archive_helper_sha256']==sha(Path(__file__).read_bytes()),'Helper changed after snapshot; freeze a new snapshot')



    files=snap['files'];need(len(files)==len({r['path'] for r in files}),'Duplicate payload paths')



    actual={p.relative_to(dest/'payload').as_posix() for p in (dest/'payload').rglob('*') if p.is_file()}



    need(actual=={r['path'] for r in files},'Unmanifested payload files')



    for row in files:



        relsafe(row['path']);b=(dest/'payload'/row['path']).read_bytes();public_bytes(b)



        need(all(row[k]==v for k,v in fingerprint(b).items()),'Frozen payload changed')



        need(row['remote_path']==snap['prefix']+row['path'],'Wrong remote payload path')



    need(sha((dest/'payload/MANIFEST.json').read_bytes())==snap['manifest_sha256'],'Manifest changed')



    return snap



def prepare(dest):



    snap=validate_local(dest);before=guard();trees=Trees();ref=api('git/ref/heads/'+BRANCH,missing=True)



    last=load(PUB/'LAST_PUBLICATION.json') if (PUB/'LAST_PUBLICATION.json').exists() else None



    parent=ref['object']['sha'] if ref else BASE



    need((last and ref and parent==last['head']) or (last is None and ref is None),'Publication branch differs from the recorded head')



    commit=api('git/commits/'+parent);tree=commit['tree']['sha']



    need(trees.lookup(tree,snap['prefix']) is None,'Immutable remote snapshot prefix already exists')



    n=exclusions(trees,tree)



    commits={}



    for row in load(dest/'payload/MANIFEST.json')['files']:



        if row['reused']:



            if row['remote_commit'] not in commits:commits[row['remote_commit']]=api('git/commits/'+row['remote_commit'])



            old=commits[row['remote_commit']];e=trees.lookup(old['tree']['sha'],row['remote_path'])



            need(e and e['type']=='blob' and e['sha']==row['git_blob_sha1'],'Reused fixed link mismatch')



    need(guard()==before,'Guard changed during prepare')



    receipt={'at':now(),'status':'READY_GET_ONLY','parent':parent,'parent_tree':tree,'create_branch':ref is None,'guard':before,



        'snapshot_sha256':sha((dest/'SNAPSHOT.json').read_bytes()),'manifest_sha256':snap['manifest_sha256'],'exclusions_preserved':n,'remote_mutations':0}



    save(dest/'PREPARED.json',receipt);return receipt



def readback(dest):



    snap=validate_local(dest)



    published=load(dest/('PUBLISHED.json' if (dest/'PUBLISHED.json').exists() else 'CREATED_COMMIT.json'))



    head=published['head'];before=published['guard']



    need(api('git/ref/heads/'+BRANCH)['object']['sha']==head,'Publication branch moved')



    if not (dest/'PUBLISHED.json').exists():save(dest/'PUBLISHED.json',{**published,'recovered_by_exact_ref_GET':True})



    files=[]



    for row in snap['files']:



        raw=api('contents/'+urllib.parse.quote(row['remote_path'],safe='/')+'?ref='+head,raw=True)



        need(all(row[k]==v for k,v in fingerprint(raw).items()),'Remote GET bytes differ')



        files.append({**row,'remote_commit':head,'exact':True})



    need(guard()==before,'Local branch/index/policy or PR91 changed')



    result={'at':now(),'head':head,'branch':BRANCH,'parent':published['parent'],'baseline':BASE,'prefix':snap['prefix'],'files':files,



        'remote_all_bytes_equal':True,'local_head_index_branch_policy_preserved':True,'PR91_preserved':True,'C064_absent':True,



        'private_exclusions_preserved':published['exclusions_preserved'],'exact_additions_only':True,'issue_or_PR_comments':0,'Goal_mutations':0,



        'receipt_not_self_included':True,'receipt_publication':'subsequent snapshot only'}



    target=dest/'REMOTE_READBACK.json';save(target,result)



    manifest=load(dest/'payload/MANIFEST.json');mapping={}



    for row in manifest['files']:



        mapping[row['logical_path']]={**row,'remote_commit':row.get('remote_commit',head)}



    save(PUB/'LAST_PUBLICATION.json',{'head':head,'branch':BRANCH,'readback_file':str(target),'files':mapping})



    return {'head':head,'remote_all_bytes_equal':True,'readback':str(target),'receipt_not_self_included':True}



def publish(dest):



    need(WRITE,'publish requires --write');snap=validate_local(dest);prepared=load(dest/'PREPARED.json')



    need(prepared['snapshot_sha256']==sha((dest/'SNAPSHOT.json').read_bytes()),'Prepared snapshot changed')



    need(not (dest/'WRITE_INTENT.json').exists(),'Existing write attempt: reconcile outcome, no blind retry')



    need(guard()==prepared['guard'],'Guard changed since preparation')



    ref=api('git/ref/heads/'+BRANCH,missing=True)



    need((ref is None and prepared['create_branch']) or (ref and not prepared['create_branch'] and ref['object']['sha']==prepared['parent']),'Publication branch moved')



    trees=Trees();exclusions(trees,prepared['parent_tree'])



    save(dest/'WRITE_INTENT.json',{'at':now(),'parent':prepared['parent'],'snapshot_sha256':prepared['snapshot_sha256'],'no_blind_retry':True,'inline_tree_content':True})



    expected=[];inline=[]



    for row in snap['files']:



        b=(dest/'payload'/row['path']).read_bytes()



        need(blob(b)==row['git_blob_sha1'],'Frozen payload blob mismatch')



        base={'path':row['remote_path'],'mode':'100644','type':'blob'}



        expected.append({**base,'sha':row['git_blob_sha1']})



        inline.append({**base,'content':b.decode('utf-8')})



    body={'base_tree':prepared['parent_tree'],'tree':inline}



    save(dest/'INLINE_TREE_REQUEST_BINDING.json',{'at':now(),'bytes':len(enc(body)),'sha256':sha(enc(body)),'entries':len(inline),'documented_GitHub_tree_content':True,'write_automatic_retries':0})



    tree=api('git/trees',body)



    save(dest/'CREATED_TREE.json',{'at':now(),'sha':tree['sha'],'base_tree':prepared['parent_tree']})



    need(sorted(trees.additions(prepared['parent_tree'],tree['sha']),key=lambda x:x['path'])==sorted(expected,key=lambda x:x['path']),'Tree contains unexpected changes or different blob bytes')



    commit=api('git/commits',{'message':'research: archive Rethlas C157 actual-trace and execution evidence '+('stop evidence' if snap['stopped'] else 'increment')+' '+snap['label'],'tree':tree['sha'],'parents':[prepared['parent']]});head=commit['sha']



    need(guard()==prepared['guard'],'Guard changed before branch publication')



    ref=api('git/ref/heads/'+BRANCH,missing=True)



    need((ref is None and prepared['create_branch']) or (ref and not prepared['create_branch'] and ref['object']['sha']==prepared['parent']),'Concurrent branch update detected')



    intent={'head':head,'parent':prepared['parent'],'guard':prepared['guard'],'exclusions_preserved':prepared['exclusions_preserved'],'branch':BRANCH,'tree':tree['sha'],'at':now()}



    save(dest/'CREATED_COMMIT.json',intent)



    if prepared['create_branch']:v=api('git/refs',{'ref':'refs/heads/'+BRANCH,'sha':head})



    else:v=api('git/refs/heads/'+BRANCH,{'sha':head,'force':False},method='PATCH')



    need(v['object']['sha']==head,'Branch response mismatch');save(dest/'PUBLISHED.json',intent)



    return readback(dest)



def main():



    global OP,WRITE



    a=argparse.ArgumentParser(description=__doc__);a.add_argument('mode',choices=('snapshot','prepare','publish','readback'));a.add_argument('--label',required=True);a.add_argument('--stop',action='store_true');a.add_argument('--write',action='store_true');args=a.parse_args()



    need(re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_-]{0,90}',args.label),'Unsafe snapshot label')



    need(not args.write or args.mode=='publish','--write only with publish');need(args.mode!='publish' or args.write,'publish requires explicit --write')



    need(not args.stop or args.mode=='snapshot','--stop only with snapshot');WRITE=args.write



    OP=PUB/'operations'/(datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S_%fZ')+'_'+args.mode);OP.mkdir(parents=True)



    save(OP/'COMMAND.json',{'argv':sys.argv,'at':now(),'write_enabled':WRITE,'no_model_calls':True})



    dest=PUB/'snapshots'/args.label



    result=snapshot(args.label,args.stop) if args.mode=='snapshot' else {'prepare':prepare,'publish':publish,'readback':readback}[args.mode](dest)



    save(OP/'RESULT.json',result);print(json.dumps(result,ensure_ascii=False))



if __name__=='__main__':



    try:main()



    except Exception as exc:



        result={'status':'STOPPED_FAIL_CLOSED','error_type':type(exc).__name__,'reason':str(exc),'remote_write_enabled':WRITE}



        if OP:save(OP/'FAILURE.json',result)



        print(json.dumps(result),file=sys.stderr);sys.exit(1)



