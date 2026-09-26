from pathlib import Path
p=Path(__file__).resolve().parent;parent=p.parent
s=(p/'departure_response.py').read_text(encoding='utf-8-sig')
s=s.replace("zeta_strings[0]='1/2';zeta_strings[17]='-8/5'","zeta_strings[0]='7/10';zeta_strings[1]='2/5';zeta_strings[17]='-8/5'")
s=s.replace('DEPARTURE_RESPONSE.json','REPAIR_RESPONSE.json').replace('Exact prescribed finite departure','One exact compensated repair departure')
(p/'repair_response.py').write_text(s,encoding='utf-8')
for name in ['interval_support.py','norm_support.py']:(p/name).write_text((parent/name).read_text(encoding='utf-8-sig'),encoding='utf-8')
s=(parent/'current_wall_certificate.py').read_text(encoding='utf-8-sig')
s=s.replace('CURRENT_RESPONSE.json','REPAIR_RESPONSE.json').replace('CURRENT_WALL_CERTIFICATE.json','REPAIR_WALL_CERTIFICATE.json').replace("data['beta2_strings']","data['current_beta_strings']")
s=s.replace('import sys','import sys\nfrom functools import lru_cache\nhconstants=lru_cache(maxsize=None)(hconstants)')
(p/'repair_wall_certificate.py').write_text(s,encoding='utf-8')
s=(parent/'current_norm_certificate.py').read_text(encoding='utf-8-sig').replace('CURRENT_RESPONSE.json','REPAIR_RESPONSE.json').replace('CURRENT_NORM_CERTIFICATE.json','REPAIR_NORM_CERTIFICATE.json')
(p/'repair_norm_certificate.py').write_text(s,encoding='utf-8')
print('Prepared exact prescribed repair and owned copies of interval certificates; no frozen file changed.')
