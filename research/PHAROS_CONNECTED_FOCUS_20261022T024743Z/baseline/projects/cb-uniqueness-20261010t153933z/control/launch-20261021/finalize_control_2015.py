from pathlib import Path
root=Path.cwd()
old='| sub55，N独立反检验 | C137/C140同权逆全m结构，CP1–CP5具体检查已成卡main全文读 | 无结构性宽度损失发现，但弱DtN阶数/归一化双侧尾/weighteddual/原p重建仍须完整证明；GM1f8db21b9ae81d7c已交共享，不冒称a23有未读错误 |'
new='| sub55，N独立核心推广screen | CP1–CP5已完成main全读并入GM；20:29同份额原生续查C043phase032正容量零体积核心的准确消费者量词 | 区分预定单调障碍族与任意未知B缩进核心；不以volume小代capacity/Mosco，不重复a23/r2b24；固定screen的独立原p/W预算若未付须明确 |'
for name in ['ROUTES.md','.checkpoint-drafts/current.md','control/launch-20261021/CONTROL_BEAT_2015.md']:
    p=root/name;t=p.read_text();assert old in t;t=t.replace(old,new)
    p.write_text(t)
note='\n\n20:29自然补位：sub55的CP1–CP5完整卡已main全文读、GM1f8db21b9ae81d7c交共享，旧进程自然结束。同一份额实际原生续启动helper_n_positive_capacity_core_screen.md，核C043phase032的正容量零体积极限能否消费任意未知B缩进核心；不重复两个prolate证明、不默认单调/包含K/唯一极限。当前仍N4/X2=6，无在途gate。后端check-codex实际回答ok；近期日志有既往API错误，但工人/助手持续活动，未把它当数学难度或宣称当前断网。\n'
for name in ['ROUTES.md','expert_guidance/GUIDANCE.md','N_PRIORITY_C043_C137_ACK_20261021.md','PARALLEL_EXPANSION_ACK_20261021.md','control/launch-20261021/CONTROL_BEAT_2015.md']:
    with (root/name).open('a') as f:f.write(note)
p=root/'.checkpoint-drafts/current.md';t=p.read_text();a=t.index('## 4. 当前完整路线板');b=t.index('## 5. 自上次快照',a);t=t[:a]+'## 4. 当前完整路线板\n\n'+(root/'ROUTES.md').read_text()+'\n'+t[b:]
t=t.replace('及时综合55CP卡与56/57新screen','55CP卡已交共享，55续查正容量核心的真实极限量词；及时综合56/57新screen')
p.write_text(t)
print('Current live allocation and complete private snapshot reconciled before publication.')
