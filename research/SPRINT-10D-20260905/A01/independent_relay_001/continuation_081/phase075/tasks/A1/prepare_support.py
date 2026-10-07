from pathlib import Path
p=Path(__file__).resolve().parent
old=p.parents[2]/'phase_074'
s=(old/'updated_whole_trace_certificate.py').read_text(encoding='utf-8-sig').split('records=[]')[0]
s=s.replace("source=json.loads((out/'UPDATED_FINITE_RESPONSE.json').read_text(encoding='utf-8'))",'# Source loading moved to caller; all interval arithmetic preserved.')
(p/'interval_support.py').write_text(s,encoding='utf-8')
n=(old/'finite_all_angle_norms_certificate.py').read_text(encoding='utf-8-sig').split('s1=json.loads')[0]
(p/'norm_support.py').write_text(n,encoding='utf-8')
print('Copied complete exact interval and Taylor-jet definitions, no old computation.')
