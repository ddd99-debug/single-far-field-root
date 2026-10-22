from pathlib import Path
from datetime import datetime,timezone
import json
r=Path.cwd();now=datetime.now(timezone.utc).isoformat()
for name in ['ROUTES.md','expert_guidance/GUIDANCE.md','HALF_ORIGINAL_COUNTEREXAMPLES_ACK_20261022.md']:
 p=r/name;s=p.read_text();lines=s.splitlines();changed=False
 for i,line in enumerate(lines):
  if not changed and line.startswith('| C2 |'):
   lines[i]='| C2 | sub56，PID1145091 | 调谐后物理关联full leading field是否有完整合法outer零壁；保全部球Poisson核、实际load/Gram及realA，不与n27source渐近重复 | 22:26:39UTC前新原生TASK已启动；旧PID1089950自然结束/最终卡与log已读 |';changed=True
 assert changed
 s='\n'.join(lines)+'\n';s=s.replace('当前22:25UTC核实六份研究','当前22:26:39UTC核实六份研究',1)
 s=s.replace('C2仍是实际C任务自然收束，不假记其新任务已生效。','C2旧任务已自然结束，新完整outer-wall任务已实际生效。',1)
 p.write_text(s)
p=r/'control/launch-20261021/HALF_SPLIT_CURRENT_STATE.json';s=json.loads(p.read_text());s['observed_at_utc']=now;s['C'][1]={'role':'sub56','pid':1145091,'started_before_utc':'2026-10-21T22:26:39Z','task':'helper_c_tuned_port_whole_zero_wall.md','previous_round_natural_end_utc':'2026-10-21T22:25:56Z'};p.write_text(json.dumps(s,ensure_ascii=False,indent=2)+'\n')
with (r/'ROUTES.md').open('a') as f:f.write('\n22:26后自然事件：C2完整卡自然完成，原进程已退出；新sub56完整leadingfield outer-wall任务启动，3C3U全部为新/保留实际研究。2225宏checkpoint不回改；下一control22:45:31/macro02:15:31不变。GM a9075718e0a51f08。\n')
# Correct current display fields; keep historical receipts in their existing records/backups.
jp=r/'C001_C151_READ_COVERAGE.json';d=json.loads(jp.read_text());rows={q['continuation']:q for q in d['rows']};q=rows['C081'];q['prior_unread_display_before_2226']=q['still_unread_or_unknown'];q['still_unread_or_unknown']='main历史原件未读；C4指定P/RESULT/FAILED/EXACT_NEXT已由stage11n和sub57全文读；C081其余A–C原P/实际原审及其它模块仍未知，C4本身无接受身份。';q['current_use']='C4完整实际单体/误差纠正式用于n26 wholeoutward诊断，已自然结束：无crediblefullreturn、无actual误差证书，非严格排除；不重复旧q-winding或bandscan。原P只归实际读者，主代理仅全报告/卡。';d['current_display_correction_2226']={'at_utc':now,'changed_ids':['C081'],'counts_unchanged':True,'main_original_credit_unchanged':True};jp.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
p=r/'C001_C151_READ_COVERAGE.md';lines=p.read_text().splitlines()
for i,line in enumerate(lines):
 if line.startswith('| C081 |'):
  c=line.split(' | ');assert len(c)==8;c[2]='main完整机制卡/新报告；历史原件未读';c[3]=c[3].replace('helper原件未知；','').replace('；sub57原RESULT','；helper sub57原RESULT');c[5]=q['current_use'];c[6]=q['still_unread_or_unknown'];lines[i]=' | '.join(c)
p.write_text('\n'.join(lines)+'\n')
print('Actual C2 handoff recorded; C081 display reconciled without changing historical reading counts.')
