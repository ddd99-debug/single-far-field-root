from pathlib import Path
p=Path(__file__).resolve().parent
s=(p/'repair_wall_certificate.py').read_text(encoding='utf-8')
s=s.replace('REPAIR_RESPONSE.json','DEPARTURE_RESPONSE.json').replace('REPAIR_WALL_CERTIFICATE.json','INITIAL_ENDPOINT_PLUS_CERTIFICATE.json').replace("for mode in ['derivative','endpoint']:","for mode in ['endpoint']:").replace('for side in range(2):','for side in range(1):')
(p/'initial_endpoint_certificate.py').write_text(s,encoding='utf-8')
s=(p/'repair_norm_certificate.py').read_text(encoding='utf-8').replace('REPAIR_RESPONSE.json','DEPARTURE_RESPONSE.json').replace('REPAIR_NORM_CERTIFICATE.json','INITIAL_NORM_CERTIFICATE.json')
(p/'initial_norm_certificate.py').write_text(s,encoding='utf-8')
print('Prepared initial rejected departure plus-wall certificate; its minus endpoint equals repair minus endpoint exactly.')
