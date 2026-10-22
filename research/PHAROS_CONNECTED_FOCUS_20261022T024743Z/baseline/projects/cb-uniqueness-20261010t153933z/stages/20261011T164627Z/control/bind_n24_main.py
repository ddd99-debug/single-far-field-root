"""Independent document/receipt byte audit only; no mathematical computation."""
from pathlib import Path
import json, hashlib, datetime, re
root=Path.cwd(); stage=root/'stages/20261011T164627Z'; d=stage/'results/max/round24'
def unwrap(p):
    x=json.loads(p.read_text()); return x.get('structuredContent',{}).get('result') or json.loads(next(y['text'] for y in x['content'] if y['type']=='text'))
def sha(b):return hashlib.sha256(b).hexdigest()
f=unwrap(stage/'control/MAIN_NATIVE_GET_a47c11bc04d476f2.json'); r=unwrap(d/'NATIVE_RESPONSE.json')
p=json.loads((d/'FROZEN_PAYLOAD.json').read_text()); v=json.loads((d/'VERIFICATION.json').read_text())
gb=(root/'fact_graph/facts/a47c11bc04d476f2.md').read_bytes(); g=gb.decode(); header,body=g[4:].split('\n---\n',1)
fields=dict(line.split(': ',1) for line in header.splitlines())
graph_s,graph_p=body.split('## statement\n',1)[1].split('\n\n## proof\n',1)
graph_p,graph_intuition=graph_p.rsplit('\n\n## intuition\n',1)
lp=Path(r['verify_log']); lb=lp.read_bytes(); log=lb.decode()
preds=[x.strip() for x in fields['predecessors'][1:-1].split(',')]
checks={'accepted_true':r['accepted'] is True,'response_id':r['fact_id']==f['fact_id']=='a47c11bc04d476f2','no_write_error':not r.get('write_error'),'correct_terminal':v['verdict']=='correct','no_errors':v['verification_report']['critical_errors']==[],'no_gaps':v['verification_report']['gaps']==[],
'S_file_payload':(d/'STATEMENT.md').read_text()==p['statement'],'P_file_payload':(d/'PROOF.md').read_text()==p['proof'],
'S_exact_minus2LF':p['statement'][:-2]==f['statement'] and p['statement'].endswith('\n\n'),'P_exact_minus1LF':p['proof'][:-1]==f['proof'] and p['proof'].endswith('\n'),
'native_predecessors':p['predecessors']==f['predecessors'],'graph_predecessors':preds==p['predecessors'],'native_glossary':f['glossary_introduces']==p['glossary_introduces'],'graph_glossary':json.loads(fields['glossary_introduces'])==p['glossary_introduces'],'external_refs_semantic_exact':json.loads(fields['external_refs'])==p['external_refs'],
'graph_statement':graph_s==f['statement'],'graph_proof':graph_p.rstrip('\n')==f['proof'].rstrip('\n'),'graph_id':fields['fact_id']==f['fact_id'],'actual_graph_copy':(d/'ACTUAL_NATIVE_FACT.md').read_bytes()==gb,
'full_log_copy':(d/'COMPLETE_VERIFIER_LOG.md').read_bytes()==lb,'terminal_copy':(lp.parent/'verification.json').read_bytes()==(d/'VERIFICATION.json').read_bytes(),'S_log':p['statement'] in log,'P_log':p['proof'] in log,
'source_original':sha((d/'N23_SOURCE_BODY.md').read_bytes())=='f6de4a28320c79191f74a4230d66576a223023d56e1d0991fcc8dd835876ff8a','whole_N23_embedded':(d/'N23_SOURCE_BODY.md').read_text() in f['proof'],'amplitude_embedded_minus_terminal_LF':(d/'CHECKED_AMPLITUDE_CONSUMER.md').read_text().rstrip('\n') in f['proof'],'graph_intuition':graph_intuition.rstrip('\n')==p['intuition'].rstrip('\n')}
for id in p['predecessors']:
    a=unwrap(d/('FACT_'+id+'_NATIVE_GET.json'));checks['predecessor_log_'+id]=id in log and a['statement'] in log
session=re.search(r'^session id: (.+)$',log,re.M).group(1)
checks['run_log']='Run_id: '+lp.parent.name+'.' in log
checks['session_log']=session=='01a12c8b-693f-7e03-abdc-cac2535b9448'
out={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'fact_id':f['fact_id'],'checks':checks,'all_checks_pass':all(checks.values()),'run':lp.parent.name,'session':session,'payload_sha256':sha((d/'FROZEN_PAYLOAD.json').read_bytes()),'native_statement_sha256':sha(f['statement'].encode()),'native_proof_sha256':sha(f['proof'].encode()),'graph_sha256':sha(gb),'full_log_bytes':len(lb),'full_log_lines':len(lb.splitlines()),'full_log_sha256':sha(lb),'graph_proof_terminal_lfs':len(graph_p)-len(graph_p.rstrip('\n')),'native_proof_terminal_lfs':len(f['proof'])-len(f['proof'].rstrip('\n')),'reading_limit':'Full frozen statement/preface, unchanged whole N23 proof, complete amplitude consumer and scope audit read before review; complete terminal report read. Entire log byte-bound with S/P/predecessors; no claim all 4260 log lines cognitively read. Original external-source reading credited to author only.','scope':'Full positive-part/source/amplitude necessary-condition and method-limit theorem for the original nested pair. No N exclusion, CB uniqueness or novelty inferred.','format_note':'Author first DRAFT graph_refs_match compared JSON key serialization order; this audit compares exact parsed keys/values with unchanged list order. Graph body checked through actual statement/proof markers and explicitly recorded terminal LFs, not an assumed extra prefix newline. Original draft preserved.'}
(stage/'control/FACT_BINDING_a47c11bc04d476f2_MAIN.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
print(json.dumps(out,indent=2,ensure_ascii=False))
