from pathlib import Path
import json
import hashlib
import subprocess
import shutil
import urllib.request

base = Path(__file__).resolve().parent
replay = base / 'replay'
comparisons = []
for name in ['complex_dipole_certificate.json','exact_angular_checks.json',
             'exact_coefficient_checks_stdlib.json','exact_localized_kernel_checks.json',
             'actual_N_interval_evaluation_v3.json']:
    fresh = json.loads((replay / name).read_text(encoding='utf-8'))
    original = json.loads((replay / ('supplied_' + name)).read_text(encoding='utf-8'))
    changed = [k for k in sorted(set(fresh) | set(original)) if fresh.get(k) != original.get(k)]
    assert not (set(changed) - {'timestamp_utc','script_sha256','python_version'}), (name, changed)
    rec = {'name':name, 'changed_top_level_keys':changed,
           'all_mathematical_output_fields_identical':True}
    if 'script_sha256' in changed:
        code = (replay / name.replace('.json','.py')).read_bytes()
        rec['source_hash_note'] = 'Fresh executable is bound to the supplied code block; original hash checked against newline variants below.'
        rec['supplied_hash'] = original['script_sha256']
        rec['fresh_LF_hash'] = hashlib.sha256(code).hexdigest()
        rec['CRLF_hash'] = hashlib.sha256(code.replace(b'\n',b'\r\n')).hexdigest()
        rec['LF_extra_newline_hash'] = hashlib.sha256(code+b'\n').hexdigest()
    comparisons.append(rec)
(base / 'REPLAY_COMPARISON.json').write_text(json.dumps(comparisons,indent=2)+'\n',encoding='utf-8')
print(json.dumps(comparisons,indent=2), flush=True)

source = base / 'primary_sources'
source.mkdir(exist_ok=True)
url = 'https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf'
with urllib.request.urlopen(url,timeout=30) as response:
    pdf = response.read()
    metadata = {'url':url,'status':response.status,'bytes':len(pdf),'sha256':hashlib.sha256(pdf).hexdigest()}
destination = source / 'KIR93.pdf'
destination.write_bytes(pdf)
assert metadata['sha256'] == '626e3d69b0ce94f6a7f8d0584d29c048a16994e642444cfb721ea7303cd48e34'
poppler = shutil.which('pdftoppm')
pdftotext = shutil.which('pdftotext')
assert poppler and pdftotext
metadata['pdftoppm'] = poppler
metadata['pdftotext'] = pdftotext
for page in [4,7,8]:
    subprocess.run([poppler,'-f',str(page),'-l',str(page),'-r','110','-singlefile','-png',str(destination),str(source / ('kirsch_pdf_page_'+str(page)))],check=True,capture_output=True)
subprocess.run([pdftotext,'-f','3','-l','9','-layout','-enc','UTF-8',str(destination),str(source/'kirsch_printed_82_88.txt')],check=True,capture_output=True)
(source/'SOURCE_ACCESS.json').write_text(json.dumps(metadata,indent=2)+'\n',encoding='utf-8')
print(json.dumps(metadata,indent=2))
