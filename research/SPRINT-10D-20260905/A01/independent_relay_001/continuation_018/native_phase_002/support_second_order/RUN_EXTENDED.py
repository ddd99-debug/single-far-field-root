"""Reproduce the explicitly noncertifying N=64,80 second-order diagnostic."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
import importlib.util,json,time
here=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('support_second_probe',here/'SECOND_ORDER_PROBE.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
start=time.time(); rows=[]
for n in (64,80):
    item=m.section(n)
    item['incident_legendre_series_in_diagnostic_truncated_at']=n+1
    item['finite_trace_defect_is_not_a_full_infinite_error_bound']=True
    rows.append(item); print(json.dumps(item),flush=True)
result={'status':'HEURISTIC ONLY; full incident and first-order tails not certified, homogeneous sectors unexhausted','sections':rows,'elapsed_seconds':time.time()-start,'decimal_precision':m.getcontext().prec}
(here/'OUTPUT_EXTENDED.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
