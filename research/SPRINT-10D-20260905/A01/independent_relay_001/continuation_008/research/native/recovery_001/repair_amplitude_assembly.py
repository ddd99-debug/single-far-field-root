from pathlib import Path
import json,hashlib
base=Path(__file__).resolve().parent
old=base/'amplitude_complete_v1'
new=base/'amplitude_complete_v2'
assert not new.exists()
new.mkdir()
statement=(old/'statement.md').read_text(encoding='utf-8')
proof=(old/'blueprint.md').read_text(encoding='utf-8')
before='Put T=81/1146880. Both endpoints of the last interval, with error2T added to −2Re, lie between 368889621/10^9 and 369172127/10^9.'
after='Put T=81/1146880. Using the unrounded Taylor enclosures in the exact calculation below, the interval enclosing −2Re(e^(−6i)C)±2T is contained in [368889621/10^9,369172127/10^9]. The separately displayed coarse interval for Re(e^(−6i)C) is informational and is not substituted for those unrounded enclosures.'
assert before in proof
proof=proof.replace(before,after)
(new/'statement.md').write_text(statement,encoding='utf-8')
(new/'blueprint.md').write_text(proof,encoding='utf-8')
(new/'verification_request.json').write_text(json.dumps({'statement':statement,'proof':proof},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
audit=json.loads((old/'ASSEMBLY_AUDIT.json').read_text(encoding='utf-8'))
audit.update({'proof_sha256':hashlib.sha256((new/'blueprint.md').read_bytes()).hexdigest(),'proof_characters':len(proof),'preserved_pre_submission_v1':True,'repair':'Clarified that the physical derivative enclosure uses unrounded Taylor intervals, not rounded display endpoints. No arithmetic rerun or mathematical conclusion change. V1 was not submitted.'})
(new/'ASSEMBLY_AUDIT.json').write_text(json.dumps(audit,indent=2)+'\n',encoding='utf-8')
print(json.dumps(audit))
