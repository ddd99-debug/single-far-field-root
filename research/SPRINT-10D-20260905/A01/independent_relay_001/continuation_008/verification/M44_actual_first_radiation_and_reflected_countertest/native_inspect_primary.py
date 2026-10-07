from pathlib import Path
import hashlib, json, urllib.request
import pypdfium2 as pdfium

out=Path(__file__).resolve().parent/'primary_sources'
out.mkdir(exist_ok=True)
url='https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf'
with urllib.request.urlopen(url, timeout=30) as response:
    data=response.read()
    status=response.status
path=out/'KIR93.pdf'
path.write_bytes(data)
doc=pdfium.PdfDocument(data)
doc[3].render(scale=2).to_pil().save(out/'KIR93_page83.png')
record={'url':url,'http_status':status,'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest(),'pages':len(doc),'rendered_page_index':3}
(out/'SOURCE_BINDING.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
print(json.dumps(record,indent=2))

# Bind the v3 replay to the supplied source, including its extra blank line.
v3=out.parent/'v3_replay'
source=(v3/'actual_N_interval_evaluation_v3.py').read_bytes()
normalized=source.rstrip(b'\r\n')+b'\n'
record={'replayed_sha256':hashlib.sha256(source).hexdigest(),'single_terminal_newline_sha256':hashlib.sha256(normalized).hexdigest(),'submitted_artifact_sha256':'39d849b6bc9dbf63d9b90aba8cd09101b30dd82c15fd8d6c3ccad1093ba6e74b','difference':'Extra terminal blank line in replay extraction; code unchanged.'}
assert record['single_terminal_newline_sha256']==record['submitted_artifact_sha256']
(v3/'NEWLINE_BINDING.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
print(json.dumps(record,indent=2))
