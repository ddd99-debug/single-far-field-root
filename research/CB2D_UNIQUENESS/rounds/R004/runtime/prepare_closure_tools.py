"""Prepare reviewed R004-only helpers. Does not stop, stage, or commit anything."""
from pathlib import Path

R = Path(__file__).resolve().parent
OLD = R.parents[1]/'R003/runtime'
text = (OLD/'inspect_stop_state.py').read_text(encoding='utf-8').replace('R003','R004')
text = text.replace("R = Path(__file__).resolve().parent\n", "R = Path(__file__).resolve().parent\nattempt = json.loads((R/'CURRENT_EXECUTION_ATTEMPT.json').read_text(encoding='utf-8'))\nACTIVE = R/attempt['relative_path']\n")
text = text.replace("stop_path = R / 'NATIVE_PROCESS_STOP.json'", "stop_path = ACTIVE / 'NATIVE_PROCESS_STOP.json'")
text = text.replace("(R / 'NATIVE_MAIN_PROCESS.json')", "(ACTIVE / 'NATIVE_MAIN_PROCESS.json')")
text = text.replace("(R / 'VERIFIER_PROCESS.json')", "(ACTIVE / 'VERIFIER_PROCESS.json')")
text = '\n'.join(line for line in text.splitlines() if "'shared_port_8092_open_read_only_observation':" not in line)+'\n'
assert not (R/'inspect_stop_state.py').exists()
(R/'inspect_stop_state.py').write_text(text, encoding='utf-8')

text = (OLD/'publish_research.py').read_text(encoding='utf-8')
text = text.replace('R003','R004').replace('r003','r004')
text = text.replace('a418c46e7c75d61aa1e85224d27e6dea8e570128', '7660904718584a70fe44cb3483a11e433e9b2e9d')
text = text.replace('INPUT_PUBLICATION_PATHS.txt', 'PREFLIGHT_PATHS.txt')
text = text.replace('assert len(input_paths) == 10', 'assert len(input_paths) == 33')
text = text.replace('existing_input_files_byte_unchanged', 'existing_preflight_files_byte_unchanged')
text = text.replace('CB2D R004: preserve scoped proofs, failed routes and unresolved checkpoint',
                    'CB2D R004: preserve actual source-action proofs and unresolved branch limits')
assert not (R/'publish_research.py').exists()
(R/'publish_research.py').write_text(text, encoding='utf-8')
print('Prepared R004 stop-observation and explicit-path publication helpers. Neither executed.')
