"""Independent execution of supplied mathematical sources in this run only."""
from pathlib import Path
import sys, subprocess, json, datetime
from concurrent.futures import ThreadPoolExecutor

run=Path(__file__).resolve().parent
replay=run/'replay'
logs=replay/'logs'
logs.mkdir(exist_ok=True)

def execute(name, command):
    begin=datetime.datetime.now(datetime.timezone.utc).isoformat()
    p=subprocess.run([sys.executable, '-B', *command], cwd=replay, capture_output=True)
    (logs/(name+'.stdout.txt')).write_bytes(p.stdout)
    (logs/(name+'.stderr.txt')).write_bytes(p.stderr)
    result={'name':name, 'started_utc':begin, 'command':[sys.executable,'-B',*command],
            'cwd':str(replay), 'exit_code':p.returncode,
            'stdout':str((logs/(name+'.stdout.txt')).relative_to(run)),
            'stderr':str((logs/(name+'.stderr.txt')).relative_to(run))}
    print(json.dumps(result),flush=True)
    return result

cert='data/relay001/continuation_013_second_order.refs/c006/complex_dipole_certificate.json'
record=[execute('first_order',['certify_complex_dipole.py','--output',cert])]
if record[0]['exit_code']:
    raise RuntimeError('first-order certificate failed; see retained raw logs')
tasks=[('side_operator',['certify_side_operator.py','--output','SIDE_INDEPENDENT.json']),
       ('full_load',['certify_second_order_load.py','--prefix','FULL_LOAD_INDEPENDENT']),
       ('exact_algebra',['exact_algebra_checks.py']),
       ('exact_side_algebra',['exact_side_algebra.py'])]
with ThreadPoolExecutor(max_workers=4) as pool:
    futures=[pool.submit(execute,*task) for task in tasks]
    record.extend(f.result() for f in futures)

comparisons={}
if not any(r['exit_code'] for r in record):
    fresh_first=json.loads((replay/cert).read_text())
    fresh_side=json.loads((replay/'SIDE_INDEPENDENT.json').read_text())
    fresh_full=json.loads((replay/'FULL_LOAD_INDEPENDENT.json').read_text())
    comparisons['first_order_all_fields_equal']=fresh_first==json.loads((replay/'supplied_first_order.json').read_text())
    comparisons['side_all_fields_equal']=fresh_side==json.loads((replay/'supplied_side.json').read_text())
    supplied_full=json.loads((replay/'supplied_full_load.json').read_text())
    comparisons['full_load_math_fields_equal']={k:v for k,v in fresh_full.items() if k!='elapsed_seconds'}=={k:v for k,v in supplied_full.items() if k!='elapsed_seconds'}
result={'runs':record,'comparisons':comparisons,'all_exits_zero':all(r['exit_code']==0 for r in record),
        'model_request':'gpt-6-astra / ultra','effective_backend':'UNVERIFIED',
        'scope':'Fresh execution of embedded sources; analytic validity audited separately.'}
(replay/'INDEPENDENT_REPLAY_REPORT.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'comparisons':comparisons,'all_exits_zero':result['all_exits_zero']},indent=2))
