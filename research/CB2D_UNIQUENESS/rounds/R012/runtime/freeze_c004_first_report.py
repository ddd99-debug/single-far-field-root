from pathlib import Path
import json,hashlib,datetime,subprocess
R=Path(__file__).resolve().parents[1]
src=R/'native/C/results/R012_C/FIRST_REPORT_004.md';dst=R/'reviews/C004_FIRST_REPORT_FROZEN'
assert src.is_file() and not dst.exists()
assert not (R/'runtime/dispatches/MAIN_003/DISPATCH.json').exists(),'Snapshot must precede original-main reply stage'
raw=subprocess.check_output(['powershell','-NoProfile','-Command',"$p=Get-Item -LiteralPath '"+str(src)+"'; [pscustomobject]@{CreationTimeUtc=$p.CreationTimeUtc.ToString('o');LastWriteTimeUtc=$p.LastWriteTimeUtc.ToString('o');Length=$p.Length} | ConvertTo-Json -Compress"])
timing=json.loads(raw.decode('utf-8-sig'));b=src.read_bytes();dst.mkdir(parents=True);(dst/src.name).write_bytes(b)
assert src.read_bytes()==b
record={'root_snapshot_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source':str(src),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'native_stage_still_may_be_running':True,'author_reply_received_before_snapshot':False,'same_main_next_stage_not_dispatched':True,'filesystem_observation':timing,'scope':'C004 targeted participating nonleading first report; not C003 backfill, not two fresh whole-branch reviews; no historical freeze time invented.'}
(dst/'FIRST_REPORT_MANIFEST.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(record))
