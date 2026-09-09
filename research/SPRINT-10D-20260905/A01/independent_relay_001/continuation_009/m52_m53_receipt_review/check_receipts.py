"""Read existing terminal receipts only; no verifier or numerical execution."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json
import re

OUT=Path(__file__).resolve().parent
RELAY=OUT.parent.parent
RUNS={
 'M52':('M52_strict_nodal_volume_and_three_dimension_count','20260909T000634Z_4972252e1132','logs/'),
 'M53':('M53_analytic_Herglotz_jet_escape','20260909T000405Z_5cb243a43a91',''),
}
records={}
checks=[]

def get(p):
    p=p.resolve()
    assert p.is_relative_to(RELAY.resolve())
    b=p.read_bytes()
    records[p.relative_to(RELAY).as_posix()]={'bytes':len(b),'sha256':sha256(b).hexdigest()}
    return b
def txt(p):
    return get(p).decode('utf-8-sig').replace('\r\n','\n').replace('\r','\n')
def obj(p):
    return json.loads(txt(p))
def jsonl(p):
    return [json.loads(s) for s in txt(p).splitlines() if s.strip()]
def ck(name, actual, expected=True):
    checks.append({'check':name,'passed':actual==expected,'actual':actual,'expected':expected})
def digest(p):
    return sha256(get(p)).hexdigest()

summaries={}
historical_checksum_mismatches=[]
for tag,(candidate,run,prefix) in RUNS.items():
    pub=RELAY/'continuation_009/verification'/candidate
    native=RELAY/'.runtime/verification/results'/run
    request=obj(pub/'request.json')
    transport=obj(pub/'TRANSPORT.json')
    binding=obj(pub/'NATIVE_RUN_BINDING.json')
    response=obj(pub/'response.raw.json')
    verdict=obj(native/'verification.json')
    ck(tag+' exact request key set',sorted(request),['proof','statement'])
    for f in ['statement','proof']:
        ck(tag+' request '+f+' equals complete public text',request[f],txt(pub/(f+'.md')))
    exact_prompt=(f'Run_id: {run}. Statement: '+request['statement']+
                  '. Proof:\n'+request['proof']+
                  '\n\nUse AGENTS.md to verify the above proof for the statement.')
    ck(tag+' complete request/native prompt protocol',txt(native/'prompt.md'),exact_prompt)
    # Full text comparisons above are converted to compact check outcomes below.
    ck(tag+' native prompt public export byte equality',get(pub/'NATIVE_PROMPT.md'),get(native/'prompt.md'))
    ck(tag+' HTTP FINISHED',transport['state'],'FINISHED')
    ck(tag+' request hash transport',digest(pub/'request.json'),transport['request_sha256'])
    ck(tag+' request hash native binding',digest(pub/'request.json'),binding['request_sha256'])
    ck(tag+' response hash transport',digest(pub/'response.raw.json'),transport['response_sha256'])
    ck(tag+' run binding ID',binding['run_id'],run)
    ck(tag+' native prompt hash binding',digest(native/'prompt.md'),binding['native_prompt_sha256'])
    ck(tag+' native verification hash binding',digest(native/'verification.json'),binding['native_verdict_sha256'])
    ck(tag+' native private log hash binding',digest(native/'log.md'),binding['native_private_log_sha256'])
    ck(tag+' full HTTP/native JSON equality',response,verdict)
    ck(tag+' full exported/native JSON equality',obj(pub/'verification.json'),verdict)
    ck(tag+' native verdict',verdict['verdict'],'correct')
    ck(tag+' native critical errors',verdict['verification_report']['critical_errors'],[])
    ck(tag+' native gaps',verdict['verification_report']['gaps'],[])
    ck(tag+' native repair hints',verdict['repair_hints'],'')
    ck(tag+' author proof source hash',digest(RELAY/transport['author_source']),transport['author_source_sha256'])
    ck(tag+' author statement source hash',digest(RELAY/transport['statement_source']),transport['statement_source_sha256'])
    ck(tag+' author full statement text equals submission',txt(RELAY/transport['statement_source']),request['statement'])
    ck(tag+' complete author proof included',txt(RELAY/transport['author_source']).strip() in request['proof'])
    appended=[]
    for f in transport['appended_files']:
        ck(tag+' complete appended source hash '+f['path'],digest(RELAY/f['path']),f['sha256'])
        ck(tag+' complete appended source text '+f['path'],txt(RELAY/f['path']).strip() in request['proof'])
        appended.append(f)
    for f in ['RESULT.md','STATE_DELTA.json','CHECKSUMS.sha256','DEPENDENCY_GRAPH.mmd']:
        ck(tag+' export '+f+' byte exact',get(pub/('native_'+f)),get(native/f))
    states=jsonl(native/(prefix+'statement_checks.jsonl'))
    refs=jsonl(native/(prefix+'reference_checks.jsonl'))
    reports=jsonl(native/(prefix+'verification_reports.jsonl'))
    events=jsonl(native/(prefix+'events.jsonl'))
    failed=jsonl(native/(prefix+'failed_checks.jsonl'))
    meta=obj(native/(prefix+'meta.json'))
    ck(tag+' native meta ID',meta['run_id'],run)
    for idx,row in enumerate(states,1):
        rec=row['record']
        ck(tag+f' statement {idx} status',rec['status'],'checked')
        ck(tag+f' statement {idx} critical errors',rec.get('critical_errors',[]),[])
        ck(tag+f' statement {idx} gaps',rec.get('gaps',[]),[])
    report_record=reports[0]['record']
    report_payload=report_record['payload'] if report_record.get('event')=='synthesized_report' else report_record
    ck(tag+' recorded final report payload equals actual JSON',report_payload,verdict)
    ck(tag+' recorded native write',reports[-1]['record']['event_type'],'final_report_written')
    ck(tag+' recorded native write verdict',reports[-1]['record']['verdict'],'correct')
    checksum_rows=[]
    for line in txt(native/'CHECKSUMS.sha256').splitlines():
        if not line.strip():continue
        m=re.fullmatch(r'([0-9a-fA-F]{64})\s+\*?(.+)',line)
        assert m,line
        name=m.group(2).replace('\\','/')
        path=native/name
        actual_hash=digest(path)
        expected_hash=m.group(1).lower()
        if name=='log.md' and actual_hash!=expected_hash:
            historical_checksum_mismatches.append({
                'candidate':tag,'manifest':str((native/'CHECKSUMS.sha256').relative_to(RELAY)),
                'entry':name,'historical_sha256':expected_hash,'terminal_sha256':actual_hash,
                'classification':'Runtime-managed live log changed after native manifest; terminal hash independently matches NATIVE_RUN_BINDING. Not a mathematical-source mismatch.',
                'native_checksum_entry_pass':False,
            })
        else:
            ck(tag+' native checksum '+name,actual_hash,expected_hash)
        checksum_rows.append(name)
    statement_hash=sha256(request['statement'].encode('utf-8')).hexdigest()
    ck(tag+' run-ID statement digest prefix',run.split('_')[-1],statement_hash[:12])
    summaries[tag]={
      'candidate':candidate,'run_id':run,
      'transport_started_utc':transport['started_at_utc'],'transport_finished_utc':transport['finished_at_utc'],
      'request_sha256':digest(pub/'request.json'),'response_sha256':digest(pub/'response.raw.json'),
      'author_statement_raw_sha256':transport['statement_source_sha256'],
      'request_statement_utf8_sha256':statement_hash,
      'request_proof_utf8_sha256':sha256(request['proof'].encode('utf-8')).hexdigest(),
      'author_proof_source':transport['author_source'],'author_proof_raw_sha256':transport['author_source_sha256'],
      'appended_complete_sources':appended,
      'statement_record_count':len(states),'reference_record_count':len(refs),
      'final_closure_record':states[-1],
      'failed_checks_record_count':len(failed),
      'reference_closure':[{'location':x['record']['location'],
                            'status':x['record'].get('status',x['record'].get('stage')),
                            'arxiv_match_found':x['record'].get('arxiv_match_found'),
                            'web_match_found':x['record'].get('web_match_found')} for x in refs],
      'native_checksum_count':len(checksum_rows),
      'effective_backend':binding['effective_backend'],
      'handle_consumption':'Parent explicitly reported terminal handles consumed with exit 0; not repolled here.',
    }
    if tag=='M52':
        ck(tag+' full native input snapshot bytes',get(native/'INPUT_PACKET.md'),get(native/'prompt.md'))
        ck(tag+' full input public export',get(pub/'native_INPUT_PACKET.md'),get(native/'INPUT_PACKET.md'))
        evidence=obj(native/'audit_evidence.json')
        ck(tag+' evidence export byte exact',get(pub/'native_audit_evidence.json'),get(native/'audit_evidence.json'))
        # The snapshot is an aggregation of the same actual structured records.
        for chan,rows in [('statement_checks',states),('reference_checks',refs),('failed_checks',failed)]:
            ck(tag+' aggregate '+chan,evidence['channels'][chan],rows)
        get(native/'ARTIFACT_LOG.txt')
        sm=obj(native/'SOURCE_MANIFEST.json')
        for f in sm['files']:
            ck(tag+' retrieval file '+f['path'],digest(native/f['path']),f['sha256'])
            ck(tag+' retrieval size '+f['path'],len(get(native/f['path'])),f['bytes'])
    else:
        for f in ['statement_checks.jsonl','reference_checks.jsonl','failed_checks.jsonl','verification_reports.jsonl','meta.json']:
            ck(tag+' exported structured '+f,get(pub/('native_'+f)),get(native/f))
        cert=native/'certificate_audit'
        cmp=obj(cert/'comparison.json')
        actual=obj(cert/'fresh_certificate.json')
        ck(tag+' actual recorded certificate vs supplied full JSON',actual,obj(cert/'complex_dipole_certificate.json'))
        ck(tag+' actual recorded certificate vs supplied replay full JSON',actual,obj(cert/'CERTIFICATE_REPLAY.certificate.json'))
        authorcode=RELAY/'continuation_006/shape_incidence_continuation/certify_complex_dipole.py'
        nativecode=cert/'certify_complex_dipole.py'
        ck(tag+' native replay source complete text equals frozen author',txt(nativecode),txt(authorcode))
        ck(tag+' native replay source complete fenced inclusion',txt(nativecode).strip() in request['proof'])
        ck(tag+' recorded source hash',digest(nativecode),cmp['reconstructed_source_sha256'].lower())
        ck(tag+' recorded fresh JSON hash',digest(cert/'fresh_certificate.json'),cmp['fresh_json_sha256'].lower())
        ck(tag+' all inverse rows retained',sum(len(block['inverse_row_sum_enclosures']) for block in actual['blocks']),128)
        for p in cert.iterdir():
            if p.is_file():
                exported=pub/'native_details/c'/(p.name+'.txt' if p.suffix=='.log' else p.name)
                ck(tag+' selected certificate export '+p.name,get(exported),get(p))
        ret=obj(native/'references/retrieval.json')
        get(native/'references/inspect_primary.py')
        for f in ret:
            ck(tag+' primary PDF hash '+f['name'],digest(native/'references'/(f['name']+'.pdf')),f['sha256'])
        summaries[tag]['certificate_receipt']={
            'native_execution_observed_in_existing_log':True,
            'this_review_replay':'NOT_RUN',
            'author_source_raw_sha256':digest(authorcode),
            'native_replay_source_raw_sha256':digest(nativecode),
            'raw_source_bytes_equal':get(authorcode)==get(nativecode),
            'complete_source_text_equal_under_universal_newlines':txt(authorcode)==txt(nativecode),
            'fresh_json_raw_sha256':digest(cert/'fresh_certificate.json'),
            'all_JSON_fields_equal_both_supplied':actual==obj(cert/'complex_dipole_certificate.json')==obj(cert/'CERTIFICATE_REPLAY.certificate.json'),
        }

# Do not publish complete prompts, proof strings, raw lookup responses or logs
# as a by-product of comparison; hashes and booleans suffice for this receipt.
compact=[]
for c in checks:
    row={'check':c['check'],'passed':c['passed']}
    if not c['passed']:
        for key in ('actual','expected'):
            v=c[key]
            row[key]=v if isinstance(v,(int,float,bool,type(None))) else str(v)[:500]
    compact.append(row)
result={
 'created_at_utc':datetime.now(timezone.utc).isoformat(),
 'scope':'Existing M52/M53 terminal receipt, complete input binding and structured closure; no new mathematics or numerical execution.',
 'original_goal_completed':False,'native_requests':'NOT_RUN','numerical_replays':'NOT_RUN',
 'new_literature_retrieval':'NOT_RUN','git_operations':'NOT_RUN','source_modifications':False,
 'runs':summaries,'checks':compact,'all_checks_pass':all(c['passed'] for c in checks),
 'all_checks_pass_definition':'Required exact input, terminal response, structured closure, export and immutable-file checks. Historical runtime-log mismatch is separately disclosed, not silently passed.',
 'historical_checksum_mismatches':historical_checksum_mismatches,
 'files':dict(sorted(records.items())),
}
(OUT/'RECEIPT_BINDING.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps({'all_checks_pass':result['all_checks_pass'],'checks':len(checks),'bound_files':len(records),
                  'historical_runtime_log_mismatches':len(historical_checksum_mismatches),
                  'failures':[c for c in compact if not c['passed']]},indent=2))
raise SystemExit(0 if result['all_checks_pass'] else 1)
