"""M81 author preparation, provisional until root reports actual terminal.
This draft only observes and classifies into HERE. No public write, native
request, arithmetic replay, Git action or source modification is implemented.
Final assembly/base checks and one-shot export are added only after reading
the author's actual terminal assembly/seal and root authorization.
"""
from pathlib import Path
import argparse, difflib, importlib.util, json, sys
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
RELAY = HERE.parent.parent
GEN = RELAY/'.runtime/generation'
PID = 'relay001/continuation_013_graph_trace'
SRC = GEN/'results'/PID
REFS = GEN/'data'/(PID+'.refs')
LOGS = GEN/'logs'/PID
MEM = GEN/'memory'/PID
DEST = RELAY/'continuation_013/graph_trace'
CANDIDATE = 'M81_quadratic_graph_distributions_and_physical_bridge'
CORE_PATH = RELAY/'.runtime/c013_m79_verifier_export_prepare/lossless_export_core.py'
CORE_SHA = 'c31159b9dbb319d10f6acf20f8d48d75f869fb6b81e91bc9056c498a9f6b8377'
import hashlib
assert hashlib.sha256(CORE_PATH.read_bytes()).hexdigest() == CORE_SHA
sp = importlib.util.spec_from_file_location('m81_lossless_core', CORE_PATH)
lc = importlib.util.module_from_spec(sp); sp.loader.exec_module(lc)

def sha(path): return lc.digest(path.read_bytes())
def rel(path): return lc.relative(RELAY, path)
def read(path): return path.read_text(encoding='utf-8-sig')
def jread(path): return lc.strict_json(path.read_bytes())
def record(path):
    raw=path.read_bytes()
    return {'source_relative':rel(path),'sha256':lc.digest(raw),'bytes':len(raw)}
def put(name, value):
    with lc.safe(HERE,name).open('xb') as f:f.write(lc.encoded(value))

def classify():
    files=[];excerpts=[];private=[];jsonl=[]
    def omit(path, reason):
        private.append({**record(path),'reason':reason})
    def add(path, desired, category):
        if path.name=='native.log':
            omit(path,'Complete native conversation stays private, including an empty live log.');return
        if path.is_relative_to(REFS/'public') or path.suffix.lower() in ('.pdf','.html','.htm','.png','.jpg','.jpeg'):
            omit(path,'Complete third-party primary source, extracted full text or render stays private.');return
        if path.name=='THEOREM_SEARCH_RAW.json':
            omit(path,'Verbatim raw theorem-search response stays private; separate author applicability records selected.');return
        assert path.suffix!='.pyc' and '__pycache__' not in path.parts
        if path.suffix=='.jsonl':
            selection=lc.select_jsonl(RELAY,path,DEST,desired)
            for key in ['files','excerpts']:
                for row in selection[key]:row['category']=category
            files.extend(selection['files']);excerpts.extend(selection['excerpts'])
            jsonl.append({k:v for k,v in selection.items() if k not in ('files','excerpts','payload')} | {'source_relative':rel(path)})
            if selection['source_whole_private']:omit(path,'Mixed JSONL: only full safe original lines selected as exact byte excerpts.')
            return
        if path.suffix=='.json' and lc.has_raw_payload(jread(path)):
            omit(path,'Complete JSON contains raw result/tool payload. No field redaction is presented as an original copy.');return
        row,_=lc.whole_record(RELAY,path,DEST,desired,allow_cp936_derivative=True)
        row['category']=category;files.append(row)
    for base,prefix,category in [(SRC,'','complete author proof/code/certificate/history'),
        (REFS,'support/','actual staged original graph support'),
        (MEM,'native_records/memory/','complete structured author memory'),
        (LOGS,'native_records/logs/','actual execution logs and live status snapshot')]:
        for path in sorted(base.rglob('*')):
            if path.is_file():add(path,prefix+path.relative_to(base).as_posix(),category)
    add(GEN/'data'/(PID+'.md'),'native_records/author_input.md','exact governing native author input')
    add(RELAY/'continuation_013/inputs/GRAPH_TRACE_BINDING.json','native_records/GRAPH_TRACE_BINDING.json','actual staged input/source binding')
    payload=lc.materialize(RELAY,files,excerpts)
    return {'files':files,'excerpts':excerpts,'excluded_private_files':private,
        'jsonl_complete_line_selection':jsonl,'all_selected_sources_materialized_read_only':True,
        'maximum_current_public_path':max(len(str(DEST/n)) for n in payload)}

