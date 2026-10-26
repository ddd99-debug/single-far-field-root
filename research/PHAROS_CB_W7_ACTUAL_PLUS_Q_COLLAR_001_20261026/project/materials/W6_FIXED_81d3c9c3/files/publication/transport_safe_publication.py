"""Bounded transport retry for identical content-addressed blobs/trees only.
No permissions/rate-limit/HTTP retry, no commit/ref retry, no force, no new channel.
The original publisher and frozen payload remain unchanged.
"""
from pathlib import Path
from datetime import datetime, timezone
import importlib.util, json, sys, time, hashlib, base64
import urllib.error, ssl, http.client

A=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('same_single_writer',A/'publication/archive_w6_001.py')
pub=importlib.util.module_from_spec(spec);spec.loader.exec_module(pub)
original=pub.ch.api
log=A/'publication/TRANSPORT_EVENTS.jsonl'
cache=A/'publication/CONTENT_OBJECT_CACHE.json'
saved=json.loads(cache.read_bytes()) if cache.exists() else {}
def record(v):
    v['at']=datetime.now(timezone.utc).isoformat()
    with log.open('a',encoding='utf8') as f:f.write(json.dumps(v,ensure_ascii=False)+'\n')
def wrapped(path,body=None,**kwargs):
    method=kwargs.get('method') or ('POST' if body is not None else 'GET')
    content_addressed=method=='POST' and path in ['git/blobs','git/trees']
    key=None
    if content_addressed:
        key=path+':'+hashlib.sha256(json.dumps(body,sort_keys=True,separators=(',',':')).encode()).hexdigest()
        if key in saved:
            record({'event':'reuse_successful_identical_content_response','path':path,'sha':saved[key]['sha']})
            return saved[key]
    for attempt in range(1,4 if content_addressed else 2):
        try:
            out=original(path,body,**kwargs) if body is not None else original(path,**kwargs)
            if content_addressed:
                saved[key]=out;cache.write_text(json.dumps(saved,indent=2)+'\n',encoding='utf8')
            record({'event':'success','path':path,'method':method,'attempt':attempt})
            return out
        except (urllib.error.URLError,TimeoutError,ConnectionError,ssl.SSLError,http.client.IncompleteRead) as exc:
            if isinstance(exc,urllib.error.HTTPError):raise
            record({'event':'transport_exception','path':path,'method':method,'attempt':attempt,'type':type(exc).__name__,'message':str(exc),'ref_mutation_retry':False})
            if not content_addressed or attempt>=3:raise
            time.sleep(min(5*attempt,10))
pub.ch.api=wrapped
action,label=sys.argv[1:3]
record({'event':'start','action':action,'label':label,'original_publisher_sha256':hashlib.sha256((A/'publication/archive_w6_001.py').read_bytes()).hexdigest()})
try:
    {'publish':pub.publish,'readback':pub.readback}[action](label)
except BaseException as exc:
    record({'event':'failed','action':action,'label':label,'type':type(exc).__name__,'message':str(exc)})
    raise
record({'event':'completed','action':action,'label':label})
