from pathlib import Path
A=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_156/activations/20261021T012247Z')
src=Path('G:/c155_launch_review_001.py').read_text(encoding='utf8')
src=src.replace('continuation_155/activations/20261020T201109Z','continuation_156/activations/20261021T012247Z').replace('results/c155','results/c156')
anchor="reg=json.loads((R/'ROLE_REGISTRY.json').read_bytes())"
assert anchor in src
src=src.replace(anchor,"q=json.loads((R/'PRE_REVIEW_QUOTA_GATE.json').read_bytes())\nassert q['ordinaryUsageAllowed'] and q['remaining_percent']>5 and q['within_same_recorded_week']\n"+anchor)
dst=Path('G:/c156_launch_review_001.py');assert not dst.exists();dst.write_text(src,encoding='utf8',newline='\n')
print(str(dst))
