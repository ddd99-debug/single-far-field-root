from pathlib import Path
import json,hashlib,datetime
ROOT=Path(__file__).resolve().parents[1]
src=ROOT/'runtime/certify_symbol_011.py';dst=ROOT/'runtime/certify_symbol_012.py'
text=src.read_text(encoding='utf-8')
needle="  out.append(value)\nma=finite_moments"
assert text.count(needle)==1
fixed=text.replace(needle,"  out.append(value)\n return out\nma=finite_moments")
fixed=fixed.replace("coordinator_certificate_011","coordinator_certificate_012")
assert not dst.exists()
dst.write_text(fixed,encoding='utf-8')
receipt={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'failed_script':str(src),'failed_script_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),
 'observed_tool_exit_code':1,'observed_stdout':'source_intervals_complete at 2026-10-20T16:37:24.275824+00:00',
 'observed_exception':"TypeError: 'NoneType' object is not subscriptable",
 'observed_location':'line116 tail moments expression: finite_moments omitted return out',
 'raw_output_basis':'Actual visible exec tool result, not a fabricated native-model return',
 'failure_preserved':True,'mathematical_claim_from_failed_run':False,
 'fixed_script':str(dst),'fixed_script_sha256':hashlib.sha256(dst.read_bytes()).hexdigest(),
 'change':'Add missing return out; output into a new 012 directory; mathematical formulas unchanged'}
with (ROOT/'runtime/SYMBOL_CERTIFICATE_011_FAILURE_AND_012_REPAIR.json').open('x',encoding='utf-8') as f:
 json.dump(receipt,f,ensure_ascii=False,indent=2);f.write('\n')
print(json.dumps({'new_script':str(dst),'old_failure_preserved':True}))
