from pathlib import Path
import json,hashlib,datetime
ROOT=Path(__file__).resolve().parents[1]
names=['MAIN_001/PERSONAL_DERIVATION_001_v2.md','A_001/PERSONAL_DERIVATION_001.md','B_001/PERSONAL_DERIVATION_001.md','C_001/COMMON_PHYSICAL_SETUP_001.md','C_001/POSITIVE_SOURCE_ENERGY_001.md','C_001/CGO_DISK_COUNTERTEST_001.md','C_001/AUTHOR_SELF_CHECK_001.md','C_001/RESULT_001.md']
out={'recorded_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'reader':'outer coordinator /root','scope':'Full visible-text reads in this R009 turn, before or after exact freeze; not an independent nonauthor certification. C assembled PERSONAL body was indexed and its introduction/conclusion read; the three constituent complete proof files are listed separately, not falsely counted as an additional full read.','files':[{'path':'results/frozen/'+name,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()} for name in names for b in [(ROOT/'results/frozen'/name).read_bytes()]]}
(ROOT/'results/coordinator/READ_LEDGER_003.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'full_reads':len(names)}))
