from pathlib import Path
from datetime import datetime,timezone
import json
r=Path.cwd();now=datetime.now(timezone.utc).isoformat()
row='| C2 | sub56，PID1180452 | 完整物理关联端口场的剩余non-spherical整零壁seed：compact系数/全部核/真实相位约束 | 22:49UTC前新原生TASK生效；旧整壁筛查自然结束/main全卡与最终log已读；不重复sphere或AP |'
for name in ['ROUTES.md','expert_guidance/GUIDANCE.md','HALF_ORIGINAL_COUNTEREXAMPLES_ACK_20261022.md']:
 p=r/name;lines=p.read_text().splitlines()
 for i,line in enumerate(lines):
  if line.startswith('| C2 |'):lines[i]=row;break
 p.write_text('\n'.join(lines)+'\n')
note='\n22:49UTC发布前自然事件：C2旧PID1145091已退出，main全最终卡/日志核对，新的remainingnon-sphericalwhole-root任务在sub56 PID1180452实际启动。compactfield/完整phasecokernel仅advice，未宣布一般root不存在。GM14a3770235587560。六研究各半保持，无新gate。\n'
for name in ['ROUTES.md','HALF_ORIGINAL_COUNTEREXAMPLES_ACK_20261022.md']:
 with (r/name).open('a') as f:f.write(note)
p=r/'control/launch-20261021/HALF_SPLIT_CURRENT_STATE.json';s=json.loads(p.read_text());s['observed_at_utc']=now;s['C'][1]={'role':'sub56','pid':1180452,'started_before_utc':'2026-10-21T22:49:10Z','task':'helper_c_port_model_non_spherical_root.md','previous_task_naturally_completed':True,'main_read_whole_return':True};p.write_text(json.dumps(s,ensure_ascii=False,indent=2)+'\n')
p=r/'.checkpoint-drafts/current.md';s=p.read_text();a=s.index('## 4. 当前完整路线板');b=s.index('## 5. ',a);s=s[:a]+'## 4. 当前完整路线板\n\n'+(r/'ROUTES.md').read_text()+'\n'+s[b:]
s=s.replace('C56自然收束后已有明确non-sphericalroot后继，未预记启动。','C56已自然收束并由main全文核读；PID1180452新的remainingnon-sphericalwhole-root任务已实际启动。')
s=s.replace('当前2worker＋4nativehelper共6研究','当前a27/n27两worker＋sub55/56/57/58四nativehelper共6研究')
p.write_text(s);print('Late C2 natural handoff folded before immutable checkpoint publication.')
