from pathlib import Path
p=Path('results/c018_original/C018_NATIVE_LEAD_001/phase_075/tasks/B2/RESULT.md')
s=p.read_text(encoding='utf-8')
s=s.replace('original input and phase075 COMMON_INPUT first; INITIAL_JUDGMENT and native memory then initialized/persisted before any prior mathematical reports.', 'phase075 COMMON_INPUT, then the original input and local skills; native memory initialized before mathematical reasoning; INITIAL_JUDGMENT then saved and appended to memory before any prior mathematical reports.')
p.write_text(s,encoding='utf-8')
p=Path('results/c018_original/C018_NATIVE_LEAD_001/phase_075/tasks/B2/PROOF.md')
s=p.read_text(encoding='utf-8')
s=s.replace('The complete native theorem-search outputs are stored in SEARCH_RAW.json and native memory.', 'Dedicated raw native theorem-search captures are stored in SEARCH_RAW.json, SEARCH_SOURCES_RAW.json and native memory. Earlier exploratory outputs are summarized in the memory records; no missing raw output is presented as a fresh run.')
p.write_text(s,encoding='utf-8')
root=p.parent
import hashlib
lines=[]
for f in sorted(root.rglob('*')):
    if f.is_file() and f.name!='CHECKSUMS.sha256':
        lines.append(hashlib.sha256(f.read_bytes()).hexdigest()+'  '+f.relative_to(root).as_posix())
(root/'CHECKSUMS.sha256').write_text('\n'.join(lines)+'\n',encoding='ascii')
print('Wrote',len(lines),'file hashes')
