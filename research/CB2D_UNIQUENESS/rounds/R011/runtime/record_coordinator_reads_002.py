from pathlib import Path
import hashlib,json,datetime
ROOT=Path(__file__).resolve().parents[1]
items=[]
expected={
 'A_001':'f995fb4e282e81262a6b88f55e41558d67a7f1c70dba50eee1adf3000960f131',
 'B_001':'47958dc5b428fa3336436183815da7a41e64720e02039b119a39a8fc143d7bfc',
 'C_001':'33a57356002a6ed6b358f2c2a1f25766bb21aaca791eda8a46ef50c66f06f794',
 'MAIN_001':'0f8e0a60014d3b8a459b1303cd8139900ef9a4fbdfabadecb10f6f46088a7cd0'
}
notes={
 'A_001':'Final frozen proof read in full in complementary chunks. An initially truncated combined response was not counted as full; lines 43-62 and 61-280 were re-read to cover its gap.',
 'B_001':'Final frozen proof read in full using lines 1-200, 201-350, 351-470 and the last 40 lines. Final section 5.7 and final reproducibility qualifications included.',
 'C_001':'Entire 26876-byte final proof was read before the first context compaction; its frozen SHA256 matches that actually read version. No new full-read claim is based only on a hash.',
 'MAIN_001':'Entire frozen 20531-byte final proof re-read after freeze, rather than inheriting an earlier 19537-byte draft.'
}
for stage,sha in expected.items():
 p=ROOT/'results/frozen'/stage/'PERSONAL_DERIVATION_001.md';b=p.read_bytes()
 assert hashlib.sha256(b).hexdigest()==sha,stage
 items.append({'path':p.relative_to(ROOT).as_posix(),'sha256':sha,'bytes':len(b),'lines':len(b.decode('utf-8').splitlines()),'actual_read_scope':'full current frozen author proof','reading_basis':notes[stage],'independent_mathematical_acceptance':False})
out={'recorded_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'role':'outer coordinator, additional to original native main','stage':'first-wave final frozen proof reading','files':items,'historical_missing_prompt_reconstruction':False,'native_memory_success_claim':False}
p=ROOT/'results/COORDINATOR_READ_LEDGER_002.json'
with p.open('x',encoding='utf-8') as f:json.dump(out,f,ensure_ascii=False,indent=2);f.write('\n')
print(json.dumps({'files':len(items),'hashes_match_actual_read_versions':True,'scope':'reading, not independent acceptance'}))
