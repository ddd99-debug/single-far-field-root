"""Prepare guarded R003-only closure helpers; never execute them here."""
from pathlib import Path
R=Path(__file__).resolve().parent
OLD=R.parents[1]/'R002/runtime'
assert OLD.is_dir()
text=(OLD/'inspect_stop_state.py').read_text(encoding='utf-8')
text=text.replace('R002','R003')
text='\n'.join(line for line in text.splitlines() if "'earlier_concurrent_probe':" not in line)+'\n'
assert not (R/'inspect_stop_state.py').exists()
(R/'inspect_stop_state.py').write_text(text,encoding='utf-8')
text=(OLD/'publish_research.py').read_text(encoding='utf-8')
text=text.replace('R002','R003').replace('r002','r003')
text=text.replace("EXPECTED_HEAD = '8da5b32783817210103ffea8e2ec253fa61604ff'", "EXPECTED_HEAD = 'a418c46e7c75d61aa1e85224d27e6dea8e570128'")
text=text.replace("for name in ['TASK.md', 'REVIEW_AND_MATHEMATICAL_START.md', 'SOURCE_MAP.json', 'MANIFEST.json']:\n    assert get('show', EXPECTED_HEAD + ':' + PREFIX + name) == (ROUND / name).read_bytes()", "input_paths = (R / 'INPUT_PUBLICATION_PATHS.txt').read_text(encoding='utf-8').splitlines()\nassert len(input_paths) == 10\nfor path in input_paths:\n    assert path.startswith(PREFIX)\n    assert get('show', EXPECTED_HEAD + ':' + path) == (REPO / path).read_bytes(), path\nassert json.loads((R / 'ISOLATION_AUDIT.json').read_text(encoding='utf-8'))['old_rounds_all_unchanged']")
text=text.replace("'existing_input_files_byte_unchanged': 4", "'existing_input_files_byte_unchanged': len(input_paths)")
assert not (R/'publish_research.py').exists()
(R/'publish_research.py').write_text(text,encoding='utf-8')
print('Prepared inspect_stop_state.py and publish_research.py. Neither executed.')