def staged_binding():
    binding=jread(RELAY/'continuation_013/inputs/GRAPH_TRACE_BINDING.json')
    assert binding['input_sha256']==sha(GEN/'data'/(PID+'.md'))=='889aafa726d230502e65cb901976114ac2971459962b4814e3a6e70134a81bcd'
    rows=[]
    for r in binding['references']:
        staged=lc.safe(GEN,r['staged_relative']);source=lc.safe(RELAY,r['source_relative'])
        assert staged.read_bytes()==source.read_bytes()
        assert sha(staged)==r['sha256'] and staged.stat().st_size==r['bytes']
        rows.append({'staged':record(staged),'actual_original':record(source),'byte_exact':True})
    return {'input':record(GEN/'data'/(PID+'.md')),'binding':record(RELAY/'continuation_013/inputs/GRAPH_TRACE_BINDING.json'),
        'all_nine_staged_source_copies_match':len(rows)==9,'rows':rows,
        'staged_manifest_scope':'A byte-exact preserved provenance copy, not a manifest rooted at REFS: several original private entries were deliberately not staged. Final checks must retain this distinction.'}

def preterminal_comparison():
    old=RELAY/'.runtime/c013_graph_root_read_preterminal';rows=[]
    for name in ['CORE_PROOF.md','OTHER_PROOFS.md']:
        source=old/name;current=SRC/name
        before=source.read_bytes();after=current.read_bytes()
        diff=''.join(difflib.unified_diff(before.decode('utf-8-sig').splitlines(True),after.decode('utf-8-sig').splitlines(True),fromfile=rel(source),tofile=rel(current)))
        rows.append({'root_read_snapshot':record(source),'observed_author_file':record(current),
            'byte_identical':before==after,'complete_utf8_unified_diff':diff,'author_still_live_at_observation':True})
    return rows

def observe():
    # One substantive observation. It does not poll for assembly or terminal.
    value={'state':'PROVISIONAL_AUTHOR_LIVE_ROOT_TERMINAL_NOT_YET_REPORTED','candidate_provisional':CANDIDATE,
        'destination_provisional':rel(DEST),'root_terminal_notification_received':False,
        'terminal_freeze_claimed':False,'final_spec_generated':False,'public_writes':0,'native_requests':0,
        'scope':'Mechanical preparation only, not acceptance. Final source state may change.',
        'run_status_observed':jread(LOGS/'run_status.json'),'run_status_binding':record(LOGS/'run_status.json'),
        'reused_lossless_core':record(CORE_PATH),'staged_input_binding':staged_binding(),
        'preterminal_exact_snapshot_comparison':preterminal_comparison(),
        'source_selection':classify(),
        'helper_manifest':lc.verify_manifest(RELAY,SRC/'graph_helper/CHECKSUMS.sha256',SRC/'graph_helper'),
        'final_gate':'Only explicit root actual-terminal notification allows final assembly/seal/base audit and complete spec generation.'}
    put('PROVISIONAL_OBSERVATION.json',value)
    print(json.dumps({'state':value['state'],'wholefiles':len(value['source_selection']['files']),
        'excerpts':len(value['source_selection']['excerpts']),'private_exclusions':len(value['source_selection']['excluded_private_files']),
        'public_writes':0,'native_requests':0,'final_spec_generated':False}))

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--observe',action='store_true')
    args=parser.parse_args()
    if not args.observe:raise SystemExit('Provisional only. Use --observe once; no final or public-write mode exists yet.')
    observe()

if __name__=='__main__':main()
