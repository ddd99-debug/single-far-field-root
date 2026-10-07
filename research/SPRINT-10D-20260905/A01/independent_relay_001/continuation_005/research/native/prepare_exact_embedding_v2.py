from pathlib import Path
import json
lane = Path('results/relay001/main/continuation_005')
source = (lane/'assemble_global_structure.py').read_text(encoding='utf-8')
source = source.replace("dest = lane / 'global_structure_v1'", "dest = lane / 'global_structure_v2'")
source = source.replace("target.write_text(content, encoding='utf-8')", "target.write_bytes(content.encode('utf-8'))")
(lane/'assemble_global_structure_v2.py').write_bytes(source.encode('utf-8'))
(lane/'global_structure_v1/STATUS.json').write_bytes((json.dumps({'native_verification':'NOT_RUN','reason':'Pre-submission packaging audit: Windows text writing normalizes embedded line endings. Full mathematical contents retained, but v2 uses exact UTF-8 bytes for the promised verbatim proof embedding. Prepared v1 request preserved; no native report exists for it.','replacement':'global_structure_v2','mathematical_change':False},indent=2)+'\n').encode('utf-8'))
