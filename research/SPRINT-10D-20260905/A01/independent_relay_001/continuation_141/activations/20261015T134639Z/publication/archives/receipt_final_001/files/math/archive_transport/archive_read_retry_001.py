"""Run-local bounded retries of failed GET handshakes, around the frozen archiver.
No write request retry, changed TLS settings, new authentication, or model request.
"""
from pathlib import Path
from datetime import datetime, timezone
import importlib.util, json, sys, time, urllib.error

path=Path(__file__).with_name('archive_nonmodel_001.py')
spec=importlib.util.spec_from_file_location('unchanged_c141_archiver',path)
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
original_api=m.api

def read_retry_api(path, body=None, method=None, missing=False, raw=False):
    verb=method or ('GET' if body is None else 'POST')
    for attempt in range(1,4):
        try:
            return original_api(path,body,method,missing,raw)
        except urllib.error.URLError as exc:
            eligible=(verb=='GET' and body is None and 'handshake operation timed out' in str(exc))
            record={'at':datetime.now(timezone.utc).isoformat(),'method':verb,'path':path,
                    'attempt':attempt,'error_type':type(exc).__name__,'message':str(exc),
                    'retry':bool(eligible and attempt<3),'max_attempts_for_this_GET':3,
                    'single_request_timeout_unchanged':True,'TLS_verification_unchanged':True}
            if m.OP:
                with (m.OP/'GET_TRANSPORT_RETRIES.jsonl').open('a',encoding='utf-8') as f:
                    f.write(json.dumps(record,ensure_ascii=False)+'\n')
            if not eligible or attempt>=3:
                raise
            print(json.dumps({'GET_transport_retry':attempt,'path':path,'writes_retried':False}),flush=True)
            time.sleep(2)

m.api=read_retry_api
try:
    m.main()
except Exception as exc:
    result={'status':'STOPPED_FAIL_CLOSED','error_type':type(exc).__name__,
            'reason':str(exc),'remote_write_enabled':m.WRITE,'write_automatic_retries':0}
    if m.OP:m.save(m.OP/'FAILURE.json',result)
    print(json.dumps(result),file=sys.stderr)
    sys.exit(1)
