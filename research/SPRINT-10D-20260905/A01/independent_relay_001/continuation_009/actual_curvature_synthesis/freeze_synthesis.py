"""Freeze this bounded derivation only. Does not read or modify Git."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json

OUT = Path(__file__).resolve().parent
binding = json.loads((OUT/'SOURCE_BINDING.json').read_text(encoding='utf-8'))
assert binding['all_binding_checks_pass'] is True
execution = {
    'kind': 'actual local source-binding script execution, not mathematics verification',
    'command': [r'C:\Users\dell\src\Rethlas\agents\generation\.venv-win\Scripts\python.exe',
                '-B', '-X', 'utf8', str(OUT/'bind_sources.py')],
    'observed_exit_code': 0,
    'tool_output_chunk_id': '8c4db6',
    'bind_sources_sha256': sha256((OUT/'bind_sources.py').read_bytes()).hexdigest(),
    'source_binding_sha256': sha256((OUT/'SOURCE_BINDING.json').read_bytes()).hexdigest(),
    'checks': {'source_files':43, 'original_source_map_checks':51,
               'complete_source_text_inclusions':39, 'public_statements':3},
    'all_checks_pass': True,
    'source_mutation': False, 'native_request': False, 'git_operation': False,
    'numerical_certificate_replay': 'NOT_RUN',
    'editor_note': 'A no-op wording patch failed to match before a subsequent exact-context insertion of the normalized-density definition. No original source or binding input was changed.',
}
assert len(binding['sources']) == 43
assert len(binding['original_source_map_checks']) == 51
assert len(binding['complete_embedded_source_checks']) == 39
assert len(binding['exact_public_statement_checks']) == 3
(OUT/'EXECUTION.json').write_text(json.dumps(execution, indent=2)+'\n', encoding='utf-8')
files=[]
for p in sorted(OUT.rglob('*')):
    if p.is_file() and p.name != 'FROZEN_MANIFEST.json':
        b=p.read_bytes()
        b.decode('utf-8-sig')
        files.append({'path':p.relative_to(OUT).as_posix(), 'bytes':len(b),
                      'sha256':sha256(b).hexdigest()})
manifest={
    'frozen_at_utc':datetime.now(timezone.utc).isoformat(),
    'scope':'Exact M47 curvature is not distribution-Herglotz, not tempered and not globally polynomially bounded, from complete compatible M47/M50/M51 proofs.',
    'mathematical_status':'Complete scoped corollary; no separate native submission.',
    'original_goal_solved':False,
    'M53_used_as_premise':False,
    'file_count':len(files), 'files':files,
    'manifest_excludes_itself':True,
}
target=OUT/'FROZEN_MANIFEST.json'
assert not target.exists(), 'Do not overwrite a frozen manifest'
target.write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'file_count':len(files), 'manifest_sha256':sha256(target.read_bytes()).hexdigest(),
                  'main_hashes':{p['path']:p['sha256'] for p in files if p['path'] in
                                 ['STATEMENT.md','PROOF.md','COMPATIBILITY.md','SOURCE_BINDING.json']}},indent=2))
